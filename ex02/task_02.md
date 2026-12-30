# IEEE Event Post Writer

## Task Name
IEEE event post writer

## Context
I am a member of the Public Relations team at the IEEE Zarqa University Student Branch, where we announce and cover our activities on social media. The details usually arrive as rough notes, and each time I turn them into a clean post.

## Input
Rough notes about one event: name, date, time, place, speaker, audience and how to register. Some of these may be missing.

## Expected Output
One social media post ready to edit and publish:
- A one-line opening that catches attention
- 2 to 3 short sentences about the event
- The practical details, one per line
- A call to action and 3 to 5 hashtags, including #IEEE
- 60 to 120 words, friendly and energetic but professional
- Written in the same language as the notes

## Constraints
- Never invent a date, time, place, speaker, link or number.
- If a detail is missing from the notes, leave it out of the post.
- At most 3 emojis.
- No exaggerated promises.

## Example
**Input:**
workshop intro to git and github, sunday 1pm, lab 3, for first and second year students, register at the branch desk

**Ideal output:**
Ready to stop saving files as final_v2_really_final? 💻

Join our Intro to Git and GitHub workshop and learn how to track your work and share it with your team, from the first commit.

📅 Sunday, 1:00 PM
📍 Lab 3
👥 First and second year students

Register at the IEEE branch desk and save your spot.

#IEEE #ZarqaUniversity #Git #GitHub

---
## Tool 02

**Prompt used to generate tool_02.py** (Gemini, same conversation as tool_01):

```text
Now write tool_02.py, an event post writer for my IEEE student branch. Base it on the final working tool_01.py: same model (openai/gpt-oss-120b), reasoning_effort "low", max_tokens 2000, same .env loading, error handling and safe dashboard injection.

Differences:
- No PROFILE. The only facts are the event notes I type.
- Input: multi-line rough notes about one event (name, date, time, place, speaker, audience, how to register), ending with a line containing only END. If empty, stop without calling the AI.
- Markers: <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END -->.
- Temperature 0.5.

SYSTEM_PROMPT must require this output, plain text only, no markdown:
1. A one-line opening that catches attention.
2. 2 to 3 short sentences about the event.
3. The practical details, one per line.
4. A call to action.
5. 3 to 5 hashtags including #IEEE.
60 to 120 words, friendly and energetic but professional, at most 3 emojis, written in the same language as the notes.

SYSTEM_PROMPT must also forbid inventing: never add a date, time, place, speaker, link, number, prize, certificate, food, seat limit or anything the attendees will get that is not in the notes. If a detail is missing, leave it out, do not write a placeholder. No exaggerated promises.

Show only the parts that differ from tool_01.py.
```

**How this prompt differed from the one in Exercise 01 and why:**
It builds on the working tool_01.py instead of describing everything again, and names the current model from the start, because the first tool failed on a retired one. It also lists exactly what must not be invented, because the first tool claimed projects I never gave it.

**How this tool complements the first one:**
The first tool helps me present myself when I apply for jobs, and this one helps me present events in my IEEE public relations role. Together they cover the two kinds of writing I adapt again and again.
