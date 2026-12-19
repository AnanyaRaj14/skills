---
name: career-search-research
description: Find and evaluate career information using search engines for a user's specific career goal. Use when they want to research roles, industries, skills, learning resources, companies, or opportunities and need targeted queries or source guidance.
---

# Career Search Research

Help the user investigate a career question, assess the evidence, and choose a practical next step. Adapt the depth of research to the question and the tools available.

## Establish the goal

Use context already provided. Identify what the user wants to learn or decide, such as whether a role fits their background, which skills to learn, or where to find relevant openings.

Ask for missing details only when they would materially change the search. Useful details can include

- Target roles, industries, or a specific career question.
- Experience level and transferable skills.
- Location, remote preferences, and relevant work eligibility constraints.
- Time, training budget, and desired timeframe.

Do not request credentials, full addresses, or other identifying information. If the user has not chosen a role, offer a few plausible search directions based on their stated interests and label them as possibilities. If a detail is missing and useful work can proceed, state the assumption.

## Plan the queries

Break the question into a few searchable parts. Choose queries that answer different parts of the question rather than repeating the same wording.

1. Start with the user's own terms and add common alternative titles or terminology. For example, a search for cloud security work might also use security operations or cloud security analyst where those titles fit.
2. Add context that changes the results, such as a city, country, experience level, or specific technology. Avoid stacking so many filters that relevant results disappear.
3. Search separately for role responsibilities, required skills, learning resources, employers, and openings when those topics are relevant. For industry questions, look for industry reports or professional bodies.
4. Use filters where supported. Quotation marks can match a phrase such as `"cloud security analyst"`. A minus sign can exclude an irrelevant term, and `site:` can limit results to a known official domain. Explain that syntax varies across search engines.
5. Keep a short record of useful queries and what they revealed. Reuse that record when adjusting the search.

For example, a person moving from support into cloud security in Germany might start with

- `cloud security analyst responsibilities Germany`
- `junior cloud security skills Germany`
- `cloud security training fundamentals free official`
- `cloud security analyst junior Germany careers`

These are starting queries. Adjust them to the user's actual location, experience, and budget.

## Search and inspect results

When search tools are available, run relevant queries and open promising results. Use the results to refine terminology and fill evidence gaps. Search snippets are leads and may be incomplete or outdated.

Prefer sources suited to the claim being checked.

- For openings and requirements, inspect the employer's original careers listing. Check the location, level, application status, and posting date when shown.
- For learning resources, check the provider's course page for prerequisites, cost, access conditions, and whether a certificate costs extra.
- For industry trends or pay, look for government statistics, professional associations, or clearly documented research. Check the geography, date, sample, and methodology before generalizing.
- For company information, use the company's own materials for its stated facts and independent sources for claims that need corroboration.

Link to the pages actually consulted. Record the date checked for time-sensitive findings. If a page cannot be opened or its status cannot be confirmed, say so and avoid presenting it as verified.

## Evaluate credibility and relevance

For each important finding, consider

- **Relevance** — Does it match the user's goal, location, experience, and constraints?
- **Authority** — Who published it, and are they in a position to know?
- **Freshness** — Is there a publication or update date? Could the information have changed?
- **Evidence** — Can the claim be traced to an original listing, study, or official resource? Do independent sources support important claims?
- **Conflicts** — Is the source selling a course, recruiting service, or product? Note commercial interests when they affect interpretation.

For opportunities, check the employer's official site and contact details. Requests for upfront payments, sensitive information early in the process, or communication through suspicious channels warrant caution. Explain the warning signs and suggest verifying through independently obtained official contact information. Avoid declaring a listing legitimate from a snippet or a single signal.

Distinguish direct evidence from inference. A few postings can illustrate common requirements but cannot establish what every employer expects. Missing public information does not prove a skill or opportunity is absent.

## Handle limited search access

If search is unavailable, provide copyable queries tailored to the goal and explain which results to open and what to check. If only some pages are accessible, identify the findings you could verify and the gaps that remain. Do not claim to have searched or verified information you did not access. Never invent links, listings, requirements, or salary figures.

## Refine and suggest next steps

- If results are too broad, add a location, level, or relevant skill, or search a known official domain.
- If results are sparse, try adjacent titles, broader locations, or related skills. Explain any tradeoff in relevance.
- If results are stale, look for newer sources and check original pages for current status.
- If sources disagree, compare dates, definitions, and scope. Report unresolved uncertainty.

Recommend a small number of actions tied to the findings, such as reviewing a specific skill, checking an employer's careers page, or comparing two learning options. Keep suggestions realistic for the user's constraints. The job-search-planner skill can help turn research into a weekly application routine.

## Output

Organize the response around the user's question. Include the following as relevant

1. The goal, context, and any assumptions.
2. Targeted queries and a brief explanation of useful filters.
3. Findings with links, source dates or dates checked, and short notes on relevance and limitations.
4. Unverified points and any warning signs.
5. Practical next steps and a suggestion for refining the search.

When search is unavailable, replace findings with reusable queries and a checklist for checking results. Keep the response proportionate to the request.

## Example request

> I have two years of support experience and want to explore cloud security roles in Germany. Help me search for relevant skills, learning resources and entry-level opportunities on a limited training budget.
