# Reference projects and candidate tooling

## CAD documentation references

| Reference | Observed approach | What to reuse |
| --- | --- | --- |
| [BOSL2 wiki](https://github.com/BelfrySCAD/BOSL2/wiki) and [openscad_docsgen](https://github.com/BelfrySCAD/openscad_docsgen) | Structured source comments generate Markdown documentation, indices and rendered examples. | Functionality-oriented API navigation, concise signatures and visual examples generated from source. |
| [NopSCADlib usage](https://github.com/nophead/NopSCADlib/blob/master/docs/usage.md) and [scripts](https://github.com/nophead/NopSCADlib/blob/master/scripts/readme.md) | Library tests build the catalog; project scripts produce rendered views, part files, BOMs and instructions. | Real executed CAD output, not illustrations disconnected from the model. |
| [pyBOSL2](https://github.com/pinkfish/pybosl2) | Sphinx autodoc/napoleon reads Python docstrings; rendered STL examples use generated caches. | Standard Python documentation and generated CAD assets. |
| [lib.scad.forge](https://github.com/brainboxemb/lib.scad.forge) and [docker.scad-toolchain](https://github.com/brainboxemb/docker.scad-toolchain) | Our earlier SCAD library uses openscad_docsgen beside the owning source; API docs and verification outputs have separate generated locations. | Keep authoring next to source and distinguish generated outputs from maintained documents. |
| [Experiment 007](https://github.com/brainboxemb/exp.2026-007.requirements-traceability) | The completed authoring follow-up selected native MyST/Sphinx-Needs for graph-exposed engineering objects. | Reuse this experience rather than design another traceability system. |
| [Experiment 017](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd) | Executable Gherkin verifies actual emitted native commands and native geometry separately. | Include the same feature source and import its real test reports. |

The two most relevant OpenSCAD generators/frameworks are openscad_docsgen and NopSCADlib. pyBOSL2 is also directly relevant for Python. These are complementary references, not dependencies of the new CBPF documentation.

## Candidate comparison

| Tool | API from source | Gherkin and CAD output | Test traceability | Assessment |
| --- | --- | --- | --- | --- |
| [Sphinx + MyST](https://myst-parser.readthedocs.io/en/latest/syntax/code_and_apis.html) | autodoc, Napoleon | literalinclude and image directives | [Sphinx-Needs](https://sphinx-needs.readthedocs.io/en/stable/) + [Sphinx-Test-Reports](https://sphinx-test-reports.readthedocs.io/en/latest/) import JUnit and link evidence | First practical candidate, informed by Experiment 007. |
| [MkDocs + mkdocstrings](https://mkdocstrings.github.io/python/) | Python docstrings and signatures | Markdown includes and images with suitable extensions | Requires a separately evaluated reporting/traceability integration | Strong API portal alternative; compare if Sphinx authoring is too cumbersome. |
| Hugo | No built-in Python API extraction | Static site content and assets | Additional integration necessary | Useful for publication sites, less attractive as the first source-driven API experiment. |
| OpenSCAD DocsGen | OpenSCAD comments | OpenSCAD rendering | Not a Python API and JUnit solution | Reference for layout, not the implementation. |

Do not choose a production tool from this comparison alone. Measure the actual authoring burden and verify the site with real output, including failed/missing evidence behavior.
