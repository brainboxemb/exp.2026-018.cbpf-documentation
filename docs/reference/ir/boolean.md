# BooleanIR

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} BooleanIR
:id: IR_BOOLEAN
:links: IR_SHAPE, IR_LINEAGE
:python_symbol: cbpf.ir.shape.BooleanIR

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.shape.BooleanIR
   :members: lineage, origin_coordinates, to_dict
```

## Related objects

```{needtable}
:filter: '"IR_BOOLEAN" in links or "IR_BOOLEAN" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The plate-with-hole model retains the box and cylinder as two authored operands, despite the native execution using a direct cylinder cut.

```{literalinclude} ../../_generated/cut-ir.json
:language: json
```

