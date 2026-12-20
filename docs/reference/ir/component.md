# ComponentIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} ComponentIR
:id: IR_COMPONENT
:links: IR_SHAPE, IR_OCCURRENCE

A frozen local solid definition containing shape or component roots and occurrence, placement and joint actions. It has one implicit identity occurrence and may carry assembly, material and anchor metadata. Component ownership and occurrence identity are distinct from the shape geometry hierarchy.

**Fields and state.** `name` identifies the authored definition; `objects` owns its local roots. The occurrence name, material, appearance, assembly flag and anchors add local metadata.

**Invariants.** The definition name must be nonempty and the object tuple must contain valid solid/component roots or supported occurrence actions. Named assemblies restrict their members to component/occurrence and related actions.

**Ownership and boundary.** A component is a local definition with an implicit identity occurrence, not a kind of solid geometry. Its placement and repeated instances are distinct concerns.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/component.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.component.ComponentIR
   :members: to_dict
```

## Related objects

```{needtable}
:filter: "IR_COMPONENT" in links or "IR_COMPONENT" in links_back
:columns: id, title, type_name
```

## Example and verification scope

No standalone component instance is compiled by the current documentation reference slice.

