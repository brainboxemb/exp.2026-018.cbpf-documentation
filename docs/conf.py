project = "CBPF documentation experiment"
author = "BrainboxEmb"
extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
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
