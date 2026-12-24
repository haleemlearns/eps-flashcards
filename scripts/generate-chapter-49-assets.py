"""Render Chapter 49 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-49-assets.py /path/to/49.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-49"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 49 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 49.pdf")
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
        save_webp(image, f"source-pages/page-{index + 195}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1600), "hero-mineral-resource-development.webp")

    # Page 197: twelve labels on one mine drawing (eight places, then a miner and three
    # vehicles or machines), then four related words.
    tunnel_boxes = [
        (410, 296, 772, 478),  # 갱도 · tunnel
        (816, 254, 1141, 426),  # 갱구 · tunnel entrance
        (1170, 254, 1487, 426),  # 선탄장 · coal washery
        (704, 424, 894, 632),  # 사갱 · shaft
        (885, 439, 1302, 632),  # 수평갱 · horizontal shaft
        (509, 447, 708, 762),  # 수갱 · drainage shaft
        (201, 504, 514, 723),  # 막장/채광장 · mine/mining site
        (1109, 632, 1510, 772),  # 티플링실 · tippling room
        (909, 563, 1229, 738),  # 인차 · mantrip
        (210, 720, 426, 889),  # 광부 · miner
        (568, 733, 791, 858),  # 권양기 · winch
        (1128, 830, 1434, 930),  # 광차 · mine cart
    ]
    tunnel_related_boxes = [
        (217, 978, 366, 1019),  # 일손 · worker
        (378, 978, 576, 1019),  # 탄광 · coal mining
        (588, 978, 705, 1019),  # 석탄 · coal
        (718, 978, 921, 1019),  # 석회석 · limestone
    ]

    # Page 200: eight pictured operations, four pieces of equipment, then three related words.
    operation_boxes = [
        (171, 255, 447, 557),  # 바위에 구멍을 뚫다 · to drill a hole in the rock
        (499, 255, 775, 557),  # 폭약을 설치하다 · to install explosives
        (826, 255, 1102, 557),  # 발파하다/폭파하다 · to blast
        (1154, 255, 1430, 557),  # 버력을 골라내다 · to pick out impurities
        (171, 562, 447, 864),  # 지주를 세우다 · to set up supports
        (499, 562, 775, 864),  # 레일을 깔다 · to lay rails
        (826, 562, 1102, 864),  # 석탄을 부수다/깨다 · to break up coal
        (1154, 562, 1430, 864),  # 석탄을 퍼 올리다 · to scoop up coal
    ]
    equipment_boxes = [
        (171, 868, 447, 1171),  # 착암기 · rock drill
        (499, 868, 775, 1171),  # 함마(해머) · sledgehammer
        (826, 868, 1102, 1171),  # 컨베이어 · conveyor belt
        (1154, 868, 1430, 1171),  # 스크레이퍼 · scraper
    ]
    mining_related_boxes = [
        (162, 1224, 314, 1264),  # 덩어리 · lump
        (328, 1224, 525, 1264),  # 채탄 · coal mining
        (537, 1224, 766, 1264),  # 간격 · space, interval
    ]
    page_197_boxes = tunnel_boxes + tunnel_related_boxes
    page_200_boxes = operation_boxes + equipment_boxes + mining_related_boxes
    for item_index, box in enumerate(page_197_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch49-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_200_boxes, start=len(page_197_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch49-v{item_index:03d}.webp")

    excerpts = [
        (1, (185, 245, 1525, 936), "vocabulary/tunnel-facilities.webp"),
        (1, (185, 1068, 1525, 1562), "practice/tunnel-facilities-matching.webp"),
        (1, (185, 1615, 1525, 2196), "practice/tunnel-facilities-blanks.webp"),
        (2, (130, 108, 1470, 757), "grammar/deon-pattern.webp"),
        (2, (130, 814, 1470, 1309), "practice/deon-word-bank.webp"),
        (2, (130, 1362, 1470, 2149), "practice/deon-picture-conversations.webp"),
        (3, (177, 108, 1529, 999), "conversation/coal-washery-dialogue.webp"),
        (3, (185, 1031, 1529, 1273), "practice/coal-washery-answer-me.webp"),
        (3, (185, 1342, 1529, 1798), "practice/tippling-room-speaking.webp"),
        (3, (185, 1820, 1529, 2187), "pronunciation/hieut-after-final-consonants.webp"),
        (4, (130, 245, 1475, 1176), "vocabulary/mining-and-ore-transport.webp"),
        (4, (130, 1333, 1475, 2189), "practice/mining-picture-conversations.webp"),
        (5, (185, 108, 1525, 649), "grammar/neurago-pattern.webp"),
        (5, (185, 764, 1525, 1298), "practice/neurago-word-bank.webp"),
        (5, (185, 1350, 1525, 2180), "practice/neurago-conversations.webp"),
        (6, (130, 108, 1475, 1066), "conversation/explosives-installation-dialogue.webp"),
        (6, (130, 1081, 1475, 1359), "practice/explosives-installation-answer-me.webp"),
        (6, (130, 1399, 1475, 1856), "practice/rail-repair-speaking.webp"),
        (6, (130, 1876, 1475, 2187), "useful-expression/we-work-well-together.webp"),
        (7, (185, 108, 1529, 1803), "culture/connecting-electric-wires.webp"),
        (7, (185, 1818, 1529, 2187), "practice/self-assessment.webp"),
        (8, (130, 108, 1475, 2134), "reading/eps-topik-reading.webp"),
        (9, (185, 108, 1529, 1483), "listening/eps-topik-listening.webp"),
        (9, (185, 1633, 1529, 2187), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + len(page_197_boxes) + len(page_200_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
