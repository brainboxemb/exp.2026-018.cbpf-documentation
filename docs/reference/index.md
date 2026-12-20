# Object reference

The object reference is the internal counterpart to the public API reference. The Python class and method docstrings own the documentation; the reference pages contain navigation, stable relationship IDs, renderer directives and references to actual examples only. Sphinx viewcode and mkdocstrings show the installed implementation without a manually maintained GitHub source link. The architecture explains how objects cooperate, while the workspace browses relationships. This initial catalogue covers twelve existing IR types; missing class documentation must be improved in Python source, not filled with a second description in Markdown.

## Model and ownership

```{toctree}
:maxdepth: 1

ir/model
ir/component
ir/occurrence
```

## Solid geometry

```{toctree}
:maxdepth: 1

ir/shape
ir/box
ir/cylinder
```

## Operations and history

```{toctree}
:maxdepth: 1

ir/boolean
ir/body-move
ir/lineage
```

## Planar geometry and extrusion

```{toctree}
:maxdepth: 1

ir/profile-move
ir/sketch
ir/extrude
```

## Documentation demonstration

```{toctree}
:maxdepth: 1

ir/demo
```
