# Lineage

Internal object reference for the pinned CBPF implementation.

## Contract

```{irtype} Lineage
:id: IR_LINEAGE
:links: IR_SHAPE

The receiver, tools, source keys, relation and continuity describe an exact authored application. receiver_history walks the receiver chain newest first and stops at a continuity boundary. material_dependencies returns the immediate receiver and tools even at a boundary.

**Fields and state.** `receiver` identifies the exact predecessor, `tools` lists material dependencies, `source_keys` carries application selectors, and `relation` and `continuity` identify the relationship and history boundary.

**Invariants.** The operation creates the relationship; lineage is not a native feature number. The receiver history walker detects cycles and stops at a continuity boundary. Operand identity is distinct from equality of dimensions.

**Ownership and boundary.** A helper value returned by an operation's lineage contract, not another geometry node. The traversal functions operate on ShapeIR snapshots.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/operations/history.py)
```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.operations.history.Lineage
```

## Related objects

```{needtable}
:filter: "IR_LINEAGE" in links or "IR_LINEAGE" in links_back
:columns: id, title, type_name
```

## Example and verification scope

The compiled history probe publishes actual lineage observations for a transform and a cut, including receiver and tool geometry types.

```{literalinclude} ../../_generated/composite_move-history.json
:language: json
```

