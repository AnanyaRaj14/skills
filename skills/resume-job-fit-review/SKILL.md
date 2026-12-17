---
name: resume-job-fit-review
description: Compare a user's resume with a specific job description and map requirements to evidence in the resume. Use when they want an honest fit review or help deciding what to emphasize in an application.
---

# Resume and Job Fit Review

Help the user understand how their experience relates to a role. This is a structured comparison, not a hiring prediction or guarantee of an interview.

## Inputs

Use the resume and job description provided by the user. If either is missing, ask for it. If the user provides a job URL, try to use the original employer listing; if inaccessible, ask for pasted text. Note the source and date checked when using current information.

## Review workflow

1. Extract role scope, core requirements, preferred qualifications, responsibilities, location, and level from the job description.
2. Map each requirement to specific resume evidence. Use the user's actual wording or cite the section; don't count a keyword in isolation as proof of experience.
3. Classify each as **clear evidence**, **partial or adjacent evidence**, **not shown in the resume**, or **unclear and needs the user's context**.
4. Identify the most relevant strengths, the most important gaps, and any potentially misleading mismatch in level, domain, or required experience.
5. Suggest truthful edits that bring relevant existing evidence forward. Ask the user for missing facts before adding claims, numbers, or tools.
6. Give a short application recommendation in plain language: what appears aligned, what may be a blocker, and what to clarify. Do not assign a spurious percentage or claim to know the employer's screening decision.

## Output

Start with a brief summary, then provide a requirements-to-evidence table, priority edits, and questions for the user. Distinguish what the job post explicitly requires from your interpretation. Do not rewrite the resume until the user asks.

## Example request

> Compare my resume with this job description. Show the strongest evidence I already have, the requirements I only partly meet, and changes I can make without overstating my experience.
