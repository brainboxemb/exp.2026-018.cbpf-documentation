# Box

## Python API

```{eval-rst}
.. autoclass:: cbpf.Box
```

```{spec} Rectangular solid
:id: SPEC_BOX

Create a rectangular solid with the specified positive dimensions and placement.
```

## Example and expected behavior

The following example is the actual executable native scenario, included directly from the pinned BDD repository.

```{literalinclude} ../../_bdd/features/solidcraft_geometry.feature
:language: gherkin
:start-at: Scenario: Create a box
:end-before: Scenario: Create a plate with a hole
:dedent: 2
```

```{image} ../_generated/box.png
:alt: Actual SolidCraft render of the tested cube
:width: 420px
```

(box-backend)=
## SolidCraft output

Native command: `solid.box`. See [SolidCraft command catalog](https://docs.solidcraft.io/guide/mcp.html) for the external interface. The JSON below is observed in the real native session; it is not the expected test data.

```{literalinclude} ../_generated/box-native.json
:language: json
```

{download}`Full native session <../_generated/box-trace.json>` · {download}`Measured body <../_generated/box-measurement.json>` · {download}`Stubbed command sequence <../_generated/box-stub.json>`

(box-tests)=
## Verification

### Stubbed backend

```{literalinclude} ../../_bdd/features/solidcraft_commands.feature
:language: gherkin
:start-at: Scenario: Create a box
:end-before: Scenario: Create a cylinder
:dedent: 2
```

Additional cases verify placement, dimensions and invalid input. [Complete stubbed source](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/blob/08b3ba6290418220457928d33a39ac76d9d2cdfb/features/solidcraft_commands.feature).

```{test-file} Box — stubbed integration
:id: TF_BOX_STUB
:file: _generated/box-stub.xml
:links: SPEC_BOX
:auto_suites:
:auto_cases:
```

### Native SolidCraft

```{test-file} Box — native integration
:id: TF_BOX_NATIVE
:file: _generated/box-native.xml
:links: SPEC_BOX
:auto_suites:
:auto_cases:
```
