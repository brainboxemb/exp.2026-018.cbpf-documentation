# Verification index

The test specifications are executed by pytest-bdd. Behave is compared in Experiment 017; this documentation prototype does not select the final BDD runner.

The two JUnit files are imported once. Sphinx-Test-Reports uses each testcase's `verifies` property to link it to the API specification. The API pages filter these same objects; they do not maintain individual test lists.

## Coverage by specification

```{needtable}
:filter: type == "spec"
:columns: id, title, links_back
```

Links in the last column lead to actual executed test cases. The native Cylinder test is still absent; it is not counted as passed.

## Stubbed integration

```{test-file} Stubbed integration
:id: TF_STUB
:file: _generated/stub.xml
:auto_suites:
:auto_cases:
```

## Native SolidCraft integration

```{test-file} Native SolidCraft integration
:id: TF_NATIVE
:file: _generated/native.xml
:auto_suites:
:auto_cases:
```

## All executed test cases

```{needtable}
:filter: type == "testcase"
:columns: id, scenario_id, case_name, backend, result, links
:sort: scenario_id
```

An outline shares its stable scenario ID across rows; the report retains distinct testcase objects for the individual parameter combinations.

## Raw reports and provenance

{download}`Stubbed JUnit <_generated/stub.xml>` · {download}`Native JUnit <_generated/native.xml>`

```{literalinclude} _generated/provenance.txt
:language: text
```
