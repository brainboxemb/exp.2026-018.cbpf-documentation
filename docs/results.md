# Experiment results

## First source-driven build

[CI run 50659314809](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50659314809), commit 4c6fab5.

| Suite | Passed |
| --- | ---: |
| Box, stub | 6/6 |
| Cylinder, stub | 1/1 |
| Cut, stub | 2/2 |
| Box, native | 2/2 |
| Cut, native | 2/2 |

The actual BDD tests passed and the capture hook produced the raw evidence artifact (17 files). Sphinx rendered the site but the strict build failed on one deprecation warning: the test-report extension must be loaded as `sphinx_test_reports` in version 4.1.0. No successful site artifact was published from that run.

The next revision corrects the extension name, includes constructor docstrings, and uses standard Sphinx download links for the raw evidence. [CI run 50659482711](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50659482711), commit 03217a2, passed all 13 scenarios and the strict Sphinx build. It produced both the documentation site and raw evidence artifacts.

The downloaded site was inspected: all local file links resolve, the generated PNGs are 800 × 600 pixels, five JUnit reports contain 13/13 passing scenarios, and the exported Needs graph contains 26 objects including all five report-to-spec links. However, the rendered API signatures were printed as raw reStructuredText in the MyST pages rather than registered Python-domain objects. A green documentation build alone did not catch this. Commit c99dcb6 wraps the autodoc directives in standard MyST `eval-rst` blocks and checks for the actual Python-domain anchors and expected report coverage in CI. [CI run 50659769208](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50659769208) passed the strict build and these checks. The downloaded HTML archive was independently inspected: Box and Cylinder have real Python signature and parameter elements; Cut has a real Python method signature; all five report links and all 13 passing cases are present, with no missing local file links. Browser-based visual inspection was blocked by the review environment; HTML structure and generated assets were checked instead.

## Pages publication

The verified HTML is published from MAIN only, after the documentation tests and evidence challenges succeed. The standard GitHub Pages deployment is a separate job; [CI run 50660685946](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50660685946) completed both the documentation and deployment jobs successfully. Direct browser reachability was not independently confirmed.

## Execution and inspection separation

The previous native output contained both CBPF modeling requests and test inspection requests. The BDD observation now records the execution interval before geometry measurement, and the documentation captures execution and verification separately. Box and Cut acceptance tests check the exact modeling sequence and the actual later inspection requests. A separate unit test ensures topology queries inside CBPF execution are retained. [CI run 50662446699](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50662446699) passed both test suites, all three documentation checks, evidence challenges and Pages deployment.

## Side-by-side documentation experiment

The next revision builds Sphinx and MkDocs Material separately from the same evidence and publishes a static landing page. MkDocs uses mkdocstrings for API signatures and standard macros/snippets for the shared graph and evidence. [Run 50663384804](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50663384804) built both sites and passed both portal checks. Its deployment was green, but review of the workflow found the Pages upload still targeted the Sphinx-only build directory; the combined artifact was only uploaded for download. The next revision corrects the actual Pages artifact path and adds a deployment smoke check.

## Traceability workspace reuse

The Event Timing workspace presentation is reused from commit 0e53a7155a2e2e3b9dcac4822abf070daf72748e. The CBPF adapter uses the same Needs export and captures, and introduces two explicit native command objects. The normal Sphinx site remains independent of the Material workspace. [CI run 50664440192](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50664440192) passed all integration and documentation checks and the public deployment smoke test. The delivered site contains 22 objects and 47 directed links; the browser assets exactly match the upstream pinned revision. The downloaded artifact was also inspected independently. Local Chrome could start, but the environment blocked localhost navigation. [CI run 50664792731](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50664792731) passed the Playwright browser checks and public deployment. The verified interactions include deep links, comparison, swapping panes, filtering the object tree, selecting another API, comparing a real test case and opening its object details. The screenshot was retained as the workspace-browser-review artifact and inspected. The workspace now displays executed Gherkin source excerpts and captured command JSON directly in the panes. A subsequent small correction removes an extra slash from the GitHub scenario-source URL and adds a URL-path assertion.

