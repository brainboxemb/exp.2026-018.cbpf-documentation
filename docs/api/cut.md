# Boolean Cut

## Python API

The subtraction operator removes material from the left-hand solid using the right-hand solid as a tool.

```{eval-rst}
.. automethod:: cbpf.frontend.bodies.shape.Shape.__sub__
```

```{spec} Boolean subtraction
:id: SPEC_CUT
:links: SPEC_BOX, SPEC_CYLINDER, CMD_SOLID_BOX, CMD_SOLID_CYLINDER, IR_BOOLEAN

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
## CBPF output to SolidCraft

For this direct primitive cut, the observed native sequence creates the receiver with `solid.box` and applies `solid.cylinder` with operation `cut`. Other Boolean compositions may use different command sequences. Only requests sent during CBPF model execution are shown here.

```{literalinclude} ../_generated/cut-native.json
:language: json
```

{download}`Session trace through verification <../_generated/cut-trace.json>` · {download}`Execution boundaries <../_generated/cut-phases.json>` · {download}`Stubbed command sequence <../_generated/cut-stub.json>`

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
:columns: id, scenario_id, case, result
:sort: scenario_id
```

### Native SolidCraft

#### Verification commands

These requests are sent by the testsuite after CBPF has finished building the model. The screenshot is a separate publication action.

```{literalinclude} ../_generated/cut-verification.json
:language: json
```

#### Verification results

{download}`Measured body <../_generated/cut-measurement.json>`. The executed scenario results are listed below.


```{literalinclude} ../../_bdd/features/solidcraft_geometry.feature
:language: gherkin
:start-after: @CASE_CUT_NATIVE_OFFSET
:end-before: @SPEC_
:dedent: 2
```

```{needtable}
:filter: type == "testcase" and "SPEC_CUT" in links and backend == "native"
:columns: id, scenario_id, case, result
:sort: scenario_id
```
