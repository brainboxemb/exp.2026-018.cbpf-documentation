# CylinderIR

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} CylinderIR
:id: IR_CYLINDER
:python_symbol: cbpf.ir.primitives3d.cylinder.CylinderIR

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.primitives3d.cylinder.CylinderIR
   :members: half_extents, orientation_frame, to_dict
```

## Related objects

```{needtable}
:filter: '"IR_CYLINDER" in links or "IR_CYLINDER" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The standalone cylinder has compiled IR and stubbed command verification, but no standalone native CAD scenario in this slice.

```{literalinclude} ../../_generated/cylinder-ir.json
:language: json
```

