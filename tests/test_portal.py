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
