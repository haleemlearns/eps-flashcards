"""Render the supplied Chapter 39 PDF and save source-faithful WebP crops.

Usage: python scripts/generate-chapter-39-assets.py /path/to/39.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The PDF is not copied into the repository; reviewed page scans and crops are
written to public/images/chapter-39/.
"""
from pathlib import Path
import argparse

import pymupdf as fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-39"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 39 source scans and image crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 39.pdf")
    args = parser.parse_args()
    if not args.source_pdf.is_file():
        parser.error(f"source PDF not found: {args.source_pdf}")

    document = fitz.open(args.source_pdf)
    if len(document) != 10:
        parser.error(f"expected ten supplied pages, found {len(document)}")

    pages: list[Image.Image] = []
    for index, pdf_page in enumerate(document, start=1):
        pixmap = pdf_page.get_pixmap(matrix=fitz.Matrix(SCALE, SCALE), alpha=False)
        image = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
        if image.size != (1655, 2341):
            raise ValueError(f"unexpected rendered size on PDF page {index}: {image.size}")
        pages.append(image)
        save_webp(image, f"source-pages/page-{index + 95}.webp")

    # Chapter opener and the three vocabulary sections.
    crop(pages[0], (0, 40, 1655, 1510), "hero-metal-processing.webp")
    crop(pages[1], (170, 65, 1530, 825), "vocabulary/workplace-tools.webp")
    crop(pages[1], (170, 790, 1530, 1410), "vocabulary/workplace-tool-usage.webp")
    crop(pages[4], (110, 70, 1525, 750), "vocabulary/cutting-terms.webp")
    crop(pages[4], (110, 735, 1525, 1315), "vocabulary/welding-terms.webp")
    crop(pages[4], (120, 1295, 1510, 1475), "vocabulary/cutting-welding-related-words.webp")

    # Page 97: eight illustrated tools and eight illustrated tool-use phrases.
    tool_columns = [(450, 700), (710, 960), (970, 1220), (1230, 1490)]
    workplace_tool_boxes = [
        (x1, y1, x2, y2)
        for y1, y2 in [(280, 530), (530, 790)]
        for x1, x2 in tool_columns
    ]
    for item_index, box in enumerate(workplace_tool_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch39-v{item_index:03d}.webp")

    tool_usage_boxes = [
        (x1, y1, x2, y2)
        for y1, y2 in [(850, 1130), (1120, 1400)]
        for x1, x2 in tool_columns
    ]
    for item_index, box in enumerate(tool_usage_boxes, start=9):
        crop(pages[1], box, f"vocabulary/items/ch39-v{item_index:03d}.webp")

    # Page 100: cutting terms (8), welding terms (7), and the blue word strip (8).
    cutting_boxes = [
        (345, 265, 565, 520), (620, 265, 865, 520), (900, 265, 1145, 520), (1185, 265, 1440, 520),
        (340, 515, 620, 730), (605, 515, 890, 730), (895, 515, 1160, 730), (1175, 515, 1425, 720),
    ]
    for item_index, box in enumerate(cutting_boxes, start=17):
        crop(pages[4], box, f"vocabulary/items/ch39-v{item_index:03d}.webp")

    welding_columns = [(345, 555), (560, 780), (785, 1000), (1000, 1215), (1215, 1435)]
    welding_boxes = [(x1, 765, x2, 1015) for x1, x2 in welding_columns]
    welding_boxes.extend([(500, 1020, 840, 1275), (930, 1020, 1210, 1275)])
    for item_index, box in enumerate(welding_boxes, start=25):
        crop(pages[4], box, f"vocabulary/items/ch39-v{item_index:03d}.webp")

    related_word_boxes = [
        (160, 1320, 330, 1365), (370, 1320, 915, 1365), (930, 1320, 1220, 1365),
        (160, 1365, 735, 1410), (750, 1365, 1010, 1410), (1020, 1365, 1240, 1410),
        (160, 1410, 455, 1455), (480, 1410, 800, 1455),
    ]
    for item_index, box in enumerate(related_word_boxes, start=32):
        crop(pages[4], box, f"vocabulary/items/ch39-v{item_index:03d}.webp")

    # Page excerpts keep the printed prompts, examples, and unanswered state.
    excerpts = [
        (1, (100, 1380, 1540, 2215), "practice/workplace-tools-matching.webp"),
        (2, (100, 65, 1540, 900), "grammar/reported-command-pattern.webp"),
        (2, (100, 870, 1540, 1460), "practice/reported-command-picture-dialogues.webp"),
        (2, (100, 1420, 1540, 2220), "practice/reported-command-picture-sentences.webp"),
        (3, (100, 65, 1540, 1070), "conversation/pipe-cutting-dialogue.webp"),
        (3, (100, 1035, 1540, 1300), "practice/pipe-cutting-answer-me.webp"),
        (3, (100, 1275, 1540, 1810), "practice/workplace-tools-speaking.webp"),
        (3, (100, 1785, 1540, 2220), "pronunciation/n-m-tensing-pattern.webp"),
        (4, (100, 1450, 1540, 2220), "practice/cutting-welding-picture-sentences.webp"),
        (5, (100, 65, 1540, 735), "grammar/before-action-pattern.webp"),
        (5, (100, 720, 1540, 1345), "practice/before-action-picture-sentences.webp"),
        (5, (100, 1320, 1540, 2220), "practice/before-action-matching-practice.webp"),
        (6, (100, 65, 1540, 1015), "conversation/welding-process-dialogue.webp"),
        (6, (100, 990, 1540, 1265), "practice/welding-process-answer-me.webp"),
        (6, (100, 1245, 1540, 1795), "practice/welding-process-speaking.webp"),
        (6, (100, 1780, 1540, 2220), "useful-expression/is-that-true.webp"),
        (7, (80, 55, 1580, 1850), "culture/grinder-safety-article.webp"),
        (7, (100, 1820, 1540, 2220), "practice/self-assessment.webp"),
        (8, (75, 55, 1580, 2230), "reading/eps-topik-reading.webp"),
        (9, (75, 55, 1580, 1570), "listening/eps-topik-listening.webp"),
        (9, (90, 1550, 1570, 2225), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 6 + len(workplace_tool_boxes) + len(tool_usage_boxes) + len(cutting_boxes) + len(welding_boxes) + len(related_word_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
