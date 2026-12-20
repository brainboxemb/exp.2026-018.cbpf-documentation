"""Capture actual outputs from the pinned BDD scenarios, not a docs generator."""

import json
import os
from dataclasses import asdict
from pathlib import Path


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def native_requests(trace):
    """Preserve every native tool request, including reads and measurements."""
    requests = []
    for item in trace:
        request = item.get("request", {})
        if request.get("method") != "tools/call":
            continue
        params = request["params"]
        if params["name"] == "execute":
            requests.append(params["arguments"])
        else:
            requests.append({"tool": params["name"], "arguments": params["arguments"]})
    return requests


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
    # Reuse the exact authored expression of the executed representative scenario.
    expression = request.getfixturevalue("expression")
    (output / f"{name}-{kind}.py").write_text(
        f"from cbpf import Box, Cylinder\n\nmodel = {expression}\n", encoding="utf-8"
    )
    if kind == "stub":
        check = request.getfixturevalue("command_check")
        write_json(output / f"{name}-stub.json", check.commands)
        return

    observed = request.getfixturevalue("geometry")
    backend = observed.backend
    trace = list(backend.trace)
    start, end = observed.execution_start, observed.execution_end
    assert 0 <= start < end <= len(trace)
    write_json(output / f"{name}-native.json", native_requests(trace[start:end]))
    write_json(output / f"{name}-verification.json", native_requests(trace[end:]))
    write_json(output / f"{name}-trace.json", trace)
    write_json(output / f"{name}-phases.json", {
        "execution_start": start,
        "execution_end": end,
        "verification_end": len(trace),
    })
    write_json(output / f"{name}-measurement.json", [asdict(body) for body in observed.bodies])
    (output / f"{name}.png").write_bytes(
        backend.screenshot(view="iso", width=800, height=600, grid=False, axes=False)
    )
