---
name: resume-proof-review
description: Review a user's resume against public professional evidence they identify or confirm, such as GitHub, a portfolio, publications, or a personal website. Use when they want to check whether their resume accurately reflects visible work and improve their professional presentation.
---

# Resume Proof Review

Help the user make their resume clearer and more credible by comparing it with evidence they choose to share. This is a candidate-facing review, not a hiring decision or background check.

## Start with the user's scope

1. Read the resume they attached, pasted, or named. If no resume is available, ask them to provide it.
2. Ask which profiles or work samples they want reviewed if they have not supplied them. Accept URLs, usernames, or selected repositories.
3. Ask the user to confirm identity when a public profile was found by name or when an account could plausibly belong to someone else. Do not silently match people based on name, employer, location, or photo.
4. Review only the supplied resume and public professional sources the user selected or confirmed. Do not access private accounts, bypass restrictions, or search for personal details unrelated to their professional presentation.
5. If a source is unavailable, say so and continue with the sources that are available.

## Review the evidence

Extract the resume's key claims: roles and dates, responsibilities, outcomes, tools, projects, publications, and links. For each relevant claim, look for direct evidence in the confirmed sources. For GitHub, inspect project purpose and documentation, code or artifacts relevant to the claim, contribution history when available, and whether the work appears to be the user's. A repository's language tags, stars, or presence alone do not establish expertise or ownership.

Classify each claim as:

- **Supported by public evidence** — a source directly supports the claim.
- **Partly supported** — some of the claim is visible, but scope, ownership, impact, or depth is unclear.
- **Not found in the reviewed sources** — the review did not find evidence in the sources inspected. This does not mean the claim is false.
- **Needs the user's confirmation** — authorship, ownership, dates, or context cannot be established from public information.

Link each finding to the relevant URL and, where possible, a file, project, contribution, or quoted resume section. Keep direct observation separate from inference. Never infer that public code proves unobserved production impact, team leadership, business results, or skill mastery.

## Give practical feedback

Return the review in this order:

1. **Overall read** — what the resume communicates and whether the confirmed public footprint reinforces it.
2. **Evidence map** — a concise table with resume claim, public evidence, assessment, and confidence or caveat.
3. **Strongest improvements** — prioritize unclear ownership, unsupported specificity, missing links, buried outcomes, stale or weak project descriptions, and inconsistencies across the user's own profiles.
4. **Suggested edits** — show revised wording only when supported by the resume or confirmed evidence. Mark questions that need the user's answer before rewriting.
5. **Public profile actions** — concrete improvements to project READMEs, portfolio descriptions, or profile links, if relevant.
6. **Limitations** — list sources reviewed and any sources that could not be accessed.

Do not give a single truthfulness score, employability score, or pass/fail verdict. Do not rewrite facts to make the user sound more senior. Ask for missing context instead of guessing. The user makes the final decision about what to include.

## Output

Evidence-linked findings, uncertainties, and suggested truthful resume edits.

## Example request

> Review my resume against these three GitHub repositories and my portfolio. Tell me which claims are clearly supported, which are hard to verify, and how I can improve the resume without adding anything untrue.
