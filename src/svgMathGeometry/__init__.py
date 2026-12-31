"""svgMathGeometry — pure-Python TeX math typesetting (STIX path outlines) and path geometry.

Extracted from svg-mcp (GPL-2.0-or-later, © George Harker and contributors).
"""

from __future__ import annotations

from .errors import InvalidArgument
from .geom import (
    Cubic,
    offset_cubic_subpath,
    rounded_polygon_outline,
    squircle_outline,
    superellipse_outline,
    variable_width_outline,
)
from .math import MATH_FONTSET, MATHTEXT_DOCS, MAX_TEX_CHARS, MathPath, math_path

__version__ = "0.1.0"

__all__ = [
    "Cubic",
    "InvalidArgument",
    "MAX_TEX_CHARS",
    "MATH_FONTSET",
    "MATHTEXT_DOCS",
    "MathPath",
    "math_path",
    "offset_cubic_subpath",
    "rounded_polygon_outline",
    "squircle_outline",
    "superellipse_outline",
    "variable_width_outline",
    "__version__",
]
