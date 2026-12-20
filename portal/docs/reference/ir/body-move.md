# BodyMoveIR

{% set object_id = "IR_BODY_MOVE" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.shape.BodyMoveIR
    options:
      show_source: true
      show_bases: true
      members: ["lineage","to_dict"]

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The composite move probe retains a preceding BooleanIR and a 15 mm displacement; the actual receiver history contains the transform followed by the cut.

```json
--8<-- "docs/_generated/composite_move-history.json"
```

