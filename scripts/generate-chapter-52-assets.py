"""Render Chapter 52 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-52-assets.py /path/to/52.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-52"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 52 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 52.pdf")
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
        save_webp(image, f"source-pages/page-{index + 225}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1590), "hero-food-preparation.webp")

    # Page 227: twelve labels around the storeroom drawing (four actions, then eight storage words),
    # the kitchen supplies heading and its six pictures, then five related words.
    stock_handling_boxes = [
        (332, 262, 664, 656),  # 주문서를 확인하다 · to check the order form
        (624, 262, 825, 757),  # 검수하다 · to inspect
        (1017, 563, 1250, 854),  # 개봉하다 · to open
        (1227, 326, 1514, 560),  # 소분하다/나누다 · to divide up/separate
    ]
    storeroom_boxes = [
        (201, 349, 425, 611),  # 냉장 보관 · refrigeration
        (201, 611, 425, 821),  # 냉동 보관 · freezing
        (907, 262, 1127, 510),  # 밀폐용기 · airtight container
        (802, 493, 996, 785),  # 소비 기한 · expiration date
        (1134, 484, 1408, 698),  # 대용량 · bulk
        (1358, 560, 1512, 740),  # 소스 · sauce
        (1330, 735, 1527, 895),  # 통조림 · canned food
        (1161, 687, 1371, 976),  # 식자재 · food ingredients
    ]
    kitchen_supply_boxes = [
        (197, 996, 1514, 1396),  # 주방용품 · kitchen supplies (heading and six pictures)
        (219, 1100, 426, 1377),  # 키친타월 · paper towel
        (433, 1100, 640, 1377),  # 지퍼백 · zipper bag
        (645, 1100, 852, 1377),  # 비닐랩 · plastic wrap
        (859, 1100, 1066, 1377),  # 위생백 · sanitary bag
        (1072, 1100, 1280, 1377),  # 망 · net
        (1285, 1100, 1492, 1377),  # 쿠킹호일 · aluminum foil
    ]
    storage_related_boxes = [
        (219, 1449, 348, 1494),  # 썩다 · to rot
        (367, 1449, 528, 1494),  # 시들다 · to wilt
        (547, 1449, 693, 1494),  # 녹다 · to melt
        (711, 1449, 935, 1494),  # 싹이 나다 · to sprout
        (953, 1449, 1163, 1494),  # 신문지 · newspaper
    ]

    # Page 230: twelve captioned pictures (four food types, then eight food safety words), the kitchen
    # utensils heading and its seven pictures, then six related words.
    food_type_boxes = [
        (164, 258, 456, 518),  # 곡류 · grains
        (492, 258, 783, 518),  # 해산물 · seafood
        (820, 258, 1110, 518),  # 육류 · meats
        (1146, 258, 1437, 518),  # 유제품 · dairy products
    ]
    food_safety_boxes = [
        (164, 526, 456, 785),  # 실온 · room temperature
        (492, 526, 783, 785),  # 부패하다/상하다 · to rot/spoil
        (820, 526, 1110, 785),  # 핏물이 생기다 · to bleed
        (1146, 526, 1437, 785),  # 냄새가 나다 · to smell
        (164, 792, 456, 1051),  # 벌레가 생기다 · to have bugs
        (492, 792, 783, 1051),  # 곰팡이가 피다 · to grow mold
        (820, 792, 1110, 1051),  # 세균이 번식하다 · to produce bacteria
        (1146, 792, 1437, 1051),  # 식중독에 걸리다 · to get food poisoning
    ]
    utensil_boxes = [
        (142, 1072, 1459, 1367),  # 주방 도구 · kitchen utensils (heading and seven pictures)
        (164, 1146, 330, 1354),  # 식칼 · knife
        (351, 1146, 513, 1354),  # 도마 · cutting board
        (539, 1146, 693, 1354),  # 국자 · ladle
        (724, 1146, 872, 1354),  # 강판 · grater
        (901, 1146, 1068, 1354),  # 깎기(필러) · peeler
        (1089, 1146, 1250, 1354),  # 뒤집개 · spatula
        (1273, 1146, 1434, 1354),  # 주걱 · rice scoop
    ]
    food_related_boxes = [
        (165, 1402, 304, 1448),  # 개월 · month
        (321, 1402, 405, 1448),  # 쌀 · rice
        (423, 1402, 541, 1448),  # 조개 · clam
        (560, 1402, 702, 1448),  # 치즈 · cheese
        (721, 1402, 912, 1448),  # 손질하다 · to trim
        (931, 1402, 1294, 1448),  # 해동하다/녹이다 · to defrost/melt
    ]
    page_227_boxes = stock_handling_boxes + storeroom_boxes + kitchen_supply_boxes + storage_related_boxes
    page_230_boxes = food_type_boxes + food_safety_boxes + utensil_boxes + food_related_boxes
    for item_index, box in enumerate(page_227_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch52-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_230_boxes, start=len(page_227_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch52-v{item_index:03d}.webp")

    excerpts = [
        (1, (195, 258, 1529, 979), "vocabulary/storeroom-and-ingredients.webp"),
        (1, (195, 994, 1516, 1516), "vocabulary/kitchen-supplies.webp"),
        (1, (195, 1648, 1516, 2185), "practice/ingredient-storage-sentences.webp"),
        (2, (140, 254, 1461, 874), "grammar/should-have-pattern.webp"),
        (2, (140, 939, 1461, 1544), "practice/should-have-conversations.webp"),
        (2, (140, 1578, 1461, 2185), "practice/should-have-speaking.webp"),
        (3, (195, 114, 1525, 1109), "conversation/expired-ingredients-dialogue.webp"),
        (3, (195, 1110, 1516, 1385), "practice/expired-ingredients-answer-me.webp"),
        (3, (195, 1411, 1516, 1798), "practice/food-problem-speaking.webp"),
        (3, (195, 1823, 1516, 2183), "pronunciation/palatalized-final-consonants.webp"),
        (4, (140, 254, 1461, 1060), "vocabulary/food-types-and-safety.webp"),
        (4, (140, 1068, 1461, 1474), "vocabulary/kitchen-utensils.webp"),
        (4, (140, 1527, 1461, 2185), "practice/food-storage-matching.webp"),
        (5, (195, 254, 1516, 821), "grammar/time-since-pattern.webp"),
        (5, (195, 854, 1516, 1392), "practice/time-since-sentences.webp"),
        (5, (195, 1449, 1516, 2185), "practice/time-since-speaking.webp"),
        (6, (140, 114, 1470, 1157), "conversation/defrosting-meat-dialogue.webp"),
        (6, (140, 1163, 1461, 1390), "practice/defrosting-meat-answer-me.webp"),
        (6, (140, 1445, 1461, 1849), "practice/food-delivery-speaking.webp"),
        (6, (140, 1880, 1461, 2183), "useful-expression/seems-like-it-needs-to-be-fixed.webp"),
        (7, (195, 114, 1516, 1849), "culture/k-food-industry.webp"),
        (7, (195, 1857, 1516, 2185), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2094), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1465), "listening/eps-topik-listening.webp"),
        (9, (195, 1603, 1516, 2185), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + len(page_227_boxes) + len(page_230_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
