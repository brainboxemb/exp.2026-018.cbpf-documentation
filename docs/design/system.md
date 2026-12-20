# System and package architecture

```{include} ../../design/system.md
```

## Selected runtime call paths

```{image} ../_generated/packages.svg
:alt: Selected CBPF application and package call paths
```

This diagram shows the selected load and execute paths, not every Python import dependency.

## Architecture elements

### Frontend and ownership

```{arch} Frontend and ownership
:id: ARCH_FRONTEND
:links: IR_SHAPE, ARCH_COMPILER

Frontend Shape owns an immutable ShapeIR. Registration removes consumed operands from the current root set by identity, while keeping their ownership records. Shape._apply_operand validates that each new operation step refers to the previous exact receiver. This is authoring bookkeeping, not a native body registry.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/frontend/bodies/shape.py)
```

### Backend execution

```{arch} Backend execution
:id: ARCH_EXECUTION
:links: ARCH_PLAN, IR_MODEL

Forge.execute delegates the ModelIR to the configured backend. SolidCraftBackend creates an execution context and dispatches to solid, sketch or assembly paths. Native identity binding, parameter declarations and result inspection belong to this execution boundary.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/backend/solidcraft/backend.py)
```

### OccurrenceIR

```{irtype} OccurrenceIR
:id: IR_OCCURRENCE
:links: IR_COMPONENT

A linked occurrence references a completed component or an earlier occurrence. Its owner-local source index is serialized instead of a native occurrence ID. A fresh identity pose must reference a completed component definition.

[Implementation source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cbbf48d7cbce87d3c062305ed4a52414604459f1/src/cbpf/ir/component.py)
```

