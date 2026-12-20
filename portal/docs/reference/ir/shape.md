# ShapeIR

{% set object_id = "IR_SHAPE" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.shape.ShapeIR
    options:
      show_source: true
      show_bases: true
      members: ["translated","rotated","positioned","origin_coordinates","to_dict"]

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The literal primitive move probe demonstrates the current placement behavior: the final ShapeIR has an updated position and no separate move node.

```json
--8<-- "docs/_generated/primitive_move-history.json"
```

