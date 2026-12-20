# ModelIR

Internal object reference for the pinned CBPF implementation.

## Object identity

```{irtype} ModelIR
:id: IR_MODEL
:links: IR_SHAPE, IR_SKETCH, IR_COMPONENT
:python_symbol: cbpf.ir.model.ModelIR

```

## Python declaration and methods

```{eval-rst}
.. autoclass:: cbpf.ir.model.ModelIR
   :members: for_local_plan, to_dict
```

## Related objects

```{needtable}
:filter: '"IR_MODEL" in links or "IR_MODEL" in links_back'
:columns: id, title, type_name
```

## Example and verification scope

The generated box model contains one ShapeIR root; `objects` is an ordered collection even in this simplest case.

```{literalinclude} ../../_generated/box-ir.json
:language: json
```

