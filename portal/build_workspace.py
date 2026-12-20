"""Adapt the verified Needs export to the existing Event Timing workspace UI.

Reuse the pinned upstream tree, page renderers, JavaScript and CSS. This file
contains only CBPF presentation vocabulary and source/evidence references.
"""

import json
import runpy
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "_event_timing"
DOCS = ROOT / "portal/docs"
EVIDENCE = ROOT / "docs/_generated"
SITE = "https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/mkdocs/"
REPO = "https://github.com/brainboxemb/exp.2026-018.cbpf-documentation"
BDD_REPO = "https://github.com/brainboxemb/exp.2026-017.cbpf-bdd"


def revision(directory):
    return subprocess.check_output(
        ["git", "-C", str(directory), "rev-parse", "HEAD"], text=True
    ).strip()


def definition(need, doc_revision, bdd_revision):
    kind = need["type"]
    content = need.get("content") or ""
    if kind == "testcase":
        backend = need["backend"]
        filename = "solidcraft_geometry.feature" if backend == "native" else "solidcraft_commands.feature"
        feature = ROOT / "_bdd/features" / filename
        tag = "@" + need["scenario_id"]
        matches = [(index, line) for index, line in enumerate(
            feature.read_text().splitlines(), 1
        ) if tag in line.split()]
        assert len(matches) == 1, (need["id"], tag)
        line, _ = matches[0]
        source = f"{BDD_REPO}/blob/{bdd_revision}/features/{filename}#L{line}"
        content = (
            f"**Scenario:** `{need['scenario_id']}`\n\n"
            f"**Executed case:** `{need['case']}`\n\n"
            f"**Backend:** {backend}  \n**Result:** **{need['result']}**\n\n"
            f"[Original JUnit report]({SITE}evidence/{backend}.xml)"
        )
        return source, content
    if kind in ("testfile", "testsuite"):
        backend = "native" if need["id"].startswith("TF_NATIVE") else "stub"
        source = f"{SITE}evidence/{backend}.xml"
        content = "\n\n".join(
            f"**{key.title()}:** {need[key]}" for key in
            ("cases", "passed", "failed", "errors", "skipped") if key in need
        )
        return source, content
    source = f"{REPO}/blob/{doc_revision}/docs/{need['docname']}.md#L{need['lineno']}"
    if kind == "spec":
        slug = need["id"].removeprefix("SPEC_").lower()
        kind_of_example = "native" if (EVIDENCE / f"{slug}-native.py").exists() else "stub"
        expression = (EVIDENCE / f"{slug}-{kind_of_example}.py").read_text().strip()
        content += f"\n\n[API reference and executed example]({SITE}api/{slug}/)\n\n"
        content += f"```python\n{expression}\n```\n"
        if kind_of_example == "native":
            content += f"\n![Actual SolidCraft output]({SITE}evidence/{slug}.png)\n"
        else:
            content += "\nNo standalone native result is available.\n"
        content += f"\n[Observed CBPF requests]({SITE}evidence/{slug}-{kind_of_example}.json)"
    elif kind == "command":
        content += f"\n\n[Observed mapping index]({SITE}backend/)"
    return source, content


def relation_groups(need, needs):
    """Describe existing edges by linked object's role; never invent edges."""
    groups = []
    labels = {
        "spec": "API specifications",
        "command": "SolidCraft commands",
        "testcase": "Executed test cases",
        "testfile": "Test reports",
        "testsuite": "Test suites",
    }
    for field, direction in (("links", "outgoing"), ("links_back", "incoming")):
        buckets = defaultdict(list)
        for target in need.get(field, []):
            buckets[needs[target]["type"]].append(target)
        for kind, ids in sorted(buckets.items()):
            groups.append({
                "type": field, "direction": direction,
                "title": labels.get(kind, kind) + (" — outgoing" if direction == "outgoing" else " — incoming"),
                "description": "",
                "related_ids": sorted(ids),
                "document_groups": [],
            })
    return groups


def build():
    raw = json.loads((ROOT / "_build/html/needs.json").read_text())
    needs = raw["versions"][raw["current_version"]]["needs"]
    source_revision = revision(ROOT)
    bdd_revision = revision(ROOT / "_bdd")
    objects = {}
    for object_id, need in needs.items():
        source, content = definition(need, source_revision, bdd_revision)
        objects[object_id] = {
            "id": object_id,
            "type": need["type"],
            "type_label": need["type_name"],
            "title": need["title"],
            "status": need.get("status") or "",
            "content": content,
            "content_html": markdown.markdown(content, extensions=["fenced_code", "tables"]),
            "source_url": source,
            "relation_groups": relation_groups(need, needs),
        }
    view = {
        "source_revision": source_revision,
        "object_count": len(objects),
        "relation_count": sum(len(need.get("links", [])) for need in needs.values()),
        "objects": objects,
    }

    render = runpy.run_path(str(UPSTREAM / "tools/generate_engineering_portal.py"))
    tree = runpy.run_path(str(UPSTREAM / "docs/_portal/hooks/engineering_workspace.py"))
    workspace = render["render_workspace"](view)
    workspace = workspace.replace(tree["TREE_MARKER"], tree["_render_tree"](needs))
    # Only replace project-specific navigation. The three-pane UI is unchanged.
    workspace = workspace.replace(
        '<a href="../explorer/">Engineering Explorer</a>',
        '<a href="../backend/">SolidCraft output</a>',
    ).replace(
        '<a href="../book/">Architecture Book</a>',
        '<a href="../verification/">Verification</a>',
    )
    (DOCS / "workspace.md").write_text(workspace, encoding="utf-8")
    directory = DOCS / "objects"
    directory.mkdir(exist_ok=True)
    index = render["render_object_index"](view)
    for object_id, obj in objects.items():
        index = index.replace(f"](./{object_id}/)", f"]({object_id}.md)")
        page = render["render_object_page"](obj, view)
        # CBPF has no architecture explorer yet.
        page = "\n".join(line for line in page.splitlines()
                         if not line.startswith("**Engineering Explorer:**"))
        (directory / f"{object_id}.md").write_text(page + "\n", encoding="utf-8")
    (directory / "index.md").write_text(index, encoding="utf-8")

    assets = DOCS / "assets"
    for path in ("javascripts/explorer.js", "stylesheets/explorer.css"):
        target = assets / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(UPSTREAM / "docs/_portal/assets" / path, target)
    provenance = {
        "workspace_source": "brainboxemb/2026-010-01.meta.event-timing-software",
        "workspace_revision": revision(UPSTREAM),
        "documentation_revision": source_revision,
        "bdd_revision": bdd_revision,
        "object_count": len(objects),
        "relation_count": view["relation_count"],
    }
    (DOCS / "evidence/workspace-provenance.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    build()
