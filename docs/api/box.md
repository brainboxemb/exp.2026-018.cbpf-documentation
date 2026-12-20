# Box

## Python API

```{eval-rst}
.. autoclass:: cbpf.Box
```

```{spec} Rectangular solid
:id: SPEC_BOX
:links: CMD_SOLID_BOX, IR_BOX, IR_SHAPE

Create a rectangular solid with the specified positive dimensions and placement.
```

## Example and expected behavior

The following example is the actual executable native scenario, included directly from the pinned BDD repository.

```{literalinclude} ../../_bdd/features/solidcraft_geometry.feature
:language: gherkin
:start-after: @CASE_BOX_NATIVE_CREATE
:end-before: @SPEC_
:dedent: 2
```

```{image} ../_generated/box.png
:alt: Actual SolidCraft render of the tested cube
:width: 420px
```

(box-backend)=
## CBPF output to SolidCraft

Native command: `solid.box`. See [SolidCraft command catalog](https://docs.solidcraft.io/guide/mcp.html) for the external interface. The JSON below contains only requests sent during CBPF model execution, before test inspection.

```{literalinclude} ../_generated/box-native.json
:language: json
```

{download}`Session trace through verification <../_generated/box-trace.json>` · {download}`Execution boundaries <../_generated/box-phases.json>` · {download}`Stubbed command sequence <../_generated/box-stub.json>`

(box-tests)=
## Verification

### Stubbed backend

```{literalinclude} ../../_bdd/features/solidcraft_commands.feature
:language: gherkin
:start-after: @CASE_BOX_STUB_CREATE
:end-before: @SPEC_
:dedent: 2
```

Additional cases verify placement, dimensions and invalid input. The table below is populated from the executed cases, not a maintained list.

```{needtable}
:filter: type == "testcase" and "SPEC_BOX" in links and backend == "stub"
:columns: id, scenario_id, case, result
:sort: scenario_id
```

### Native SolidCraft

#### Verification commands

These requests are sent by the testsuite after CBPF has finished building the model. The screenshot is a separate publication action.

```{literalinclude} ../_generated/box-verification.json
:language: json
```

#### Verification results

{download}`Measured body <../_generated/box-measurement.json>`. The executed scenario results are listed below.


```{needtable}
:filter: type == "testcase" and "SPEC_BOX" in links and backend == "native"
:columns: id, scenario_id, case, result
:sort: scenario_id
```
