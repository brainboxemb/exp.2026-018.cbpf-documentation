# Lineage

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} Lineage
:id: IR_LINEAGE
:links: IR_SHAPE
:python_symbol: cbpf.ir.operations.history.Lineage

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.operations.history.Lineage
```

## Related objects

```{needtable}
:filter: '"IR_LINEAGE" in links or "IR_LINEAGE" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The compiled history probe publishes actual lineage observations for a transform and a cut, including receiver and tool geometry types.

```{literalinclude} ../../_generated/composite_move-history.json
:language: json
```

