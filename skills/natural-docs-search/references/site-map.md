# Natural documentation: doc sets, URL layouts, section entry pages

Routing hints for `SKILL.md` Steps 1 and 4, checked against the live site in November 2026. Only cite pages you fetched; titles and versions drift, slugs and section folders are stable.

## URL layouts

Every doc set lives at `https://documentation.softwareag.com/<code>/<version>/en/`. Two page layouts exist:

| Layout | Landing page (TOC) | Topic page |
|---|---|---|
| **htm** (all but `nlc`) | `…/<code>/<version>/en/index.html`, plus `…/en/webhelp/<code>-webhelp/overview.htm` | `…/<code>/<version>/en/webhelp/<code>-webhelp/<section>/<slug>.htm` |
| **dita** (`nlc`) | `…/<code>/<version>/en/webhelp/<code>-webhelp/<code>-webhelp.html` | `…/<code>/<version>/en/webhelp/<code>-webhelp/<code>-webhelp/<slug>.html` (folder doubled) |

A dita link of the form `…/index.html#page/<code>-webhelp/<slug>.html` (or `%2F`-encoded) is a JavaScript frame; cite the direct topic URL instead.

Current version of any doc set: fetch `https://documentation.softwareag.com/product/<code>/` (JSON, `landingPage`). Release list: `https://documentation.softwareag.com/<code>/releases/versions.json` (unordered).

## Doc sets

| Product | Code | Version | Platform rule |
|---|---|---|---|
| Natural for z/OS (core) | `natmf` | 9.2.5 | mainframe |
| Natural for Linux and Cloud (core) | `natux` | 9.3.4 | Linux |
| Natural for Windows (core) | `natwin` | 9.3.4 | Windows |
| Natural Security, Natural RPC, Natural Web I/O Interface, Natural API Server | inside the core set | core's | per platform |
| Natural SAF Security, Natural for zIIP, Natural for Db2 (and for zIIP), Natural for VSAM, Natural Messaging, TP monitors | inside `natmf` | 9.2.5 | mainframe |
| Natural Availability Server, Natural/HA | inside `natux` | 9.3.4 | Linux |
| Natural Development Server for z/OS (Batch, CICS, IMS) | `ndvzos` | 9.2.5 | mainframe |
| Natural Development Server for z/OS (Com-plete) | `ndvcpl` | 9.2.5 | mainframe |
| Natural Development Server for Linux and Cloud | `ndvux` | 9.3.4 | Linux |
| Natural Development Server for Windows | `ndvwin` | 9.3.4 | Windows |
| Natural ISPF | `isp` | 9.2.5 | mainframe |
| Super Natural | `nsn` | 9.2.5 | mainframe |
| NaturalONE | `one` | 9.3.4 | one doc set |
| Natural for Visual Studio Code | `nlc` | 1.2.1 | one doc set (dita) |
| Natural for Ajax | `njx` | 9.3.4 | one doc set |
| Natural Business Services, Natural Construct | `nbs` | 8.2.2 | one doc set |
| Predict | `prd` | 8.6.1 | one doc set |

NaturalONE's doc set carries copies of the core language docs (`…/one-webhelp/natmf/`, `natux/`, `natwin/`); cite the core set instead.

## Core sections, all three platforms

The same folder and entry page in each core set, unless the platform tables below say otherwise.

| Section | Entry page |
|---|---|
| Statements (one page per statement, e.g. `sm/readwork.htm`) | `sm/sm-over.htm` |
| System Functions | `func/func-over.htm` |
| System Variables (grouped by kind, e.g. `vari/appl.htm`) | `vari/vari-over.htm` |
| Terminal Commands | `tcom/tcom-over.htm` |
| Parameter Reference (profile and session parameters) | `parms/parms-over.htm` |
| Programming Guide | `pg/pg-over.htm` |
| Editors | `edis/edis-over.htm` |
| System Commands | `syscom/syscom-over.htm` |
| Utilities | `utis/utis-over.htm` |
| Web Technology | `webtech/webtech-over.htm` |
| Natural Web I/O Interface | `webio/webio-over.htm` |
| Natural Security | `nsc/nsc-over.htm` |
| Natural RPC | `rpc/rpc-over.htm` |
| Database Management System Interfaces | `dbms/dbms-over.htm` |
| First Steps | `firststeps/fs-over.htm` |
| Unicode and Code Page Support | `unicode/uni-over.htm` |
| Glossary | `glossary/glossary.htm` |

