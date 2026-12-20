# Lineage

{% set object_id = "IR_LINEAGE" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: cbpf.ir.operations.history.Lineage
    options:
      show_source: true
      show_bases: true

## Related objects

{% include "ir-relations.md" %}

## Example and verification scope

The compiled history probe publishes actual lineage observations for a transform and a cut, including receiver and tool geometry types.

```json
--8<-- "docs/_generated/composite_move-history.json"
```

