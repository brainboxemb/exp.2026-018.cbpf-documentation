"""Backend-free architecture probes: inspect the real compiler and lineage."""
import json
from pathlib import Path

from cbpf.compilation.compiler import compile_model_source
from cbpf.ir.operations.history import lineage_of, receiver_history

ROOT = Path(__file__).resolve().parent


def observe(source):
    model = compile_model_source(source.read_bytes(), source.name)
    (root,) = model.objects
    history = []
    for node in receiver_history(root):
        relation = lineage_of(node)
        history.append({
            "geometry_type": type(node.geometry).__name__,
            "relation": relation.relation.value,
            "continuity": relation.continuity.value,
            "receiver_geometry_type": type(relation.receiver.geometry).__name__,
            "tool_geometry_types": [type(tool.geometry).__name__ for tool in relation.tools],
        })
    return {"model": model.to_dict(), "receiver_history_newest_first": history}


if __name__ == "__main__":
    for source in sorted((ROOT / "examples").glob("*_move.py")):
        (ROOT / "docs/_generated" / (source.stem + "-history.json")).write_text(
            json.dumps(observe(source), indent=2) + "\n", encoding="utf-8"
        )
