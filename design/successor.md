## Status: proposal, not accepted design

The current CBPF is a working reference. A successor needs a simpler, maintainable object model and clear package boundaries. Do not copy the existing IR merely because its classes are documented.

## Candidate separation of responsibilities

| Area | Proposed responsibility |
| --- | --- |
| Frontend | Construct typed objects, register their ownership and record authored operations. |
| IR | Store original geometry and ordered authored operations, stable references and parameters. Sketch owns planar entities and constraints; component owns definitions and occurrences. |
| Evaluation | Derive positions, dimensions and other backend-neutral information without destroying authored history. |
| Backend translation | Choose the native operations from the evaluated intent and preserve references to the original operations. |
| Backend execution | Resolve actual body/face identities, execute commands and return native results. |

The distinction is that evaluation may calculate a simpler effective placement, but need not replace or discard its original operations. Whether evaluation produces a separate immutable result or a separate evaluated IR is still open.

## Candidate use case: two translations

```python
part = Box(10, 10, 10)
part = part.move(x=5)
part = part.move(x=10)
```

A proposed authored model records one box and two ordered moves. A neutral evaluation can compute an effective displacement of 15 mm. A backend can create the box directly at the final position if that preserves the required feature semantics. These three views are intentionally distinct. This is a proposed example, not existing runtime output.

## Decisions to make before implementation

| Decision | Options and acceptance evidence |
| --- | --- |
| Object identity | Immutable snapshots with stable operation IDs, or owner-local object IDs with an operation collection. Compare references before and after repeated moves, cuts and copies. |
| Operation ownership | A common operation contract with typed arguments; determine whether operations live on the object or in a graph referenced by it. Demonstrate that no earlier operation disappears. |
| Evaluation | Derive values lazily or as an explicit evaluation pass. Check repeated evaluation, symbolic dimensions, and original intent preservation without invoking CAD. |
| Sketch and component ownership | Sketch contains entities; component contains local definitions and occurrences. Verify distinct instances, exact references and containment rules. |
| Backend boundary | Translate evaluated intent without relying on native topology for neutral operations. Check emitted commands with a stub, and resulting CAD geometry with native tests. |

No new class hierarchy or persistence contract is approved yet. Design a small prototype and write executable tests for these cases before implementation of a full library.
