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
