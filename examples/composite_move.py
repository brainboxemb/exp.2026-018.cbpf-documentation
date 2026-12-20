from cbpf import Box, Cylinder

model = (Box(60, 40, 10) - Cylinder(d=8, h=20)).move(x=15)
