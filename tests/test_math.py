"""The math facade: path-only output and the baseline contract."""

from __future__ import annotations

import importlib.util

import pytest

from svgMathGeometry.math import math_path

pytestmark = pytest.mark.skipif(
    importlib.util.find_spec("matplotlib") is None, reason="the math extra is not installed"
)


def test_formula_is_one_path_with_no_text_or_references() -> None:
    rendered = math_path(r"$F = m a$", 16.0)
    assert rendered.d.startswith("M ")
    assert "<" not in rendered.d
    assert "href" not in rendered.d
    assert "use" not in rendered.d


def test_delimiters_are_accepted() -> None:
    bare = math_path(r"F = m a", 16.0)
    delimited = math_path(r"$F = m a$", 16.0)
    assert bare.d == delimited.d


def test_fraction_and_radical_are_typeset() -> None:
    for tex in (r"$\frac{1}{2}$", r"$v=\sqrt{2gh}$", r"$\sum_{i=1}^{n} x_i$"):
        rendered = math_path(tex, 16.0)
        assert rendered.d
        assert rendered.x1 > rendered.x0


def test_le_and_ge_aliases_are_typeset_as_their_mathtext_spellings() -> None:
    assert math_path(r"x \le y", 16.0).d == math_path(r"x \leq y", 16.0).d
    assert math_path(r"x \ge y", 16.0).d == math_path(r"x \geq y", 16.0).d
    # the alias rewrite must not touch commands that merely start with \le/\ge
    assert math_path(r"\left(\frac{a}{b}\right)", 16.0).d
    assert math_path(r"\leq", 16.0).d == math_path(r"\le", 16.0).d


def test_unknown_command_names_mathtext_and_the_docs() -> None:
    from svgMathGeometry.errors import InvalidArgument

    with pytest.raises(InvalidArgument) as excinfo:
        math_path(r"\notacommand{x}", 16.0)
    message = str(excinfo.value)
    assert "matplotlib's mathtext" in message
    assert "restricted TeX subset" in message
    assert "https://matplotlib.org/stable/users/explain/text/mathtext.html" in message
