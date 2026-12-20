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


def test_native_output_is_split_at_execution_boundary():
    for path in sorted(EVIDENCE.glob("*-phases.json")):
        name = path.name.removesuffix("-phases.json")
        boundaries = json.loads(path.read_text())
        trace = json.loads((EVIDENCE / f"{name}-trace.json").read_text())
        start = boundaries["execution_start"]
        end = boundaries["execution_end"]
        assert 0 <= start < end < len(trace) == boundaries["verification_end"]

        def observed_requests(entries):
            result = []
            for entry in entries:
                request = entry.get("request", {})
                if request.get("method") == "tools/call":
                    params = request["params"]
                    result.append(params["arguments"] if params["name"] == "execute"
                                  else {"tool": params["name"], "arguments": params["arguments"]})
            return result

        output = json.loads((EVIDENCE / f"{name}-native.json").read_text())
        verification = json.loads((EVIDENCE / f"{name}-verification.json").read_text())
        assert output == observed_requests(trace[start:end])
        assert verification == observed_requests(trace[end:])
        assert verification, name

    # Independent reference cases: these are known primitive operations.
    # This is not a general denylist for CBPF's own inspection requests.
    box = json.loads((EVIDENCE / "box-native.json").read_text())
    assert [call["command"] for call in box] == ["solid.box"]
    assert box[0]["params"]["length"] == 10
    cut = json.loads((EVIDENCE / "cut-native.json").read_text())
    assert [call["command"] for call in cut] == ["solid.box", "solid.cylinder"]
    assert cut[1]["params"]["operation"] == "cut"
    for name in ("box", "cut"):
        checks = json.loads((EVIDENCE / f"{name}-verification.json").read_text())
        assert any(call.get("command") == "model.faces" for call in checks)
        assert any(call.get("tool") == "measure" for call in checks)
    assert any(call.get("command") == "view.pick" for call in checks)


def test_native_requests_preserve_reads_in_cbpf_phase():
    from capture_evidence import native_requests

    requests = [
        {"request": {"method": "tools/call", "params": {
            "name": "execute", "arguments": {"command": command, "params": {}}
        }}}
        for command in ("solid.box", "model.faces", "solid.chamfer")
    ]
    assert [call["command"] for call in native_requests(requests)] == [
        "solid.box", "model.faces", "solid.chamfer"
    ]


def test_compiled_ir_and_unbound_plan():
    def read(name):
        return json.loads((EVIDENCE / name).read_text())

    box = read("box-ir.json")
    assert box["type"] == "model" and len(box["objects"]) == 1
    shape = box["objects"][0]
    assert shape["position"] == [0, 0, 0]
    assert shape["geometry"] == {"type": "box", "length": 10, "width": 10, "height": 10}
    cylinder = read("cylinder-ir.json")["objects"][0]["geometry"]
    assert cylinder["type"] == "cylinder"
    assert (cylinder["diameter"], cylinder["height"]) == (8, 20)
    cut = read("cut-ir.json")
    assert len(cut["objects"]) == 1
    boolean = cut["objects"][0]["geometry"]
    assert boolean["type"] == "boolean" and boolean["operation"] == "cut"
    assert boolean["left"]["geometry"]["type"] == "box"
    assert boolean["left"]["geometry"]["length"] == 60
    assert boolean["right"]["geometry"]["type"] == "cylinder"
    assert boolean["right"]["geometry"]["diameter"] == 8

    box_plan = read("box-plan.json")
    assert len(box_plan) == 1 and box_plan[0]["command_type"] == "BoxCommand"
    assert box_plan[0]["command_fields"]["corner"] == [-5, -5, -5]
    assert box_plan[0]["target_result_index"] is None
    cut_plan = read("cut-plan.json")
    assert [step["command_type"] for step in cut_plan] == ["BoxCommand", "CylinderCommand"]
    assert cut_plan[1]["target_result_index"] == 0
    assert cut_plan[1]["tool_result_index"] is None
    assert cut_plan[1]["command_fields"]["operation"] == "cut"
    actual = read("cut-native.json")
    assert actual[1]["params"]["targets"] == [actual[0]["params"]["body_name"]]
    assert (EVIDENCE / "ir-classes.svg").read_text().find("ModelIR") >= 0
