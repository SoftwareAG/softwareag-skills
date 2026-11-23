# JOPAZ docs search

An agent skill that answers JOPAZ questions from the official product
documentation at
[documentation.softwareag.com/jopaz-modernize-cobol](https://documentation.softwareag.com/jopaz-modernize-cobol)
and cites the exact pages it used. JOPAZ compiles COBOL into Java classes that
run on z/OS JVMs and zIIP engines; the skill covers JOPAZ 2.1.0 (and 1.3.0 on
request): installation, configuration, compiling and running, JOPAZ for Adabas
and Db2, debugging, performance tuning, profiling, troubleshooting, and the
compiler and runtime messages.

For "how do I…" questions that need JCL or configuration (`JPZCOMP`,
`COMPCONF`, `EXECCONF`, `PROFCONF`, compiler and runtime properties), it
answers from the documentation, then builds the result from the documented
syntax, with site-specific names as placeholders, for you to review and
submit.

It is plain instructions, no bundled scripts, so it runs on any client that
can fetch a web page. The doc set's TOC page lists every topic, so discovery
needs no search engine; web search is an optional booster.

AJZ\* messages and Adabas Service for Java go to `adabas-docs-search`; MLC\*
license messages and Natural programs go to `natural-docs-search`.

## Contents

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow: fix the version, classify, discover (message shortcut, TOC, search booster), fetch, answer with citations, build for review. |
| `references/site-map.md` | Doc set code and versions, the URL layout, section entry pages and the page for each message prefix and compiler severity. |
| `LICENSE`, `NOTICE` | Apache-2.0 licence; copyright notice (Software GmbH). |
| `dependencies.yaml` | Hand-offs to `adabas-docs-search` and `natural-docs-search`. |
| `evals/evals.json` | Four regression prompts: a runtime message (JPZJ10E), a severe compiler error, a JCL build for review, and a navigational query. |

## Installation

**Any agent that supports Agent Skills.** The skill follows the open
[Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`.
Put the `jopaz-docs-search/` directory wherever your agent reads skills
from; its documentation names the directory. The agent picks the skill up
when a question matches its description.

**Claude Code.** Install it from the plugin marketplace of the public
repository, or put the `jopaz-docs-search/` directory under
`.claude/skills/` (project scope) or `~/.claude/skills/` (user scope).

**Claude Desktop / claude.ai.** Zip the `jopaz-docs-search/` directory
(with `SKILL.md` at its top level) and upload it under *Settings ›
Capabilities › Skills*, or have an admin provision it under *Organization
settings › Skills*.

## How to invoke it

Ask in natural language. Agents that let you call a skill by name can do
that too; in Claude Code, for example:

```
/jopaz-docs-search what does JPZJ10E mean?
```

```
/jopaz-docs-search how do I pass PARM values to the LINKAGE SECTION?
```

## What you get

| Question shape | Answer shape |
|---|---|
| How-to / conceptual | Product and version on the first line, a concise answer, then `## Documentation References`. |
| Lookup (runtime message, compiler error, property, option) | The exact reference entry, with its link. |
| Navigational | A ranked list: `[Page title](url) — one-line summary`. |
| Build (JCL, configuration members, properties) | The documentation answer, then the result built from it, with placeholders. |

## Environments

The skill uses whatever tools the agent provides:

| Capability | Any agent | Claude Code | Claude Desktop / claude.ai |
|---|---|---|---|
| Web fetch (required) | The agent's fetch or browse tool | `WebFetch` | Built-in browsing |
| Web search (optional booster) | Optional; the TOC page covers discovery without it | `WebSearch` | Built-in search |

With no web access the skill names likely page URLs from
`references/site-map.md` and states that it could not open them.

## Gotchas

- **Doubled folder.** Topic pages live at
  `…/jpz/<version>/en/webhelp/jpz-webhelp/jpz-webhelp/<slug>.html`;
  `…/webhelp/jpz-webhelp/overview.htm` does not exist.
- **Compiler error numbers overlap** between the Severe Errors page and the
  Errors, Informationals and Warnings page; the severity letter (`--S:`,
  `--E:`, `--I:`, `--W:`) picks the page.
- **Slugs are irregular**: `re_common_error_messages.html` uses an
  underscore, and the Go-Live overview is spelled
  `co-go_live_recommenations_over.html` on the site.
- **Versions move.** The current version is pinned in the site map;
  `https://documentation.softwareag.com/product/jpz/` returns the live one.

## Notes

- The doc site is public; no authentication is needed.
- Licence: Apache-2.0. Copyright Software GmbH; see `NOTICE`.

## Disclaimer

These tools are provided as-is and without warranty or support. They do not
constitute part of the Software AG product suite. Users are free to use, fork
and modify them, subject to the license agreement. While Software AG welcomes
contributions, we cannot guarantee to include every contribution in the master
project.
