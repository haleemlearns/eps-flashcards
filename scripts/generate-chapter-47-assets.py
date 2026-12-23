"""Render Chapter 47 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-47-assets.py /path/to/47.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-47"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 47 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 47.pdf")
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
        save_webp(image, f"source-pages/page-{index + 175}.webp")

    # Opener and the two complete vocabulary sections.
    crop(pages[0], (0, 30, 1655, 1600), "hero-coastal-fishery-and-aquaculture.webp")
    crop(pages[1], (185, 108, 1529, 1640), "vocabulary/fishery-tools-and-activities.webp")
    crop(pages[4], (130, 108, 1475, 1328), "vocabulary/aquaculture.webp")

    # Page 177: twelve fishery tools, four fishery activities, then four related words.
    tool_boxes = [
        (225, 331, 503, 591),      # 그물 · fishing net
        (553, 331, 831, 591),      # 통발 · fish trap
        (880, 331, 1158, 591),     # 양망기 · net hauler
        (1207, 331, 1485, 591),    # 밧줄 · rope
        (225, 598, 503, 858),      # 차광막 · shade cloth
        (553, 598, 831, 858),      # 닻 · anchor
        (880, 598, 1158, 858),     # 부표 · buoy
        (1207, 598, 1485, 858),    # 바늘대 · netting needle
        (225, 865, 503, 1125),     # 뜰채 · hand net
        (553, 865, 831, 1125),     # 바구니 · basket
        (880, 865, 1158, 1125),    # 낚시 바늘 · fishing hook
        (1207, 865, 1485, 1125),   # 고압 분사기 · pressure washer
    ]
    activity_boxes = [
        (225, 1239, 503, 1501),    # 끌어올리다 · to pull up
        (553, 1239, 831, 1501),    # 세척하다 · to clean
        (880, 1239, 1158, 1501),   # 건조하다/말리다 · to dry
        (1207, 1239, 1485, 1501),  # (그물을) 수선하다 · to mend (a net)
    ]
    fishery_related_boxes = [
        (217, 1565, 341, 1609),    # 갑판 · deck
        (355, 1565, 615, 1609),    # 흔들리다 · to be shaken
        (630, 1565, 858, 1609),    # 찢어지다 · to be torn
        (873, 1565, 1008, 1609),   # 물고기 · fish
    ]

    # Page 180: six pictured places, animals, and equipment, four pictured tasks (some
    # labels are wider or taller than their picture), then eight related words.
    aquaculture_boxes = [
        (202, 256, 526, 534),      # 양식장 · aquaculture farm
        (638, 256, 963, 534),      # 수조 · tank
        (1075, 256, 1399, 534),    # 펌프 · pump
        (202, 538, 526, 816),      # 물고기/어류 · fish
        (638, 538, 963, 816),      # 산소 공급기 · oxygen supply system
        (1075, 538, 1399, 816),    # 온도계 · thermometer
        (179, 837, 441, 1167),     # 어류 상태를 확인하다 · to check the condition of the fish
        (505, 837, 768, 1139),     # 사료를 주다 · to feed the fish
        (819, 837, 1110, 1139),    # 수질을 측정하다 · to check the water quality
        (1161, 837, 1422, 1139),   # 어류를 선별하다 · to sort fish
    ]
    aquaculture_related_boxes = [
        (163, 1213, 354, 1254),    # 추가하다 · to add
        (369, 1213, 617, 1254),    # 꼬이다 · to get tangled
        (638, 1213, 866, 1254),    # 접히다 · to be folded
        (880, 1213, 1114, 1254),   # 대비하다 · to prepare
        (1129, 1213, 1412, 1254),  # 유통기한 · expiration date
        (163, 1257, 318, 1299),    # 예비용 · spare
        (332, 1257, 694, 1299),    # 산소 농도 · oxygen concentration
        (709, 1257, 927, 1299),    # 보고하다 · to report
    ]
    page_177_boxes = tool_boxes + activity_boxes + fishery_related_boxes
    page_180_boxes = aquaculture_boxes + aquaculture_related_boxes
    for item_index, box in enumerate(page_177_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch47-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_180_boxes, start=len(page_177_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch47-v{item_index:03d}.webp")

    excerpts = [
        (1, (185, 1158, 1529, 1523), "vocabulary/fishery-activities.webp"),
        (1, (185, 1695, 1529, 2189), "practice/fishery-tools-matching.webp"),
        (2, (130, 108, 1470, 834), "grammar/neun-dongane-pattern.webp"),
        (2, (130, 865, 1470, 1631), "practice/dongane-sentences.webp"),
        (2, (130, 1675, 1470, 2196), "practice/dongane-word-bank.webp"),
        (3, (185, 108, 1529, 914), "conversation/net-cleaning-dialogue.webp"),
        (3, (185, 938, 1529, 1178), "practice/net-cleaning-answer-me.webp"),
        (3, (185, 1342, 1529, 1798), "practice/fishery-work-speaking.webp"),
        (3, (185, 1851, 1529, 2187), "pronunciation/hieut-before-nieun.webp"),
        (4, (130, 1344, 1475, 2189), "practice/aquaculture-conversations.webp"),
        (5, (185, 108, 1525, 653), "grammar/giro-hada-pattern.webp"),
        (5, (185, 671, 1525, 1485), "practice/giro-hada-sentences.webp"),
        (5, (185, 1531, 1525, 2187), "practice/giro-hada-matching.webp"),
        (6, (130, 108, 1475, 1090), "conversation/pump-installation-dialogue.webp"),
        (6, (130, 1117, 1475, 1390), "practice/pump-installation-answer-me.webp"),
        (6, (130, 1454, 1475, 1882), "practice/aquaculture-work-speaking.webp"),
        (6, (130, 1900, 1475, 2187), "useful-expression/shall-we-have-a-drink.webp"),
        (7, (185, 108, 1529, 1845), "culture/aquaculture-industry.webp"),
        (7, (185, 1887, 1529, 2187), "practice/self-assessment.webp"),
        (8, (130, 108, 1475, 2163), "reading/eps-topik-reading.webp"),
        (9, (185, 108, 1529, 1461), "listening/eps-topik-listening.webp"),
        (9, (185, 1631, 1529, 2187), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 3 + len(page_177_boxes) + len(page_180_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
