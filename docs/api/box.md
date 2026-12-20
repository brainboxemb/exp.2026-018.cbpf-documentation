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
:start-after: @CASE_BOX_NATIVE_CREATE
:end-before: @SPEC_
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
:start-after: @CASE_BOX_STUB_CREATE
:end-before: @SPEC_
:dedent: 2
```

Additional cases verify placement, dimensions and invalid input. The table below is populated from the executed cases, not a maintained list.

```{needtable}
:filter: type == "testcase" and "SPEC_BOX" in links and backend == "stub"
:columns: id, scenario_id, case_name, result
:sort: scenario_id
```

### Native SolidCraft

```{needtable}
:filter: type == "testcase" and "SPEC_BOX" in links and backend == "native"
:columns: id, scenario_id, case_name, result
:sort: scenario_id
```
