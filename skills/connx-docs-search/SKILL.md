---
name: connx-docs-search
description: "Searches the official CONNX Data Integration Suite product documentation (v15.0) and answers from it with citation links. Use this skill whenever the user asks how to install, configure, administer, secure, or troubleshoot CONNX; how a feature works; what CONNX supports; or where the docs cover a topic — e.g. REST/JDBC server setup, ODBC/CDD/data dictionary configuration, adapters (Adabas, VSAM, IMS, Db2, RMS, C-ISAM, Oracle, SQL Server…), SSL/TLS, Event Replicator, DataSync, InfoNaut, OLE DB, SQL/ODBC/JDBC access to Adabas (Adabas SQL Gateway), catalog/schema support, COBOL copybook import, release notes, known issues. Trigger on phrasing like 'how do I…', 'how does CONNX…', 'where are the docs on…', 'what does CONNX support for…', 'CONNX documentation for X', even when the user doesn't name a URL. Also use it when the user wants a CONNX SQL query written, e.g. 'how do I write a query to do X'."
---

# CONNX Documentation Search

Find and answer questions from the official CONNX Data Integration Suite documentation, and always cite the exact pages you used. There is no scrapeable search index on the doc site, so discovery works by reading the master table of contents and (as a booster) web search, then fetching the specific topic pages.

## Scope — what this skill is for

This skill is about the **product documentation**: installation, configuration, administration, security, adapters, server setup, features, concepts, troubleshooting, release notes. It is the right tool whenever the user wants to *know how CONNX works or how to do something with it*.

It is **not** for running queries against the user's data. Pure data questions ("how many employees in dept X", "show me all orders", "list tables") need a live connection to CONNX, which this skill does not have. The one overlap is handled explicitly below: a "how do I write a query for X" question is answered from the docs here, and the query is **built, not executed**.

## Tools this skill needs (works in any skills-compatible agent)

This skill is plain instructions — no bundled scripts — so it runs in any agent that supports skills. It leans on host capabilities that are named differently per agent; use whatever your agent surfaces:

- **Web fetch (required)** — retrieve a URL's content: the agent's fetch or browse tool (`WebFetch` in Claude Code). Wherever the steps below say "fetch a page," use that.
- **Web search (optional booster)** — the agent's search tool (`WebSearch` in Claude Code); may be absent. It only speeds up slug discovery; the master TOC + bundled `references/site-map.md` cover discovery without it.

**If the client has no web access at all:** you can't fetch or verify pages, so don't fabricate answers. Instead use `references/site-map.md` to point the user at the most likely 15.0 page URL(s) for their topic, state plainly that you couldn't open them to confirm, and suggest they open the links (or the [Master TOC](https://documentation.softwareag.com/cxi/15.0.0/en/webhelp/cxi-webhelp/cxi-webhelp.html)). A web-fetch capability is what makes this skill reliable; without it, it degrades to a curated pointer.

## Base URLs (version 15.0.0)

```
Topic page:  https://documentation.softwareag.com/cxi/15.0.0/en/webhelp/cxi-webhelp/cxi-webhelp/<slug>.html
Master TOC:  https://documentation.softwareag.com/cxi/15.0.0/en/webhelp/cxi-webhelp/cxi-webhelp.html
```

Watch the path carefully: topic pages live one directory **deeper** than the TOC — note the doubled `cxi-webhelp/cxi-webhelp/` for pages versus single `cxi-webhelp/cxi-webhelp.html` for the TOC. Using the single-level path for a topic page returns 404. This is the #1 way to emit dead links, so always build topic URLs from the nested base above.

Page slugs are descriptive and carry a DITA-style prefix: `co-` concept/overview, `re-` reference, `ta-` task/how-to, `to-` topic/legal. Example slug: `ta-connx_catalog_support.html` → full URL `…/cxi-webhelp/cxi-webhelp/ta-connx_catalog_support.html`.

**Changing version:** swap the `15.0.0` segment to target another release (e.g. `14.8.0`), keeping the rest of the path shape. Note that older releases may use the single-level layout (`…/cxi-webhelp/<slug>.html`) — if a swapped URL 404s, try the other depth. Slugs themselves are stable across versions, which is what makes the web-search booster below work.

## Workflow

### Step 1 — Classify the question

| Question shape | What to produce |
|---|---|
| How-to / conceptual ("how do I configure SSL on the REST server?", "how does the Event Replicator work?") | A concise **synthesized answer** drawn from the relevant pages, with citation links. |
| Broad / navigational ("where are the docs on VSAM?", "what's documented about security?") | A **ranked list** of the most relevant pages — title, link, one-line summary — so the user can click through. |
| Query-writing ("how do I write a query that joins orders to customers?") | Answer the *documentation* part here (syntax, supported features), **then** build the SQL from the conventions below — see Step 4. |

