# Contributing

Issues and pull requests are welcome: a dead documentation link, a question a
skill answers wrongly, a product area it misses.

## How changes land

This repository is published from Software AG's internal skills repository.
A pull request here is reviewed here; when it is accepted, the change is
applied to the internal source and arrives back in a later sync commit. The
disclaimer in
[`README.md`](README.md) applies: not every contribution can be included.

## Before you open a pull request

| Check | Command |
|---|---|
| Skill layout, frontmatter, evals and marketplace | `uv run --script scripts/validate-skills.py` |
| The skill still answers its eval prompts | Load the changed skill in an agent that supports Agent Skills and ask the prompts in its `evals/evals.json` |

A skill folder holds `SKILL.md` (frontmatter `name:` equal to the folder
name, and a `description:`), `README.md`, `LICENSE`, `NOTICE` and, where it
has them, `references/` and `evals/evals.json`.

## License

By contributing you agree that your contribution is licensed under the
Apache License 2.0 of this repository.
