# OccurrenceIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} OccurrenceIR
:id: IR_OCCURRENCE
:links: IR_COMPONENT

A linked occurrence references a completed component or an earlier occurrence. Its owner-local source index is serialized instead of a native occurrence ID. A fresh identity pose must reference a completed component definition.

**Fields and state.** `source` references a completed component or an earlier occurrence. `name` is an optional occurrence label; `inherit_pose` distinguishes copy-time pose inheritance from a fresh identity pose.

**Invariants.** A fresh instance must refer to a completed component definition. The source reference is resolved in its owning model/component rather than against an arbitrary native name.

**Ownership and boundary.** An occurrence refers to an existing definition. It does not duplicate its geometry or become a subtype of ShapeIR. Its serialized source index is local to the owner.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/component.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.component.OccurrenceIR
   :members: to_dict
```

## Related objects

```{needtable}
:filter: "IR_OCCURRENCE" in links or "IR_OCCURRENCE" in links_back
:columns: id, title, type_name
```

## Example and verification scope

No standalone occurrence example is compiled by the current reference slice.

