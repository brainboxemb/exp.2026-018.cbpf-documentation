# Product architecture — Intermediate Representation

```{include} ../../design/overview.md
```

## Selected class relationships

```{image} ../_generated/ir-classes.svg
:alt: Selected CBPF IR class and containment relationships
```

The arrows labelled with field names show references or containment; hollow arrows show inheritance. This is a selected view, not an exhaustive UML class diagram.

## Design elements

### Source compilation

```{arch} Source compilation
:id: ARCH_COMPILER
:links: IR_MODEL

The compiler loads trusted Python source, collects registered roots or selects the explicit model, and calls the frontend objects' to_ir() methods. ModelIR performs owner and parameter validation. Source compilation does not need a configured CAD runtime.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/compilation/compiler.py)
```

### ModelIR

```{irtype} ModelIR
:id: IR_MODEL
:links: IR_SHAPE, IR_SKETCH, IR_COMPONENT

The frozen model root owns an ordered tuple of model objects. Other fields carry parameters, configuration, drawings, parameter edits and exploded views. Owner-local references are represented by ordered indices in to_dict(); this is inspection data, not a native request or a guaranteed persistence format.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/model.py)
```

### ShapeIR

```{irtype} ShapeIR
:id: IR_SHAPE
:links: IR_BOX, IR_CYLINDER, IR_BOOLEAN, IR_EXTRUDE

The frozen shape definition contains exactly one primitive or composite geometry, local XYZ position, anchor and optional naming, feature and presentation metadata. ShapeIR contains geometry; it is not a base class of every geometry type. A frontend Shape owns a ShapeIR instance.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/shape.py)
```

### BoxIR

```{irtype} BoxIR
:id: IR_BOX

A frozen PrimitiveGeometryIR with positive length, width and height in millimetres. Literal dimensions and scalar expressions are accepted. It describes a box centered on the local origin; placement belongs to ShapeIR. Its analytical half-extents do not inspect native faces.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/primitives3d/box.py)
```

### CylinderIR

```{irtype} CylinderIR
:id: IR_CYLINDER

A frozen PrimitiveGeometryIR with diameter, height and authored axis. It validates dimensions and the axis, and provides analytical extents and orientation. Native base coordinates and body names are not part of this geometry definition.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/primitives3d/cylinder.py)
```

### BooleanIR

```{irtype} BooleanIR
:id: IR_BOOLEAN
:links: IR_SHAPE, IR_LINEAGE

A frozen operation with left and right ShapeIR operands and join, cut or intersect. The left operand is the receiver, the right is the tool. Its lineage preserves operand identities; its authored origin follows the left operand. The backend decides whether to lower it to a direct native feature or a separate combine.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/shape.py)
```

### SketchIR

```{irtype} SketchIR
:id: IR_SKETCH

A frozen sketch owner with a name, plane, ordered typed entities, patterns and placement data. Entity identity is its owner-local index in this revision. A sketch is not a subclass of a planar material expression or of ShapeIR. This documentation does not claim that public constraints or every edit history are implemented.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/sketch.py)
```

### ExtrudeIR

```{irtype} ExtrudeIR
:id: IR_EXTRUDE
:links: IR_SKETCH

A frozen extrusion intent referencing either a SketchIR or a ProfileIR. It retains distance or interval, direction, through-all flag, profile selection and taper. Through-all and support relationships require additional validation. A closed profile and the resulting solid are different objects.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/extrude.py)
```

### ComponentIR

```{irtype} ComponentIR
:id: IR_COMPONENT
:links: IR_SHAPE, IR_OCCURRENCE

A frozen local solid definition containing shape or component roots and occurrence, placement and joint actions. It has one implicit identity occurrence and may carry assembly, material and anchor metadata. Component ownership and occurrence identity are distinct from the shape geometry hierarchy.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/component.py)
```

### SolidCraft command planning

```{arch} SolidCraft command planning
:id: ARCH_PLAN
:links: IR_MODEL, IR_SHAPE, IR_BOOLEAN, CMD_SOLID_BOX, CMD_SOLID_CYLINDER

ShapeTranslator lowers supported model roots to an ordered list of PlannedCommand objects. Each step owns a typed native command and optional indices of preceding target and tool results. The pure plan has no observed native body identities. PlannedCommand.bind() resolves those dependencies before execution. For a direct cylindrical cut, the planner can create the box and apply the cylinder directly to the observed receiver, rather than first creating a separate cutter body.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/backend/solidcraft/translators/plan.py)
```

See {doc}`history` for the operation history and {doc}`system` for component and execution boundaries.

## Actual Python class declarations

The signatures below are generated from the installed pinned library, not maintained separately.

```{eval-rst}
.. autoclass:: cbpf.ir.model.ModelIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.shape.ShapeIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.primitives3d.box.BoxIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.primitives3d.cylinder.CylinderIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.shape.BooleanIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.sketch.SketchIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.extrude.ExtrudeIR
```

```{eval-rst}
.. autoclass:: cbpf.ir.component.ComponentIR
```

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

