# ModelIR

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} ModelIR
:id: IR_MODEL
:links: IR_SHAPE, IR_SKETCH, IR_COMPONENT

The frozen model root owns an ordered tuple of model objects. Other fields carry parameters, configuration, drawings, parameter edits and exploded views. Owner-local references are represented by ordered indices in to_dict(); this is inspection data, not a native request or a guaranteed persistence format.

**Fields and state.** The ordered `objects` tuple defines the roots; configuration, drawings, parameter edits and exploded views attach to this owner. The derived parameter collection is resolved from the owned objects.

**Invariants.** The constructor validates owner-local relationships, parameter references and drawing targets. A drawing must reference an exact final root. The root is frozen; `for_local_plan()` deliberately omits document-level automatic pattern derivation.

**Ownership and boundary.** ModelIR is the compiler output and backend input. It does not own CAD body names, sessions or a native command sequence.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/model.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.model.ModelIR
   :members: for_local_plan, to_dict
```

## Related objects

```{needtable}
:filter: "IR_MODEL" in links or "IR_MODEL" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The generated box model contains one ShapeIR root; `objects` is an ordered collection even in this simplest case.

```{literalinclude} ../../_generated/box-ir.json
:language: json
```

