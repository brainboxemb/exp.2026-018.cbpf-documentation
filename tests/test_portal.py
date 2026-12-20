"""Check both presentation views use one verified evidence set."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "_build/pages"
EVIDENCE = ROOT / "docs/_generated"


def test_landing_and_independent_sites():
    landing = (PAGES / "index.html").read_text()
    for site in ("sphinx", "mkdocs"):
        assert f'href="./{site}/"' in landing
        assert (PAGES / site / "index.html").is_file()
    assert (PAGES / "sphinx/needs.json").read_bytes() == (
        PAGES / "mkdocs/evidence/needs.json"
    ).read_bytes()


def test_material_api_and_shared_results():
    graph = json.loads((PAGES / "sphinx/needs.json").read_text())
    needs = graph["versions"][graph["current_version"]]["needs"]
    for slug, anchor in (
        ("box", "cbpf.Box"),
        ("cylinder", "cbpf.Cylinder"),
        ("cut", "cbpf.frontend.bodies.shape.Shape.__sub__"),
    ):
        page = (PAGES / f"mkdocs/api/{slug}/index.html").read_text()
        assert f'id="{anchor}"' in page, anchor
        spec = "SPEC_" + slug.upper()
        cases = [case for case in needs.values()
                 if case["type"] == "testcase" and spec in case["links"]]
        assert cases
        for case in cases:
            assert case["scenario_id"] in page
            assert case["result"] in page
        native = any(case["backend"] == "native" for case in cases)
        if native:
            assert f"{slug}.png" in page
            assert (PAGES / f"mkdocs/evidence/{slug}.png").read_bytes() == (
                EVIDENCE / f"{slug}.png"
            ).read_bytes()
            assert "Verification commands" in page
        else:
            assert "No standalone native example" in page
        for kind in ("stub", "native") if native else ("stub",):
            path = f"{slug}-{kind}.json"
            assert (PAGES / "mkdocs/evidence" / path).read_bytes() == (
                EVIDENCE / path
            ).read_bytes()
    verification = (PAGES / "mkdocs/verification/index.html").read_text()
    for case in needs.values():
        if case["type"] == "testcase":
            assert case["scenario_id"] in verification


def test_workspace_is_the_same_graph_and_upstream_ui():
    import re
    from html.parser import HTMLParser

    graph = json.loads((PAGES / "sphinx/needs.json").read_text())
    needs = graph["versions"][graph["current_version"]]["needs"]
    workspace = (PAGES / "mkdocs/workspace/index.html").read_text()
    data = json.loads(re.search(
        r'<script id="eng-graph-data" type="application/json">(.*?)</script>',
        workspace, re.S,
    ).group(1))
    assert set(data["objects"]) == set(needs)
    assert data["object_count"] == len(needs)
    assert data["relation_count"] == sum(len(n["links"]) for n in needs.values())

    class Tree(HTMLParser):
        def __init__(self):
            super().__init__()
            self.ids = []

        def handle_starttag(self, tag, attrs):
            values = dict(attrs)
            if "data-workspace-root-id" in values:
                self.ids.append(values["data-workspace-root-id"])

    tree = Tree()
    tree.feed(workspace)
    assert sorted(tree.ids) == sorted(needs)
    assert workspace.count('data-eng-resizer=') == 2
    for object_id, need in needs.items():
        item = data["objects"][object_id]
        for direction, field in (("incoming", "links_back"), ("outgoing", "links")):
            observed = sorted(target for group in item["relation_groups"]
                              if group["direction"] == direction
                              for target in group["related_ids"])
            assert observed == sorted(need[field])
        assert (PAGES / f"mkdocs/objects/{object_id}/index.html").is_file()
        if need["type"] == "testcase":
            from urllib.parse import urlsplit
            assert "//" not in urlsplit(item["source_url"]).path
            assert need["result"] in item["content"]
            assert need["scenario_id"] in item["content"]

    for command in ("CMD_SOLID_BOX", "CMD_SOLID_CYLINDER"):
        assert "```json" in data["objects"][command]["content"]
    for item in data["objects"].values():
        if item["type"] == "testcase":
            assert "```gherkin" in item["content"] and "Given " in item["content"]
    for asset in ("javascripts/explorer.js", "stylesheets/explorer.css"):
        assert (PAGES / "mkdocs/assets" / asset).read_bytes() == (
            ROOT / "_event_timing/docs/_portal/assets" / asset
        ).read_bytes()


def test_native_command_relations_match_captured_examples():
    graph = json.loads((PAGES / "sphinx/needs.json").read_text())
    needs = graph["versions"][graph["current_version"]]["needs"]
    commands = {key: need["title"] for key, need in needs.items()
                if need["type"] == "command"}
    assert commands
    for key, need in needs.items():
        if need["type"] != "spec":
            continue
        slug = key.removeprefix("SPEC_").lower()
        actual = EVIDENCE / f"{slug}-native.json"
        if not actual.exists():
            actual = EVIDENCE / f"{slug}-stub.json"
        observed = {call["command"] for call in json.loads(actual.read_text())
                    if call.get("command", "").startswith("solid.")}
        linked = {commands[target] for target in need["links"] if target in commands}
        assert linked == observed, key


def test_architecture_reference_is_shared_and_traceable():
    graph = json.loads((PAGES / "sphinx/needs.json").read_text())
    needs = graph["versions"][graph["current_version"]]["needs"]
    assert "IR_BOOLEAN" in needs["SPEC_CUT"]["links"]
    assert "IR_MODEL" in needs["ARCH_COMPILER"]["links"]
    assert "IR_SHAPE" in needs["IR_BOOLEAN"]["links"]
    assert "IR_EXTRUDE" in needs["IR_SKETCH"]["links_back"]
    sphinx = (PAGES / "sphinx/design/ir.html").read_text()
    material = (PAGES / "mkdocs/design/ir/index.html").read_text()
    for page in (sphinx, material):
        assert "ir-classes.svg" in page
        assert "target_result_index" in page
        assert "as-built reference" in page
    assert (PAGES / "mkdocs/evidence/ir-classes.svg").read_bytes() == (
        EVIDENCE / "ir-classes.svg"
    ).read_bytes()
    for object_id in ("IR_MODEL", "IR_BOOLEAN", "ARCH_PLAN"):
        assert (PAGES / f"mkdocs/objects/{object_id}/index.html").is_file()


def test_product_architecture_navigation_and_evidence():
    for slug in ("system", "history", "successor"):
        for prefix, suffix in (("sphinx", ".html"), ("mkdocs", "/index.html")):
            assert (PAGES / f"{prefix}/design/{slug}{suffix}").is_file()
    for prefix, suffix in (("sphinx", ".html"), ("mkdocs", "/index.html")):
        history = (PAGES / f"{prefix}/design/history{suffix}").read_text()
        assert "receiver_history_newest_first" in history
        assert "BodyMoveIR" in history and "BooleanIR" in history
        successor = (PAGES / f"{prefix}/design/successor{suffix}").read_text()
        assert "proposal, not accepted design" in successor
    graph = json.loads((PAGES / "sphinx/needs.json").read_text())
    needs = graph["versions"][graph["current_version"]]["needs"]
    assert "IR_LINEAGE" in needs["IR_BOOLEAN"]["links"]
    assert "IR_COMPONENT" in needs["IR_OCCURRENCE"]["links"]
    assert "ARCH_PLAN" in needs["ARCH_EXECUTION"]["links"]


def test_individual_ir_object_reference():
    graph = json.loads((PAGES / "sphinx/needs.json").read_text())
    needs = graph["versions"][graph["current_version"]]["needs"]
    irtypes = {key: value for key, value in needs.items() if value["type"] == "irtype"}
    assert irtypes
    for object_id, need in irtypes.items():
        import inspect
        from importlib import import_module

        docname = need["docname"]
        assert docname.startswith("reference/ir/"), object_id
        module, name = need["python_symbol"].rsplit(".", 1)
        cls = getattr(import_module(module), name)
        docstring = inspect.getdoc(cls)
        assert docstring
        assert not need.get("content", "").strip(), object_id
        assert "github.com/brainboxemb/lib.py.cad.cbpf/blob/" not in (
            ROOT / "docs" / (docname + ".md")
        ).read_text()
        for path in (PAGES / f"sphinx/{docname}.html",
                     PAGES / f"mkdocs/{docname}/index.html"):
            page = path.read_text()
            assert need["title"] in page
            from html import escape
            assert escape(docstring.splitlines()[0], quote=False) in page, object_id
            assert "Python declaration and methods" in page
            assert "Example and verification scope" in page
        derived = (PAGES / f"mkdocs/objects/{object_id}/index.html").read_text()
        assert "Complete object reference and source" in derived
        assert escape(docstring.splitlines()[0], quote=False) in derived, object_id
        material = (PAGES / f"mkdocs/{docname}/index.html").read_text()
        assert "Source code in" in material, object_id
    for slug, symbol in [["model","cbpf.ir.model.ModelIR"],["component","cbpf.ir.component.ComponentIR"],["occurrence","cbpf.ir.component.OccurrenceIR"],["shape","cbpf.ir.shape.ShapeIR"],["box","cbpf.ir.primitives3d.box.BoxIR"],["cylinder","cbpf.ir.primitives3d.cylinder.CylinderIR"],["boolean","cbpf.ir.shape.BooleanIR"],["body-move","cbpf.ir.shape.BodyMoveIR"],["lineage","cbpf.ir.operations.history.Lineage"],["profile-move","cbpf.ir.operations.profile.ProfileMoveIR"],["sketch","cbpf.ir.sketch.SketchIR"],["extrude","cbpf.ir.extrude.ExtrudeIR"]]:
        for path in (PAGES / f"sphinx/reference/ir/{slug}.html",
                     PAGES / f"mkdocs/reference/ir/{slug}/index.html"):
            assert f'id="{symbol}"' in path.read_text(), path
    for slug in ("box", "cylinder", "cut"):
        page = (PAGES / f"mkdocs/api/{slug}/index.html").read_text()
        assert "Internal representation" in page and "reference/ir/" in page


def test_demo_docstrings_are_rendered():
    from demo_ir import DemoBoxIR

    for path in (PAGES / "sphinx/reference/ir/demo.html",
                 PAGES / "mkdocs/reference/ir/demo/index.html"):
        page = path.read_text()
        assert 'id="demo_ir.DemoBoxIR"' in page
        assert "Describe a rectangular solid independently of a CAD backend." in page
        assert "Positive dimension along X" in page
        assert "Calculate the volume from the authored dimensions." in page
        assert "Relative displacement along X in mm." in page
        assert "not an approved CBPF IR design" in page
        assert "6000" in page
    assert DemoBoxIR(10, 20, 30).volume() == 6000
