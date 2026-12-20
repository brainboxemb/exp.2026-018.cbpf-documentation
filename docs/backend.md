# SolidCraft command index

This is a secondary view on the API reference. It links to the observed command sequences, not a second copy of the SolidCraft API.

| SolidCraft command | CBPF interface | Observed output |
| --- | --- | --- |
| `solid.box` | {doc}`api/box` | {ref}`box-backend` |
| `solid.cylinder` | {doc}`api/cylinder` | {ref}`cylinder-backend` |
| `solid.cylinder` with `operation=cut` | {doc}`api/cut` | {ref}`cut-backend` |

For the external interface, use the [SolidCraft command catalog](https://docs.solidcraft.io/guide/mcp.html) and the [CLI guide](https://docs.solidcraft.io/guide/getting-started.html). These public guides may describe a newer release than the pinned runtime. The native session evidence is authoritative for what this experiment actually sent.

## Native command identities

```{command} solid.box
:id: CMD_SOLID_BOX

Create or modify a rectangular solid. For this reference slice, see the observed creation requests on the linked API pages. The command catalog remains the owner of the full native contract.
```

```{command} solid.cylinder
:id: CMD_SOLID_CYLINDER

Create or modify a cylindrical solid. The reference slice includes standalone stubbed creation and real subtractive use. The command catalog remains the owner of the full native contract.
```
