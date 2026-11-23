# Natural docs search

An agent skill that answers Natural questions from the official product
documentation at
[documentation.softwareag.com/application-modernization](https://documentation.softwareag.com/application-modernization)
and cites the exact pages it used. Every answer is scoped to **one doc set**:

| Doc set | Products searched |
|---|---|
| Natural for z/OS | Natural 9.2.5 (incl. Natural Security, SAF Security, zIIP, Db2, VSAM, Messaging, RPC, Web I/O, API Server, TP monitors), Natural Development Server for z/OS and Com-plete, Natural ISPF, Super Natural |
| Natural for Linux and Cloud | Natural 9.3.4 (incl. Natural Security, RPC, Web I/O, API Server, Availability Server, Natural/HA), Natural Development Server |
| Natural for Windows | Natural 9.3.4 (incl. Natural Security, RPC, Web I/O, Natural Studio, SPoD), Natural Development Server |
| One doc set for all platforms | NaturalONE, Natural for Visual Studio Code, Natural for Ajax, Natural Business Services and Natural Construct, Predict |

The skill reads the platform from the question (z/OS, CICS, JCL, version
9.2.x → z/OS; Linux, Docker, Natural/HA → Linux; Natural Studio, dialogs →
Windows) and asks when a core Natural question carries no signal. It never
mixes the platform doc sets.

For "how do I write…" questions it answers from the documentation, then
builds the Natural code from the documented syntax, with site-specific names
as placeholders. It never runs the code.

It is plain instructions, no bundled scripts, so it runs on any client that
can fetch a web page. The site's own search is client-side, so discovery walks
the landing and section entry pages, boosted by web search.

Adabas administration goes to `adabas-docs-search`; Adabas SQL Gateway and
CONNX go to `connx-docs-search`.

## Contents

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow: fix the doc set and platform, fix the version, classify, discover (TOC, search booster with slug rebuild, NAT message shortcut), fetch, answer with citations, build code. |
| `references/site-map.md` | Doc set codes, current versions and platform rules, the two URL layouts, and section entry pages for every doc set. |
| `LICENSE`, `NOTICE` | Apache-2.0 licence; copyright notice (Software GmbH). |
| `dependencies.yaml` | Hand-offs to `adabas-docs-search` and `connx-docs-search`. |
| `evals/evals.json` | Four regression prompts: a z/OS message lookup (NAT0954), a question that must ask for the platform, a Linux code-writing question and a VS Code navigational query. |

## Installation

**Any agent that supports Agent Skills.** The skill follows the open
[Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`.
Put the `natural-docs-search/` directory wherever your agent reads skills
from; its documentation names the directory. The agent picks the skill up
when a question matches its description.

**Claude Code.** Install it from the plugin marketplace of the public
repository, or put the `natural-docs-search/` directory under
`.claude/skills/` (project scope) or `~/.claude/skills/` (user scope).

**Claude Desktop / claude.ai.** Zip the `natural-docs-search/` directory
(with `SKILL.md` at its top level) and upload it under *Settings ›
Capabilities › Skills*, or have an admin provision it under *Organization
settings › Skills*.

## How to invoke it

Ask in natural language. Agents that let you call a skill by name can do
that too; in Claude Code, for example:

```
/natural-docs-search on z/OS, what does NAT0954 mean?
```

```
/natural-docs-search on Linux, how do I read a work file line by line?
```

## What you get

| Question shape | Answer shape |
|---|---|
| How-to / conceptual | Product, platform and version on the first line, a concise answer, then `## Documentation References`. |
| Lookup (statement, system variable, parameter, NAT message) | The exact reference entry, with its link. |
| Navigational | A ranked list: `[Page title](url) — one-line summary`. |
| Code writing | The documentation answer, then Natural code built from it, with placeholders. |

## Environments

The skill uses whatever tools the agent provides:

| Capability | Any agent | Claude Code | Claude Desktop / claude.ai |
|---|---|---|---|
| Web fetch (required) | The agent's fetch or browse tool | `WebFetch` | Built-in browsing |
| Web search (optional booster) | Optional; the TOC pages cover discovery without it | `WebSearch` | Built-in search |

With no web access the skill names likely page URLs from
`references/site-map.md` and states that it could not open them.

## Gotchas

- **Search engines index the old layout**
  (`…/natural/nat912mf/sm/readwork.htm`, `…/natural/nat911unx/…`,
  `…/naturalONE/natONE913/natmf/…`), which 404s today. The skill keeps
  `<section>/<slug>.htm` and rebuilds it on the current base.
- **NAT messages sit in pages of 50** (`NAT0954` is on `mcERRN_0950.htm`),
  in `mc_mf/` on z/OS and `mc/` on Linux and Windows.
- **Two page layouts.** Most doc sets use `…/webhelp/<code>-webhelp/<section>/<slug>.htm`;
  Natural for Visual Studio Code uses the doubled
  `…/webhelp/nlc-webhelp/nlc-webhelp/<slug>.html`.
- **Versions move.** Current versions are pinned in the site map;
  `https://documentation.softwareag.com/product/<code>/` returns the live one.

## Notes

- The doc site is public; no authentication is needed.
- Licence: Apache-2.0. Copyright Software GmbH; see `NOTICE`.

## Disclaimer

These tools are provided as-is and without warranty or support. They do not
constitute part of the Software AG product suite. Users are free to use, fork
and modify them, subject to the license agreement. While Software AG welcomes
contributions, we cannot guarantee to include every contribution in the master
project.
