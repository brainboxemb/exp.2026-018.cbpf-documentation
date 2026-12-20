{% set needs = graph.versions[graph.current_version].needs %}
{% set cases = needs.values() | selectattr("type", "equalto", "testcase") | list %}
{% set native = namespace(present=false) %}
{% for case in cases if spec in case.links and case.backend == "native" %}
{% set native.present = true %}
{% endfor %}

## Internal representation

{% for id in needs[spec].links if needs[id].type == "irtype" %}
- [{{ needs[id].title }}](../{{ needs[id].docname }}.md)
{% endfor %}

## Functional example

The example expression comes from the executed scenario tagged `@example`.

{% if native.present %}
```python
--8<-- "docs/_generated/{{ slug }}-native.py"
```

![SolidCraft output](../evidence/{{ slug }}.png)
{% else %}
```python
--8<-- "docs/_generated/{{ slug }}-stub.py"
```

!!! note "Native coverage"
    No standalone native example or native test is present for this operation.
{% endif %}

## CBPF output to SolidCraft

{% if native.present %}
Actual requests sent by CBPF during model execution, before test inspection.

```json
--8<-- "docs/_generated/{{ slug }}-native.json"
```
{% else %}
Actual requests captured at the stubbed host boundary; no CAD engine was started.

```json
--8<-- "docs/_generated/{{ slug }}-stub.json"
```
{% endif %}

[Stubbed command sequence](../evidence/{{ slug }}-stub.json)

## Verification

Specification: `{{ spec }}`. [Compare related objects](../workspace.md?object={{ spec }}) · [Executable specifications and all results](../verification.md).

{% if native.present %}
### Verification commands

These requests belong to the testsuite, not the CBPF modeling phase.

```json
--8<-- "docs/_generated/{{ slug }}-verification.json"
```

[Measured body](../evidence/{{ slug }}-measurement.json) · [Session trace](../evidence/{{ slug }}-trace.json) · [Execution boundaries](../evidence/{{ slug }}-phases.json)
{% endif %}

### Executed test results

| Backend | Scenario ID | Executed case | Result |
| --- | --- | --- | --- |
{% for case in cases | sort(attribute="scenario_id") if spec in case.links -%}
| {{ case.backend }} | `{{ case.scenario_id }}` | `{{ case.case }}` | **{{ case.result }}** |
{% endfor %}

The rows are projected directly from the Sphinx-Needs export of this run's JUnit files. A missing native test is not a pass.
