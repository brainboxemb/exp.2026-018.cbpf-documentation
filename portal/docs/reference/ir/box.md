# BoxIR

{% set object_id = "IR_BOX" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.primitives3d.box.BoxIR
    options:
      show_source: true
      show_bases: true
      members: ["half_extents","local_cardinal_half_extents","to_dict"]

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The compiled 10 × 10 × 10 mm box shows the actual BoxIR geometry within its ShapeIR and ModelIR.

```json
--8<-- "docs/_generated/box-ir.json"
```

