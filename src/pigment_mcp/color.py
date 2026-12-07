"""Colour maths. MCP-3.

Pipeline: hex -> sRGB (0-1) -> linear RGB -> XYZ (D65) -> CIE Lab -> CIEDE2000 delta E.

Why Lab + CIEDE2000: RGB distance doesn't match how people see colour difference.
Rough guide to delta E: < 1 not noticeable, 1-2 close look, 2-10 noticeable, > 10 different colour.

Reference: Sharma, Wu, Dalal (2005), "The CIEDE2000 Color-Difference Formula".
That paper's test data table is what tests/test_color.py should use.
"""

from __future__ import annotations

Lab = tuple[float, float, float]


def hex_to_rgb(hex_str: str) -> tuple[float, float, float]:
    """'#3B5E2B' -> (0.231, 0.369, 0.169). Validate format; raise ValueError on bad input."""
    raise NotImplementedError


def srgb_to_linear(c: float) -> float:
    """c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4"""
    raise NotImplementedError


def rgb_to_xyz(rgb: tuple[float, float, float]) -> tuple[float, float, float]:
    """Linearise each channel, then multiply by the sRGB D65 matrix:
    X = 0.4124*r + 0.3576*g + 0.1805*b
    Y = 0.2126*r + 0.7152*g + 0.0722*b
    Z = 0.0193*r + 0.1192*g + 0.9505*b
    """
    raise NotImplementedError


def xyz_to_lab(xyz: tuple[float, float, float]) -> Lab:
    """Reference white D65: Xn=0.95047, Yn=1.0, Zn=1.08883
    f(t) = t ** (1/3) if t > (6/29)**3 else t / (3 * (6/29)**2) + 4/29
    L = 116 f(Y/Yn) - 16;  a = 500 (f(X/Xn) - f(Y/Yn));  b = 200 (f(Y/Yn) - f(Z/Zn))
    """
    raise NotImplementedError


def hex_to_lab(hex_str: str) -> Lab:
    raise NotImplementedError


def delta_e_2000(lab1: Lab, lab2: Lab) -> float:
    """Implement step by step from the Sharma paper (it numbers the equations):
    1. C1, C2, mean C; G = 0.5 * (1 - sqrt(Cbar^7 / (Cbar^7 + 25^7)))
    2. a' = (1 + G) * a;  C' and h' (degrees, 0-360) for both colours
    3. dL', dC', dH' (careful with the hue wrap-around cases)
    4. means L'bar, C'bar, H'bar (again, hue wrap-around)
    5. T, SL, SC, SH, RT
    6. sqrt((dL'/SL)^2 + (dC'/SC)^2 + (dH'/SH)^2 + RT*(dC'/SC)*(dH'/SH))
    Tip: write the tests from the paper's table first.
    """
    raise NotImplementedError
