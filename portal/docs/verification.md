# Verification

{% set needs = graph.versions[graph.current_version].needs %}
{% set cases = needs.values() | selectattr("type", "equalto", "testcase") | list %}

## Executed results

| Report | Cases | Passed | Failed | Errors | Skipped |
| --- | ---: | ---: | ---: | ---: | ---: |
{% for report in needs.values() if report.type == "testfile" -%}
| {{ report.title }} | {{ report.cases }} | {{ report.passed }} | {{ report.failed }} | {{ report.errors }} | {{ report.skipped }} |
{% endfor %}

| Scenario ID | Case | Backend | Specification | Result |
| --- | --- | --- | --- | --- |
{% for case in cases | sort(attribute="scenario_id") -%}
| `{{ case.scenario_id }}` | [`{{ case.case }}`](workspace.md?object={{ case.id }}) | {{ case.backend }} | {% for id in case.links if id.startswith("SPEC_") %}[{{ id }}](api/{{ id[5:] | lower }}.md) {% endfor %}| **{{ case.result }}** |
{% endfor %}

## Executable specifications

### Stubbed backend

```gherkin
--8<-- "_bdd/features/solidcraft_commands.feature"
```

### Native SolidCraft

```gherkin
--8<-- "_bdd/features/solidcraft_geometry.feature"
```

## Evidence

[Stubbed JUnit](evidence/stub.xml) · [Native JUnit](evidence/native.xml) · [Needs graph](evidence/needs.json)

```text
--8<-- "docs/_generated/provenance.txt"
```

The standard Sphinx view imports JUnit through Sphinx-Test-Reports. This Material view reads the same verified export; no additional test execution or maintained copy of test results is needed.
