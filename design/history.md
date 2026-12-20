## Why operation history matters

A final shape is not simply a set of dimensions. A cut has a receiver and tool; a transformation can refer to an earlier result. Applied-feature selection needs exact identity, not just equality of dimensions or a reconstructed command sequence.

In the pinned implementation the receiver history is a chain of immutable ShapeIR snapshots. The geometry stored in each snapshot supplies a Lineage when it has a receiver. Lineage distinguishes the material receiver from tools and records whether the history continues on the same body or crosses a boundary. This is independent of the native CAD feature identifiers.

## A concrete difference in the existing design

| Authoring operation | Stored intent in the pinned implementation |
| --- | --- |
| `Box(10, 10, 10).move(x=15)` | BoxIR with updated ShapeIR.position; no separate literal move node |
| `(Box(60, 40, 10) - Cylinder(d=8, h=20)).move(x=15)` | BodyMoveIR containing the preceding BooleanIR result and displacement |

The first case cannot recover the original position or individual literal moves from the final IR. The second explicitly retains its predecessor. This is an existing implementation choice, not a requirement for a new library.

## Verification boundary

The following two examples are architecture probes, compiled without a CAD backend. They verify the actual IR and receiver relationship, not realized geometry. The existing native integration tests cover the original box and cut examples separately.
