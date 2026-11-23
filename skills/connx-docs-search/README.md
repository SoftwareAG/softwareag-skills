# CONNX docs search

An agent skill that answers questions about the CONNX Data Integration Suite
from the official 15.0 product documentation and cites the exact pages it
used. It covers installation, configuration, administration, security,
adapters (Adabas, VSAM, IMS, Db2, RMS, C-ISAM, Oracle, SQL Server, …), the
REST and JDBC servers, CDDs and the data dictionary, Event Replicator,
DataSync, InfoNaut, OLE DB, release notes and known issues.

It is plain instructions — no bundled scripts — so it runs on any client that
can fetch a web page. The doc site has no scrapeable search index, so
discovery reads the master table of contents, boosts it with web search, then
fetches the specific topic pages.

What it is **not** for: running queries against your data — it has no live
connection to CONNX. The overlap — "how do I write a query that does X" — is
answered from the docs here and the SQL is built (never executed) from the
conventions in `SKILL.md`.

## Contents

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow: classify the question, discover pages (master TOC + web-search booster), fetch and read, answer with citations, build-only SQL. Includes the URL shape that avoids dead links and the CONNX SQL conventions. |
| `LICENSE`, `NOTICE` | Apache-2.0 licence; copyright notice (Software GmbH). |
| `dependencies.yaml` | Skills this one calls or hands off to (`name`, `source`, `required`, `reason`). |
| `references/site-map.md` | Section map of the 15.0 docs with known entry slugs per area and per adapter, for routing before fetching the full TOC. |
| `evals/evals.json` | Three regression prompts: a how-to (SSL/TLS on the REST server), a navigational query (VSAM docs) and a build-only SQL query. |

## Installation

**Any agent that supports Agent Skills.** The skill follows the open
[Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`.
Put the `connx-docs-search/` directory wherever your agent reads skills from; its
documentation names the directory. The agent picks the skill up when a
question matches its description.

**Claude Code.** Install it from the plugin marketplace of the public
repository, or put the `connx-docs-search/` directory under `.claude/skills/`
(project scope) or `~/.claude/skills/` (user scope).

**Claude Desktop / claude.ai.** Zip the `connx-docs-search/` directory (with
`SKILL.md` at its top level) and upload it under *Settings › Capabilities ›
Skills*, or have an admin provision it under *Organization settings › Skills*.

## How to invoke it

Ask in natural language — "how do I…", "how does CONNX…", "where are the
docs on…", "what does CONNX support for…". Agents that let you call a skill
by name can do that too; in Claude Code, for example:

```
/connx-docs-search how do I set up SSL/TLS for the CONNX REST server?
```

```
/connx-docs-search where in the docs is connecting to VSAM covered?
```

## What you get

| Question shape | Answer shape |
|---|---|
| How-to / conceptual | A concise synthesized answer, then a `## Documentation References` list of the 15.0.0 pages used. |
| Broad / navigational | A ranked list: `[Page title](url) — one-line summary`. |
| Query-writing | The documentation part (syntax, supported features), then a finished `SELECT` for review — built, not executed. |

Every page named anywhere in the answer is a clickable 15.0.0 link. If
discovery finds nothing the skill says so rather than inventing a slug.

## Environments

The skill uses whatever tools the agent provides:

| Capability | Any agent | Claude Code | Claude Desktop / claude.ai |
|---|---|---|---|
| Web fetch (required) | The agent's fetch or browse tool | `WebFetch` | Built-in browsing |
| Web search (optional booster) | Optional; the TOC + `references/site-map.md` cover discovery without it | `WebSearch` | Built-in search |

With no web access at all the skill degrades to a curated pointer: it names
the most likely page URLs from `references/site-map.md` and states that it
could not open them to confirm.

## Gotchas

- **Topic pages live one directory deeper than the TOC**
  (`…/cxi-webhelp/cxi-webhelp/<slug>.html` versus
  `…/cxi-webhelp/cxi-webhelp.html`). The single-level path 404s for topics —
  the #1 source of dead links, and why the skill always rebuilds URLs from the
  nested base.
- **Older releases are what search engines index.** Take the slug from a
  14.8.0 hit and plug it into the 15.0 base; don't just swap the version
  segment, because older releases use the single-level layout.
- **Changing version:** swap the `15.0.0` segment; if the page 404s, try the
  other path depth.

## Notes

- The doc site is public; no authentication is needed.
- Licence: Apache-2.0. Copyright Software GmbH; see `NOTICE`.

## Disclaimer

These tools are provided as-is and without warranty or support. They do not
constitute part of the Software AG product suite. Users are free to use, fork
and modify them, subject to the license agreement. While Software AG welcomes
contributions, we cannot guarantee to include every contribution in the master
project.
