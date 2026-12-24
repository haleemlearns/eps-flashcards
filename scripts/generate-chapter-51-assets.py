"""Render Chapter 51 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-51-assets.py /path/to/51.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-51"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 51 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 51.pdf")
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
        save_webp(image, f"source-pages/page-{index + 215}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1590), "hero-accommodation-services.webp")

    # Page 217: four headed drawings (supply room, cleaning tool box, housekeeping cart, and
    # amenities) with their labels, then three of the four related words.
    # The fourth, 객실, is also the page 220 heading, so its card uses that page's drawing.
    supply_room_boxes = [
        (197, 256, 848, 890),  # 비품실/린넨실(리넨실) · supply room/linen room (heading and labeled drawing)
        (231, 565, 497, 753),  # 수건 · towel
        (313, 747, 814, 888),  # 시트 · bed sheet
        (558, 381, 814, 677),  # 목욕 가운 · bathrobe
    ]
    cleaning_tool_boxes = [
        (863, 256, 1514, 890),  # 청소도구함 · cleaning tool box (heading and labeled drawing)
        (945, 341, 1201, 474),  # 방향제 · air freshener
        (863, 497, 1142, 594),  # 마른걸레 · dry cloth
        (909, 588, 1058, 861),  # 대걸레 · mop
        (1309, 554, 1514, 869),  # 플러그를 꽂다/빼다 · to plug in/unplug a plug
    ]
    housekeeping_cart_boxes = [
        (197, 916, 859, 1550),  # 하우스키핑 카트 · housekeeping cart (heading and labeled drawing)
        (423, 1083, 844, 1269),  # 마스터키를 대다/떼다 · to tap/remove a master key
        (501, 1172, 766, 1265),  # 손잡이 · handle
        (357, 1379, 647, 1550),  # 생수 · bottled water
        (609, 1326, 858, 1533),  # 수거함 · collection bin
    ]
    amenity_boxes = [
        (863, 916, 1514, 1550),  # 소모품/어메니티 · consumable/amenity (heading and labeled drawing)
        (883, 1017, 1077, 1271),  # 샴푸 · shampoo
        (1084, 1017, 1293, 1271),  # 린스 · (hair) conditioner
        (1302, 1017, 1495, 1271),  # 바디워시 · body wash
        (883, 1286, 1077, 1530),  # 비누 · soap
        (1084, 1286, 1293, 1530),  # 치약 · toothpaste
        (1302, 1286, 1495, 1530),  # 칫솔 · toothbrush
    ]
    hotel_related_boxes = [
        (220, 1597, 436, 1641),  # 전화선 · phone cord
        (663, 1597, 926, 1641),  # 전동식 · motor operated
        (944, 1597, 1322, 1641),  # 커튼을 치다 · to draw the curtains
    ]

    # Page 220: the guest room heading and drawing, its ten labels, the room amenities heading and its four
    # pictures, then five related words.
    guest_room_boxes = [
        (140, 256, 1461, 1053),  # 객실 · guest room (heading and labeled drawing)
        (1010, 326, 1222, 493),  # 전등 · light
        (144, 470, 438, 622),  # 스위치를 켜다/끄다 · to turn on/off the switch
        (431, 495, 825, 757),  # 시트를 교체하다 · to change the sheets
        (336, 675, 736, 874),  # 이불보 · duvet cover
        (419, 711, 592, 920),  # 얼룩 · stain
        (190, 698, 379, 979),  # 침대보 · bed sheet
        (556, 810, 1008, 1049),  # 쓰레기를 줍다 · to pick up trash
        (1089, 571, 1354, 711),  # 객실 전화기 · room phone
        (1261, 353, 1457, 761),  # 화장대 · dressing table
        (1163, 759, 1457, 1026),  # 미니바 · mini bar
    ]
    room_item_boxes = [
        (144, 1100, 950, 1483),  # 객실 용품 · room amenities (heading and four pictures)
        (188, 1214, 364, 1449),  # 리모컨 · remote control
        (370, 1214, 541, 1449),  # 헤어드라이어 · hair dryer
        (550, 1214, 723, 1449),  # 슬리퍼 · slippers
        (732, 1214, 901, 1449),  # 옷걸이 · hanger
    ]
    room_related_boxes = [
        (1036, 1144, 1177, 1184),  # 스낵 · snacks
        (1036, 1188, 1375, 1228),  # DND 카드 · do not disturb card
        (1036, 1231, 1339, 1271),  # 메이드 보고서 · maid report
        (1036, 1275, 1351, 1316),  # 메이크업 카드 · makeup card
        (1036, 1319, 1385, 1359),  # 가져다 놓다 · to place/put down
    ]
    page_217_boxes = (
        supply_room_boxes + cleaning_tool_boxes + housekeeping_cart_boxes + amenity_boxes + hotel_related_boxes
    )
    page_220_boxes = guest_room_boxes + room_item_boxes + room_related_boxes
    for item_index, box in enumerate(page_217_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch51-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_220_boxes, start=len(page_217_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch51-v{item_index:03d}.webp")

    excerpts = [
        (1, (195, 252, 1516, 897), "vocabulary/supply-room-and-cleaning-tools.webp"),
        (1, (195, 912, 1516, 1660), "vocabulary/housekeeping-cart-and-amenities.webp"),
        (1, (195, 1724, 1516, 2195), "practice/hotel-supplies-sentences.webp"),
        (2, (140, 254, 1461, 804), "grammar/atdaga-pattern.webp"),
        (2, (140, 854, 1461, 1483), "practice/atdaga-conversations.webp"),
        (2, (140, 1525, 1461, 2195), "practice/atdaga-sentences.webp"),
        (3, (195, 114, 1525, 996), "conversation/motor-operated-cart-dialogue.webp"),
        (3, (195, 1015, 1516, 1280), "practice/motor-operated-cart-answer-me.webp"),
        (3, (195, 1349, 1516, 1798), "practice/room-problem-speaking.webp"),
        (3, (195, 1823, 1516, 2183), "pronunciation/sino-korean-rieul-as-nieun.webp"),
        (4, (140, 254, 1461, 1487), "vocabulary/guest-room-and-amenities.webp"),
        (4, (140, 1569, 1461, 2185), "practice/room-cleaning-matching.webp"),
        (5, (195, 254, 1516, 1051), "grammar/banmal.webp"),
        (5, (195, 1083, 1516, 1533), "practice/banmal-sentences.webp"),
        (5, (195, 1565, 1516, 2187), "practice/banmal-speaking.webp"),
        (6, (140, 114, 1470, 1089), "conversation/guest-belongings-dialogue.webp"),
        (6, (140, 1100, 1461, 1326), "practice/guest-belongings-answer-me.webp"),
        (6, (140, 1373, 1461, 1815), "practice/room-check-speaking.webp"),
        (6, (140, 1846, 1461, 2183), "useful-expression/i-will-be-more-careful-next-time.webp"),
        (7, (195, 114, 1516, 1834), "culture/korea-tourist-attractions.webp"),
        (7, (195, 1857, 1516, 2185), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2191), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1451), "listening/eps-topik-listening.webp"),
        (9, (195, 1637, 1516, 2185), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + len(page_217_boxes) + len(page_220_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
