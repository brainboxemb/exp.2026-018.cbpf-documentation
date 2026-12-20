# ModelIR

{% set object_id = "IR_MODEL" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.model.ModelIR
    options:
      show_source: true
      show_bases: true
      members: ["for_local_plan","to_dict"]

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The generated box model contains one ShapeIR root; `objects` is an ordered collection even in this simplest case.

```json
--8<-- "docs/_generated/box-ir.json"
```

