"""Independent checks for the two architecture probes."""
import json
from pathlib import Path

from capture_history import observe, ROOT


def test_literal_primitive_move_is_folded():
    result = observe(ROOT / "examples/primitive_move.py")
    (shape,) = result["model"]["objects"]
    assert shape["geometry"]["type"] == "box"
    assert shape["position"] == [15, 0, 0]
    assert result["receiver_history_newest_first"] == []


def test_composite_move_retains_receiver_and_tool():
    result = observe(ROOT / "examples/composite_move.py")
    geometry = result["model"]["objects"][0]["geometry"]
    assert geometry["type"] == "body_move"
    assert geometry["offset"] == [15, 0, 0]
    assert geometry["source"]["geometry"]["type"] == "boolean"
    history = result["receiver_history_newest_first"]
    assert [entry["relation"] for entry in history] == ["transform", "cut"]
    assert history[0]["receiver_geometry_type"] == "BooleanIR"
    assert history[1]["receiver_geometry_type"] == "BoxIR"
    assert history[1]["tool_geometry_types"] == ["CylinderIR"]


def test_published_probes_match_compiler():
    for source in (ROOT / "examples").glob("*_move.py"):
        report = ROOT / "docs/_generated" / (source.stem + "-history.json")
        assert json.loads(report.read_text()) == observe(source)
