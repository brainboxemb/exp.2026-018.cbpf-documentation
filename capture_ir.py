"""Compile the tested representative sources; inspect actual neutral IR and pure plans."""

import json
from dataclasses import asdict
from pathlib import Path

from cbpf.compilation.compiler import compile_model_source
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator

EVIDENCE = Path(__file__).resolve().parent / "docs/_generated"


def build():
    for stub in sorted(EVIDENCE.glob("*-stub.py")):
        name = stub.name.removesuffix("-stub.py")
        native = EVIDENCE / f"{name}-native.py"
        source = native if native.exists() else stub
        if native.exists():
            assert native.read_bytes() == stub.read_bytes(), name
        model = compile_model_source(source.read_bytes(), source.name)
        plan = ShapeTranslator().translate(model)
        values = {
            "ir": model.to_dict(),
            "plan": [
                {
                    "index": index,
                    "command_type": type(step.command).__name__,
                    "command_fields": asdict(step.command),
                    "target_result_index": step.target,
                    "tool_result_index": step.tool,
                }
                for index, step in enumerate(plan)
            ],
        }
        for kind, value in values.items():
            (EVIDENCE / f"{name}-{kind}.json").write_text(
                json.dumps(value, indent=2) + "\n", encoding="utf-8"
            )


if __name__ == "__main__":
    build()