When in doubt between synthesize vs. list, lean on the user's intent: a specific question wants an answer; a "show me what's there" wants a list.

### Step 2 — Discover the relevant pages

Use these two methods together — they reinforce each other, and the second covers gaps in the first.

**A. Read the master TOC (primary).** WebFetch the Master TOC URL with a prompt that names the topic keywords and asks for candidate page URLs, e.g.:

> "List the documentation pages most relevant to <topic keywords>. Return each as a title plus its full URL."

The TOC is server-rendered HTML with real anchors, so this reliably returns slugs. Ask for several candidates — the helper model summarizing the page may not surface every match in one pass.

**B. Web-search booster (recommended, especially to confirm slugs).** Older CONNX versions are indexed by search engines even when 15.0 is not yet, and slugs are stable across versions. Search:

> `site:documentation.softwareag.com cxi <topic keywords>`

Take the **slug** (the final `<name>.html`) from any hit — e.g. a `14.8.0` result like `…/cxi-webhelp/ta-connx_catalog_support.html` — and rebuild it against the 15.0 nested page base: `…/cxi-webhelp/cxi-webhelp/ta-connx_catalog_support.html`. Don't just swap the version segment in the matched URL; older results use the single-level layout, so you must plug the slug into the 15.0 base shape. This often pinpoints the exact page faster than the TOC.

If a quick topic map would help you route before fetching, see `references/site-map.md` for the major doc areas and known slugs.

### Step 3 — Fetch and read the chosen pages

WebFetch each candidate 15.0.0 page with a prompt focused on the user's question. Read 1–3 pages — enough to answer confidently without over-fetching. If a page is a stub that links onward (overview pages often are), follow the most relevant link.

If a 15.0.0 URL returns 404, the topic may have been renamed or merged; fall back to the web-search booster to find the current slug, or fetch the same slug at `14.8.0` and note to the user that you used the prior release.

### Step 4 — Answer, with citations (and SQL construction when relevant)

- **Synthesized answers:** lead with the answer, keep it tight, then list the pages you drew from under a `## Documentation References` heading (use that exact title, not "Sources"), each as a markdown link. Never present doc content without the link the user can open.
- **Link lists:** a short ranked list, each item `[Page title](url) — one-line summary`.
- **Link every page you name, everywhere — not just in the references section.** Whenever you mention a specific documentation page in prose (including a "where to start" / next-steps recap), make the page title a clickable link rather than leaving it as bold or plain text. A reader should be able to click straight through from any place a page is referenced; a bolded page name they then have to go hunting for is a dead end.
- **Always link to 15.0.0 pages** (the version this skill targets), even if you discovered the slug via an older-version search result.
- **Query-writing:** once you've covered the documentation angle, build the SQL statement for the user from the docs plus the conventions in the next section. This is **build-only**: present the finished query for the user to review, and do **not** execute it or retrieve data (don't call any database or live-data tool the host exposes) unless the user explicitly asks you to run it. The job is to teach + build the query from the docs, not to fetch results.

### CONNX SQL conventions (for query construction)

Enough to build a correct query. For full grammar, cite and read the [SQL Grammar](https://documentation.softwareag.com/cxi/15.0.0/en/webhelp/cxi-webhelp/cxi-webhelp/co-title_sql_grammar.html) page.

- **Read-only**: produce a `SELECT` only — no INSERT/UPDATE/DELETE/DDL.
- **Fully-qualified, double-quoted identifiers**: `"database"."schema"."table"` with a short alias, e.g. `"Adabas"."dbo"."ORDERS" "o"`; reference columns as `"o"."col"`.
- **ANSI joins**: prefer explicit `INNER JOIN … ON` / `LEFT OUTER JOIN … ON` over comma joins; avoid the `*=` operator and `{oj …}` braces.
- **CHAR columns are fixed-width, space-padded**: wrap them in `TRIM()` in `WHERE`, `GROUP BY`, and output, or exact-match comparisons can silently miss (`TRIM("o"."status") = 'COMPLETED'`).
- **Narrow large tables** with `WHERE` rather than selecting every row.
- **Confirm names against the schema** when the user supplies it or the host exposes the CONNX catalog; otherwise mark table/column names as placeholders for the user to adjust.

## Notes

- Cite real pages you actually fetched — don't invent slugs. If discovery turns up nothing, say so and suggest the closest documented area rather than guessing.
- Don't dump whole pages back to the user; synthesize. The links let them read in full.
- The doc site is public; no authentication is needed. WebFetch caches each URL for ~15 minutes, so re-fetching the same page during a session is cheap.
