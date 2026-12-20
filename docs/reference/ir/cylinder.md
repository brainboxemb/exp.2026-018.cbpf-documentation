# CylinderIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} CylinderIR
:id: IR_CYLINDER

A frozen PrimitiveGeometryIR with diameter, height and authored axis. It validates dimensions and the axis, and provides analytical extents and orientation. Native base coordinates and body names are not part of this geometry definition.

**Fields and state.** `diameter` and `height` are authored dimensions; `axis` identifies a Cartesian axis or direction vector. The local geometry is centered.

**Invariants.** Dimensions must be positive, and the axis must be valid and nonzero. The analytical extents account for orientation; the inspection representation retains the authored axis rather than normalizing away its magnitude.

**Ownership and boundary.** Inherits PrimitiveGeometryIR. Native base coordinates, body identities and cut targets are translation/execution concerns.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/primitives3d/cylinder.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.primitives3d.cylinder.CylinderIR
   :members: half_extents, orientation_frame, to_dict
```

## Related objects

```{needtable}
:filter: "IR_CYLINDER" in links or "IR_CYLINDER" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The standalone cylinder has compiled IR and stubbed command verification, but no standalone native CAD scenario in this slice.

```{literalinclude} ../../_generated/cylinder-ir.json
:language: json
```

