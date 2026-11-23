# Adabas documentation: product sets, URL layouts, section entry pages

Routing hints for `SKILL.md` Step 4, checked against the live site in November 2026. Only cite pages you fetched; titles and versions drift, slugs and section folders are stable.

## URL layouts

Every product lives at `https://documentation.softwareag.com/<code>/<version>/en/`. Two page layouts exist:

| Layout | Landing page (TOC) | Topic page |
|---|---|---|
| **htm** (most products) | `…/<code>/<version>/en/index.html`, plus `…/en/webhelp/<code>-webhelp/overview.htm` | `…/<code>/<version>/en/webhelp/<code>-webhelp/<section>/<slug>.htm` |
| **dita** (`adc`, `ajz`) | `…/<code>/<version>/en/webhelp/<code>-webhelp/<code>-webhelp.html` | `…/<code>/<version>/en/webhelp/<code>-webhelp/<code>-webhelp/<slug>.html` (folder doubled) |

A dita link of the form `…/index.html#page/<code>-webhelp/<slug>.html` (or `%2F`-encoded) is a JavaScript frame; cite the direct topic URL instead.

Current version of any product: fetch `https://documentation.softwareag.com/product/<code>/` (JSON, `landingPage`). Release list: `https://documentation.softwareag.com/<code>/releases/versions.json` (unordered).

## Mainframe product set

| Product | Code | Version | Layout |
|---|---|---|---|
| Adabas for Mainframes (core; includes Adabas for zIIP) | `adamf` | 8.6.2 | htm |
| Adabas Online System (AOS) | `aos` | 8.6.2 | htm |
| Adabas Review | `rev` | 5.3.2 | htm |
| Adabas System Coordinator | `cor` | 8.6.2 | htm |
| Adabas Cluster Services | `als` | 8.6.2 | htm |
| Adabas Parallel Services | `asm` | 8.6.2 | htm |
| Adabas Caching Facility | `acf` | 8.6.2 | htm |
| Adabas Delta Save Facility | `ade` | 8.6.2 | htm |
| Adabas SAF Security | `aaf` | 8.6.2 | htm |
| Adabas Encryption for z/OS | `aez` | 8.6.2 | htm |
| Event Replicator for Adabas (server) | `arf` | 4.2.2 | htm |
| Adabas Service for Java | `ajz` | 1.2.1 | dita |
| Adabas Manager, mainframe pages only | `amn` | 9.5.0 | htm, `user/DatabaseAdministrationMF.htm` |

### `adamf` 8.6.2 sections

Base: `https://documentation.softwareag.com/adamf/8.6.2/en/webhelp/adamf-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes | `relnotes/relnotes.htm` |
| Concepts and Facilities | `concepts/cfover.htm` |
| Installation on z/OS | `install_os3/instover.htm` |
| Mainframe Product Licensing | `license/license.htm` |
| DBA Tasks | `dbatasks/dbaover.htm` |
| Operations (incl. ADARUN, operator commands) | `operator/operover.htm` |
| Command Reference (direct calls, control block) | `comref/comrefover.htm` |
| Utilities (ADARES, ADASAV, ADAORD, …; one page per function, e.g. `util/adares-Regen.htm`) | `util/utilover.htm` |
| Messages and Codes (response codes, `messages/ADARES.htm` per utility) | `messages/macover.htm` |
| User, Hyperdescriptor, Collation Descriptor and SMF Exits | `exits/uexover.htm` |
| Command logs, date-time edit masks, time zones, UES encodings | `appx/comlog.htm`, `appx/datetime.htm`, `appx/timezone.htm`, `appx/uesenc.htm` |
| Triggers and Stored Procedures | `triggers/trgsover.htm` |
| DBA / Programmer's Reference Summary | `dbacard/dbacard.htm`, `pgmcard/pgmcard.htm` |
| Adabas for zIIP | `ziip/ziip-over.htm` |
| SAF Security Kernel | `safkernel/safover.htm` |
| Glossary | `general/glossary.htm` |

Add-on products: fetch `https://documentation.softwareag.com/<code>/<version>/en/index.html` for their section cards (each card's `onclick` holds the `webhelp/…` path).

## Open-systems product set (Linux, Windows, Cloud)

| Product | Code | Version | Layout |
|---|---|---|---|
| Adabas on Windows and for Linux and Cloud (core; includes Adabas Encryption for Linux) | `adaos` | 7.5.0 | htm |
| Adabas Cluster | `adc` | 7.5.0 | dita |
| Adabas Manager | `amn` | 9.5.0 | htm |

### `adaos` 7.5.0 sections

Base: `https://documentation.softwareag.com/adaos/7.5.0/en/webhelp/adaos-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes | `relnotes/relover.htm` |
| Installation on Windows / on Linux | `install/inst-over.htm`, `install_ux/inst-over.htm` |
| Adabas in a Docker Environment | `docker/docker-over.htm` |
| Adabas Basics | `basics/over.htm` |
| Utilities (ADABCK, ADAREC, ADAOPR, …; list on `utils/over.htm`, one page each, e.g. `utils/rec.htm`) | `utils/over.htm` |
| Command Reference | `commands/over.htm` |
| Messages and Codes | `messages/mcover.htm` |
| Extended Operation | `extendop/extover.htm` |
| Code Page Support, Terminal Server Support, Universal Encoding Support | `cps/over.htm`, `tss/over.htm`, `ues/over.htm` |
| Database Monitoring and Tuning | `dbmon/over.htm` |
| External Backup Support | `extback/over.htm` |
| Adabas Manager (bundled chapter) | `manager/over.htm` |
| Adabas Services | `serv/over.htm` |
| Remote Database Access | `remote/remote-over.htm` |
| REST Administration | `restful/restful-over.htm` |
| Tracing | `trace/over.htm` |
| Security Facilities / Encryption for Linux | `secfac/over.htm`, `secfac/secfacencryption.htm` |

The utilities preface `utils/pref.htm` carries no per-utility links; walk `utils/over.htm`.

## Handed to `connx-docs-search`

| Product | Why |
|---|---|
| Adabas SQL Gateway (`ace`) | Its documentation is the CONNX 15.0 doc set. |
| Adabas Event Replicator for Linux and Windows (`arn`) | Its documentation is the CONNX 15.0 doc set. The mainframe Event Replicator Server (`arf`) stays here. |
