# CBPF documentation experiment

Experiment 2026-018 investigates a single navigable documentation tree connecting Python API, SolidCraft commands, executable specifications, native CAD output and actual verification evidence.

## Scope

The first reference slice is Box, Cylinder and Boolean Cut. Reuse the pinned CBPF library and the existing BDD experiment; do not introduce a new CAD implementation or documentation framework.

See [research](docs/research.md) for the comparison with BOSL2, OpenSCAD DocsGen, NopSCADlib, pyBOSL2 and our previous engineering documentation experiment. See [architecture](docs/architecture.md) for ownership, navigation, build flow and acceptance criteria.

## Build

The initial candidate is Sphinx with MyST, autodoc and Sphinx-Test-Reports. A single CI workflow obtains the pinned BDD sources, runs the two actual integration suites, captures tagged representative outputs and builds the documentation. It uploads the site and raw evidence for review. A successful MAIN run also deploys the verified HTML to [GitHub Pages](https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/) using the official Pages actions. Pull requests build and verify without deploying.

Stable Gherkin specification/case tags link the JUnit results to API pages via Sphinx-Test-Reports. Tests are not selected per operation or by display name in the normal build.

See [experiment results](docs/results.md) for observed runs and remaining checks.

Status: initial experiment, not a production tooling selection.
