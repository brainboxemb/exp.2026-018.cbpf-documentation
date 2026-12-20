# Object reference

The object reference is the internal counterpart to the public API reference. The Python class and method docstrings own the documentation; the reference pages contain navigation, stable relationship IDs, renderer directives and references to actual examples only. Sphinx viewcode and mkdocstrings show the installed implementation without a manually maintained GitHub source link. The architecture explains how objects cooperate, while the workspace browses relationships. This initial catalogue covers twelve existing IR types; missing class documentation must be improved in Python source, not filled with a second description in Markdown.

## Model and ownership

- [ModelIR](ir/model.md)
- [ComponentIR](ir/component.md)
- [OccurrenceIR](ir/occurrence.md)

## Solid geometry

- [ShapeIR](ir/shape.md)
- [BoxIR](ir/box.md)
- [CylinderIR](ir/cylinder.md)

## Operations and history

- [BooleanIR](ir/boolean.md)
- [BodyMoveIR](ir/body-move.md)
- [Lineage](ir/lineage.md)

## Planar geometry and extrusion

- [ProfileMoveIR](ir/profile-move.md)
- [SketchIR](ir/sketch.md)
- [ExtrudeIR](ir/extrude.md)

## Documentation demonstration

- [DemoBoxIR — source-owned documentation](ir/demo.md)
