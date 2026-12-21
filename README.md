# CBPF documentation experiment

| Repository status | Details |
| --- | --- |
| Lifecycle | Experimental — documentation and navigation reference slice |
| MAIN | Both documentation renderers and source reference implemented |
| DEV | Not used in this experiment |
| Verification | [Successful run 50669659885](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions/runs/50669659885) at `10f202c` · [all runs](https://github.com/brainboxemb/exp.2026-018.cbpf-documentation/actions) |
| Documentation | [Published reference site](https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/) · [observed results](docs/results.md) |
| Release | None; no production tooling selection |

Experiment 2026-018 investigates a single navigable documentation tree connecting Python API, SolidCraft commands, executable specifications, native CAD output and actual verification evidence.

## Scope

The first reference slice is Box, Cylinder and Boolean Cut. Reuse the pinned CBPF library and the existing BDD experiment; do not introduce a new CAD implementation or documentation framework.

See [research](docs/research.md) for the comparison with BOSL2, OpenSCAD DocsGen, NopSCADlib, pyBOSL2 and our previous engineering documentation experiment. See [architecture](docs/architecture.md) for ownership, navigation, build flow and acceptance criteria.

## Build

Two presentation candidates are built side by side: standard Sphinx/MyST with autodoc and Sphinx-Test-Reports, and MkDocs Material with mkdocstrings. A single CI workflow obtains the pinned BDD sources, runs the two actual integration suites, captures tagged representative outputs and builds both documentation views from that single evidence set. It uploads the combined site and raw evidence for review. A successful MAIN run also deploys the verified HTML to [GitHub Pages](https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/) using the official Pages actions. The landing page links to [Sphinx](https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/sphinx/) and [MkDocs](https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/mkdocs/). Pull requests build and verify without deploying.

Stable Gherkin specification/case tags link the JUnit results to API pages via Sphinx-Test-Reports. Tests are not selected per operation or by display name in the normal build.

The Material workspace reuses the existing Event Timing portal UI at a pinned revision, with the verified Needs graph as its only relationship source. Product architecture starts with [the product architecture](docs/design/index.md), including actual compiled examples and class relationships. It is an as-built description, not a decision for a successor. See [experiment results](docs/results.md) for observed runs and remaining checks.


The internal [object reference](docs/reference/index.md) renders the individual IR class contracts directly from Python source; the architecture and interactive graph refer to those same objects.
