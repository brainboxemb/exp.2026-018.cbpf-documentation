# ShapeIR

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} ShapeIR
:id: IR_SHAPE
:links: IR_BOX, IR_CYLINDER, IR_BOOLEAN, IR_EXTRUDE
:python_symbol: cbpf.ir.shape.ShapeIR

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.shape.ShapeIR
   :members: translated, rotated, positioned, origin_coordinates, to_dict
```

## Related objects

```{needtable}
:filter: '"IR_SHAPE" in links or "IR_SHAPE" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The literal primitive move probe demonstrates the current placement behavior: the final ShapeIR has an updated position and no separate move node.

```{literalinclude} ../../_generated/primitive_move-history.json
:language: json
```

