# Cylinder

## Python API

```{eval-rst}
.. autoclass:: cbpf.Cylinder
```

```{spec} Cylindrical solid
:id: SPEC_CYLINDER

Create a cylindrical solid with the specified diameter, height and placement.
```

## Example and expected behavior

```{literalinclude} ../../_bdd/features/solidcraft_commands.feature
:language: gherkin
:start-at: Scenario: Create a cylinder
:end-before: Scenario: Create a plate with a hole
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

```{test-file} Cylinder — stubbed integration
:id: TF_CYLINDER_STUB
:file: _generated/cylinder-stub.xml
:links: SPEC_CYLINDER
:auto_suites:
:auto_cases:
```

### Native SolidCraft

**Not covered in this reference slice.** The pinned BDD suite does not contain a standalone native cylinder scenario. No standalone image, measurement or native test pass is claimed. Cylinder-as-cut-tool geometry is covered under {doc}`cut`.
