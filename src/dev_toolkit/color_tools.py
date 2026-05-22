import re
import sys
from typing import Tuple


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 3:
        hex_color = "".join(c * 2 for c in hex_color)
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02x}{g:02x}{b:02x}"


def rgb_to_hsl(r: int, g: int, b: int) -> Tuple[float, float, float]:
    r, g, b = r / 255, g / 255, b / 255
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    if mx == mn:
        h = s = 0
    else:
        d = mx - mn
        s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
        if mx == r:
            h = (g - b) / d + (6 if g < b else 0)
        elif mx == g:
            h = (b - r) / d + 2
        else:
            h = (r - g) / d + 4
        h /= 6
    return round(h * 360, 1), round(s * 100, 1), round(l * 100, 1)


def hsl_to_rgb(h: float, s: float, l: float) -> Tuple[int, int, int]:
    h, s, l = h / 360, s / 100, l / 100
    if s == 0:
        v = round(l * 255)
        return v, v, v
    q = l * (1 + s) if l < 0.5 else l + s - l * s
    p = 2 * l - q
    for i, c in enumerate([h + 1/3, h, h - 1/3]):
        if c < 0: c += 1
        elif c > 1: c -= 1
        if c < 1/6: t = p + (q - p) * 6 * c
        elif c < 0.5: t = q
        elif c < 2/3: t = p + (q - p) * (2/3 - c) * 6
        else: t = p
        if i == 0: r = t
        elif i == 1: g = t
        else: b = t
    return round(r * 255), round(g * 255), round(b * 255)


def handle_color(args):
    value = args.value.strip()
    fmt = args.from_format
    
    if fmt == "hex":
        rgb = hex_to_rgb(value)
        hsl = rgb_to_hsl(*rgb)
    elif fmt == "rgb":
        match = re.match(r"(\d+),?\s*(\d+),?\s*(\d+)", value)
        if not match:
            print("Invalid RGB format. Use: r,g,b", file=sys.stderr)
            sys.exit(1)
        rgb = tuple(int(x) for x in match.groups())
        hsl = rgb_to_hsl(*rgb)
    elif fmt == "hsl":
        match = re.match(r"([\d.]+),?\s*([\d.]+)%?,?\s*([\d.]+)%?", value)
        if not match:
            print("Invalid HSL format. Use: h,s%,l%", file=sys.stderr)
            sys.exit(1)
        hsl = tuple(float(x) for x in match.groups())
        rgb = hsl_to_rgb(*hsl)
    
    hex_val = rgb_to_hex(*rgb) if fmt != "hex" else value
    print(f"HEX: {hex_val}")
    print(f"RGB: {rgb[0]}, {rgb[1]}, {rgb[2]}")
    print(f"HSL: {hsl[0]}°, {hsl[1]}%, {hsl[2]}%")
