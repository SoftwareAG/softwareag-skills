---
name: natural-docs-search
description: "Searches the official Natural documentation, scoped to one platform (z/OS, Linux and Cloud, or Windows), plus the Natural tools and add-ons, and answers with citation links. Use it when the user asks how to install, configure, administer, program, debug or troubleshoot Natural; what a statement, system variable or function, parameter, system command or NATnnnn error means; to write or fix a Natural program; or where the docs cover a topic — e.g. DEFINE DATA, READ/FIND/HISTOGRAM, work files, maps, NATPARM, buffer pool, Natural Security, RPC, Web I/O, CICS/Com-plete/IMS/TSO, Db2, VSAM, zIIP, Natural/HA, NaturalONE, Natural for VS Code, Natural for Ajax, Natural Development Server, Natural ISPF, Super Natural, Natural Construct, Natural Business Services, Predict (data dictionary: files, fields, DDMs). Trigger even when Natural is not named: system variables (*ISN, *COUNTER, *DATX), NATnnnn errors and Natural statements identify it. NAT3nnn except NAT37xx is an Adabas response code: use adabas-docs-search."
---

# Natural Documentation Search

Answer questions from the official Natural documentation at `https://documentation.softwareag.com/application-modernization`, cite the exact pages used, and search **one doc set only**. Natural for z/OS, Natural for Linux and Cloud, and Natural for Windows are separate doc sets with different statement options, parameters and message texts; an answer that blends them is wrong for every reader.

Hand off what lives elsewhere: Adabas administration (utilities, ADARUN, Adabas response codes behind a `NAT3nnn` message, except the Natural SQL/Db2, CICS and IMS errors `NAT3700`–`NAT3749`, which stay here) to the `adabas-docs-search` skill; Adabas SQL Gateway and CONNX to `connx-docs-search`. EntireX and the Entire products are out of scope: say so and link their landing page. Running Natural code needs a live Natural environment, which this skill does not have.

## Tools

- **Web fetch (required)**: the host's fetch or browse tool (`WebFetch` in Claude Code).
- **Web search (optional booster)**: the host's search tool (`WebSearch` in Claude Code). Speeds up slug discovery; the TOC pages cover discovery without it.
- **Exact text**: fetch tools often summarize and cap quotes. For a message text, a syntax diagram or an example program, ask the fetch tool for the passage in short pieces, or read the raw page (`curl -s <url>`) when the host has a shell. Quote and build code from the exact text, never from a summary.

With no web access at all, name the most likely page URLs from [`references/site-map.md`](references/site-map.md), say plainly they are unverified, and stop.

## Step 1: Fix the doc set

Find the product in [`references/site-map.md`](references/site-map.md). Its row says whether it needs a **platform**:

- **Per platform** (core Natural and everything documented inside it, Natural Development Server): fix one platform, `mainframe`, `Linux` or `Windows`.
- **One doc set** (NaturalONE, Natural for VS Code, Natural for Ajax, Natural Business Services and Construct, Predict): no platform; pick the platform chapter only for installation.
- **Mainframe only** (Natural ISPF, Super Natural): the platform is `mainframe`.

| Signal in the question or conversation | Platform |
|---|---|
| z/OS, JCL, CICS, IMS TM, Com-plete/SMARTS, TSO, batch, NTxxx parameter macros, buffer pool, roll server, SAF, zIIP, Db2, VSAM, Natural Optimizer Compiler, Natural Review, Natural ISPF, Super Natural, version 9.2.x | mainframe |
| Linux, UNIX, Docker, Kubernetes, cloud, Natural/HA, Natural Availability Server, version 9.3.x with no Windows signal | Linux |
| Windows, Natural Studio, dialogs, Dialog Component Reference, plug-ins, SPoD client, version 9.3.x with no Linux signal | Windows |

Act on the strongest signal. When the signals are absent or conflict, ask the user one question ("z/OS, Linux/Cloud or Windows?") before fetching anything. A language question (a statement, a system variable, a NAT message) still needs the platform: the pages differ.

State the product, platform and version in the answer's first line, e.g. *Natural for z/OS 9.2.5:*. Done when one doc set is fixed and every later fetch stays inside it.