### `natmf` 9.2.5 (z/OS)

Base: `https://documentation.softwareag.com/natmf/9.2.5/en/webhelp/natmf-webhelp/`

| Section | Entry page |
|---|---|
| Statements / Programming Guide / Parameter Reference | `sm/sm-over.htm`, `pg/pg-over.htm`, `parms/parms-over.htm` |
| System Variables / System Functions | `vari/vari-over.htm`, `func/func-over.htm` |
| Messages and Codes (NAT messages: `mc_mf/mcERRN_<block>.htm`) | `mc_mf/mc-over.htm`, `mc_mf/mc_err-over.htm` |
| Release Notes | `rnotes_mf/rn-mf-over.htm` |
| Installation / Mainframe Product Licensing | `inst_zos/inst_zos-over.htm`, `license/license.htm` |
| System Architecture / Using Natural | `arc/arc-over.htm`, `using/use-over.htm` |
| Operations | `ops_mf/ops_mf-over.htm` |
| Debugger / Natural Optimizer Compiler / Natural Review | `debug_mf/debug_mf-over.htm`, `noc_mf/noc_mf-over.htm`, `rnm_mf/rnm_mf-over.htm` |
| Natural API Server | `npi/npi.htm` |
| Natural SAF Security / SAF Security Kernel | `nsf_mf/nsf_mf-over.htm`, `safkernel/safover.htm` |
| Natural Connection / Natural Advanced Facilities | `ntc/ntc-over.htm`, `naf_mf/naf_mf-over.htm` |
| Natural for zIIP | `ziip/ziip-over.htm` |
| TP monitors: overview, CICS, Com-plete/SMARTS, IMS TM, TSO | `tp_mf/tpuse.htm`, `tp_mf/nci-docu.htm`, `tp_mf/cmpl.htm`, `tp_mf/ims-over.htm`, `tp_mf/tso.htm` |
| Natural for Db2 / for Db2 for zIIP / for VSAM / Natural Messaging | `dbms/db2-over.htm`, `dbms/ndb-ziip.htm`, `dbms/nvs-over.htm`, `dbms/nmsg.htm` |

### `natux` 9.3.4 (Linux and Cloud)

Base: `https://documentation.softwareag.com/natux/9.3.4/en/webhelp/natux-webhelp/`

| Section | Entry page |
|---|---|
| Statements / Programming Guide / Parameter Reference | `sm/sm-over.htm`, `pg/pg-over.htm`, `parms/parms-over.htm` |
| System Variables / System Functions | `vari/vari-over.htm`, `func/func-over.htm` |
| Messages and Codes (NAT messages: `mc/mcERRN_<block>.htm`) | `mc/mc-over.htm` |
| Release Notes | `relnotes/rn-over.htm` |
| Installation / Configuration Utility / Operations | `install/inst-over.htm`, `config/cfg-over.htm`, `ops/ops-over.htm` |
| Work files (Operations) | `ops/ops-workfiles.htm` |
| Using Natural | `using/use-over.htm` |
| Natural API Server | `npi/npi.htm` |
| Natural Availability Server / Natural/HA | `nha/nha_overview.htm`, `nha_nat/nha_nat_overview.htm` |
| Natural Connection | `ntc/ntc-over.htm` |

### `natwin` 9.3.4 (Windows)

Base: `https://documentation.softwareag.com/natwin/9.3.4/en/webhelp/natwin-webhelp/`

| Section | Entry page |
|---|---|
| Statements / Programming Guide / Parameter Reference | `sm/sm-over.htm`, `pg/pg-over.htm`, `parms/parms-over.htm` |
| System Variables / System Functions | `vari/vari-over.htm`, `func/func-over.htm` |
| Messages and Codes (NAT messages: `mc/mcERRN_<block>.htm`) | `mc/mc-over.htm` |
| Dialog Component Reference | `dcm_win/dcm_win-over.htm` |
| Release Notes | `relnotes/rn-over.htm` |
| Installation / Configuration Utility / Operations | `install/inst-over.htm`, `config/cfg-over.htm`, `ops/ops-over.htm` |
| Using Natural Studio | `using/stu-over.htm` |
| Remote Development Using SPoD | `spod/spod-over.htm` |
| Plug-ins / Natural Studio Extensions / Debugger | `plugin/plg-over.htm`, `ext/ext-over.htm`, `debug/debug-over.htm` |

