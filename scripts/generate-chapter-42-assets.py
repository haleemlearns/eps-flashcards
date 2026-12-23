"""Render Chapter 42 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-42-assets.py /path/to/42.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-42"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 42 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 42.pdf")
    args = parser.parse_args()
    if not args.source_pdf.is_file():
        parser.error(f"source PDF not found: {args.source_pdf}")

    document = pymupdf.open(args.source_pdf)
    if len(document) != 10:
        parser.error(f"expected ten supplied pages, found {len(document)}")

    pages: list[Image.Image] = []
    for index, pdf_page in enumerate(document, start=1):
        pixmap = pdf_page.get_pixmap(matrix=pymupdf.Matrix(SCALE, SCALE), alpha=False)
        image = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
        if image.size != (1655, 2341):
            raise ValueError(f"unexpected rendered size on PDF page {index}: {image.size}")
        pages.append(image)
        save_webp(image, f"source-pages/page-{index + 125}.webp")

    # Opener and the two complete vocabulary pages.
    crop(pages[0], (0, 30, 1655, 1600), "hero-furniture-making.webp")
    crop(pages[1], (90, 75, 1555, 1340), "vocabulary/furniture-making-preparations.webp")
    crop(pages[4], (90, 75, 1555, 1300), "vocabulary/furniture-sanding-painting.webp")

    # Page 127: wood dimensions, measuring units, five tools, and two related terms.
    preparation_boxes = [
        (190, 250, 480, 360),   # 원목/목재 · hardwood
        (550, 405, 695, 485),   # 길이 · length
        (220, 680, 385, 760),   # 폭 · width
        (510, 785, 690, 865),   # 두께 · thickness
        (815, 345, 1065, 455),  # 센티미터 · centimeters
        (1060, 345, 1310, 455), # 밀리미터 · millimeters
        (1220, 780, 1360, 855), # 인치 · inch
        (185, 900, 465, 1210),  # 테이블톱과 날물 · table saw and saw blade
        (460, 900, 720, 1210),  # 그라인더 · grinder
        (720, 900, 985, 1210),  # 대패 · plane
        (980, 900, 1255, 1210), # 끌 · chisel
        (1250, 900, 1520, 1210),# 클램프 · clamp
        (205, 1230, 575, 1335), # -짜리 · worth (money, time, etc)
        (565, 1230, 900, 1335), # 메모하다 · to take notes
    ]
    for item_index, box in enumerate(preparation_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch42-v{item_index:03d}.webp")

    # Page 130: nine finishing actions and the twelve labeled materials/tools.
    sanding_action_boxes = [
        (85, 260, 505, 570),    # 물을 뿌리다
        (640, 260, 1025, 570),  # 샌딩을 하다/사포질을 하다
        (1025, 260, 1460, 570), # 홈을 메우다
        (85, 570, 595, 875),    # 초벌재 to apply a base coat, including the full roller label
        (600, 570, 1035, 875),  # 페인트를 칠하다, including the full paint and brush labels
        (1080, 570, 1475, 875), # 마감재를 칠하다/바르다
        (135, 875, 505, 1175),  # 페인트를 섞다/혼합하다
        (495, 875, 970, 1175),  # 스프레이를 뿌리다
        (1080, 875, 1480, 1175),# 말리다/건조시키다
    ]
    for item_index, box in enumerate(sanding_action_boxes, start=15):
        crop(pages[4], box, f"vocabulary/items/ch42-v{item_index:03d}.webp")

    related_item_boxes = [
        (90, 270, 270, 510),     # 분무기 · sprayer
        (875, 270, 1060, 410),   # 사포 · sandpaper
        (1210, 270, 1490, 420),  # 퍼티헤라 · puttyhera
        (1035, 390, 1190, 495),  # 홈 · groove
        (1280, 390, 1480, 495),  # 퍼티 · putty
        (100, 585, 270, 715),    # 젯소 · gesso
        (380, 660, 610, 795),    # 롤러 · roller
        (565, 585, 745, 735),   # 페인트 · paint, with margin around the complete label
        (860, 590, 1035, 720),  # 붓 · brush
        (1290, 580, 1490, 715), # 바니시 · varnish
        (500, 850, 750, 1020),  # 스프레이 건 · spray gun
        (1275, 850, 1495, 1030),# 열풍기 · hot air fan
        (100, 1200, 575, 1300), # 도색 · painting
    ]
    for item_index, box in enumerate(related_item_boxes, start=24):
        crop(pages[4], box, f"vocabulary/items/ch42-v{item_index:03d}.webp")

    excerpts = [
        (1, (90, 1360, 1550, 2220), "practice/wood-tools-matching.webp"),
        (2, (90, 70, 1550, 870), "grammar/-(eu)lkkabwa-pattern.webp"),
        (2, (90, 870, 1550, 1450), "practice/-(eu)lkkabwa-word-bank.webp"),
        (2, (90, 1450, 1550, 2220), "practice/-(eu)lkkabwa-conversations.webp"),
        (3, (90, 65, 1550, 1035), "conversation/furniture-preparations-dialogue.webp"),
        (3, (90, 1035, 1550, 1270), "practice/furniture-preparations-answer-me.webp"),
        (3, (90, 1320, 1550, 1790), "practice/furniture-preparations-speaking.webp"),
        (3, (90, 1780, 1550, 2220), "pronunciation/compound-sai-siot-tensing.webp"),
        (4, (90, 1300, 1550, 2220), "practice/furniture-sanding-painting-conversations.webp"),
        (5, (90, 70, 1550, 930), "grammar/neunyao-(eu)nyago-pattern.webp"),
        (5, (90, 930, 1550, 1450), "practice/neunyao-question-reporting-rewrite.webp"),
        (5, (90, 1450, 1550, 2220), "practice/neunyao-question-reporting-speaking.webp"),
        (6, (80, 65, 1560, 1055), "conversation/furniture-painting-dialogue.webp"),
        (6, (90, 1040, 1550, 1285), "practice/furniture-painting-answer-me.webp"),
        (6, (90, 1335, 1550, 1815), "practice/furniture-painting-speaking.webp"),
        (6, (90, 1810, 1550, 2220), "useful-expression/extremely-busy.webp"),
        (7, (70, 60, 1580, 1820), "culture/built-in-furniture.webp"),
        (7, (130, 1820, 1530, 2180), "practice/self-assessment.webp"),
        (8, (70, 60, 1580, 2230), "reading/eps-topik-reading.webp"),
        (9, (70, 60, 1580, 1570), "listening/eps-topik-listening.webp"),
        (9, (85, 1560, 1570, 2230), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 3 + len(preparation_boxes) + len(sanding_action_boxes) + len(related_item_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
