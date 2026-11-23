# Adabas docs search

An agent skill that answers Adabas questions from the official product
documentation at
[documentation.softwareag.com/application-modernization](https://documentation.softwareag.com/application-modernization)
and cites the exact pages it used. Every answer is scoped to **one platform**:

| Platform | Products searched |
|---|---|
| Mainframe (z/OS) | Adabas for Mainframes 8.6.2 (incl. zIIP), Adabas Online System, Review, System Coordinator, Cluster Services, Parallel Services, Caching Facility, Delta Save Facility, SAF Security, Encryption for z/OS, Event Replicator Server, Service for Java |
| Open systems (Linux, Windows, Cloud) | Adabas 7.5.0 (incl. Encryption for Linux, Docker), Adabas Cluster, Adabas Manager |

The skill reads the platform from the question (z/OS, JCL, ADARES, version
8.x → mainframe; Linux, Docker, ADABCK, version 7.x → open systems) and asks
when the question carries no signal. It never mixes the two doc sets.

It is plain instructions, no bundled scripts, so it runs on any client that
can fetch a web page. The site's own search is client-side, so discovery walks
the product landing pages and section overview pages, boosted by web search.

Adabas SQL Gateway and the Event Replicator for Linux and Windows are
documented in the CONNX doc set; those questions go to `connx-docs-search`.

## Contents

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow: fix the platform, fix the version, classify, discover (TOC + search booster with slug rebuild), fetch, answer with citations. |
| `references/site-map.md` | Product codes and current versions per platform, the two URL layouts, and section entry pages for `adamf` and `adaos`. |
| `LICENSE`, `NOTICE` | Apache-2.0 licence; copyright notice (Software GmbH). |
| `dependencies.yaml` | Hand-off to `connx-docs-search`. |
| `evals/evals.json` | Three regression prompts: a mainframe how-to (ADARES REGENERATE), an open-systems navigational query (Docker) and an ambiguous question that must ask for the platform. |

## Installation

**Any agent that supports Agent Skills.** The skill follows the open
[Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`.
Put the `adabas-docs-search/` directory wherever your agent reads skills from; its
documentation names the directory. The agent picks the skill up when a
question matches its description.

**Claude Code.** Install it from the plugin marketplace of the public
repository, or put the `adabas-docs-search/` directory under `.claude/skills/`
(project scope) or `~/.claude/skills/` (user scope).

**Claude Desktop / claude.ai.** Zip the `adabas-docs-search/` directory (with
`SKILL.md` at its top level) and upload it under *Settings › Capabilities ›
Skills*, or have an admin provision it under *Organization settings › Skills*.

## How to invoke it

Ask in natural language. Agents that let you call a skill by name can do
that too; in Claude Code, for example:

```
/adabas-docs-search on z/OS, how do I regenerate updates with ADARES?
```

```
/adabas-docs-search where are the docs on running Adabas in Docker on Linux?
```

## What you get

| Question shape | Answer shape |
|---|---|
| How-to / conceptual | Platform and version on the first line, a concise answer, then `## Documentation References`. |
| Lookup (response code, message, parameter) | The exact reference entry, with its link. |
| Navigational | A ranked list: `[Page title](url) — one-line summary`. |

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
  (`…/adabas/ada825mfr/adamf/util/<slug>.htm`, `…/adabas/ada70luw/utils/<slug>.htm`),
  which 404s today. The skill keeps `<section>/<slug>.htm` and rebuilds it on
  the current base. Slugs are case-sensitive (`adares-Regen.htm`).
- **Two page layouts.** Most products use `…/webhelp/<code>-webhelp/<section>/<slug>.htm`;
  Adabas Cluster and Adabas Service for Java use the doubled
  `…/webhelp/<code>-webhelp/<code>-webhelp/<slug>.html`.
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
