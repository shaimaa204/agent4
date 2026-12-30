#!/usr/bin/env python3
"""Generate a short, grounded job application message via Groq and inject it into dashboard/index.html."""

from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_NAME = "openai/gpt-oss-120b"
MAX_TOKENS = 2000
REASONING_EFFORT = "low"
TEMPERATURE = 0.4
REQUEST_TIMEOUT = 30

START_MARKER = "<!-- TOOL_01_OUTPUT_START -->"
END_MARKER = "<!-- TOOL_01_OUTPUT_END -->"

PROFILE = """- Name: Shaimaa AlQahwaji
- B.Sc. in Artificial Intelligence, Zarqa University, graduated May 2026
- Coursework: natural language processing, distributed systems, cloud databases, operating systems
- Member of the Public Relations team, IEEE Zarqa University Student Branch
- Python: did the exercises of the 42 Amman Discovery Piscine Python track"""

SYSTEM_PROMPT = """You write short job application messages from a job description. Follow every rule strictly:
- Output one subject line first, then the message.
- Keep the message between 100 and 150 words.
- Use a professional, warm, and direct tone.
- Output plain text only, with no bullet points.
- Write in the same language as the job description.
- Use only facts from the provided background. Never invent experience, skills, employers, or numbers.
- Do not claim any requirement that the background does not show.
- Mention at most two points from the background, choosing the ones closest to the job.
- If the company name is not given in the job description, do not guess it.
- Do not use cliches such as "I am writing to express my interest".
- Coursework means studied, not built or applied.
- Never mention projects, work experience, results, or daily activities that the background does not state.
- If the job asks for something the background lacks, leave it out or say I am keen to learn it.
- For the IEEE membership, state only that I am a member of the Public Relations team."""


def load_env() -> None:
    """Load GROQ_API_KEY from a .env file in the script folder or its parent folder."""
    script_dir = Path(__file__).resolve().parent
    candidate_paths = [script_dir / ".env", script_dir.parent / ".env"]

    for env_path in candidate_paths:
        if not env_path.is_file():
            continue
        try:
            lines = env_path.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue

        for raw_line in lines:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[len("export ") :].strip()
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            if key != "GROQ_API_KEY":
                continue
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                value = value[1:-1]
            if not os.environ.get("GROQ_API_KEY"):
                os.environ["GROQ_API_KEY"] = value
        if os.environ.get("GROQ_API_KEY"):
            return


def get_api_key() -> str:
    """Return GROQ_API_KEY from the environment (loading .env if needed)."""
    load_env()
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Add it to the environment or a .env file "
            "in the script folder or its parent folder."
        )
    return api_key


def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Send a chat completion request to Groq and return the generated text."""
    api_key = get_api_key()

    payload = {
        "model": MODEL_NAME,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "reasoning_effort": REASONING_EFFORT,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        GROQ_API_URL,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            raw_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        if exc.code == 401:
            raise RuntimeError("Groq API error (401 Unauthorized): check your GROQ_API_KEY.") from exc
        if exc.code == 429:
            raise RuntimeError("Groq API error (429 Too Many Requests): rate limit exceeded.") from exc
        detail = ""
        try:
            detail = exc.read().decode("utf-8", errors="replace").strip()
        except OSError:
            pass
        message = f"Groq API HTTP error ({exc.code} {exc.reason})."
        if detail:
            message += f" {detail}"
        raise RuntimeError(message) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Connection error while calling Groq API: {exc.reason}") from exc
    except TimeoutError as exc:
        raise RuntimeError("Connection error while calling Groq API: request timed out.") from exc

    try:
        data = json.loads(raw_body)
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise RuntimeError("Unexpected response format from Groq API.") from exc

    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("Groq API returned an empty message.")

    return content.strip()


def inject_into_dashboard(content: str) -> None:
    """Inject escaped <p>-wrapped lines into dashboard/index.html between markers."""
    script_dir = Path(__file__).resolve().parent
    dashboard_path = script_dir / "dashboard" / "index.html"

    if not dashboard_path.is_file():
        print(f"Warning: {dashboard_path} does not exist. Skipping HTML injection.", file=sys.stderr)
        return

    html_text = dashboard_path.read_text(encoding="utf-8")
    if START_MARKER not in html_text or END_MARKER not in html_text:
        print(
            f"Warning: markers not found in {dashboard_path}. Skipping HTML injection.",
            file=sys.stderr,
        )
        return

    paragraphs = [
        f"<p>{html.escape(line.strip())}</p>"
        for line in content.splitlines()
        if line.strip()
    ]
    injected_block = f"{START_MARKER}\n" + "\n".join(paragraphs) + f"\n{END_MARKER}"

    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        flags=re.DOTALL,
    )
    updated_html, count = pattern.subn(lambda _match: injected_block, html_text, count=1)
    if count == 0:
        print(
            f"Warning: could not update {dashboard_path}. Skipping HTML injection.",
            file=sys.stderr,
        )
        return

    dashboard_path.write_text(updated_html, encoding="utf-8")


def read_job_description() -> str:
    """Read multi-line job description from stdin until a line containing only END."""
    print("Paste the job description, then enter a line containing only END:")
    lines: list[str] = []
    for line in sys.stdin:
        stripped = line.rstrip("\r\n")
        if stripped == "END":
            break
        lines.append(stripped)
    return "\n".join(lines).strip()


def main() -> None:
    job_description = read_job_description()
    if not job_description:
        print("No job description provided. Stopping without calling the AI.")
        return

    user_prompt = f"Stored background:\n{PROFILE}\n\nJob description:\n{job_description}"

    try:
        result = call_ai(SYSTEM_PROMPT, user_prompt)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    print("\n--- Generated Message ---")
    print(result)
    print("-------------------------")

    inject_into_dashboard(result)


if __name__ == "__main__":
    main()
