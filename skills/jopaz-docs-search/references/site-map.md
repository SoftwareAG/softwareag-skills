# JOPAZ documentation: URL layout, sections, message pages

Routing hints for `SKILL.md` Steps 1 and 3, checked against the live site in November 2026. Only cite pages you fetched; titles drift, slugs are stable.

## Doc set

| Product | Code | Current version | Other versions | Platform |
|---|---|---|---|---|
| JOPAZ | `jpz` | 2.1.0 | 1.3.0 | z/OS; Windows/Eclipse for the developer tools |

Product landing page: `https://documentation.softwareag.com/jopaz-modernize-cobol`. Live version: `https://documentation.softwareag.com/product/jpz/` (JSON, `landingPage`). Release list: `https://documentation.softwareag.com/jpz/releases/versions.json`.

## URL layout (dita)

| Page | URL |
|---|---|
| Landing page | `https://documentation.softwareag.com/jpz/<version>/en/index.html` |
| TOC page (every topic, one level of nesting per section) | `https://documentation.softwareag.com/jpz/<version>/en/webhelp/jpz-webhelp/jpz-webhelp.html` |
| Topic page | `https://documentation.softwareag.com/jpz/<version>/en/webhelp/jpz-webhelp/jpz-webhelp/<slug>.html` (folder doubled) |

TOC links are relative (`jpz-webhelp/<slug>.html#`): resolve against the TOC page URL and drop the trailing `#`. A link of the form `…/index.html#page/jpz-webhelp/<slug>.html` is a JavaScript frame; cite the direct topic URL. `…/webhelp/jpz-webhelp/overview.htm` does not exist.

Slug prefixes: `co-` concept, `ta-` task, `re-` reference, `to-` section header. A slug ending `_over` is a section overview that only links onward.

## Sections

| Section | Entry page | Covers |
|---|---|---|
| Release Notes | `to-part_relnotes.html` | What changed in this version |
| "Go-Live" Recommendations | `co-go_live_recommenations_over.html` (slug misspelled on the site) | Verifying the SMF SVC installation, file systems used, backup strategy |
| Getting Started | `co-getting_started_over.html` | What JOPAZ is, requirements, z/OS installation (file system, Java, JZOS, installer script, z/OSMF workflow, SMF SVC routine `JPZSMFI`, folder structure), Windows/Eclipse developer tools, configuration, license check |
| Configuring JOPAZ | `co-configuring_jpz.html` | Compiler `COMPOPT` (`co-configuring_compiler.html`, options `re-compiler_options.html`, properties `re-compiler_properties.html`), runtime `RUNOPT` (`co-configuring_runtime.html`, properties `re-runtime_properties.html`), JZOS JVM, time zone, SMF record reporting |
| JOPAZ for Adabas | `co-jopaz_for_adabas_over.html` | Adabas Service for Java installation, installation parameters, `TESTADA` verification |
| JOPAZ for Db2 | `co-jopaz_for_db2_over.html` | Configuration files, Db2 password, static SQL preparation (`PREPROCS`, `JVMCOMP`, `GENPROF`, `CUSTOM`, `BIND`, …), trusted context, SQLJ vs JDBC, `TESTDB2`, stored procedures, `DSNTIAR`, `GET DIAGNOSTICS` |
| Compiling with JOPAZ | `co-compiling_with_jopaz_over.html` | Windows and z/OS compiles, `JPZCOMP` (`re-compile_job.html`), `COMPCONF` (`re-compconf.html`), `JPZEXEC` (`re-jpzexec.html`), `EXECCONF` (`re-EXECCONF.html`), parameters (`re-pass_param.html`: STDIN, `MAINARGS`, `ARGS`; PARM fix `co-passing_parameters.html`), `JPZINFO` |
| Remote Debugging | `co-remote_debugging.html` | Eclipse and stand-alone remote debugger |
| Optimizing DFSORT | `co-optimizing_dfsort_over.html` | Runtime settings, faster compiling |
| Optimizing the Runtime Performance | `co-optimizing_runtime.html` | Runtime performance |
| Optimizing the JVM | `co-optimizing_the_jvm_over.html` | `-X`/`-XX` options, Log4j, external calls and sort, FB/VB sequential files, VSAM KSDS, default JVM settings |
| Profiling | `co-profiling_over.html` | `PROFCONF`, profiler JARs, output, options |
| Troubleshooting and Statistics | `co-troubleshooting_over.html` | Java 8 → 17 upgrade, CPU statistics (JES and JOPAZ), `COMPAREJ`, tracing, JCL `TIME`, configuration errors, `BPXI039I`, "too many constants", before you call support (`TRSMAIN`, `TERSEPCK`) |
| Messages and Codes | `co-messages_over.html` | See below |
| Reserved COBOL Words | `re-reserved_cobol_words.html` | Words the JOPAZ compiler reserves |

## Messages and codes

| Message seen | Page |
|---|---|
| Compiler line `--S: #nnn …` (severe: no class is built) | `re-severe_errors.html` |
| Compiler line `--E:`, `--I:` or `--W: #nnn …` | `re-error_info_warn.html` (severity changeable with `jopaz.compiler.messagelevel.<nnn>`) |
| Compiler message text without a number | `re_common_error_messages.html` (underscore, not hyphen) |
| Java compiler error during a JOPAZ compile | `re_common_java_errors.html` |
| `JPZJnnx` (`jpz.jar`: initialization, modules, execution) | `re-jpzj_messages.html` |
| `JPZCnnx` (native runtime library `libjpz*.so`) | `re-jpzc_messages.html` |
| `JPZSnnx` (sort, `jpz-sort.jar`) | `re-jpzs_messages.html` |
| `JPZInnx` (I/O, `jpz-io.jar`) | `re-jpzi_messages.html` |
| `MLC*` (LICUTIL license validation) | Hand off to `natural-docs-search`: Mainframe Product Licensing in Natural for z/OS (`natmf/<version>/…/license/license.htm`) |
| `AJZ*` (Adabas Service for Java runtime) | Hand off to `adabas-docs-search`: the `ajz` doc set's Messages and Codes |

Compiler error numbers overlap between the two number pages: the severity letter picks the page, not the number. The last letter of a runtime message id is its severity: `I` informational, `E` error.
