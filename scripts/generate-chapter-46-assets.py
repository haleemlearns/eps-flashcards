"""Render Chapter 46 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-46-assets.py /path/to/46.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-46"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 46 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 46.pdf")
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
        save_webp(image, f"source-pages/page-{index + 165}.webp")

    # Opener and the two complete vocabulary sections.
    crop(pages[0], (0, 30, 1655, 1600), "hero-livestock-management.webp")
    crop(pages[1], (185, 108, 1529, 1322), "vocabulary/feeding-livestock.webp")
    crop(pages[4], (130, 108, 1475, 1701), "vocabulary/barn-cleaning.webp")

    # Page 167: animals and types of farming (the four small animal photos are cropped
    # without their side labels), then feed and equipment, then two related words.
    animal_boxes = [
        (218, 280, 481, 578),      # 소 · cow
        (218, 592, 481, 890),      # 양우 · cattle farming
        (532, 280, 794, 578),      # 돼지 · pig
        (532, 592, 794, 890),      # 양돈 · pig farming
        (846, 280, 1109, 578),     # 닭 · chicken
        (846, 592, 1109, 890),     # 양계 · poultry farming
        (1164, 285, 1355, 420),    # 양 · sheep
        (1164, 441, 1355, 576),    # 오리 · duck
        (1164, 597, 1355, 732),    # 말 · horse
        (1164, 754, 1355, 888),    # 토끼 · rabbit
    ]
    feed_boxes = [
        (195, 930, 458, 1225),     # 사료/먹이 · feed/food
        (477, 930, 739, 1225),     # 짚 · straw
        (759, 930, 1022, 1225),    # 바가지 · bowl with handle
        (1045, 933, 1277, 1031),   # 급이기 · feeder
        (1281, 933, 1513, 1031),   # 사료조 · feed bin
        (1045, 1031, 1277, 1128),  # 급수기 · waterer
        (1281, 1031, 1513, 1128),  # 배합 사료 · compound feed
        (1045, 1128, 1277, 1226),  # 조사료 · coarse forage
        (1281, 1128, 1513, 1226),  # 계량컵 · measuring cup
    ]
    feeding_related_boxes = [
        (217, 1257, 394, 1300),    # 키우다 · to raise
        (408, 1257, 531, 1300),    # 농장 · farm
    ]

    # Page 170: barns and equipment, the six boxes of the cleaning flow chart, then one
    # related word.
    barn_boxes = [
        (163, 298, 552, 653),      # 소 농장/소 축사 · cow farm/cow barn
        (607, 298, 995, 653),      # 돼지 농장/돼지 축사 · pig farm/pig barn
        (1050, 298, 1438, 653),    # 닭 농장/양계장 · chicken farm/poultry house
        (163, 714, 473, 1013),     # 분뇨 · manure
        (485, 714, 794, 1013),     # 분뇨 탱크 · manure tank
        (807, 714, 1117, 1013),    # 건초 · hay
        (1129, 714, 1438, 1013),   # 트랙터 · tractor
    ]
    cleaning_step_boxes = [
        (182, 1146, 548, 1324),    # 소를 다른 우방으로 이동시켜요.
        (629, 1145, 995, 1323),    # 톱밥과 분뇨를 치워요.
        (1053, 1146, 1419, 1324),  # 물청소를 해요.
        (221, 1369, 591, 1551),    # 분무기로 소독약을 뿌려요.
        (636, 1369, 1006, 1551),   # 바닥을 말려요.
        (1053, 1371, 1419, 1549),  # 소를 다시 우방으로 이동시켜요.
    ]
    barn_related_boxes = [
        (162, 1630, 324, 1673),    # 톱밥 · sawdust
    ]
    page_167_boxes = animal_boxes + feed_boxes + feeding_related_boxes
    page_170_boxes = barn_boxes + cleaning_step_boxes + barn_related_boxes
    for item_index, box in enumerate(page_167_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch46-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_170_boxes, start=len(page_167_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch46-v{item_index:03d}.webp")

    excerpts = [
        (1, (185, 1337, 1529, 2190), "practice/feeding-conversations.webp"),
        (2, (130, 108, 1470, 825), "grammar/eun-jeogi-itda-pattern.webp"),
        (2, (130, 861, 1470, 1498), "practice/experience-sentences.webp"),
        (2, (130, 1542, 1470, 2188), "practice/experience-chart-speaking.webp"),
        (3, (185, 108, 1529, 1043), "conversation/feeding-cows-dialogue.webp"),
        (3, (185, 1046, 1529, 1315), "practice/feeding-cows-answer-me.webp"),
        (3, (185, 1375, 1529, 1828), "practice/feeding-speaking.webp"),
        (3, (185, 1851, 1529, 2187), "pronunciation/weak-hieut.webp"),
        (4, (130, 1024, 1470, 1598), "vocabulary/barn-cleaning-steps.webp"),
        (4, (130, 1750, 1470, 2187), "practice/barn-cleaning-text.webp"),
        (5, (185, 108, 1525, 719), "grammar/ge-hada-pattern.webp"),
        (5, (185, 728, 1525, 1434), "practice/ge-hada-sentence-changes.webp"),
        (5, (185, 1448, 1525, 2189), "practice/ge-hada-picture-text.webp"),
        (6, (130, 108, 1475, 1090), "conversation/barn-cleaning-dialogue.webp"),
        (6, (130, 1112, 1475, 1344), "practice/barn-cleaning-answer-me.webp"),
        (6, (130, 1406, 1475, 1858), "practice/barn-work-speaking.webp"),
        (6, (130, 1880, 1475, 2187), "useful-expression/was-everything-okay.webp"),
        (7, (185, 108, 1529, 1763), "culture/meat-consumption.webp"),
        (7, (185, 1776, 1529, 2187), "practice/self-assessment.webp"),
        (8, (130, 108, 1475, 2124), "reading/eps-topik-reading.webp"),
        (9, (185, 108, 1529, 1454), "listening/eps-topik-listening.webp"),
        (9, (185, 1600, 1529, 2187), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 3 + len(page_167_boxes) + len(page_170_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
