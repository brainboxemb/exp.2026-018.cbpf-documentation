# CylinderIR

{% set object_id = "IR_CYLINDER" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.primitives3d.cylinder.CylinderIR
    options:
      show_source: true
      show_bases: true
      members: ["half_extents","orientation_frame","to_dict"]

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The standalone cylinder has compiled IR and stubbed command verification, but no standalone native CAD scenario in this slice.

```json
--8<-- "docs/_generated/cylinder-ir.json"
```

