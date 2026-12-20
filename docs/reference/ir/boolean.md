# BooleanIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} BooleanIR
:id: IR_BOOLEAN
:links: IR_SHAPE, IR_LINEAGE

A frozen operation with left and right ShapeIR operands and join, cut or intersect. The left operand is the receiver, the right is the tool. Its lineage preserves operand identities; its authored origin follows the left operand. The backend decides whether to lower it to a direct native feature or a separate combine.

**Fields and state.** `left` is the material receiver; `right` is the tool. `operation` selects join, cut or intersect. Both operands are exact ShapeIR references.

**Invariants.** Both operands must be valid ShapeIR objects. Through-all extrusion tools have additional constraints: the tool must be a subtraction from its exact support. The authored origin follows the left operand.

**Ownership and boundary.** A BooleanIR is geometry held by a ShapeIR. Its lineage supplies the receiver and tool identities; the backend may lower a direct primitive cut to one applied native command rather than create a separate tool body.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/shape.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.shape.BooleanIR
   :members: lineage, origin_coordinates, to_dict
```

## Related objects

```{needtable}
:filter: "IR_BOOLEAN" in links or "IR_BOOLEAN" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The plate-with-hole model retains the box and cylinder as two authored operands, despite the native execution using a direct cylinder cut.

```{literalinclude} ../../_generated/cut-ir.json
:language: json
```

