# SketchIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} SketchIR
:id: IR_SKETCH

A frozen sketch owner with a name, plane, ordered typed entities, patterns and placement data. Entity identity is its owner-local index in this revision. A sketch is not a subclass of a planar material expression or of ShapeIR. This documentation does not claim that public constraints or every edit history are implemented.

**Fields and state.** `name`, `plane`, `entities` and `patterns` define the sketch owner and its ordered geometry/operations. Offset, origin, rotation and open-chain information describe its placement and special cases.

**Invariants.** Names must be nonempty, planes must be supported, and entities must be a tuple of allowed typed sketch entities. Placement combinations are constrained; a standard-plane offset cannot be combined with every alternative datum.

**Ownership and boundary.** A sketch contains planar entities and is not a subclass of ProfileIR or ShapeIR. ExtrudeIR can reference it as a source. The existing entity identity is an index within this owner.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/sketch.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.sketch.SketchIR
   :members: standard_basis, standard_origin, to_dict
```

## Related objects

```{needtable}
:filter: "IR_SKETCH" in links or "IR_SKETCH" in links_back
:columns: id, title, type_name
```

## Example and verification scope

No standalone sketch example is compiled by this reference slice.

