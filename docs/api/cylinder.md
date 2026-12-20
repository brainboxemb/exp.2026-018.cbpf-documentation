# Cylinder

## Python API

```{eval-rst}
.. autoclass:: cbpf.Cylinder
```

```{spec} Cylindrical solid
:id: SPEC_CYLINDER
:links: CMD_SOLID_CYLINDER, IR_CYLINDER, IR_SHAPE

Create a cylindrical solid with the specified diameter, height and placement.
```

## Example and expected behavior

```{literalinclude} ../../_bdd/features/solidcraft_commands.feature
:language: gherkin
:start-after: @CASE_CYLINDER_STUB_CREATE
:end-before: @SPEC_
:dedent: 2
```

(cylinder-backend)=
## SolidCraft output

Native command: `solid.cylinder`. The output below was captured at the native host boundary in the stubbed scenario, not executed by the CAD engine.

```{literalinclude} ../_generated/cylinder-stub.json
:language: json
```

(cylinder-tests)=
## Verification

```{needtable}
:filter: type == "testcase" and "SPEC_CYLINDER" in links and backend == "stub"
:columns: id, scenario_id, case, result
:sort: scenario_id
```

### Native SolidCraft

**Not covered in this reference slice.** The pinned BDD suite does not contain a standalone native cylinder scenario. No standalone image, measurement or native test pass is claimed. Cylinder-as-cut-tool geometry is covered under {doc}`cut`.
