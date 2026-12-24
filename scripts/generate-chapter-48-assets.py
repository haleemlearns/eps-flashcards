"""Render Chapter 48 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-48-assets.py /path/to/48.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-48"
SCALE = 2.78
WEBP_QUALITY = 90
WHITE = (255, 255, 255)


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(
    page: Image.Image,
    box: tuple[int, int, int, int],
    relative_path: str,
    masks: tuple[tuple[tuple[int, int, int, int], tuple[int, int, int]], ...] = (),
) -> None:
    """Save one crop. Masks (page coordinates) blank out the labels of neighboring parts."""
    image = page.crop(box)
    draw = ImageDraw.Draw(image)
    for (left, top, right, bottom), fill in masks:
        draw.rectangle((left - box[0], top - box[1], right - box[0], bottom - box[1]), fill=fill)
    save_webp(image, relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 48 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 48.pdf")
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
        save_webp(image, f"source-pages/page-{index + 185}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1600), "hero-ship-hull-construction.webp")

    # Page 187: seven labeled ship parts, five hull words, four pieces of painting
    # equipment, then seven related words. The three ship sections share one drawing, so
    # each card shows the whole ship with only its own label left visible.
    ship_part_boxes = [
        ((395, 282, 797, 552), (((647, 282, 883, 371), WHITE), ((413, 439, 498, 519), WHITE), ((781, 371, 797, 552), WHITE))),  # 조타실 · wheelhouse
        ((642, 282, 889, 552), ()),  # 선원실 · crew's quarters
        ((296, 433, 620, 554), ()),  # 갑판 · deck
        ((723, 574, 889, 797), ()),  # 프로펠러 · propeller
        ((194, 386, 896, 944), (((413, 439, 498, 519), WHITE), ((744, 712, 876, 791), WHITE), ((458, 858, 622, 938), WHITE), ((722, 858, 886, 938), WHITE))),  # 선수부 · bow section
        ((194, 386, 896, 944), (((413, 439, 498, 519), WHITE), ((744, 712, 876, 791), WHITE), ((203, 858, 360, 938), WHITE), ((722, 858, 886, 938), WHITE))),  # 중앙부 · midsection
        ((194, 386, 896, 944), (((413, 439, 498, 519), WHITE), ((744, 712, 876, 791), WHITE), ((203, 858, 360, 938), WHITE), ((458, 858, 622, 938), WHITE))),  # 선미부 · stern section
    ]
    hull_boxes = [
        ((996, 448, 1420, 730), ()),  # 선체 · hull
        ((1161, 254, 1503, 441), ()),  # 변색 · discoloration
        ((905, 741, 1112, 969), ()),  # 분사하다 · to spray
        ((1114, 741, 1302, 969), ()),  # 균열 · crack
        ((1315, 741, 1501, 969), ()),  # 녹 · rust
    ]
    equipment_boxes = [
        ((226, 1002, 502, 1309), ()),  # 에어 스프레이 건 · air spray gun
        ((554, 1002, 830, 1309), ()),  # 에어리스 스프레이 건 · airless spray gun
        ((882, 1002, 1157, 1309), ()),  # 페인트/도료 호스 · paint hose
        ((1206, 1002, 1485, 1309), ()),  # 에어리스 스프레이 펌프 · airless spray pump
    ]
    painting_related_boxes = [
        ((217, 1343, 385, 1384), ()),  # 물기 · moisture
        ((398, 1343, 573, 1384), ()),  # 부식 · corrosion
        ((586, 1343, 705, 1384), ()),  # 면적 · area
        ((718, 1343, 985, 1384), ()),  # 매끄럽다 · to be smooth
        ((999, 1343, 1234, 1384), ()),  # 마무리하다 · to finish
        ((1246, 1343, 1414, 1384), ()),  # 골고루 · evenly
        ((217, 1386, 508, 1428), ()),  # 금이 가다 · to get cracked
    ]

    # Page 190: nine labels around one scaffold drawing, a photo and three direction
    # drawings, then ten related words.
    scaffold_boxes = [
        ((1158, 364, 1470, 532), ()),  # 안전난간 · safety railing
        ((686, 485, 916, 622), (((682, 621, 772, 622), WHITE),)),  # 장선 · joist
        ((675, 574, 960, 708), (((686, 572, 779, 619), WHITE),)),  # 띳장 · wale
        ((1114, 485, 1465, 655), (((1302, 402, 1467, 493), WHITE),)),  # 작업발판 · work platform
        ((856, 410, 1434, 746), (((1302, 402, 1435, 481), WHITE), ((1281, 572, 1435, 651), WHITE))),  # 가새 · brace
        ((605, 662, 938, 841), (((671, 660, 768, 705), WHITE), ((852, 783, 940, 843), WHITE))),  # 밑받침 철물 · base metal fitting
        ((843, 653, 1035, 867), (((1034, 764, 1037, 867), WHITE),)),  # 밑동잡이 · base stabilizer
        ((933, 519, 1214, 847), (((927, 783, 1031, 850), WHITE),)),  # 비계기둥 · scaffold pole
        ((1086, 649, 1364, 883), (((1081, 764, 1209, 843), WHITE), ((1334, 647, 1368, 741), WHITE))),  # 깔판 · floorboard
    ]
    direction_boxes = [
        ((172, 962, 448, 1264), ()),  # 안전 로프 · safety rope
        ((500, 962, 776, 1264), ()),  # 수평 · horizontal
        ((828, 962, 1103, 1264), ()),  # 수직 · vertical
        ((1154, 962, 1430, 1264), ()),  # 대각선 · diagonal
    ]
    scaffold_related_boxes = [
        ((162, 1303, 344, 1344), ()),  # 안정성 · stability
        ((357, 1303, 540, 1344), ()),  # 지지대 · support
        ((553, 1303, 747, 1344), ()),  # 세우다 · to set up
        ((760, 1303, 982, 1344), ()),  # 임시로 · temporarily
        ((994, 1303, 1310, 1344), ()),  # 구조물 · temporary structure
        ((162, 1347, 338, 1388), ()),  # 능률 · efficiency
        ((351, 1347, 525, 1388), ()),  # 고객 · customer
        ((538, 1347, 684, 1388), ()),  # 품질 · quality
        ((697, 1347, 871, 1388), ()),  # 정기적 · regular
        ((884, 1347, 1085, 1388), ()),  # 고장 · malfunction
    ]
    page_187_boxes = ship_part_boxes + hull_boxes + equipment_boxes + painting_related_boxes
    page_190_boxes = scaffold_boxes + direction_boxes + scaffold_related_boxes
    for item_index, (box, masks) in enumerate(page_187_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch48-v{item_index:03d}.webp", masks)
    for item_index, (box, masks) in enumerate(page_190_boxes, start=len(page_187_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch48-v{item_index:03d}.webp", masks)

    excerpts = [
        (1, (185, 265, 896, 951), "vocabulary/ship-parts.webp"),
        (1, (896, 238, 1520, 980), "vocabulary/hull-surface.webp"),
        (1, (185, 993, 1525, 1313), "vocabulary/painting-equipment.webp"),
        (1, (185, 1485, 1525, 2196), "practice/ship-painting-word-banks.webp"),
        (2, (130, 108, 1470, 885), "grammar/ajida-eojida-pattern.webp"),
        (2, (130, 984, 1470, 1540), "practice/ajida-eojida-sentences.webp"),
        (2, (130, 1587, 1470, 2103), "practice/ajida-eojida-word-bank.webp"),
        (3, (185, 108, 1529, 1006), "conversation/hull-painting-dialogue.webp"),
        (3, (185, 1035, 1529, 1275), "practice/hull-painting-answer-me.webp"),
        (3, (185, 1342, 1529, 1798), "practice/hull-painting-speaking.webp"),
        (3, (185, 1820, 1529, 2187), "pronunciation/hieut-aspiration.webp"),
        (4, (130, 252, 1475, 938), "vocabulary/scaffold-parts.webp"),
        (4, (130, 958, 1475, 1269), "vocabulary/safety-rope-and-directions.webp"),
        (4, (130, 1430, 1475, 2189), "practice/scaffold-parts-matching.webp"),
        (5, (185, 108, 1525, 967), "grammar/deokbune-pattern.webp"),
        (5, (185, 984, 1525, 1505), "practice/deokbune-phrases.webp"),
        (5, (185, 1518, 1525, 2193), "practice/deokbune-sentences.webp"),
        (6, (130, 108, 1475, 1057), "conversation/scaffold-installation-dialogue.webp"),
        (6, (130, 1092, 1475, 1333), "practice/scaffold-installation-answer-me.webp"),
        (6, (130, 1421, 1475, 1860), "practice/scaffold-work-speaking.webp"),
        (6, (130, 1876, 1475, 2187), "useful-expression/please-treat-us.webp"),
        (7, (185, 108, 1529, 1849), "culture/shipbuilding-industry.webp"),
        (7, (185, 1854, 1529, 2187), "practice/self-assessment.webp"),
        (8, (130, 108, 1475, 2081), "reading/eps-topik-reading.webp"),
        (9, (185, 108, 1529, 1474), "listening/eps-topik-listening.webp"),
        (9, (185, 1602, 1529, 2187), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + len(page_187_boxes) + len(page_190_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
