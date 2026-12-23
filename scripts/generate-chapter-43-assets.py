"""Render Chapter 43 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-43-assets.py /path/to/43.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-43"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 43 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 43.pdf")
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
        save_webp(image, f"source-pages/page-{index + 135}.webp")

    # Opener and the two complete vocabulary sections.
    crop(pages[0], (0, 30, 1655, 1600), "hero-building-construction.webp")
    crop(pages[1], (185, 110, 1525, 1375), "vocabulary/rebar-reinforcement.webp")
    crop(pages[4], (130, 110, 1470, 1555), "vocabulary/formwork-assembly.webp")

    # Page 137: twelve pictured terms in a 4 x 3 grid, then eleven related words.
    rebar_boxes = [
        (225, 252, 505, 558),    # 철근 · rebar
        (552, 252, 832, 558),    # 배근하다 · to arrange rebar
        (880, 252, 1160, 558),   # 물 · water
        (1207, 252, 1487, 558),  # 모래 · sand
        (225, 560, 505, 864),    # 결속선 · binding wire
        (552, 560, 832, 864),    # 결속하다 · to bind/tie
        (880, 560, 1160, 864),   # 시멘트 · cement
        (1207, 560, 1487, 864),  # 자갈 · gravel
        (225, 866, 505, 1172),   # 결속 핸들 · rebar tying handle
        (552, 866, 832, 1172),   # 콘크리트 · concrete
        (880, 866, 1160, 1172),  # 콘크리트 믹서 트럭 · concrete mixer truck
        (1207, 866, 1487, 1172), # 타설하다 · to pour concrete
    ]
    rebar_related_boxes = [
        (214, 1217, 512, 1262),  # 필요하다 · to be necessary
        (517, 1217, 777, 1262),  # 완료하다 · to complete
        (783, 1217, 988, 1262),  # 가져가다 · to take
        (994, 1217, 1197, 1262), # 손전등 · flashlight
        (1204, 1217, 1423, 1262),# 움직이다 · to move
        (214, 1259, 446, 1304),  # 교차점 · intersection
        (451, 1259, 577, 1304),  # 꽉 · tightly
        (582, 1259, 823, 1304),  # 부탁하다 · to request
        (829, 1259, 1227, 1304), # 복잡하다 · to be messy/complicated
        (214, 1300, 568, 1345),  # 다녀오다 · to go and come back
        (574, 1300, 796, 1345),  # 충분히 · sufficiently
    ]

    # Page 140: six pictured terms, two labeled fasteners, then five related words.
    formwork_boxes = [
        (135, 250, 705, 722),    # 건물을 짓다 · to build a building
        (135, 742, 705, 1214),   # 공사장 · construction site
        (790, 288, 1420, 560),   # 거푸집 · formwork
        (790, 565, 1420, 836),   # 거푸집을 설치하다 · to assemble formwork
        (790, 842, 1420, 1112),  # 체결하다 · to bind/fasten
        (790, 1118, 1420, 1388), # 하중을 받다 · to get under pressure
        (808, 868, 1072, 1090),  # 플랫 타이 · flat tie
        (960, 868, 1176, 1090),  # 웨지 핀 · wedge pin
    ]
    formwork_related_boxes = [
        (159, 1476, 320, 1522),  # 기둥 · column
        (325, 1476, 591, 1522),  # 사라지다 · to disappear
        (596, 1476, 838, 1522),  # 철거하다 · to remove
        (843, 1476, 1048, 1522), # 마주 · face to face
        (1053, 1476, 1150, 1522),# 양 · bi-
    ]
    page_137_boxes = rebar_boxes + rebar_related_boxes
    page_140_boxes = formwork_boxes + formwork_related_boxes
    for item_index, box in enumerate(page_137_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch43-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_140_boxes, start=len(page_137_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch43-v{item_index:03d}.webp")

    excerpts = [
        (1, (185, 1390, 1525, 2195), "practice/rebar-picture-sentences.webp"),
        (2, (130, 110, 1470, 835), "grammar/eul-tende-pattern.webp"),
        (2, (130, 835, 1470, 1310), "practice/eul-tende-sentences.webp"),
        (2, (130, 1325, 1470, 2205), "practice/eul-tende-conversations.webp"),
        (3, (185, 110, 1530, 985), "conversation/rebar-tying-dialogue.webp"),
        (3, (185, 1010, 1530, 1255), "practice/rebar-tying-answer-me.webp"),
        (3, (185, 1340, 1530, 1795), "practice/rebar-tying-speaking.webp"),
        (3, (185, 1810, 1530, 2190), "pronunciation/sino-korean-rieul-tensing.webp"),
        (4, (130, 1575, 1470, 2205), "practice/formwork-word-bank.webp"),
        (5, (185, 110, 1530, 905), "grammar/eulgeolyo-pattern.webp"),
        (5, (185, 915, 1530, 1690), "practice/eulgeolyo-conversations.webp"),
        (5, (185, 1700, 1530, 2195), "practice/eulgeolyo-picture-speaking.webp"),
        (6, (130, 110, 1475, 1030), "conversation/formwork-assembly-dialogue.webp"),
        (6, (130, 1070, 1475, 1395), "practice/formwork-assembly-answer-me.webp"),
        (6, (130, 1435, 1475, 1855), "practice/formwork-assembly-speaking.webp"),
        (6, (130, 1870, 1475, 2190), "useful-expression/watch-and-follow-along.webp"),
        (7, (185, 110, 1530, 640), "culture/heavy-machinery-overview.webp"),
        (7, (185, 640, 1530, 1018), "culture/civil-engineering-equipment.webp"),
        (7, (185, 1015, 1530, 1406), "culture/transportation-equipment.webp"),
        (7, (185, 1405, 1530, 1812), "culture/paving-equipment.webp"),
        (7, (185, 1815, 1530, 2190), "practice/self-assessment.webp"),
        (8, (130, 110, 1475, 2205), "reading/eps-topik-reading.webp"),
        (9, (185, 110, 1530, 1410), "listening/eps-topik-listening.webp"),
        (9, (185, 1660, 1530, 2190), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 3 + len(page_137_boxes) + len(page_140_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
