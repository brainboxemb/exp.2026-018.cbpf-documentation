"""Capture actual outputs from the pinned BDD scenarios, not a docs generator."""

import json
import os
from dataclasses import asdict
from pathlib import Path

EXAMPLES = {
    "Create a box": "box",
    "Create a cylinder": "cylinder",
    "Create a plate with a hole": "cut",
}


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def pytest_bdd_after_scenario(request, feature, scenario):
    name = EXAMPLES.get(scenario.name)
    if name is None:
        return
    output = Path(os.environ["EVIDENCE_DIR"])
    output.mkdir(parents=True, exist_ok=True)
    if "native" not in feature.tags:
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
