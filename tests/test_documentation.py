"""Check the rendered documentation against the actual JUnit evidence."""

import json
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "_build/html"
EVIDENCE = ROOT / "docs/_generated"


def test_junit_cases_and_api_links_are_preserved():
    report = json.loads((HTML / "needs.json").read_text())
    needs = report["versions"][report["current_version"]]["needs"]
    specs = {key: value for key, value in needs.items() if value["type"] == "spec"}
    imported = [value for value in needs.values() if value["type"] == "testcase"]
    expected = Counter()
    for backend in ("stub", "native"):
        cases = ElementTree.parse(EVIDENCE / f"{backend}.xml").findall(".//testcase")
        assert cases, f"No executed {backend} tests"
        aggregate = needs[f"TF_{backend.upper()}"]
        assert aggregate["cases"] == aggregate["passed"] == len(cases)
        assert not any(aggregate[field] for field in ("failed", "errors", "skipped"))
        for case in cases:
            props = {p.attrib["name"]: p.attrib["value"]
                     for p in case.findall("./properties/property")}
            assert props["backend"] == backend
            assert props["scenario_id"].startswith("CASE_")
            links = tuple(sorted(props["verifies"].split(",")))
            assert links and all(link in specs for link in links), links
            assert not any(case.find(tag) is not None
                           for tag in ("failure", "error", "skipped"))
            expected[backend, props["scenario_id"], case.attrib["name"], links] += 1

    actual = Counter()
    for case in imported:
        links = tuple(sorted(link for link in case["links"] if link in specs))
        actual[case["backend"], case["scenario_id"], case["case"], links] += 1
        assert case["result"] == "passed"
        assert not case["has_dead_links"]
        for link in links:
            spec = specs[link]
            assert case["id"] in spec["links_back"]
            page = HTML / (spec["docname"] + ".html")
            assert f'#{case["id"]}' in page.read_text(), (link, case["id"])

    assert actual == expected