## Step 2: Fix the version

Use the current version from the site map unless the user names another. When a page under that version returns 404, check the live version at `https://documentation.softwareag.com/product/<code>/` (JSON, `landingPage`). For a named version, fetch `https://documentation.softwareag.com/<code>/releases/versions.json` and use the matching `href`; when it is not listed, say so and answer from the current version.

## Step 3: Classify the question

| Question shape | What to produce |
|---|---|
| How-to / conceptual ("how do I define a work file on Linux?") | A concise synthesized answer with citation links. |
| Lookup (a statement, system variable, system function, parameter, system or terminal command, NAT message) | The exact entry from the reference page, quoted tightly, with its link. |
| Lookup plus "what do we do" ("NAT0954 under CICS: what now?") | The quoted entry, then the documented next steps from the platform's related section (for example the TP monitor or Operations pages). |
| Navigational ("where are the docs on Natural RPC?") | A ranked list: `[Page title](url) — one-line summary`. |
| Code writing ("how do I write a program that reads a work file and…") | The documentation answer, then Natural code built from it (Step 6). |

## Step 4: Discover the pages

Open [`references/site-map.md`](references/site-map.md) for the doc set's code, URL layout and section entry pages. Then use these methods:

**A. Walk the TOC (primary).** Fetch the section entry page from the site map, asking for the page titles and links that match the topic keywords. Entry pages are server-rendered link lists with relative links: resolve each against the URL of the page you fetched. Follow one level down to the topic page.

**B. Search booster.** Search `site:documentation.softwareag.com natural <keywords>`. Search engines index older releases under other paths, so take the **slug** from a hit and rebuild it on the current base:

| Hit path | Platform | Keep |
|---|---|---|
| `natural/nat<ver>mf/<section>/<slug>.htm`, `naturalONE/natONE<ver>/natmf/<section>/<slug>.htm` | mainframe | `<section>/<slug>.htm` |
| `natural/nat<ver>unx/…`, `naturalONE/…/natux/…` | Linux | `<section>/<slug>.htm` |
| `natural/nat<ver>win/…`, `naturalONE/…/natwin/…` | Windows | `<section>/<slug>.htm` |
| `<code>/<version>/en/webhelp/<code>-webhelp/<section>/<slug>.htm` | the code's | swap in the current version |

Example: hit `…/natural/nat912mf/sm/readwork.htm` becomes `https://documentation.softwareag.com/natmf/9.2.5/en/webhelp/natmf-webhelp/sm/readwork.htm`. Slugs are case-sensitive. Discard hits from another platform. The mainframe Messages and Codes folder is `mc_mf/` where the others use `mc/`.

**C. NAT message shortcut.** Messages sit in pages of 50: `NATnnnn` is on `mcERRN_<nnnn rounded down to 50>.htm` (`NAT0954` → `mcERRN_0950.htm`; `NAT0001`–`NAT0049` → `mcERRN_0001.htm`). Some blocks are missing; on a 404, walk the Messages and Codes entry page.

Done when you hold 1–3 candidate URLs, all inside the fixed doc set, plus, for code writing, the statement page of every statement the code will use.

## Step 5: Fetch and read

Fetch each candidate with a prompt focused on the question. An overview page that only links onward is a stub: follow its most relevant link. On a 404, rediscover the slug through the TOC; when the page exists only in an earlier release, use it and say which release.

## Step 6: Answer with citations

- **Every answer shape** leads with the answer and ends with a `## Documentation References` section listing every page used as a markdown link.
- **Every page named anywhere is a link**, including in prose and next-step recaps.
- **Cite only pages you fetched**, at the version fixed in Step 2. When discovery finds nothing, say so and name the closest documented section.
- **Code is built, never run.** Write Natural code only from the exact syntax and examples on pages you fetched for this answer, one statement page per statement used: structured mode, a `DEFINE DATA` block, explicit loop ends (`END-READ`, `END-WORK`). Mark site-specific names (DDMs, views, fields, libraries, work file paths) as placeholders. JCL, parameter settings and command lines follow the documentation's own syntax, with the same placeholders. Present the code for the user to review; call no tool that executes it.
- Synthesize; the links carry the full text.
