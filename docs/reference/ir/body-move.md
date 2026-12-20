# BodyMoveIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} BodyMoveIR
:id: IR_BODY_MOVE
:links: IR_SHAPE, IR_LINEAGE

An ordered relative translation containing its source ShapeIR and XYZ offset. Symbolic moves and nonzero composite moves retain this node. A literal primitive move can instead update the placement on the ShapeIR without retaining a separate move.

**Fields and state.** `source` is the exact preceding ShapeIR; `offset` contains the relative XYZ displacement. The source is not replaced by an evaluated coordinate.

**Invariants.** The offset must have three coordinates and the source must be a supported shape. In the pinned implementation literal primitive moves usually update initial placement, while symbolic and nonzero composite moves retain BodyMoveIR.

**Ownership and boundary.** This node retains an authored receiver relationship. A separate evaluation or native placement choice must not be confused with its stored source.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/shape.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.shape.BodyMoveIR
   :members: lineage, to_dict
```

## Related objects

```{needtable}
:filter: "IR_BODY_MOVE" in links or "IR_BODY_MOVE" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The composite move probe retains a preceding BooleanIR and a 15 mm displacement; the actual receiver history contains the transform followed by the cut.

```{literalinclude} ../../_generated/composite_move-history.json
:language: json
```

