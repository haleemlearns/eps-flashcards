"""Render the supplied Chapter 40 PDF and save source-faithful WebP crops.

Usage: python scripts/generate-chapter-40-assets.py /path/to/40.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The PDF is not copied into the repository; reviewed page scans and crops are
written to public/images/chapter-40/.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-40"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(
    page: Image.Image,
    box: tuple[int, int, int, int],
    relative_path: str,
    masks: tuple[tuple[int, int, int, int], ...] = (),
) -> None:
    image = page.crop(box)
    if masks:
        draw = ImageDraw.Draw(image)
        for mask in masks:
            draw.rectangle(mask, fill=(255, 255, 255))
    save_webp(image, relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 40 source scans and image crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 40.pdf")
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
        save_webp(image, f"source-pages/page-{index + 105}.webp")

    # Chapter opener and the two vocabulary spreads.
    crop(pages[0], (0, 30, 1655, 1580), "hero-plastic-rubber-molding.webp")
    crop(pages[1], (105, 90, 1540, 650), "vocabulary/mixing-terms.webp")
    crop(pages[1], (105, 640, 1540, 1350), "vocabulary/measuring-terms.webp")
    crop(pages[1], (105, 1350, 1540, 1470), "vocabulary/mixing-measuring-related-words.webp")
    crop(pages[4], (105, 150, 1540, 805), "vocabulary/product-defects.webp")
    crop(pages[4], (105, 800, 1540, 1370), "vocabulary/product-defect-actions.webp")
    crop(pages[4], (105, 1365, 1540, 1445), "vocabulary/product-defect-related-words.webp")

    # Page 107: sixteen illustrated/labelled source vocabulary entries.
    mixing_measuring_boxes = [
        (575, 265, 1040, 345),  # 혼합하다 / to mix
        (355, 350, 665, 630),   # 원재료 / raw material
        (700, 350, 1010, 630),  # 첨가제 / additive
        (1035, 350, 1370, 630), # 혼합기 / mixer
        (575, 660, 1040, 750),  # 측정하다 / to measure
        (235, 765, 505, 1030),  # 접시 저울 / pan scale
        (565, 765, 830, 1030),  # 전자 저울 / electronic scale
        (850, 765, 1220, 1030), # 무게를 재다, 중량을 측정하다
        (1220, 765, 1430, 895), # 가로 / width
        (1340, 810, 1510, 1015),# 세로 / vertical length
        (235, 1045, 505, 1315),# 자 / ruler
        (565, 1045, 830, 1315),# 줄자 / tape measure
        (865, 1045, 1165, 1315),# 버니어 캘리퍼스
        (1200, 1045, 1455, 1315),# 길이를 측정하다
        (180, 1360, 350, 1425),# 비율 / ratio
        (360, 1360, 560, 1425),# 투입하다 / to insert
    ]
    for item_index, box in enumerate(mixing_measuring_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch40-v{item_index:03d}.webp")

    # Page 110: seven defect terms, eight actions, five related words.
    defect_boxes = [
        (430, 265, 700, 500),   # 검사하다
        (685, 265, 1085, 500),  # 불량품이 나오다
        (1100, 265, 1370, 500), # 휘다
        (320, 505, 610, 785),   # 성형이 덜 되다
        (635, 505, 865, 785),   # 깨지다
        (890, 505, 1125, 785), # 검은 점이 생기다
        (1135, 505, 1380, 785),# 검은 줄이 생기다
    ]
    for item_index, box in enumerate(defect_boxes, start=17):
        crop(pages[4], box, f"vocabulary/items/ch40-v{item_index:03d}.webp")

    action_boxes = [
        (565, 815, 825, 1050),  # 작동을 중지하다
        (955, 815, 1210, 1050), # 살펴보다
        (325, 1040, 500, 1315), # 압력
        (515, 1040, 690, 1315), # 압력을 낮추다
        (705, 1040, 880, 1315), # 압력을 높이다
        (855, 1048, 1070, 1340), # 온도를 조절하다
        (1045, 1048, 1245, 1340),# 온도를 낮추다
        (1255, 1048, 1460, 1340),# 온도를 높이다
    ]
    action_crop_masks = {
        # These neighboring printed cells touch; mask their clipped remnants while
        # retaining the complete temperature icon and label in each crop.
        29: ((0, 0, 49, 169), (0, 170, 29, 280)),
        30: ((0, 0, 39, 169), (0, 170, 24, 280)),
    }
    for item_index, box in enumerate(action_boxes, start=24):
        crop(
            pages[4],
            box,
            f"vocabulary/items/ch40-v{item_index:03d}.webp",
            action_crop_masks.get(item_index, ()),
        )

    related_boxes = [
        (120, 1365, 330, 1435),
        (325, 1365, 655, 1435),
        (655, 1365, 825, 1435),
        (825, 1365, 995, 1435),
        (990, 1365, 1460, 1435),
    ]
    for item_index, box in enumerate(related_boxes, start=32):
        crop(pages[4], box, f"vocabulary/items/ch40-v{item_index:03d}.webp")

    # Page excerpts retain printed prompts, examples, and unanswered state.
    excerpts = [
        (1, (90, 1460, 1550, 2220), "practice/mixing-measuring-matching.webp"),
        (2, (90, 150, 1550, 830), "grammar/instead-of-pattern.webp"),
        (2, (90, 830, 1550, 1350), "practice/instead-of-word-bank.webp"),
        (2, (90, 1325, 1550, 2220), "practice/instead-of-picture-sentences.webp"),
        (3, (85, 80, 1560, 1000), "conversation/mixing-measuring-dialogue.webp"),
        (3, (90, 990, 1550, 1280), "practice/mixing-measuring-answer-me.webp"),
        (3, (90, 1320, 1550, 1780), "practice/mixing-measuring-speaking.webp"),
        (3, (90, 1810, 1550, 2220), "pronunciation/adnominal-r-tensing.webp"),
        (4, (90, 1480, 1550, 2220), "practice/product-defects-picture-dialogues.webp"),
        (5, (90, 145, 1550, 620), "grammar/speculation-pattern.webp"),
        (5, (90, 610, 1550, 1120), "practice/speculation-picture-sentences.webp"),
        (5, (90, 1080, 1550, 2220), "practice/speculation-conversation-completion.webp"),
        (6, (85, 80, 1560, 960), "conversation/product-defects-dialogue.webp"),
        (6, (90, 940, 1550, 1240), "practice/product-defects-answer-me.webp"),
        (6, (90, 1300, 1550, 1800), "practice/product-defects-speaking.webp"),
        (6, (90, 1800, 1550, 2220), "useful-expression/put-it-anywhere.webp"),
        (7, (75, 65, 1580, 1850), "culture/eco-friendly-energy.webp"),
        (7, (90, 1840, 1550, 2230), "practice/self-assessment.webp"),
        (8, (70, 60, 1580, 2230), "reading/eps-topik-reading.webp"),
        (9, (70, 60, 1580, 1590), "listening/eps-topik-listening.webp"),
        (9, (85, 1570, 1570, 2230), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 7 + len(mixing_measuring_boxes) + len(defect_boxes) + len(action_boxes) + len(related_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