## Product architecture and IR reference

The new design section separates the library architecture from documentation infrastructure. It describes the pinned implementation, adds navigable architecture and IR objects with links from the public API, renders a selected class relationship diagram and generates actual ModelIR.to_dict() and pure command plan examples from the already-tested model sources. Both sites consume the same architecture source and generated evidence. No CBPF implementation change or future IR design decision is made. [Run 50665772603](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50665772603) passed both documentation builds, IR checks, browser checks and deployment.

## Architecture structure and history probes

The product architecture now has separate system/package, IR, operation history and successor candidate pages. The two backend-free probes distinguish folded primitive placement from retained composite move history and check the actual compiler/lineage output. The successor text records a candidate separation of authored operations, neutral evaluation and native translation without approving a new object hierarchy. Six additional architecture objects extend the existing graph. [Run 50666275537](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50666275537) passed documentation and deployment.

## Individual IR object reference

The twelve existing IR type Needs are moved to individual pages, keeping stable IDs and links. Each page adds an explicit contract (state, invariants, ownership), source-generated class/method documentation, related objects and available compiled examples. The architecture becomes a description of cooperation between types. The Material portal presents a grouped internal Object Reference alongside the public API, and the traceability pages remain a separate derived view. Both renderers use the same authored contract and captured evidence. No new CBPF type or runtime behavior is introduced. [Run 50666890414](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50666890414) failed strict Sphinx on incorrectly quoted needtable filters; no deployment took place.

## Source-owned object documentation

The object reference now uses installed Python class and method docstrings directly. Twelve Markdown pages retain symbol selection, relationship metadata and example references only. The duplicated class contract prose and hardcoded GitHub blob links are removed. Sphinx viewcode and mkdocstrings source display provide access to the actual installed implementation. The workspace obtains the same class docstring with Python inspection and links to the source-bearing reference page. The malformed filter options are quoted correctly.

This experiment still uses the original pinned CBPF revision. Its docstrings vary in completeness; missing fields or invariants must be documented in the owning Python class in the future library rather than recreated in reference Markdown. No changes were made to CBPF production code. Run 50667384137 built both sites, but the portal check expected a CSS class that the pinned mkdocstrings template does not emit. The native source disclosure uses the summary text 'Source code in'; the check now follows that template.

## Standalone documentation demo

DemoBoxIR in demo_ir.py is a deliberately small, backend-free class with typed attributes, invariants, method contracts and executable docstring examples. Both renderers read this source, using their normal autodoc features. The class is listed separately in the object reference and traceability graph. Python doctest executes its example. No CBPF production type or successor design has changed. [Run 50669213728](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50669213728) passed the dummy doctest and both builds, but failed the existing Lineage source-display check. The mkdocstrings class template shows constructor source instead of class source when merge_init_into_class is enabled; a dataclass without a handwritten constructor can therefore omit the source disclosure. Disable constructor merging, allow standard public-member discovery for the dummy, and exercise the rendered reference and source disclosure in the existing browser test. No test requirement has been removed. The corrected build still needs verification.

## Next experiments

- Perform a browser-based visual review of the generated site.
- [CI run 50659974102](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50659974102) passed the deliberate failure and missing-report challenges. The successful site and original reports were preserved.
- Stable Gherkin identities are implemented in Experiment 017 and passed its [CI run 50660596225](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50660596225). Experiment 018 now imports two JUnit reports instead of five, maps properties through native Sphinx-Test-Reports configuration and uses filtered operation tables. The first tagged build ([run 50661202627](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50661202627)) passed all 13 scenarios but stopped on the deprecated Sphinx-Needs configuration option. The following revision uses typed needs_fields and checks the imported cases and reverse links against actual JUnit testcase metadata, instead of hardcoded scenario counts. [CI run 50661424400](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50661424400) passed the strict build and evidence checks.
- Review both views and compare authoring effort. Exercise workspace navigation, selection and comparison in a real browser. Native command contract extraction from the pinned runtime remains separate.
