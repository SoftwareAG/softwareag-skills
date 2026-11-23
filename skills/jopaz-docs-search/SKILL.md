---
name: jopaz-docs-search
description: "Searches the official JOPAZ documentation (COBOL compiled to Java on z/OS, zIIP-eligible) and answers with citation links. Use it when the user asks how to install, configure, compile, run, debug, tune or troubleshoot JOPAZ; what a JOPAZ message or compiler error means; to write JOPAZ JCL or configuration; or where the docs cover a topic — e.g. z/OSMF or script installation, JZOS, SMF SVC (JPZSMFI), COMPOPT/RUNOPT, JPZCOMP/COMPCONF, JPZEXEC/EXECCONF, MAINARGS, JPZINFO, Eclipse developer tools, remote debugging, JOPAZ for Adabas, JOPAZ for Db2 (SQLJ, JDBC, BIND), DFSORT, VSAM, JVM tuning, profiling (PROFCONF), CPU statistics, COMPAREJ, Java 17 upgrade, release notes. Trigger even when JOPAZ is not named: JPZJ/JPZC/JPZS/JPZI messages, compiler lines like '--S: #109' and moving COBOL batch to Java or zIIP identify it."
---

# JOPAZ Documentation Search

Answer questions from the official JOPAZ documentation at `https://documentation.softwareag.com/jopaz-modernize-cobol`, cite the exact pages used, and stay inside the `jpz` doc set. JOPAZ compiles COBOL into Java classes that run in a JVM on z/OS, so every answer is a mainframe answer.

Hand off what lives elsewhere: AJZ\* messages and Adabas Service for Java to `adabas-docs-search`; MLC\* license messages (LICUTIL) to `natural-docs-search`, which holds Mainframe Product Licensing; Natural programs to `natural-docs-search`. IBM products (Db2, JZOS, z/OSMF, DFSORT, the IBM SQLJ translator) are documented by IBM: answer from the JOPAZ pages that describe their use, and name IBM's documentation for the rest. Running a compile or job needs a live z/OS system, which this skill does not have.

## Tools

- **Web fetch (required)**: the host's fetch or browse tool (`WebFetch` in Claude Code).
- **Web search (optional booster)**: the host's search tool (`WebSearch` in Claude Code). The TOC page lists every topic, so discovery works without it.
- **Exact text**: fetch tools often summarize and cap quotes. For a message text, a property list or a JCL example, ask the fetch tool for the passage in short pieces, or read the raw page (`curl -s <url>`) when the host has a shell. Quote and build from the exact text, never from a summary.

With no web access at all, name the most likely page URLs from [`references/site-map.md`](references/site-map.md), say plainly they are unverified, and stop.

## Step 1: Fix the version

Use the current version from the site map unless the user names another. When a page under that version returns 404, check the live version at `https://documentation.softwareag.com/product/jpz/` (JSON, `landingPage`). For a named version, fetch `https://documentation.softwareag.com/jpz/releases/versions.json` and use the matching `href`; when it is not listed, say so and answer from the current version.

State the product and version in the answer's first line, e.g. *JOPAZ 2.1.0:*. Done when one version is fixed and every later fetch stays inside it.

## Step 2: Classify the question

| Question shape | What to produce |
|---|---|
| How-to / conceptual ("how do I pass PARM values to the LINKAGE SECTION?") | A concise synthesized answer with citation links. |
| Lookup (a runtime message, a compiler error, a compiler or runtime property, a profiler option) | The exact entry from the reference page, quoted tightly, with its link. |
| Lookup plus "what do we do" ("JPZJ10E in our batch job: what now?") | The quoted entry, then the documented next steps from Troubleshooting and Statistics or the topic the message names. |
| Navigational ("where are the docs on remote debugging?") | A ranked list: `[Page title](url) — one-line summary`. |
| Build ("write the JPZCOMP job for…", "which COMPCONF settings for…") | The documentation answer, then the JCL, configuration or COBOL built from it (Step 5). |

## Step 3: Discover the pages

Open [`references/site-map.md`](references/site-map.md) for the URL layout, section entry pages and the message shortcuts. Then use these methods:

**A. Message shortcut.** A message or compiler line names its page directly; the site map's *Messages and codes* table maps each prefix and severity to one page.

**B. Walk the TOC (primary).** Fetch the TOC page from the site map, asking for the page titles and links that match the topic keywords. It lists every topic of the doc set with relative links: resolve each against the URL of the page you fetched. A section entry page from the site map narrows a broad topic.

**C. Search booster.** Search `site:documentation.softwareag.com jopaz <keywords>`. Keep the **slug** (`<slug>.html`) from a hit under `jpz/<version>/` and rebuild it on the current base; slugs are case-sensitive.

Done when you hold 1–3 candidate URLs inside the fixed version, plus, for a build, the page that documents every job, property or option the result uses.

## Step 4: Fetch and read

Fetch each candidate with a prompt focused on the question. An overview page (`co-…_over.html`) that only links onward is a stub: follow its most relevant link. On a 404, rediscover the slug through the TOC; when the page exists only in an earlier release, use it and say which release.

## Step 5: Answer with citations

- **Every answer shape** leads with the answer and ends with a `## Documentation References` section listing every page used as a markdown link.
- **Every page named anywhere is a link**, including in prose and next-step recaps.
- **Cite only pages you fetched**, at the version fixed in Step 1. When discovery finds nothing, say so and name the closest documented section.
- **Builds are for review.** Write JCL, `COMPCONF`/`EXECCONF`/`PROFCONF` members, compiler and runtime properties and shell commands only from the syntax and examples on pages you fetched for this answer. Mark site-specific names (data set names, USS paths, HLQs, job cards, Db2 subsystems, plan and collection names) as placeholders. Present the result for the user to review and submit; call no tool that submits or runs it.
- Synthesize; the links carry the full text.
