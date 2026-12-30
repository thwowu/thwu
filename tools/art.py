"""Draw the Experience page illustrations into docs/assets/art. Run: python3 tools/art.py"""
from pathlib import Path

ART = Path(__file__).resolve().parent.parent / "docs" / "assets" / "art"
INK, RUST, PAPER, SAND, GOLD, SAGE, SKY = "#1c1917", "#c2410c", "#faf8f4", "#e4d8c6", "#e0a43a", "#7d9079", "#cfdcda"


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def dot(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def path(d, fill="none", stroke=None, width=4):
    s = f' stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s}/>'


def save(name, sky, body):
    (ART / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 220">{rect(0, 0, 560, 220, sky)}{body}</svg>\n')


def windows(x, y, cols, rows, fill=PAPER, step=22):
    return "".join(rect(x + c * step, y + r * step, 11, 13, fill) for r in range(rows) for c in range(cols))


# Wolt: a courier crossing town at dusk, past a billboard
city = "".join(rect(x, 180 - h, w, h, SAND) + windows(x + 10, 190 - h, (w - 10) // 22, (h - 20) // 22)
               for x, w, h in [(20, 70, 110), (96, 56, 80), (300, 66, 96), (372, 80, 134), (458, 80, 74)])
billboard = rect(182, 62, 96, 58, PAPER, 3, f'stroke="{INK}" stroke-width="4"') + dot(206, 91, 14, GOLD) + rect(228, 80, 38, 7, RUST) + rect(228, 96, 28, 7, INK) + rect(227, 120, 6, 60, INK)
wheel = lambda x: dot(x, 184, 20, "none", f'stroke="{INK}" stroke-width="6"') + dot(x, 184, 4, INK)
courier = (wheel(326) + wheel(412) + path("M326 184 350 148 392 184 326 184M350 148 396 148 412 184M350 148 344 134M392 184 402 134 416 130", stroke=INK, width=5)
           + rect(312, 92, 40, 44, RUST, 5, 'transform="rotate(-8 332 114)"') + path("M350 130 376 104 398 134", stroke=INK, width=13)
           + path("M376 104 368 148 384 178", stroke=SAGE, width=11) + dot(387, 88, 13, INK) + path("M375 85a13 13 0 0 1 25 1z", GOLD)
           + path("M270 130h28M258 150h40M276 170h22", stroke=RUST, width=4))
save("job-wolt", SKY, dot(504, 46, 22, GOLD) + city + billboard + rect(0, 204, 560, 16, INK) + courier)

# bettermarks: a maths lesson
board = rect(40, 24, 300, 140, INK, 4) + path("M70 140V50M70 140h240", stroke=PAPER, width=3) + path("M74 136C130 132 150 60 200 70S260 110 304 52", stroke=GOLD, width=5) + "".join(dot(x, y, 6, RUST) for x, y in [(130, 107), (200, 70), (260, 89), (304, 52)])
student = lambda x, c: dot(x, 150, 17, INK) + path(f"M{x - 32} 204c0-46 64-46 64 0z", c)
books = rect(470, 178, 66, 12, RUST) + rect(478, 164, 56, 12, SAGE) + rect(474, 150, 60, 12, GOLD)
ruler = path("M372 60l56-28v62z", "none", INK, 5) + dot(455, 100, 26, "none", f'stroke="{RUST}" stroke-width="5"') + path("M455 74v-16", stroke=RUST)
save("job-bettermarks", SAND, board + ruler + rect(0, 196, 560, 24, SAGE) + books + student(372, RUST) + student(430, GOLD))

# Have: money kept safely, and counted
vault = rect(60, 36, 170, 160, INK, 10) + rect(74, 50, 142, 132, SAGE, 6) + dot(145, 116, 40, PAPER) + dot(145, 116, 12, INK) + path("M145 76v24M145 132v24M105 116h24M161 116h24", stroke=INK, width=6)
coins = "".join(rect(x, 184 - i * 13, 58, 11, GOLD, 5, f'stroke="{INK}" stroke-width="2"') for x, n in [(270, 4), (342, 7), (414, 10)] for i in range(n))
save("job-have", SKY, vault + coins + rect(0, 196, 560, 24, INK) + path("M270 112 352 76 392 90 462 38", stroke=RUST, width=6) + path("M440 36h24v24", stroke=RUST, width=6))


# Homeday: a street of homes, one of them found
def house(x, w, h, colour, roof):
    top = 190 - h
    return (rect(x, top, w, h, colour) + path(f"M{x - 8} {top}L{x + w / 2} {top - 40}L{x + w + 8} {top}z", roof)
            + windows(x + 14, top + 16, 2, 1, SKY if colour == PAPER else PAPER, w - 39) + rect(x + w / 2 - 11, 156, 22, 34, INK))


pin = path("M279 82c-22-26-28-36-28-48a28 28 0 1 1 56 0c0 12-6 22-28 48z", RUST) + dot(279, 34, 10, PAPER)
tree = lambda x: rect(x - 3, 160, 6, 30, INK) + dot(x, 148, 22, SAGE)
save("job-homeday", SKY, house(36, 90, 70, SAND, INK) + tree(160) + house(236, 86, 62, GOLD, RUST) + tree(362) + house(396, 104, 92, PAPER, SAGE) + rect(0, 190, 560, 30, SAGE) + path("M0 206h560", stroke=PAPER, width=3) + pin + tree(528))

# EyeEm: a camera and the pictures on the wall
camera = (rect(58, 70, 190, 118, INK, 14) + rect(92, 50, 62, 28, INK, 6) + rect(198, 82, 34, 18, GOLD, 3) + dot(148, 130, 46, PAPER) + dot(148, 130, 34, SAGE)
          + dot(148, 130, 18, INK) + dot(137, 119, 7, PAPER) + rect(70, 58, 18, 12, RUST, 2))


def photo(x, y, sky, sun, tilt):
    return (f'<g transform="rotate({tilt} {x + 55} {y + 50})">' + rect(x, y, 110, 100, PAPER, 2, f'stroke="{INK}" stroke-width="3"') + rect(x + 9, y + 9, 92, 68, sky)
            + dot(x + 74, y + 30, 10, sun) + path(f"M{x + 9} {y + 77}l30-34 22 24 16-14 24 24z", INK) + "</g>")


save("job-eyeem", SAND, path("M262 34Q400 70 548 30", stroke=INK, width=2) + photo(278, 58, SKY, GOLD, -6) + photo(412, 62, GOLD, RUST, 5) + camera + rect(0, 196, 560, 24, RUST))
