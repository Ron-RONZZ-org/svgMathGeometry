# svgMathGeometry

Pure-Python TeX math typesetting and parametric SVG path geometry, extracted from
[svg-mcp](https://github.com/Ron-RONZZ-org/svg-mcp) so the SVG toolchain and the
Libre Science Simulate server share one implementation.

- `math_path(tex, size)` — TeX → a single path-only SVG fragment (matplotlib mathtext,
  STIX font set; baseline at `y=0`, y down); no `<text>`, no font dependency.
- `variable_width_outline`, `squircle_outline`, `rounded_polygon_outline`,
  `superellipse_outline`, `offset_cubic_subpath` — parametric path geometry.

No MCP, MediaWiki or rendering dependencies. `matplotlib` is an optional extra
(`pip install svgMathGeometry[math]`).

Licence: GPL-2.0-or-later (same as svg-mcp). Extracted from svg-mcp, © George Harker
and contributors.
