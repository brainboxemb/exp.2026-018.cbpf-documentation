# BoxIR

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} BoxIR
:id: IR_BOX
:python_symbol: cbpf.ir.primitives3d.box.BoxIR

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.primitives3d.box.BoxIR
   :members: half_extents, local_cardinal_half_extents, to_dict
```

## Related objects

```{needtable}
:filter: '"IR_BOX" in links or "IR_BOX" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The compiled 10 × 10 × 10 mm box shows the actual BoxIR geometry within its ShapeIR and ModelIR.

```{literalinclude} ../../_generated/box-ir.json
:language: json
```

