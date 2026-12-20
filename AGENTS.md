# Working agreements

- The purpose is to evaluate documentation, not replace CBPF or its test framework.
- Use the actual pinned public Python API, original executable Gherkin, observed SolidCraft commands, native CAD output and actual JUnit results.
- Keep expected behavior separate from observed output. Separate CBPF execution from testsuite inspection by trace boundaries, never by command-name filtering. Do not copy test specifications or API signatures into documentation.
- Compare Sphinx/MyST and MkDocs Material using standard extensions. Share the actual evidence and Needs graph; do not run the CAD tests separately for each renderer or create a second graph model.
- Keep any evidence capture adapter small and independent of the documentation renderer.
- An absent or failed test is never presented as a pass. Record the source revision, CAD version and run.
- Keep one navigable page per API operation, with secondary backend and verification indices. Write readable technical English.

- Class responsibility, fields, invariants, ownership and method contracts belong to Python docstrings and type annotations. Reference pages may select symbols and link evidence; never maintain a second class description in Markdown. Use renderer-native source browsing instead of hardcoded GitHub blob links or commit hashes in object documentation. Keep cross-object architecture and test evidence separate.