## Natural Development Server

### `ndvzos` 9.2.5 (z/OS Batch, CICS, IMS)

Base: `https://documentation.softwareag.com/ndvzos/9.2.5/en/webhelp/ndvzos-webhelp/`

| Section | Entry page |
|---|---|
| Overview / Introduction / Prerequisites | `ndv/ndv-over.htm`, `ndv/ndv-intro.htm`, `ndv/ndv-prereq.htm` |
| Installation / Configuration / Operation | `ndv/ndv-instzos.htm`, `ndv/ndv-conf.htm`, `ndv/ndv-operate.htm` |
| Under CICS / under IMS | `ndv/ndv-cics-over.htm`, `ndv/ndv-ims-over.htm` |
| Limitations / FAQ | `ndv/ndv-limit.htm`, `ndv/ndv-faq.htm` |

### `ndvcpl` 9.2.5 (z/OS Com-plete)

Base: `https://documentation.softwareag.com/ndvcpl/9.2.5/en/webhelp/ndvcpl-webhelp/`

| Section | Entry page |
|---|---|
| Overview / Prerequisites / Installation | `ndv/ndv-over.htm`, `ndv/ndv-prereq.htm`, `ndv/ndv-instcpl.htm` |
| Configuration / Operation / FAQ | `ndv/ndv-conf.htm`, `ndv/ndv-operate.htm`, `ndv/ndv-faq.htm` |

### `ndvux` 9.3.4 (Linux and Cloud) and `ndvwin` 9.3.4 (Windows)

The two sets share slugs; swap the code for Windows.

Base: `https://documentation.softwareag.com/ndvux/9.3.4/en/webhelp/ndvux-webhelp/`

| Section | Entry page |
|---|---|
| Overview / Introduction / Installation | `ndv/ndv-over.htm`, `ndv/ndv-intro.htm`, `ndv/ndv-instos.htm` |
| Configuration / Operation / Limitations | `ndv/ndv-confux.htm`, `ndv/ndv-operateux.htm`, `ndv/ndv-limit.htm` |

## Tools and add-ons

### `one` 9.3.4 (NaturalONE)

Base: `https://documentation.softwareag.com/one/9.3.4/en/webhelp/one-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes / Introduction / Installation | `core/relnotes/rn-over.htm`, `core/introduction/intro-over.htm`, `core/install/inst-over.htm` |
| NaturalONE in a Nutshell / Using NaturalONE | `core/nutshell/nut-over.htm`, `core/using/use-over.htm` |
| FAQ / Sample Applications / Glossary | `core/faq/faq.htm`, `core/samples/sample-over.htm`, `core/glossary/glossary.htm` |
| Application Testing / Code Generation | `test/test/overview.htm`, `cgen/n1codegeneration/overview.htm` |
| Business Services / Predict Description and Generation / Mainframe Navigation | `nbs/services/bs-over.htm`, `prf/usage/overview.htm`, `mfn/mfn/mfn-over.htm` |

### `nlc` 1.2.1 (Natural for Visual Studio Code)

Topic page: https://documentation.softwareag.com/nlc/1.2.1/en/webhelp/nlc-webhelp/nlc-webhelp/<slug>.html

| Section | Entry page |
|---|---|
| Quick Start / Required Environment / Limitations | `co-quick_start.html`, `co-required_environment.html`, `co-limitations.html` |
| Preparing the Workspace / a Natural Project | `co-prepare_workspace.html`, `co-prepare_natural_project.html` |
| Natural Preferences / Properties Manager | `re-natural_preferences.html`, `co-natural_properties_manager.html` |
| Building / Troubleshooting | `co-build_natural_application.html`, `co-troubleshooting.html` |
| Debugging: overview (hub) / starting a session / attach launch / line breakpoints | `co-debug_natural_application.html`, `co-start_debug_session.html`, `co-debug_attach_launch.html`, `co-line_breakpoints.html` |

TOC: `https://documentation.softwareag.com/nlc/1.2.1/en/webhelp/nlc-webhelp/nlc-webhelp.html`

