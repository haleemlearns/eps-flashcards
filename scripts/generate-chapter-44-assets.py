"""Render Chapter 44 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-44-assets.py /path/to/44.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-44"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 44 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 44.pdf")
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
        save_webp(image, f"source-pages/page-{index + 145}.webp")

    # Opener and the two complete vocabulary sections.
    crop(pages[0], (0, 30, 1655, 1600), "hero-civil-engineering.webp")
    crop(pages[1], (185, 110, 1525, 1378), "vocabulary/dredging.webp")
    crop(pages[4], (130, 110, 1470, 1300), "vocabulary/water-supply-sewage.webp")

    # Page 147: eleven pictured terms in a four-column grid, then fourteen related words.
    dredging_boxes = [
        (225, 252, 505, 558),    # 흙/토사 · soil/sediment
        (552, 252, 832, 558),    # 침전물 · silt
        (880, 252, 1160, 558),   # 수로 · waterway
        (1207, 252, 1487, 558),  # 준설하다 · to dredge
        (225, 560, 505, 864),    # 쌓이다 · to pile up
        (552, 560, 832, 864),    # 퍼내다 · to excavate
        (880, 560, 1160, 864),   # 제거하다/긁어내다 · to remove/scrape off
        (1207, 560, 1487, 864),  # 토사를 처리하다 · to handle sediment
        (225, 866, 505, 1172),   # 빨아들이다/흡입하다 · to suck up
        (552, 866, 832, 1172),   # 물을 뿌리다 · to spray water
        (880, 866, 1160, 1172),  # 물을 빼다 · to drain water
    ]
    dredging_related_boxes = [
        (214, 1217, 368, 1262),  # 하천 · stream
        (374, 1217, 600, 1262),  # 고압 · high pressure
        (606, 1217, 738, 1262),  # 호스 · hose
        (744, 1217, 991, 1262),  # 딱딱하다 · to be hard
        (999, 1217, 1234, 1262), # 미루다 · to postpone
        (1240, 1217, 1395, 1262),# 구역 · district
        (214, 1261, 413, 1306),  # 나누다 · to divide
        (419, 1261, 679, 1306),  # 주문량 · order quantity
        (685, 1261, 866, 1306),  # 흐르다 · to flow
        (872, 1261, 1028, 1306), # 어서 · quickly
        (1034, 1261, 1316, 1306),# 그동안 · in the meantime
        (214, 1305, 448, 1350),  # 부드럽다 · to be soft
        (454, 1305, 597, 1350),  # 펌프 · pump
        (603, 1305, 788, 1350),  # 굳다 · to harden
    ]

    # Page 150: six framed construction steps, four drawings below, then seven related words.
    water_system_boxes = [
        (195, 262, 533, 547),    # 땅을 파다(터파기) · to excavate the ground
        (632, 262, 970, 547),    # 관을 배치하다 · to place the pipes
        (1068, 262, 1406, 547),  # 관을 연결하다 · to connect the pipes
        (195, 548, 533, 830),    # 채우다 · to fill up
        (632, 548, 970, 830),    # 메우다 · to fill in
        (1068, 548, 1406, 830),  # 다지다 · to compact
        (170, 853, 449, 1146),   # 흙을 깎다(절토) · to cut the soil
        (497, 853, 776, 1146),   # 흙을 쌓다(성토) · to pile the soil
        (824, 853, 1103, 1146),  # 균열이 생기다 · to have cracks
        (1152, 853, 1431, 1146), # 누수가 발생하다 · to have leaks
    ]
    water_system_related_boxes = [
        (159, 1181, 379, 1226),  # 주위 · surroundings
        (386, 1181, 564, 1226),  # 가까이 · nearby
        (570, 1181, 758, 1226),  # 제자리 · in place
        (766, 1181, 905, 1226),  # 너비 · width
        (913, 1181, 1150, 1226), # 되메우기 · backfilling
        (159, 1225, 493, 1270),  # 진행되다 · to have progressed
        (501, 1225, 782, 1270),  # 핸드 램머 · hand rammer
    ]
    page_147_boxes = dredging_boxes + dredging_related_boxes
    page_150_boxes = water_system_boxes + water_system_related_boxes
    for item_index, box in enumerate(page_147_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch44-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_150_boxes, start=len(page_147_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch44-v{item_index:03d}.webp")

    excerpts = [
        (1, (185, 1395, 1525, 2200), "practice/dredging-conversations.webp"),
        (2, (130, 110, 1470, 930), "grammar/ayagess-pattern.webp"),
        (2, (130, 935, 1470, 1512), "practice/ayagess-conversations.webp"),
        (2, (130, 1514, 1470, 2195), "practice/ayagess-matching.webp"),
        (3, (185, 110, 1530, 1040), "conversation/dredging-dialogue.webp"),
        (3, (185, 1062, 1530, 1310), "practice/dredging-answer-me.webp"),
        (3, (185, 1375, 1530, 1832), "practice/dredging-speaking.webp"),
        (3, (185, 1845, 1530, 2190), "pronunciation/hieut-dropping.webp"),
        (4, (130, 1310, 1470, 2200), "practice/water-supply-picture-conversations.webp"),
        (5, (185, 110, 1530, 645), "grammar/dorok-pattern.webp"),
        (5, (185, 660, 1530, 1375), "practice/dorok-sentences.webp"),
        (5, (185, 1400, 1530, 2200), "practice/dorok-sentence-changes.webp"),
        (6, (130, 110, 1475, 962), "conversation/water-supply-dialogue.webp"),
        (6, (130, 985, 1475, 1305), "practice/water-supply-answer-me.webp"),
        (6, (130, 1395, 1475, 1858), "practice/water-supply-speaking.webp"),
        (6, (130, 1870, 1475, 2190), "useful-expression/feel-so-sorry.webp"),
        (7, (185, 110, 1530, 1810), "culture/large-scale-civil-engineering.webp"),
        (7, (185, 1815, 1530, 2190), "practice/self-assessment.webp"),
        (8, (130, 110, 1475, 2205), "reading/eps-topik-reading.webp"),
        (9, (185, 110, 1530, 1475), "listening/eps-topik-listening.webp"),
        (9, (185, 1595, 1530, 2190), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 3 + len(page_147_boxes) + len(page_150_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
