# BodyMoveIR

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} BodyMoveIR
:id: IR_BODY_MOVE
:links: IR_SHAPE, IR_LINEAGE
:python_symbol: cbpf.ir.shape.BodyMoveIR

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.shape.BodyMoveIR
   :members: lineage, to_dict
```

## Related objects

```{needtable}
:filter: '"IR_BODY_MOVE" in links or "IR_BODY_MOVE" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The composite move probe retains a preceding BooleanIR and a 15 mm displacement; the actual receiver history contains the transform followed by the cut.

```{literalinclude} ../../_generated/composite_move-history.json
:language: json
```

