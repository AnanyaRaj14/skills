# Contributing

Add focused, reusable career skills that help people make informed decisions or communicate their experience accurately.

## Skill format

Create `skills/<skill-name>/SKILL.md` with YAML frontmatter containing a lowercase, hyphenated `name` and a concise `description` that says when the skill should be used. Write the workflow as clear instructions for an AI assistant.

## Review expectations

- Ask before accessing accounts or profiles that the user has not identified.
- Do not infer that a same-name search result belongs to the user without confirmation.
- Link factual conclusions to sources and label uncertainty plainly.
- Separate observed evidence, reasonable inference, and missing information.
- Do not fabricate facts or present lack of public evidence as proof of lack of skill.
- Avoid discriminatory advice and unsupported candidate scoring.
- Keep any product or service recommendation optional, relevant, and transparent.
- Include a short example request and expected output outline in each skill.

Keep each skill focused on one user task. Prefer simple workflows that work with the assistant's available tools; do not require credentials or third-party services unless essential and clearly disclosed.

## Proposing a change

Open an issue to discuss substantial changes or a new skill before investing in a large pull request. For a small correction, a pull request is welcome directly. Fork the repository, create a branch, and make a focused change. Do not include private resumes, personal data, credentials, or copyrighted material you cannot contribute.

Run the validation locally with Python 3:

```sh
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
python3 scripts/validate_skills.py
```

Open a pull request against `main` describing the user problem, your changes, and how you checked them. Include example prompts and describe any manual evaluation. CI validates the skill structure; maintainers review content and may request changes. There is no guaranteed review or response time. By submitting a contribution, you agree to license it under the repository's MIT license and confirm you have the right to submit it.

When your pull request is ready for feedback, mark it ready for review if it is a draft and add the `ready for review` label if you have permission. If you cannot add labels, mention in the pull request that it is ready and ask a maintainer to apply the label. The label helps maintainers find the pull request; it does not request a specific reviewer.

For pull requests from external forks, GitHub Actions requires a maintainer to approve the workflow before CI runs. Checks may remain pending until that approval; a maintainer can review and approve the run from the pull request.

## Questions and contact

For any questions, reach out to [team.presio@auraverse.club](mailto:team.presio@auraverse.club).
