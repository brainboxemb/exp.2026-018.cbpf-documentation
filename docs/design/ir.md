# Product architecture — Intermediate Representation

```{include} ../../design/overview.md
```

## Selected class relationships

```{image} ../_generated/ir-classes.svg
:alt: Selected CBPF IR class and containment relationships
```

The arrows labelled with field names show references or containment; hollow arrows show inheritance. This is a selected view, not an exhaustive UML class diagram.

## Design elements and object references

### Source compilation

```{arch} Source compilation
:id: ARCH_COMPILER
:links: IR_MODEL

The compiler loads trusted Python source, collects registered roots or selects the explicit model, and calls the frontend objects' to_ir() methods. ModelIR performs owner and parameter validation. Source compilation does not need a configured CAD runtime.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/compilation/compiler.py)
```

- {doc}`../reference/ir/model`

- {doc}`../reference/ir/shape`

- {doc}`../reference/ir/box`

- {doc}`../reference/ir/cylinder`

- {doc}`../reference/ir/boolean`

- {doc}`../reference/ir/sketch`

- {doc}`../reference/ir/extrude`

- {doc}`../reference/ir/component`

### SolidCraft command planning

```{arch} SolidCraft command planning
:id: ARCH_PLAN
:links: IR_MODEL, IR_SHAPE, IR_BOOLEAN, CMD_SOLID_BOX, CMD_SOLID_CYLINDER

ShapeTranslator lowers supported model roots to an ordered list of PlannedCommand objects. Each step owns a typed native command and optional indices of preceding target and tool results. The pure plan has no observed native body identities. PlannedCommand.bind() resolves those dependencies before execution. For a direct cylindrical cut, the planner can create the box and apply the cylinder directly to the observed receiver, rather than first creating a separate cutter body.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/backend/solidcraft/translators/plan.py)
```

See {doc}`history` for the operation history and {doc}`system` for component and execution boundaries.

## Backend planning declaration

The IR type declarations and methods live in the individual object reference pages above. The backend-specific plan declaration is shown here.

```{eval-rst}
.. autoclass:: cbpf.backend.solidcraft.translators.plan.PlannedCommand
```

## Executable examples: from source to IR to plan

### Box

Compiled intent:

```{literalinclude} ../_generated/box-ir.json
:language: json
```

Unbound command plan (typed fields and dependency indices, not protocol JSON):

```{literalinclude} ../_generated/box-plan.json
:language: json
```

Compare with the {doc}`../api/box` integration evidence.

### Cylinder

Compiled intent:

```{literalinclude} ../_generated/cylinder-ir.json
:language: json
```

Unbound command plan (typed fields and dependency indices, not protocol JSON):

```{literalinclude} ../_generated/cylinder-plan.json
:language: json
```

Compare with the {doc}`../api/cylinder` integration evidence.

### Boolean cut

Compiled intent:

```{literalinclude} ../_generated/cut-ir.json
:language: json
```

Unbound command plan (typed fields and dependency indices, not protocol JSON):

```{literalinclude} ../_generated/cut-plan.json
:language: json
```

Compare with the {doc}`../api/cut` integration evidence.

