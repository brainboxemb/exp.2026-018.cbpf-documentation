# ProfileMoveIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} ProfileMoveIR
:id: IR_PROFILE_MOVE

A planar expression that retains its source ProfileIR and local XY offset. The class exists in the pinned implementation. Its existence alone does not establish that every public sketch edit retains an independent operation.

**Fields and state.** `source` references the original ProfileIR; `offset` contains the relative local XY displacement.

**Invariants.** The displacement must be a valid finite two-dimensional position under the profile contract. The inspection representation keeps both source and displacement.

**Ownership and boundary.** This is a planar expression, not a sketch owner or a solid body move. The existence of this type does not establish that every public sketch edit preserves such a node.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/operations/profile.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.operations.profile.ProfileMoveIR
   :members: to_dict
```

## Related objects

```{needtable}
:filter: "IR_PROFILE_MOVE" in links or "IR_PROFILE_MOVE" in links_back
:columns: id, title, type_name
```

## Example and verification scope

No standalone profile-move probe is currently published.

