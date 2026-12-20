# BooleanIR

{% set object_id = "IR_BOOLEAN" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.shape.BooleanIR
    options:
      show_source: true
      show_bases: true
      members: ["lineage","origin_coordinates","to_dict"]

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The plate-with-hole model retains the box and cylinder as two authored operands, despite the native execution using a direct cylinder cut.

```json
--8<-- "docs/_generated/cut-ir.json"
```

