"""Paints the generated contribution graphics in the profile's colours.

The generator draws them in greys plus GitHub's own language colours. This runs
after it in the workflow: language colours become greys, then every grey takes
its place on the ramp below.

    python scripts/mono_contrib.py profile-3d-contrib/*.svg
"""
import re
import sys

PALETTE = ["#14163a", "#2a2a66", "#7a4a86", "#dc7a7c", "#ffb48c", "#fff3e0"]
GREYS = ["#f2f2f2", "#b8b8b8", "#8c8c8c", "#666666", "#4d4d4d", "#3a3a3a", "#2e2e2e"]
OTHER = {"#444444": "#262626"}
HEX = re.compile(r"#([0-9a-fA-F]{6})\b")
RGB = re.compile(r"rgb\((\d+), (\d+), (\d+)\)")


def split(h):
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def to_grey(svg):
    seen = dict(OTHER)
    for m in HEX.finditer(svg):
        h, c = "#" + m.group(1).lower(), split(m.group(1))
        if h not in seen and max(c) - min(c) > 12:
            seen[h] = GREYS[min(len(seen) - len(OTHER), len(GREYS) - 1)]
    return HEX.sub(lambda m: seen.get("#" + m.group(1).lower(), m.group(0)), svg)


def ramp(v):
    k = max(0, min(1, v / 255)) * (len(PALETTE) - 1)
    i = min(int(k), len(PALETTE) - 2)
    a, b = split(PALETTE[i][1:]), split(PALETTE[i + 1][1:])
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * (k - i)) for x, y in zip(a, b))


def paint(svg):
    svg = RGB.sub(lambda m: ramp(int(m[1])) if m[1] == m[2] == m[3] else m[0], to_grey(svg))
    return HEX.sub(lambda m: ramp(split(m[1])[0]) if len(set(split(m[1]))) == 1 else m[0], svg)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as fh:
            svg = fh.read()
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(paint(svg))
        print("painted", path)
