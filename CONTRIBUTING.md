# Contributing

Thanks for helping improve MGMT-Paper-Skills / 管研智序 Skills.

## Principles

- Keep claims modest and verifiable.
- Do not fabricate citations, datasets, benchmark numbers, compatibility claims, or journal requirements.
- Prefer small, reviewable changes.
- Keep each `SKILL.md` focused; move long examples into `references/` or `templates/`.
- Add or update tests for every new script, MCP tool, or template family.

## Development

```bash
python3 scripts/validate_workspace.py --strict-release
python3 scripts/validate_workspace.py --run-tests
```

For MCP modules, install development dependencies in the module's virtual environment or run `./install.sh --with-dev`.

## Skill Checklist

- `SKILL.md` has `name` and `description` frontmatter.
- References are specific and do not overclaim.
- Templates are runnable or clearly marked as skeletons.
- Data licensing and local software requirements are stated.
- Reviewer risks and limitations are included when the workflow touches academic claims.
