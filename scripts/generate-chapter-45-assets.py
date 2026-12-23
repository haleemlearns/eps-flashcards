"""Render Chapter 45 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-45-assets.py /path/to/45.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-45"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 45 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 45.pdf")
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
        save_webp(image, f"source-pages/page-{index + 155}.webp")

    # Opener and the two complete vocabulary sections.
    crop(pages[0], (0, 30, 1655, 1600), "hero-crop-cultivation.webp")
    crop(pages[1], (185, 108, 1529, 1470), "vocabulary/field-crops.webp")
    crop(pages[4], (130, 108, 1475, 1501), "vocabulary/orchard-cultivation.webp")

    # Page 157: labels in the farm scene (paddy side, then field side), the crops grouped
    # by harvesting verb, then ten related words. Scene crops overlap on purpose, so a
    # neighboring figure can show at an edge.
    field_scene_boxes = [
        (202, 759, 772, 1000),     # 논 · paddy
        (377, 243, 613, 417),      # 비닐하우스 · greenhouse
        (245, 437, 552, 669),      # 모판 · seedbed
        (574, 488, 775, 688),      # 파종 상자/육모 상자 · sowing tray/seedling tray
        (202, 677, 441, 883),      # 모내기를 하다 · to plant rice seedlings
        (202, 889, 750, 1074),     # 호스로 물을 대다 · to water with a hose
        (864, 221, 1514, 1075),    # 밭 · field
        (702, 243, 1033, 444),     # 지주대 · support post
        (1260, 302, 1512, 438),    # 울타리망을 설치하다/치다 · to set up/erect a net fence
        (1099, 386, 1342, 574),    # 씨앗을 뿌리다 · to sow seeds
        (1324, 437, 1513, 662),    # 모종을 심다 · to plant seedlings
        (788, 430, 1022, 627),     # 비료 · fertilizer
        (869, 627, 1196, 781),     # 거름을 주다 · to apply fertilizer
        (1063, 602, 1306, 781),    # 삽 · shovel
        (1061, 786, 1249, 967),    # 호미 · hoe
        (1309, 673, 1513, 903),    # 곡괭이 · pickaxe
        (1038, 938, 1513, 1075),   # 경운기 · rotary tiller
    ]
    crop_group_boxes = [
        (199, 1085, 1514, 1463),   # 농작물 · crop
        (199, 1152, 736, 1463),    # 따다 · to pick
        (210, 1220, 380, 1451),    # 고추 · pepper
        (382, 1220, 552, 1451),    # 오이 · cucumber
        (555, 1220, 725, 1451),    # 호박 · pumpkin
        (759, 1152, 1124, 1463),   # 뽑다 · to pull out
        (770, 1220, 940, 1451),    # 배추 · cabbage
        (943, 1220, 1113, 1451),   # 무 · radish
        (1147, 1152, 1513, 1463),  # 캐다 · to dig
        (1158, 1220, 1328, 1451),  # 고구마 · sweet potato
        (1331, 1220, 1501, 1451),  # 감자 · potato
    ]
    field_related_boxes = [
        (218, 1497, 323, 1541),    # 낫 · sickle
        (338, 1497, 551, 1541),    # 고라니 · water deer
        (567, 1497, 703, 1541),    # 잎사귀 · leaf
        (730, 1497, 974, 1541),    # 나뭇가지 · tree branch
        (990, 1497, 1159, 1541),   # 트랙터 · tractor
        (1173, 1497, 1410, 1541),  # 케이블타이 · cable tie
        (217, 1541, 418, 1585),    # 파이다 · to be dug
        (433, 1541, 696, 1585),    # 따 먹다 · to pick and eat
        (711, 1541, 1014, 1585),   # 벼를 베다 · to cut rice stalks
        (1030, 1541, 1266, 1585),  # 넘어지다 · to fall over
    ]

    # Page 160: labels in the orchard scene, seven fruits, then five related words.
    orchard_scene_boxes = [
        (143, 243, 1459, 1167),    # 과수원 · orchard
        (307, 310, 541, 485),      # 봉지를 씌우다 · to cover with a bag
        (404, 381, 618, 651),      # 수확하다 · to harvest
        (523, 590, 717, 723),      # 사다리 · ladder
        (820, 287, 1104, 485),     # 마스크를 쓰다 · to wear a mask
        (807, 362, 1155, 655),     # 농약을 뿌리다 · to spray pesticides
        (1104, 278, 1374, 483),    # 장갑을 끼다 · to wear gloves
        (1155, 436, 1374, 609),    # 예초기 · weed cutter
        (1288, 433, 1458, 613),    # 잡초를 제거하다 · to remove weeds
        (424, 690, 811, 978),      # 나르다 · to carry
        (481, 985, 695, 1149),     # 모으다 · to gather
        (708, 865, 999, 1165),     # 상자에 담다 · to put into a box
        (958, 693, 1421, 1066),    # 트럭에 싣다 · to load onto a truck
    ]
    fruit_boxes = [
        (143, 1158, 1459, 1495),   # 과일 · fruit
        (164, 1253, 332, 1483),    # 복숭아 · peach
        (349, 1253, 516, 1483),    # 참외 · oriental melon
        (532, 1253, 700, 1483),    # 배 · pear
        (717, 1253, 885, 1483),    # 감 · persimmon
        (900, 1253, 1068, 1483),   # 귤 · tangerine
        (1086, 1253, 1253, 1483),  # 블루베리 · blueberry
        (1269, 1253, 1437, 1483),  # 포도 · grape
    ]
    orchard_related_boxes = [
        (162, 1538, 300, 1582),    # 살짝 · lightly
        (315, 1538, 470, 1582),    # 익다 · to ripen
        (486, 1538, 656, 1582),    # 붉다 · to be red
        (672, 1538, 874, 1582),    # 변하다 · to change
        (889, 1538, 1269, 1582),   # 손자국이 남다 · to have handprints
    ]
    page_157_boxes = field_scene_boxes + crop_group_boxes + field_related_boxes
    page_160_boxes = orchard_scene_boxes + fruit_boxes + orchard_related_boxes
    for item_index, box in enumerate(page_157_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch45-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_160_boxes, start=len(page_157_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch45-v{item_index:03d}.webp")

    excerpts = [
        (1, (185, 1633, 1525, 2192), "practice/field-work-sentences.webp"),
        (2, (130, 108, 1470, 863), "grammar/eulkka-hada-pattern.webp"),
        (2, (130, 877, 1470, 1414), "practice/eulkka-hada-conversations.webp"),
        (2, (130, 1434, 1470, 2190), "practice/eulkka-hada-speaking.webp"),
        (3, (185, 108, 1529, 1002), "conversation/damaged-field-dialogue.webp"),
        (3, (185, 1017, 1529, 1256), "practice/damaged-field-answer-me.webp"),
        (3, (185, 1337, 1529, 1785), "practice/field-work-speaking.webp"),
        (3, (185, 1834, 1529, 2171), "pronunciation/nh-lh-hieut-dropping.webp"),
        (4, (130, 1642, 1470, 2190), "practice/orchard-conversations.webp"),
        (5, (185, 108, 1525, 675), "grammar/ji-malgo-pattern.webp"),
        (5, (185, 745, 1525, 1117), "practice/ji-malgo-sentences.webp"),
        (5, (185, 1183, 1525, 2157), "practice/ji-malgo-picture-conversations.webp"),
        (6, (130, 108, 1475, 1123), "conversation/peach-picking-dialogue.webp"),
        (6, (130, 1132, 1475, 1366), "practice/peach-picking-answer-me.webp"),
        (6, (130, 1410, 1475, 1858), "practice/orchard-work-speaking.webp"),
        (6, (130, 1880, 1475, 2187), "useful-expression/i-almost-died.webp"),
        (7, (185, 108, 1529, 1801), "culture/smart-farms.webp"),
        (7, (185, 1816, 1529, 2187), "practice/self-assessment.webp"),
        (8, (130, 108, 1475, 2168), "reading/eps-topik-reading.webp"),
        (9, (185, 108, 1529, 1534), "listening/eps-topik-listening.webp"),
        (9, (185, 1664, 1529, 2187), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 3 + len(page_157_boxes) + len(page_160_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
