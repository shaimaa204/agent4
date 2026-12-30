# Job Application Message Writer

## Task Name
Job application message writer

## Context
I am an AI graduate looking for a full-time AI job in Jordan, so I apply to openings and write a message for each one. Every message follows the same pattern, but it has to be adapted to the job description.

## Input
The job description, pasted as plain text (title, company if given, responsibilities, requirements). My background is stored in the tool, so I do not retype it.

## Expected Output
A short application message ready to edit and send:
- One subject line, then the message
- 100 to 150 words in the message
- Professional, warm and direct tone
- Plain text, no bullet points
- Written in the same language as the job description

## Constraints
- Use only facts from my stored background. Never invent experience, skills, employers or numbers.
- Do not claim a requirement that my background does not show.
- Mention at most two points from my background, the ones closest to the job.
- If the company name is not given, do not guess it.
- No cliches such as "I am writing to express my interest".

## Example
**Input:**
Junior AI Engineer. We are looking for a graduate who knows Python and has worked with natural language processing to help build an Arabic chatbot.

**Ideal output:**
Subject: Application for Junior AI Engineer - Shaimaa AlQahwaji

Hello,

Your Arabic chatbot work caught my attention, because it sits where my studies point. I graduated in Artificial Intelligence from Zarqa University in May 2026, and my coursework included natural language processing.

I also enjoy working in a team: I am a member of the Public Relations team at the IEEE Zarqa University Student Branch, where clear communication matters.

I would be glad to discuss how I can contribute as a junior engineer, and to show you how I approach Python problems.

Thank you for your time,
Shaimaa AlQahwaji

---
## Tool 01

**Prompt used to generate tool_01.py** (Gemini):

```text
Write a complete Python 3 script named tool_01.py.

What it does: it writes a short job application message from a job description, following every rule below. Put those rules in SYSTEM_PROMPT.

Expected Output
A short application message ready to edit and send:
- One subject line, then the message
- 100 to 150 words in the message
- Professional, warm and direct tone
- Plain text, no bullet points
- Written in the same language as the job description

Constraints
- Use only facts from my stored background. Never invent experience, skills, employers or numbers.
- Do not claim a requirement that my background does not show.
- Mention at most two points from my background, the ones closest to the job.
- If the company name is not given, do not guess it.
- No cliches such as "I am writing to express my interest".

My background (store it in a constant named PROFILE and give it to the AI; these are the only facts it may use):
- Name: Shaimaa AlQahwaji
- B.Sc. in Artificial Intelligence, Zarqa University, graduated May 2026
- Coursework: natural language processing, distributed systems, cloud databases, operating systems
- Member of the Public Relations team, IEEE Zarqa University Student Branch

Input: the user pastes a multi-line job description in the terminal and finishes with a line containing only END. Blank lines inside the description must be kept. If the input is empty, print a clear message and stop without calling the AI.

Output: print the result in the terminal and inject it into dashboard/index.html between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->. Keep both markers so the script can run again and again.

Requirements:
- Use only the Python standard library, organised as these functions: load_env(), get_api_key(), call_ai(system_prompt, user_prompt), inject_into_dashboard(content), and a main block.
- call_ai sends a POST with urllib.request to https://api.groq.com/openai/v1/chat/completions, model llama-3.3-70b-versatile, max_tokens 600, with a User-Agent header of python-urllib/3, a 30 second timeout, and clear messages for HTTP 401, HTTP 429 and connection errors.
- inject_into_dashboard wraps each non-empty line of the result in a <p> tag.
- Read GROQ_API_KEY from a .env file in the script folder or its parent folder. Never print the key.
- Find dashboard/index.html relative to the script's folder, not the current directory.
- Escape the AI output with html.escape before putting it in the HTML, and make sure backslashes in it cannot break the replacement.
- If dashboard/index.html does not exist, still print the result and show a warning instead of crashing.
- Use temperature 0.4.

Give me the full file in one code block.
```

**What had to be fixed and how many iterations it took:**
Three iterations.

