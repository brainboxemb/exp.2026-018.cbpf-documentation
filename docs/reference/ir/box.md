# BoxIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} BoxIR
:id: IR_BOX

A frozen PrimitiveGeometryIR with positive length, width and height in millimetres. Literal dimensions and scalar expressions are accepted. It describes a box centered on the local origin; placement belongs to ShapeIR. Its analytical half-extents do not inspect native faces.

**Fields and state.** `length`, `width` and `height` describe the X, Y and Z dimensions. Values may be literal dimensions or scalar expressions; the constructor normalizes and validates each.

**Invariants.** Every dimension must be finite and positive under the dimension contract. Geometry is centered on its local origin. `half_extents()` returns analytical half dimensions while retaining scalar expressions.

**Ownership and boundary.** Inherits PrimitiveGeometryIR. Placement is stored on the containing ShapeIR. The SolidCraft translator chooses the native corner or center representation; BoxIR itself does not emit a command.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/primitives3d/box.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.primitives3d.box.BoxIR
   :members: half_extents, local_cardinal_half_extents, to_dict
```

## Related objects

```{needtable}
:filter: "IR_BOX" in links or "IR_BOX" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The compiled 10 × 10 × 10 mm box shows the actual BoxIR geometry within its ShapeIR and ModelIR.

```{literalinclude} ../../_generated/box-ir.json
:language: json
```

