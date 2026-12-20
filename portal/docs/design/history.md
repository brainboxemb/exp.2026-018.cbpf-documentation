# Operation history and identity

--8<-- "design/history.md"

## Compiled examples

### Primitive move

```python
--8<-- "examples/primitive_move.py"
```

```json
--8<-- "docs/_generated/primitive_move-history.json"
```

### Composite move

```python
--8<-- "examples/composite_move.py"
```

```json
--8<-- "docs/_generated/composite_move-history.json"
```

## History contracts

{% set needs = graph.versions[graph.current_version].needs %}
{% for id in ["IR_LINEAGE","IR_BODY_MOVE","IR_PROFILE_MOVE"] %}
### {{ needs[id].title }}

{{ needs[id].content }}

[Compare related objects](../workspace.md?object={{ id }})

{% endfor %}
