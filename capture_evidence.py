"""Capture actual outputs from the pinned BDD scenarios, not a docs generator."""

import json
import os
from dataclasses import asdict
from pathlib import Path


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def pytest_bdd_after_scenario(request, feature, scenario):
    if not request.node.get_closest_marker("example"):
        return
    specs = list(request.node.iter_markers("verifies"))
    assert len(specs) == 1, "An example must have one owning specification"
    name = specs[0].args[0].removeprefix("SPEC_").lower()
    kind = "native" if "native" in feature.tags else "stub"
    output = Path(os.environ["EVIDENCE_DIR"])
    output.mkdir(parents=True, exist_ok=True)
    assert not (output / f"{name}-{kind}.json").exists(), (
        f"Duplicate representative {kind} example for {name}"
    )
    if kind == "stub":
        check = request.getfixturevalue("command_check")
        write_json(output / f"{name}-stub.json", check.commands)
        return

    bodies, backend = request.getfixturevalue("geometry")
    trace = list(backend.trace)
    calls = [
        item["request"]["params"]["arguments"]
        for item in trace
        if item.get("request", {}).get("method") == "tools/call"
        and item["request"]["params"]["name"] == "execute"
    ]
    write_json(output / f"{name}-native.json", calls)
    write_json(output / f"{name}-trace.json", trace)
    write_json(output / f"{name}-measurement.json", [asdict(body) for body in bodies])
    (output / f"{name}.png").write_bytes(
        backend.screenshot(view="iso", width=800, height=600, grid=False, axes=False)
    )
