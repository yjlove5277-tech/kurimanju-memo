"""
쿠리만쥬 메모지 배경 패턴 — 밤(군밤)·하트·점·잎을 직접 그려 아주 옅은 타일로 만든다.
출력: assets/pattern/tile.png · chestnut.png · heart.png · dot.png
누런 버터색 없이 밤만쥬 브라운(#6E473B)과 살구코랄(#E07A5F)만 사용한다.
"""
import math
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "pattern")
BROWN = (110, 71, 59, 255)     # #6E473B
COCOA = (138, 92, 76, 255)     # #8A5C4C
APRICOT = (224, 122, 95, 255)  # #E07A5F
SS = 4  # supersample

TILE = 148


def bez(p0, p1, p2, p3, n=48):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x, y))
    return pts


def chestnut(d, cx, cy, s, color=BROWN, line=None):
    """밤(군밤) 모양 — 둥근 윗면 + 뾰족한 아래. s = 반지름"""
    body = []
    body += bez((cx - s, cy - s * 0.15), (cx - s * 1.15, cy - s * 1.15),
                (cx + s * 1.15, cy - s * 1.15), (cx + s, cy - s * 0.15), 40)
    body += bez((cx + s, cy - s * 0.15), (cx + s * 0.92, cy + s * 0.62),
                (cx + s * 0.55, cy + s * 0.95), (cx, cy + s * 1.02), 24)
    body += bez((cx, cy + s * 1.02), (cx - s * 0.55, cy + s * 0.95),
                (cx - s * 0.92, cy + s * 0.62), (cx - s, cy - s * 0.15), 24)
    if line:
        d.polygon(body, fill=color, outline=line)
    else:
        d.polygon(body, fill=color)


def heart(d, cx, cy, s, color=APRICOT):
    pts = []
    for i in range(0, 361, 6):
        t = math.pi * i / 180.0
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s / 16.0, cy + y * s / 16.0))
    d.polygon(pts, fill=color)


def sparkle(d, cx, cy, s, color=COCOA):
    d.polygon([
        (cx, cy - s), (cx + s * 0.28, cy - s * 0.28),
        (cx + s, cy), (cx + s * 0.28, cy + s * 0.28),
        (cx, cy + s), (cx - s * 0.28, cy + s * 0.28),
        (cx - s, cy), (cx - s * 0.28, cy - s * 0.28),
    ], fill=color)


def leaf(d, cx, cy, s, color=COCOA):
    pts = bez((cx - s, cy + s * 0.6), (cx - s * 0.9, cy - s), (cx + s * 0.9, cy - s), (cx + s, cy + s * 0.6), 30)
    pts += bez((cx + s, cy + s * 0.6), (cx + s * 0.6, cy + s * 1.1), (cx - s * 0.6, cy + s * 1.1), (cx - s, cy + s * 0.6), 30)
    d.polygon(pts, fill=color)


def make_tile():
    S = TILE * SS
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = S / 148.0
    # 흩뿌린 모티프 (아주 옅게 깔리는 장식)
    chestnut(d, 30 * u, 30 * u, 7.5 * u, (110, 71, 59, 210))
    heart(d, 104 * u, 40 * u, 5.4 * u, (224, 122, 95, 190))
    d.ellipse([70 * u - 2.2 * u, 74 * u - 2.2 * u, 70 * u + 2.2 * u, 74 * u + 2.2 * u],
              fill=(138, 92, 76, 150))
    leaf(d, 128 * u, 100 * u, 5.0 * u, (138, 92, 76, 165))
    sparkle(d, 40 * u, 112 * u, 4.0 * u, (224, 122, 95, 170))
    d.ellipse([108 * u - 1.6 * u, 130 * u - 1.6 * u, 108 * u + 1.6 * u, 130 * u + 1.6 * u],
              fill=(110, 71, 59, 140))
    chestnut(d, 84 * u, 12 * u, 4.6 * u, (224, 122, 95, 165))
    return im.resize((TILE, TILE), Image.LANCZOS)


def make_motif(kind, size=256):
    S = size * SS
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    if kind == "chestnut":
        chestnut(d, c, c * 0.96, S * 0.34, BROWN)
        # 윗면 하이라이트
        d.ellipse([c - S * 0.16, c - S * 0.20, c + S * 0.16, c + S * 0.02],
                  fill=(255, 255, 255, 46))
    elif kind == "heart":
        heart(d, c, c, S * 0.36, APRICOT)
    elif kind == "dot":
        d.ellipse([c - S * 0.12, c - S * 0.12, c + S * 0.12, c + S * 0.12], fill=COCOA)
    return im.resize((size, size), Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    make_tile().save(os.path.join(OUT, "tile.png"))
    for kind in ("chestnut", "heart", "dot"):
        make_motif(kind).save(os.path.join(OUT, f"{kind}.png"))
    print("pattern done →", OUT)


if __name__ == "__main__":
    main()
