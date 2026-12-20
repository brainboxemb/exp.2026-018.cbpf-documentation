# Documentation architecture

This page describes the documentation build. For the CAD library itself, see {doc}`design/ir`.

## Objective

A reader starts at a public API operation and can navigate directly to its SolidCraft mapping, executable requirements, generated CAD output and actual test results. The same content is discoverable by command or verification status.

## Ownership and sources

| Content | Canonical source | Documentation mechanism |
| --- | --- | --- |
| API signature and behavior | CBPF Python source and docstrings | Sphinx autodoc + Napoleon |
| Expected behavior | Experiment 017 Gherkin | MyST/Sphinx literalinclude, original source retained |
| Native command contract | SolidCraft external documentation, pinned engine | Link to external docs; versioned observed command trace |
| Observed command sequence | Stubbed callback / real native session | Execution-phase trace boundaries and small pytest-bdd capture hook |
| CAD image and measurements | Same native scenario session | Existing SolidCraft screenshot and measure APIs |
| Test result | Actual JUnit XML | Sphinx-Test-Reports |
| Navigation and relationship | A short API operation page | Sphinx toctree, cross-references, Needs links |

The maintained pages add narrative and links, not copies of signatures, feature bodies, commands or result counts.

## Logical tree

```text
API reference
  3D primitives
    Box
    Cylinder
  Boolean operations
    Cut
Backend command index   -> API operation / observed command sequence
Verification index      -> API operation / imported test evidence
Architecture and research
```

## Build flow

```text
Pinned CBPF source             Pinned BDD feature files
       |                                |
       +------- pytest-bdd ------------+
                    |
          +---------+----------+
          |                    |
    Stubbed connector     SolidCraft runtime
    observed commands     commands, CAD render, measurements
          |                    |
          +----- JUnit --------+
                    |
            Sphinx + MyST
   autodoc + literalinclude + Test-Reports
                    |
              HTML site + raw evidence
```

This experiment uses the existing BDD scenarios, selected with two standard pytest backend markers. There is no custom parser, site generator or test runner. The capture hook records a representative scenario for each operation; the remaining cases still contribute actual JUnit evidence. For Cylinder, no native standalone test exists in the pinned source, so no standalone native render or pass is claimed.

## Stable traceability

A scenario owns a `@SPEC_...` tag and a `@CASE_...` tag. The BDD adapter exports both as standard JUnit testcase properties. Sphinx-Test-Reports maps the `verifies` property directly to Sphinx-Needs links and imports the scenario ID and backend as fields. The two report files are imported once on the verification page; each API page displays a filtered table. An outline can retain several distinct execution results under one scenario ID.

The optional `@example` tag selects the representative executed model for output capture. Capture filenames derive from the owning specification, not a scenario title. Source excerpts use the stable case tag rather than the human-readable scenario name. Adding an ordinary scenario for an existing API requires no documentation or CI changes. A small pytest acceptance test compares the actual JUnit cases with the generated Needs graph and checks reverse links and rendered API table links; the expected count comes from the executed report, not a fixed number. Adding an API still requires its public reference page and navigation entry. One representative example per operation and backend is supported in this slice.

[Native property mapping documentation](https://sphinx-test-reports.readthedocs.io/en/latest/configuration.html#tr-property-link-types) describes the extension feature used here.

## Native output versus verification

The BDD native observation marks the trace immediately before and after Forge.execute(), before Forge.measure(). The documentation capture separates that interval from later test requests, preserving all native tools (including CBPF's own inspection requests). Negotiation and setup are retained only in the session trace. Screenshot capture is a subsequent publication action and is not included in the verification trace. The API page shows the CBPF output separately from verification requests, observed body measurements and JUnit results.

This separation must not depend on filtering command names: a CBPF fillet or chamfer may require its own topology queries.

## Two presentation views

Both sites consume the same single test execution, evidence directory and pinned library. Sphinx is the existing standard reference and builds the Needs export. MkDocs Material independently renders the API using mkdocstrings and uses a shared Jinja presentation partial and the standard macros/snippets plugins to present the same evidence and Needs relationships. Neither the CAD engine nor the test suite runs a second time for MkDocs.

The Pages root is a small static landing page. The two sites live below `/sphinx/` and `/mkdocs/`; separate build directories prevent either from replacing the other. The Event Timing reference uses MkDocs Material, native MyST/Sphinx-Needs, tool.eng-docs graph normalization and a project-local workspace. The Material workspace reuses the Event Timing tree renderer, workspace/object page renderers, JavaScript and CSS from a pinned sparse checkout. A small presentation adapter reads the existing Needs objects and edges, supplies CBPF source and evidence links, and replaces only project-specific navigation. It does not create an independent engineering graph. Native command objects live in the Sphinx-Needs source, linked from API specifications; tests validate the declared command edges against executed examples. No production extraction or changes to Event Timing are made.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| AC01 | The strict documentation build generates a navigable HTML site for Box, Cylinder and Cut from the pinned inputs. |
| AC02 | API signatures are obtained from Python source; no signature is retyped in Markdown. |
| AC03 | Displayed Gherkin is included from the executable source; no copied feature text. |
| AC04 | Observed commands are captured during actual integration tests; native images and measurements come from those native sessions. |
| AC05 | Actual JUnit results are imported and linked to the relevant operation. Missing native coverage is explicit. |
| AC06 | The run records CBPF, BDD and runtime revisions and uploads both the site and raw evidence. |
| AC07 | A deliberate failure and missing evidence cannot be displayed as a passing verification. Check with an isolated failing JUnit report and a missing-report strict build. |
| AC08 | Compare authoring effort and scaling for new operations, including stable scenario IDs and automated reverse indices. |

No production adoption is implied by implementing the reference slice. Review the rendered site and test the remaining acceptance criteria before selecting a tool.
