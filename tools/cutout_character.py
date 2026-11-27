"""
쿠리만쥬(밤만쥬) 누끼 추출 — 우동 먹는 쿠리만쥬 + 통나무 상 본체만 깔끔하게 분리

입력: 전달받은 일러스트 원본 (베이지 단색 배경)
출력:
  assets/kurimanju_mascot.png   투명 PNG (전신 · 통나무 상 포함, 4배 업스케일)
  assets/kurimanju_icon.png     얼굴 아이콘 512px (헤더/트레이용)
  assets/kurimanju_icon_256.png
  assets/app_icon.ico           Windows ICO (16~256)

배경의 누런 버터색(#E8D1A7)은 결과물 어디에도 남기지 않는다.
"""
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")
SRC = os.path.join(
    ROOT, "..", "..", "attachments", "2026-11-27",
    "IMG_6078-d305fbaefa304f11ab13737020588fff.jpg",
)
SCALE = 4  # 340px 원본 → 1360px


def background_color(rgb: np.ndarray) -> np.ndarray:
    """가장자리 픽셀 평균으로 단색 배경색 추정 (JPEG 노이즈 흡수)"""
    h, w = rgb.shape[:2]
    band = np.concatenate([
        rgb[0:3].reshape(-1, 3), rgb[h - 3:h].reshape(-1, 3),
        rgb[:, 0:3].reshape(-1, 3), rgb[:, w - 3:w].reshape(-1, 3),
    ])
    return np.median(band, axis=0)


def figure_mask(rgb: np.ndarray, bg: np.ndarray, tol: float = 15.0) -> np.ndarray:
    """배경색과의 색 거리로 실루엣 추출 → 자잘한 점 제거 → 내부 구멍 메우기"""
    d = np.sqrt(((rgb - bg) ** 2).sum(axis=2))
    fg = (d > tol).astype(np.uint8)
    # 안티에일리어싱/노이즈로 생긴 1~2px 점 제거
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lbl, stats, _ = cv2.connectedComponentsWithStats(fg, 8)
    keep = np.zeros_like(fg)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 40:
            keep[lbl == i] = 1
    # 몸통 안쪽의 배경색과 비슷한 픽셀(음영)이 뚫리지 않도록 구멍 메우기
    keep = ndimage.binary_fill_holes(keep).astype(np.uint8)
    return keep


def main():
    bgr = cv2.imread(SRC, cv2.IMREAD_COLOR)
    if bgr is None:
        raise SystemExit(f"원본을 열 수 없습니다: {SRC}")
    # JPEG 링잉(윤곽선 주변 지글거림)을 먼저 제거한 뒤 작업한다
    bgr = cv2.fastNlMeansDenoisingColored(bgr, None, 4, 4, 7, 21)
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32)
    h, w = rgb.shape[:2]
    bg = background_color(rgb)
    print("배경색 추정:", bg.astype(int).tolist())

    m = figure_mask(rgb, bg)

    # 1x 마스크 → 부드러운 알파 (경계 1px 안팎을 완만하게)
    b = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.7)
    t = np.clip((b - 0.40) / 0.30, 0.0, 1.0)
    a1 = t * t * (3.0 - 2.0 * t)  # smoothstep
    a1 = np.clip((a1 - 0.06) / 0.94, 0.0, 1.0)  # 옅은 바깥 안개 제거

    a = cv2.resize(a1, (w * SCALE, h * SCALE), interpolation=cv2.INTER_LANCZOS4)
    a = cv2.GaussianBlur(a, (0, 0), 0.7)

    up = cv2.resize(rgb, (w * SCALE, h * SCALE), interpolation=cv2.INTER_LANCZOS4)

    # 경계(반투명) 픽셀은 '가장 가까운 검은 라인 색'으로 채워 배경 베이지 번짐(헤일로) 제거
    # 라인아트라 외곽선이 검다 → 반투명 테두리가 검게 남아 자연스러운 누끼가 된다
    gray = rgb.mean(axis=2)
    line = (gray < 115) & m.astype(bool)
    if line.sum() < 50:
        line = m.astype(bool)
    _, (iy, ix) = ndimage.distance_transform_edt(~line, return_indices=True)
    F = rgb[iy, ix]
    Fup = cv2.resize(F, (w * SCALE, h * SCALE), interpolation=cv2.INTER_LANCZOS4)
    w_edge = np.clip((0.97 - a) / 0.45, 0.0, 1.0)[:, :, None]
    color = np.clip(up * (1.0 - w_edge) + Fup * w_edge, 0, 255)

    rgba = np.dstack([color, a * 255.0]).astype(np.uint8)
    img = Image.fromarray(rgba, "RGBA")
    img = img.crop(img.getbbox())
    img = img.filter(ImageFilter.UnsharpMask(radius=2.2, percent=40, threshold=2))
    os.makedirs(ASSETS, exist_ok=True)
    img.save(os.path.join(ASSETS, "kurimanju_mascot.png"))
    print("mascot", img.size)

    # ---- 앱 아이콘 (동그라미 화이트 배지 + 쿠리만쥬 전신) ----
    D = 512
    badge = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    badge.paste(Image.new("RGB", (D, D), (0xFF, 0xFF, 0xFF)), (0, 0))
    fig = img.copy()
    sc = (D * 0.90) / fig.height
    fig = fig.resize((max(1, int(fig.width * sc)), max(1, int(fig.height * sc))), Image.LANCZOS)
    badge.alpha_composite(fig, ((D - fig.width) // 2, (D - fig.height) // 2))

    mask = Image.new("L", (D, D), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((0, 0, D - 1, D - 1), fill=255)
    md.ellipse((4, 4, D - 5, D - 5), fill=255)  # 가장자리 여유
    badge.putalpha(mask)
    ring = ImageDraw.Draw(badge)
    ring.ellipse((2, 2, D - 3, D - 3), outline=(230, 219, 211, 255), width=5)

    badge.save(os.path.join(ASSETS, "kurimanju_icon.png"))
    badge.resize((256, 256), Image.LANCZOS).save(
        os.path.join(ASSETS, "kurimanju_icon_256.png"))
    badge.save(
        os.path.join(ASSETS, "app_icon.ico"),
        sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)],
    )
    print("icon done")


if __name__ == "__main__":
    main()
