# DemoBoxIR — documentation example

{% set object_id = "IR_DEMO_BOX" %}
{% include "ir-object.md" %}

## Python declaration and methods

::: demo_ir.DemoBoxIR
    options:
      show_source: true
      merge_init_into_class: false
      members: [volume, moved]

## Example and verification scope

The example in the class docstring is executed using Python doctest. No CAD runtime is involved.
