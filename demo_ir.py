"""Standalone documentation demo; not part of CBPF or its successor."""

from dataclasses import dataclass, replace
from math import isfinite


@dataclass(frozen=True)
class DemoBoxIR:
    """Describe a rectangular solid independently of a CAD backend.

    This experimental type demonstrates source-owned object documentation.
    All dimensions and coordinates use millimetres. The position is the
    center of the solid; no native body identity is stored.

    Instances are immutable. Dimensions must be finite and positive,
    and center coordinates must be finite.

    Attributes:
        length: Positive dimension along X, in mm.
        width: Positive dimension along Y, in mm.
        height: Positive dimension along Z, in mm.
        center: Center position as an XYZ tuple, in mm.

    Examples:
        >>> box = DemoBoxIR(10, 20, 30)
        >>> box.volume()
        6000
        >>> box.moved(dx=5).center
        (5.0, 0.0, 0.0)
        >>> box.center
        (0.0, 0.0, 0.0)

    Note:
        This is a documentation example, not an approved CBPF IR design.
        The class does not construct actual CAD geometry.
    """

    length: float
    width: float
    height: float
    center: tuple[float, float, float] = (0.0, 0.0, 0.0)

    def __post_init__(self) -> None:
        """Reject invalid dimensions and coordinates."""
        if not all(isfinite(v) and v > 0 for v in (self.length, self.width, self.height)):
            raise ValueError("Dimensions must be finite and positive.")
        if not isinstance(self.center, tuple) or len(self.center) != 3:
            raise ValueError("Center must be an XYZ tuple.")
        if not all(isfinite(v) for v in self.center):
            raise ValueError("Center coordinates must be finite.")

    def volume(self) -> float:
        """Calculate the volume from the authored dimensions.

        Returns:
            Volume in cubic millimetres, without invoking a CAD backend.
        """
        return self.length * self.width * self.height

    def moved(self, dx: float = 0, dy: float = 0, dz: float = 0) -> "DemoBoxIR":
        """Return a new box at a relative displacement.

        The original instance is unchanged. This demonstration stores only
        the resulting center, not an authored operation history.

        Args:
            dx: Relative displacement along X in mm.
            dy: Relative displacement along Y in mm.
            dz: Relative displacement along Z in mm.

        Returns:
            New immutable box with the same dimensions.

        Raises:
            ValueError: If the resulting center is not finite.
        """
        x, y, z = self.center
        return replace(self, center=(x + dx, y + dy, z + dz))
