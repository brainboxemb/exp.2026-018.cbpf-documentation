# Product architecture — Intermediate Representation

--8<-- "design/overview.md"

## Selected class relationships

![Selected CBPF IR class and containment relationships](../evidence/ir-classes.svg)

The arrows labelled with field names show references or containment; hollow arrows show inheritance. This is a selected view, not an exhaustive UML class diagram.

## Design elements

{% set needs = graph.versions[graph.current_version].needs %}
{% for id in ["ARCH_COMPILER","ARCH_PLAN"] %}
{% set item = needs[id] %}
### {{ item.title }}

{{ item.content }}

[Compare architecture and related objects](../workspace.md?object={{ id }})

{% endfor %}

See [Operation history](history.md) and [System and package architecture](system.md).

## Object reference

Read the [individual IR object reference pages](../reference/index.md) for type contracts, fields, actual Python declarations, methods and relationships.

## Backend planning declaration

::: cbpf.backend.solidcraft.translators.plan.PlannedCommand

## Executable examples: from source to IR to plan

### Box

Compiled intent:

```json
--8<-- "docs/_generated/box-ir.json"
```

Unbound command plan (typed fields and dependency indices, not protocol JSON):

```json
--8<-- "docs/_generated/box-plan.json"
```

[Compare executed requests and test evidence](../api/box.md).

### Cylinder

Compiled intent:

```json
--8<-- "docs/_generated/cylinder-ir.json"
```

Unbound command plan (typed fields and dependency indices, not protocol JSON):

```json
--8<-- "docs/_generated/cylinder-plan.json"
```

[Compare executed requests and test evidence](../api/cylinder.md).

### Boolean cut

Compiled intent:

```json
--8<-- "docs/_generated/cut-ir.json"
```

Unbound command plan (typed fields and dependency indices, not protocol JSON):

```json
--8<-- "docs/_generated/cut-plan.json"
```

[Compare executed requests and test evidence](../api/cut.md).

