## Scope

This architecture describes the pinned implementation, not the successor. The purpose is to explain why each package exists, what enters and leaves it, and which side owns a decision. A package dependency is not the same as a runtime call.

## Package boundaries

| Package | Owns | Does not own |
| --- | --- | --- |
| `cbpf.frontend` | Python modeling API, registration and authored ownership | Native body and face identities |
| `cbpf.compilation` | Trusted source execution, root selection and model assembly | CAD sessions or SolidCraft commands |
| `cbpf.ir` | Typed intent, geometry, symbolic dimensions, owner-local references and operation relationships | Native geometry construction |
| `cbpf.shared` | Geometry value types and diagnostics shared across layers | Backend-specific topology |
| `cbpf.forge` | Application entry point, model loading and backend session lifetime | Implementation of modeling algorithms |
| `cbpf.backend.solidcraft` | Translation, native identity resolution, protocol calls and runtime result inspection | Public Python modeling semantics |

## Execution of a Boolean cut

1. The frontend creates a box and a cylinder with typed geometry. Subtraction checks the operand, preserves the exact receiver chain, and registers the resulting shape as a root.
2. The compiler selects that root and constructs the immutable ModelIR. The model validates local ownership and resolves its parameter declarations.
3. Forge.execute delegates the model to the configured backend. SolidCraftBackend initializes the execution context and dispatches to the appropriate executor.
4. For this solid-only example the translator plans a box creation followed by a cylinder cut. The latter depends on the earlier result, not a preselected native body name.
5. The executor binds the actual body identity returned by the first native call and submits the second call. The tests then inspect the realized model independently.

The pure command plan shown in the IR reference is a selected solid-only planning path. Parameter declarations, assemblies, sketch execution and runtime topology resolution have additional backend paths; they must not be inferred solely from this example.

## Relationships

The model root contains different kinds of owned objects. A sketch is a work area with entities, not a subtype of a solid. A component defines local objects; occurrences reference definitions or preceding occurrences. These relationships must remain distinct from inheritance in any class diagram.

The existing code has separate rules for receiver history and geometry evaluation. See Operation history for a concrete difference between a literal primitive move and a composite move.
