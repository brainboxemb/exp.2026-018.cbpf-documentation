# Boolean Cut

## Python API

The subtraction operator removes material from the left-hand solid using the right-hand solid as a tool.

```{eval-rst}
.. automethod:: cbpf.frontend.bodies.shape.Shape.__sub__
```

```{spec} Boolean subtraction
:id: SPEC_CUT
:links: SPEC_BOX, SPEC_CYLINDER

Remove the tool's intersecting volume from the receiver while preserving the intended placement.
```

## Example and expected behavior

```{literalinclude} ../../_bdd/features/solidcraft_geometry.feature
:language: gherkin
:start-after: @CASE_CUT_NATIVE_CENTER
:end-before: @SPEC_
:dedent: 2
```

```{image} ../_generated/cut.png
:alt: Actual SolidCraft render of the plate with a through hole
:width: 420px
```

(cut-backend)=
## SolidCraft output

For this direct primitive cut, the observed native sequence creates the receiver with `solid.box` and applies `solid.cylinder` with operation `cut`. Other Boolean compositions may use different command sequences.

```{literalinclude} ../_generated/cut-native.json
:language: json
```

{download}`Full native session <../_generated/cut-trace.json>` · {download}`Measured body <../_generated/cut-measurement.json>` · {download}`Stubbed command sequence <../_generated/cut-stub.json>`

(cut-tests)=
## Verification

### Stubbed backend

```{literalinclude} ../../_bdd/features/solidcraft_commands.feature
:language: gherkin
:start-after: @CASE_CUT_STUB_CENTER
:end-before: @SPEC_
:dedent: 2
```

```{literalinclude} ../../_bdd/features/solidcraft_commands.feature
:language: gherkin
:start-after: @CASE_CUT_STUB_OFFSET
:end-before: @SPEC_
:dedent: 2
```

```{needtable}
:filter: type == "testcase" and "SPEC_CUT" in links and backend == "stub"
:columns: id, scenario_id, case_name, result
:sort: scenario_id
```

### Native SolidCraft

```{literalinclude} ../../_bdd/features/solidcraft_geometry.feature
:language: gherkin
:start-after: @CASE_CUT_NATIVE_OFFSET
:end-before: @SPEC_
:dedent: 2
```

```{needtable}
:filter: type == "testcase" and "SPEC_CUT" in links and backend == "native"
:columns: id, scenario_id, case_name, result
:sort: scenario_id
```