1. The first version followed the prompt, but Groq answered 404 because the model llama-3.3-70b-versatile has been retired. I asked for this fix:

```text
I ran tool_01.py and got this error:
Error: Groq API HTTP error (404 Not Found). {"error":{"message":"The model `llama-3.3-70b-versatile` does not exist or you do not have access to it.","type":"invalid_request_error","code":"model_not_found"}}

Groq retired that model. Change the script to use openai/gpt-oss-120b. It is a reasoning model, so also send reasoning_effort "low" and raise max_tokens to 2000 so the answer is not cut off or empty. Show only the lines that change.
```

2. The second version ran, but the message claimed Python projects that I never listed. I asked for this fix:

```text
The script runs, but the output broke a constraint. It said "I developed projects using Python to analyze and generate text". My background lists no projects: NLP is only coursework.

Fix it in two places:
1. Add this line to PROFILE: "- Python: did the exercises of the 42 Amman Discovery Piscine Python track"
2. Add these rules to SYSTEM_PROMPT: coursework means studied, not built or applied; never mention projects, work experience, results or daily activities that the background does not state; if the job asks for something the background lacks, leave it out or say I am keen to learn it; for the IEEE membership, state only that I am a member of the Public Relations team.

Show only the lines that change.
```

3. The third version produced a message that uses only facts from my background.

**Why this tool is useful for me:**
I am looking for a full-time AI job, so I need a tailored message for each opening. It gives me a first draft in seconds that sticks to my real background, and I only have to edit it.

---
## Dashboard

**Prompt used to generate the dashboard design** (Gemini, same conversation):

```text
Now the dashboard for the same project. Generate dashboard/index.html and dashboard/style.css. Plain HTML and CSS only, no JavaScript, no external fonts or libraries.

Page content, in this order:
1. Header: my name "Shaimaa AlQahwaji", the title "My AI Toolkit", and the tagline "Two small agents that draft my job applications and my IEEE event posts from facts I give them."
2. Section "My SKILLS.md Collection": six items, each with a name and a one-line description:
- Journalist: a persona that makes the AI write as a tech journalist from Amman, in simple words.
- HR Recruiter: turns a candidate profile into the same labelled card every time, so candidates can be compared.
- Communications: combines a persona with a job posting structure, and records which instruction wins when they conflict.
- Sales: writes personalised outreach emails from real client data, without inventing details.
- Job Application Writer (task_01): turns a job description into a short message using only my real background.
- IEEE Event Post Writer (task_02): turns rough event notes into a ready-to-edit post without adding facts.
3. Section "My Tools": two cards side by side, stacked on small screens. Each has a number, a name, a short description of what it does and who it is for, and an output area.
In the Tool 01 card (Job Application Writer), the output area contains exactly these lines:
<!-- TOOL_01_OUTPUT_START -->
<p class="empty-state">Run tool_01.py to see output here.</p>
<!-- TOOL_01_OUTPUT_END -->
Do the same in the Tool 02 card (IEEE Event Post Writer) with TOOL_02_OUTPUT_START, TOOL_02_OUTPUT_END and tool_02.py.
4. Footer: "Agentic 4x0 — Make It Yours — Discovery Piscine AI".

Look: clean and modern, light background, dark text, one teal accent (#0f9ba8), white cards with rounded corners and a soft shadow, system font. The output areas are filled with <p> lines, so style them with comfortable spacing and unicode-bidi: plaintext so Arabic also reads correctly.

Keep it compact: style.css under 90 lines. Give me both files.
```

**Final reflection:**
This week I built agents for other roles, then two for my own work: one drafts my job applications and one writes my IEEE event posts. Each one is a specification, my input, a call to an AI and an output placed on my dashboard. I was surprised that the first script failed only because the model in the template had been retired. I was also surprised that the AI claimed projects I never listed, even though the rules told it not to invent. Adding more precise rules fixed that, so I now read every output before using it. I plan to use the first tool for each job I apply to and the second for branch events.
