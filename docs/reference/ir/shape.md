# ShapeIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} ShapeIR
:id: IR_SHAPE
:links: IR_BOX, IR_CYLINDER, IR_BOOLEAN, IR_EXTRUDE

The frozen shape definition contains exactly one primitive or composite geometry, local XYZ position, anchor and optional naming, feature and presentation metadata. ShapeIR contains geometry; it is not a base class of every geometry type. A frontend Shape owns a ShapeIR instance.

**Fields and state.** `geometry` contains the typed geometry or operation. `position` and `anchor` describe authored placement; naming, feature and presentation fields belong to this shape snapshot.

**Invariants.** Only supported typed geometry is accepted. Placement is normalized; feature names and initial suppression have eligibility rules. Transformations return immutable shape definitions rather than mutating the source.

**Ownership and boundary.** ShapeIR is a wrapper that **contains** geometry. BoxIR and BooleanIR are alternatives for its geometry field, not subclasses of ShapeIR. A frontend Shape owns this snapshot.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/shape.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.shape.ShapeIR
   :members: translated, rotated, positioned, origin_coordinates, to_dict
```

## Related objects

```{needtable}
:filter: "IR_SHAPE" in links or "IR_SHAPE" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The literal primitive move probe demonstrates the current placement behavior: the final ShapeIR has an updated position and no separate move node.

```{literalinclude} ../../_generated/primitive_move-history.json
:language: json
```

