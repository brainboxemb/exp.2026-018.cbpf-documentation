# System and package architecture

--8<-- "design/system.md"

## Selected runtime call paths

![Selected CBPF application and package call paths](../evidence/packages.svg)

This diagram shows the selected load and execute paths, not every Python import dependency.

## Architecture elements

{% set needs = graph.versions[graph.current_version].needs %}
{% for id in ["ARCH_FRONTEND","ARCH_EXECUTION","IR_OCCURRENCE"] %}
### {{ needs[id].title }}

{{ needs[id].content }}

[Compare related objects](../workspace.md?object={{ id }})

{% endfor %}
