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
```

### Backend execution

```{arch} Backend execution
:id: ARCH_EXECUTION
:links: ARCH_PLAN, IR_MODEL

Forge.execute delegates the ModelIR to the configured backend. SolidCraftBackend creates an execution context and dispatches to solid, sketch or assembly paths. Native identity binding, parameter declarations and result inspection belong to this execution boundary.
```

- {doc}`../reference/ir/occurrence`

