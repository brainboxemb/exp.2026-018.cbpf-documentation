# Verification index

The test specifications are executed by pytest-bdd. Behave is compared in Experiment 017; this documentation prototype does not select the final BDD runner.

## Coverage by operation

| Operation | Integration evidence |
| --- | --- |
| Box | {ref}`box-tests` |
| Cylinder | {ref}`cylinder-tests` — stub only |
| Boolean Cut | {ref}`cut-tests` |

## Imported results

```{needtable}
:filter: type == "testfile"
:columns: id, title, cases, passed, failed, errors, skipped
```

The report values above come from the JUnit files generated during this build. A missing native cylinder test is a coverage gap, not a passing result.

## Build provenance

```{literalinclude} _generated/provenance.txt
:language: text
```
