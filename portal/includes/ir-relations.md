{% set needs = graph.versions[graph.current_version].needs %}
{% set item = needs[object_id] %}
| Direction | Object | Type |
| --- | --- | --- |
{% for id in item.links -%}
| References | {% if needs[id].type == "irtype" %}[{{ needs[id].title }}](../../{{ needs[id].docname }}.md){% else %}[{{ needs[id].title }}](../../objects/{{ id }}.md){% endif %} | {{ needs[id].type_name }} |
{% endfor -%}
{% for id in item.links_back -%}
| Referenced by | {% if needs[id].type == "irtype" %}[{{ needs[id].title }}](../../{{ needs[id].docname }}.md){% else %}[{{ needs[id].title }}](../../objects/{{ id }}.md){% endif %} | {{ needs[id].type_name }} |
{% endfor %}
