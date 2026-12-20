project = "CBPF documentation experiment"
author = "BrainboxEmb"
extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
    "sphinx.ext.napoleon",
    "sphinx_needs",
    "sphinx_test_reports",
]
root_doc = "index"
html_theme = "alabaster"
exclude_patterns = ["_generated/**"]
autodoc_typehints = "signature"
needs_build_json = True

autoclass_content = "both"

# Import JUnit metadata using the extension's native field/link support.
tr_property_link_types = {"verifies": "links"}
tr_extra_options = ["scenario_id", "backend"]
needs_fields = {
    "scenario_id": {"schema": {"type": "string"}},
    "backend": {"schema": {"type": "string"}},
    "python_symbol": {"schema": {"type": "string"}},
}
tr_case_id_length = 12
tr_suite_id_length = 10

# Modeling contracts and native commands are separate navigable objects.
needs_types = [
    {"directive": "arch", "title": "Architecture element", "prefix": "ARCH_", "color": "#D9EAF7", "style": "node"},
    {"directive": "irtype", "title": "IR type", "prefix": "IR_", "color": "#E7DCF4", "style": "node"},
    {"directive": "spec", "title": "Specification", "prefix": "SPEC_", "color": "#BFD8D2", "style": "node"},
    {"directive": "command", "title": "SolidCraft command", "prefix": "CMD_", "color": "#D8E4FA", "style": "node"},
]
