# Software AG Agent Skills

Agent skills that answer questions about Software AG products from the
official product documentation at
[documentation.softwareag.com](https://documentation.softwareag.com), citing
the exact pages they used.

Each skill follows the open [Agent Skills](https://agentskills.io) format: a
folder with a `SKILL.md` and the references it reads. They are plain
instructions with no bundled scripts, so they run in any agent that supports
Agent Skills and can fetch a web page. The
[client showcase](https://agentskills.io/clients) lists agents that do.

## Skills

| Skill | Plugin | What it does |
|---|---|---|
| [`adabas-docs-search`](skills/adabas-docs-search/) | `adabas` | Searches the official Adabas product documentation, scoped to one platform (Adabas for Mainframes on z/OS, or Adabas on Linux, Windows and Cloud), and answers from it with citation links. |
| [`natural-docs-search`](skills/natural-docs-search/) | `natural` | Searches the official Natural documentation, scoped to one platform (z/OS, Linux and Cloud, or Windows), plus the Natural tools and add-ons, and answers with citation links. |
| [`connx-docs-search`](skills/connx-docs-search/) | `connx` | Searches the official CONNX Data Integration Suite product documentation (v15.0) and answers from it with citation links. |
| [`jopaz-docs-search`](skills/jopaz-docs-search/) | `jopaz` | Searches the official JOPAZ documentation (COBOL compiled to Java on z/OS, zIIP-eligible) and answers with citation links. |

Each skill's own `README.md` covers how to ask, what an answer looks like and
the gotchas of its documentation site. The *Plugin* column applies to the
Claude Code plugin marketplace only.

## Install

### Any agent that supports Agent Skills

Copy a `skills/<skill>/` folder into the directory your agent reads skills
from; its documentation names that directory. Download the repository, or a
single `<skill>.zip` from the
[latest release](https://github.com/SoftwareAG/softwareag-skills/releases/latest), which
unpacks to `<skill>/SKILL.md`. `SHA256SUMS` in the same release lists each
zip's checksum.

The agent loads a skill when a question matches its description; no further
setup is needed.

### Claude Code: plugin marketplace

This repository is also a Claude Code plugin marketplace, which keeps the
skills up to date:

```
/plugin marketplace add SoftwareAG/softwareag-skills
/plugin install adabas@softwareag-skills
/plugin install natural@softwareag-skills
/plugin install connx@softwareag-skills
/plugin install jopaz@softwareag-skills
```

A skill then runs as `/<plugin>:<skill>`, for example
`/adabas:adabas-docs-search`, or on its own when a question matches its
description. `/plugin marketplace update softwareag-skills` fetches new versions.

### Claude Desktop and claude.ai

Upload a `<skill>.zip` from the
[latest release](https://github.com/SoftwareAG/softwareag-skills/releases/latest) under
*Settings › Capabilities › Skills*, or have an organization admin provision it
under *Organization settings › Skills*.

## Requirements

| Capability | Needed for |
|---|---|
| Web fetch | Required: reading the documentation pages. |
| Web search | Optional: finds pages faster; the skills fall back to the documentation's tables of contents. |

The documentation site is public; no account or credentials are needed.

## Repository layout

| Path | Holds |
|---|---|
| `skills/<skill>/` | One skill: `SKILL.md`, `README.md`, `LICENSE`, `NOTICE`, references and evals. |
| `.claude-plugin/marketplace.json` | The Claude Code plugin marketplace: which plugin loads which skills. |
| `scripts/` | `validate-skills.py` (layout checks, run on every push and pull request) and `package-skills.sh` (release zips). |
| `.github/` | Workflows (validation on push and pull request, release zips on a `v*` tag), Dependabot for actions, and `CODEOWNERS`. |

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

Apache License 2.0; see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
Copyright Software GmbH.

## Disclaimer

These tools are provided as-is and without warranty or support. They do not
constitute part of the Software AG product suite. Users are free to use, fork
and modify them, subject to the license agreement. While Software AG welcomes
contributions, we cannot guarantee to include every contribution in the master
project.