### `njx` 9.3.4 (Natural for Ajax)

Base: `https://documentation.softwareag.com/njx/9.3.4/en/webhelp/njx-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes / Introduction / Installation | `relnotes/rn.htm`, `njx/njx-intro.htm`, `njx/njx-install.htm` |
| First Steps (classic, responsive, Java pages) | `njx/fs-over.htm`, `njx/fsresp_toc.htm`, `njx/j_fs-over.htm` |
| Page Layout Reference: Natural / responsive / Java | `njx_pagelayout_nat/pagelayout_natural.htm`, `njx_pagelayout_responsive/pagelayout_responsive.htm`, `njx_pagelayout_java/pagelayout_java.htm` |
| Natural Pages Development / Custom Controls | `njx_development/natural_development.htm`, `njx_customcontrols/njx_customcontrols.htm` |
| Configuration and Administration | `njx_config_admin/njx_config_admin.htm` |
| Application Modernization | `njx_app_modernization/njx-modern-over.htm` |

### `isp` 9.2.5 (Natural ISPF)

Base: `https://documentation.softwareag.com/isp/9.2.5/en/webhelp/isp-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes / Introduction / Installation | `rnotes/relnotes.htm`, `intro/intro-over.htm`, `inst/inst-over.htm` |
| Administration / User's Guide / Programmer's Guide | `admin/admin-over.htm`, `ug/ug-over.htm`, `pgm/pgm-over.htm` |

### `nsn` 9.2.5 (Super Natural)

Base: `https://documentation.softwareag.com/nsn/9.2.5/en/webhelp/nsn-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes / Installation and Set-Up | `relnotes/relnotes.htm`, `install/instover.htm` |
| User's Guide / Tutorial / Administration / Glossary | `ug/ugover.htm`, `tutorial/tutover.htm`, `admin/admover.htm`, `glossary/glossary.htm` |

### `nbs` 8.2.2 (Natural Business Services, Natural Construct)

Base: `https://documentation.softwareag.com/nbs/8.2.2/en/webhelp/nbs-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes / Installation on Mainframes / on Linux | `relnotes/nbs-release-notes.htm`, `mfinstall/nbs-mainframe-install.htm`, `unixinstall/inst-over.htm` |
| Business Services: Getting Started / Understanding / Administration | `getstarted/nbs-getting-started.htm`, `understandingnbs/understanding-nbs.htm`, `admin/nbs-admin.htm` |
| Natural Construct: Getting Started / Administration and Modeling / Help Text | `cstgetstart/cstgs-over.htm`, `cstadmin/cst-admin-and-modeling.htm`, `csthelptext/cst-help-text.htm` |
| Model reference: common specifications / object models | `commonspecs/common-model-specifications.htm`, `objectmodels/nc-object-models.htm` |

### `prd` 8.6.1 (Predict)

Base: `https://documentation.softwareag.com/prd/8.6.1/en/webhelp/prd-webhelp/`

| Section | Entry page |
|---|---|
| Release Notes / Introduction | `rnotes/rnotes.htm`, `intro/intro.htm` |
| Installation on Mainframes / Linux / Windows | `inst_mf/inst_mf.htm`, `inst_unix/inst-over.htm`, `inst_win/inst-over.htm` |
| Reference / Predefined Object Types / External Objects | `reference/reference.htm`, `predef/predefover.htm`, `extobjects/extover.htm` |
| Administration / Coordinator / Security | `admin/admin.htm`, `coord/coord.htm`, `security/security.htm` |
| Predict and Other Systems / Glossary | `pos/posover.htm`, `glossary/glossary.htm` |

## Handed to other skills

| Topic | Skill |
|---|---|
| Adabas administration, utilities, ADARUN, Adabas response codes (the detail behind `NAT3nnn`) | `adabas-docs-search` |
| Adabas SQL Gateway, CONNX | `connx-docs-search` |
