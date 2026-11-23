---
name: adabas-docs-search
description: "Searches the official Adabas product documentation, scoped to one platform (Adabas for Mainframes on z/OS, or Adabas on Linux, Windows and Cloud), and answers from it with citation links. Use this skill whenever the user asks how to install, configure, administer, tune, secure, recover or troubleshoot Adabas; what an Adabas utility, command, ADARUN parameter, response code or message means (Natural NAT3nnn errors, except NAT37xx, are Adabas response code nnn); or where the docs cover a topic — e.g. ADARES/ADASAV/ADAREC/ADABCK, PLOG/CLOG, nucleus and cluster setup, Adabas Online System, Review, System Coordinator, Cluster/Parallel Services, Caching Facility, Delta Save, SAF Security, encryption, Event Replicator Server, Adabas Manager, Docker, REST administration, release notes. Trigger on phrasing like 'how do I…', 'what does response code N mean', 'where are the Adabas docs on…', even when the user doesn't name a URL. SQL, ODBC or JDBC access to Adabas is CONNX: use connx-docs-search."
---

# Adabas Documentation Search

Answer questions from the official Adabas documentation at `https://documentation.softwareag.com/application-modernization`, cite the exact pages used, and search **one platform's documentation only**. Mainframe Adabas and Adabas on Linux, Windows and Cloud (open systems) are separate products with different utilities, parameters and response-code texts; an answer that blends them is wrong for both readers.

Pure data questions ("show me the records in file 12") need a live database connection, which this skill does not have. SQL, ODBC and JDBC access to Adabas (Adabas SQL Gateway) and the Event Replicator for Linux and Windows are documented inside CONNX: hand those to the `connx-docs-search` skill.

## Tools

- **Web fetch (required)**: the host's fetch or browse tool (`WebFetch` in Claude Code).
- **Web search (optional booster)**: the host's search tool (`WebSearch` in Claude Code). Speeds up slug discovery; the TOC pages cover discovery without it.

With no web access at all, name the most likely page URLs from [`references/site-map.md`](references/site-map.md), say plainly they are unverified, and stop.

## Step 1: Fix the platform

The **platform** gates everything after it. It is `mainframe` or `open systems`, never both.

| Signal in the question or conversation | Platform |
|---|---|
| z/OS, JCL, DD names, SVC, zIIP, SMF, SAF/RACF/ACF2, ISPF, Com-plete/CICS, ADARUN, ADARES, ADASAV, ADAORD, ADAULD, ADARAI, Adabas Online System (AOS), Review, System Coordinator, Cluster Services, Parallel Services, Caching Facility, Delta Save, Event Replicator Server, version 8.x | mainframe |
| Linux, Windows, Docker, Kubernetes, cloud, `adanuc`, ADABCK, ADAREC, ADAOPR, ADAFDU, ADAMUP, ADADBM, Adabas Cluster (not "Cluster Services"), REST administration, version 7.x | open systems |

Act on the strongest signal. When the signals are absent or conflict, ask the user one question ("Mainframe (z/OS) or Linux/Windows/Cloud?") before fetching anything. A question about a concept common to both (descriptors, ISNs, response code 3) still needs the platform: the pages differ.

State the platform and version in the answer's first line, e.g. *Adabas for Mainframes 8.6.2:*. Done when one platform is fixed and every later fetch stays inside its product set in the site map.

## Step 2: Fix the version

Use the current version from the site map unless the user names another. For a named version, fetch `https://documentation.softwareag.com/<code>/releases/versions.json` and use the matching `href`; when it is not listed, say so and answer from the current version.

## Step 3: Classify the question

| Question shape | What to produce |
|---|---|
| How-to / conceptual ("how do I regenerate updates from a PLOG?") | A concise synthesized answer with citation links. |
| Lookup (a response code, message, utility parameter, ADARUN parameter) | The exact entry from the reference page, quoted tightly, with its link. |
| A Natural `NAT3nnn` error | Natural reports Adabas response code `nnn` as `NAT3nnn` (`NAT3009` is response 9, `NAT3148` is response 148). Look up response code `nnn` as a lookup; the platform is that of the Adabas database, not of Natural. The response code page answers the question on its own. Exception: `NAT3700`–`NAT3749` are Natural SQL/Db2, CICS and IMS errors, not Adabas response codes: hand them to `natural-docs-search`. |
| Navigational ("where are the docs on encryption?") | A ranked list: `[Page title](url) — one-line summary`. |

## Step 4: Discover the pages

Open [`references/site-map.md`](references/site-map.md) for the platform's product codes, URL layouts and section entry pages. Then use both methods:

**A. Walk the TOC (primary).** Fetch the product's landing page or the section overview page from the site map, asking for the page titles and full URLs that match the topic keywords. Section overview pages are server-rendered link lists; follow one level down to the topic page.

**B. Search booster.** Search engines index older releases under a different path, so take the **slug** from a hit and rebuild it:

| Platform | Query | Hits to keep |
|---|---|---|
| mainframe | `site:documentation.softwareag.com adamf <keywords>` (or the add-on code) | URL contains `adamf`, `mfr` or `azp` |
| open systems | `site:documentation.softwareag.com adaos <keywords>` | URL contains `adaos`, `luw`, or an `ada<nn>os` folder (`ada63os`) |

Keep the last two path segments, `<section>/<slug>.htm`, and plug them into the current base from the site map. Example: hit `…/adabas/ada825mfr/adamf/util/adares-Regen.htm` becomes `https://documentation.softwareag.com/adamf/8.6.2/en/webhelp/adamf-webhelp/util/adares-Regen.htm`. Slugs are case-sensitive. Discard hits from the other platform.

Done when you hold 1–3 candidate URLs, all inside the platform's product set.

## Step 5: Fetch and read

Fetch each candidate with a prompt focused on the question. An overview page that only links onward is a stub: follow its most relevant link. On a 404, rediscover the slug through the TOC; when the page exists only in an earlier release, use it and say which release.

## Step 6: Answer with citations

- **Synthesized answers:** lead with the answer, then a `## Documentation References` section listing every page used as a markdown link.
- **Every page named anywhere is a link**, including in prose and next-step recaps.
- **Cite only pages you fetched**, at the version fixed in Step 2. When discovery finds nothing, say so and name the closest documented section.
- **JCL, parameter cards and command lines** in the answer come from the documentation's own syntax and examples; mark site-specific values (dataset names, DBIDs, file numbers) as placeholders.
- Synthesize; the links carry the full text.
