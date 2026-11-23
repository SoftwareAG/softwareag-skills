# CONNX 15.0 documentation — section map & routing hints

Starting points for routing a query to the right area **before** fetching the full TOC. These are hints, not a citation source: only cite pages you actually fetched and confirmed (the SKILL.md workflow covers this). Slugs are stable across versions; titles/structure can drift, so verify with a fetch.

## URL shape (read this first)

```
Topic page:  https://documentation.softwareag.com/cxi/15.0.0/en/webhelp/cxi-webhelp/cxi-webhelp/<slug>.html
Master TOC:  https://documentation.softwareag.com/cxi/15.0.0/en/webhelp/cxi-webhelp/cxi-webhelp.html
```

Topic pages are at the **doubled** `cxi-webhelp/cxi-webhelp/` path. The single-level path 404s for topics. Slug prefixes: `co-` concept/overview, `re-` reference, `ta-` task/how-to, `to-` legal/topic.

## Major areas

| Area | What lives here | Good entry slug |
|---|---|---|
| About / conventions | Guide intro, doc conventions, support, data protection | `about_this_guide_cxi_webhelp.html`, `re-document_conventions.html`, `re-online_information.html`, `to-data_protection.html` |
| Release Notes | New functionality, critical changes, known issues | `co-rnover.html`, `re-new_functionality.html`, `re-critical_changes.html`, `re-known_issues.html` |
| Introduction | Functions, benefits, components, how CONNX works, mainframe/UNIX intro | `co-functions.html`, `co-benefits.html`, `co-components.html`, `co-how_connx_works.html`, `co-intromf.html`, `co-introux.html` |
| Quick Start | Role-based getting-started (admin, app admin, developer, end user) | `co-quick_overview.html`, `co-tech_admin.html`, `co-app_admin.html`, `co-dev.html`, `co-end_user.html` |
| Enterprise Planning | Architecture, setup planning, performance, scenarios | use TOC / search |
| Installation Guide | Windows, UNIX, JDBC Server, OpenVMS, mainframe, Adabas SQL Gateway, DB-specific install | use TOC / search |
| Administration | Configuring CONNX, REST Server admin, SSL/TLS, hot connection, personal data | `co-title_connx_configuration_settings.html`, `co-title_connx_rest_server.html`, `co-title_advanced_ssl_tls_support.html`, `ta-advanced_hot_connection.html`, `co-personal_data.html` |
| Setting up Data Access | CDDs, security, views, catalog support, statistics, DB connections, adapters | see Adapters row + `co-title_working_with_cdds.html`, `co-title_connx_security.html`, `co-title_advanced_views.html`, `ta-connx_catalog_support.html`, `ta-updating_statistics.html`, `ta-adding_a_database_connection.html`, `co-view_db_info.html` |
| Accessing Data | JDBC server, data dictionary tools, InfoNaut, embedded SQL, Excel | use TOC / search |
| Moving Data | Adabas Event Replicator, DataSync | use TOC / search |
| Online CONNX Suite | Web-based data dictionary management & DB administration | `co-about_online_connx.html` |
| SQL grammar / syntax | SQL-2 language reference (for query construction) | `co-title_sql_grammar.html` |

## Adapters (data source modules) — "CONNX and <source>"

| Source | Slug |
|---|---|
| Adabas | `co-title_connx_and_adabas.html` |
| VSAM | `co-title_connx_and_vsam.html` |
| IMS | `co-title_connx_and_ims.html` |
| DB2 | `co-title_connx_and_db2_2.html` |
| Oracle | `co-title_connx_and_oracle.html` |
| SQL Server | `co-title_connx_and_sql_server.html` |
| C-ISAM / DISAM / Micro Focus | `co-title_cdisam_micro_focus.html` |
| DataFlex / RMS / DBMS | `co-title_dataflex_rms_dbms.html` |
| Adapter modules (Enterprise & Database) | `co-title_connx_adapter_modules.html` |
| Remote procedures & commands | `co-title_connx_remote.html` |
| MS Access / Visual Basic | `co-title_connx_with_access_basic.html` |
| COBOL copybook metadata import | `ta-import_metadata_cobol_copybooks.html` |

## When the map isn't enough

For anything not listed, or to confirm a current slug, fetch the Master TOC and ask for candidate pages by topic keyword, and/or run the `site:documentation.softwareag.com cxi <topic>` search booster — then rebuild the slug against the nested 15.0 base. The TOC is authoritative; this map is just a fast first guess.
