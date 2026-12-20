# ExtrudeIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} ExtrudeIR
:id: IR_EXTRUDE
:links: IR_SKETCH

A frozen extrusion intent referencing either a SketchIR or a ProfileIR. It retains distance or interval, direction, through-all flag, profile selection and taper. Through-all and support relationships require additional validation. A closed profile and the resulting solid are different objects.

**Fields and state.** `source` is a SketchIR or ProfileIR. Distance, direction, through-all mode, optional profile selection and taper describe the authored extrusion.

**Invariants.** The source must be planar; an open sketch chain is not a closed extrusion profile. Profile selection requires an explicit sketch and distance/direction/taper combinations have further validation.

**Ownership and boundary.** ExtrudeIR describes solid-producing geometry referencing a planar source; it does not inherit from the source or own native sketch IDs. Translation chooses native feature commands.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/extrude.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.extrude.ExtrudeIR
   :members: bounds, authored_interval, profile_side_extent, to_dict
```

## Related objects

```{needtable}
:filter: "IR_EXTRUDE" in links or "IR_EXTRUDE" in links_back
:columns: id, title, type_name
```

## Example and verification scope

No standalone extrusion example is compiled by the current documentation reference slice.

