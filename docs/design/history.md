# Operation history and identity

```{include} ../../design/history.md
```

## Compiled examples

### Primitive move

```{literalinclude} ../../examples/primitive_move.py
:language: python
```

```{literalinclude} ../_generated/primitive_move-history.json
:language: json
```

### Composite move

```{literalinclude} ../../examples/composite_move.py
:language: python
```

```{literalinclude} ../_generated/composite_move-history.json
:language: json
```

## History contracts

### Lineage

```{irtype} Lineage
:id: IR_LINEAGE
:links: IR_SHAPE

The receiver, tools, source keys, relation and continuity describe an exact authored application. receiver_history walks the receiver chain newest first and stops at a continuity boundary. material_dependencies returns the immediate receiver and tools even at a boundary.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/operations/history.py)
```

### BodyMoveIR

```{irtype} BodyMoveIR
:id: IR_BODY_MOVE
:links: IR_SHAPE, IR_LINEAGE

An ordered relative translation containing its source ShapeIR and XYZ offset. Symbolic moves and nonzero composite moves retain this node. A literal primitive move can instead update the placement on the ShapeIR without retaining a separate move.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/shape.py)
```

### ProfileMoveIR

```{irtype} ProfileMoveIR
:id: IR_PROFILE_MOVE

A planar expression that retains its source ProfileIR and local XY offset. The class exists in the pinned implementation. Its existence alone does not establish that every public sketch edit retains an independent operation.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/operations/profile.py)
```

