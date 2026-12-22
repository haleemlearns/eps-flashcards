"""Render the supplied Chapter 37 PDF and save source-faithful WebP crops.

Usage: python scripts/generate-chapter-37-assets.py /path/to/37.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The PDF is not copied into the repository; only reviewed page scans and crops
are written to public/images/chapter-37/.
"""
from pathlib import Path
import argparse

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-37"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 37 source scans and image crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 37.pdf")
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
        save_webp(image, f"source-pages/page-{index + 75}.webp")

    # Chapter opener and both complete, reviewed vocabulary spreads.
    crop(pages[0], (0, 405, 1655, 1400), "hero-machine-processing.webp")
    crop(pages[1], (125, 85, 1525, 1510), "vocabulary/operating-machines.webp")
    crop(pages[1], (190, 1505, 1515, 1625), "vocabulary/operating-machines-related-words.webp")
    crop(pages[4], (125, 85, 1525, 1575), "vocabulary/tools-and-their-uses.webp")
    crop(pages[4], (145, 1578, 1480, 1665), "vocabulary/tools-related-words.webp")

    # Page 77: source cards for operating-machine vocabulary, including the
    # two cards that each print a pair of directional words.
    operating_boxes = [
        (230, 250, 500, 560), (550, 250, 825, 560), (875, 250, 1150, 560), (1200, 250, 1485, 560),
        (230, 560, 500, 870), (550, 560, 825, 870), (875, 560, 1150, 870), (1200, 560, 1485, 870),
        (230, 870, 500, 1175), (550, 870, 825, 1175), (875, 870, 1150, 1175), (1200, 870, 1485, 1175),
        (230, 1175, 500, 1500), (550, 1175, 825, 1500), (875, 1175, 1150, 1500),
    ]
    for item_index, box in enumerate(operating_boxes[:12], start=1):
        crop(pages[1], box, f"vocabulary/items/ch37-v{item_index:03d}.webp")
    # The left/right and up/down headwords share one printed illustration each.
    directional_boxes = {
        13: operating_boxes[12], 14: operating_boxes[12],
        15: operating_boxes[13], 16: operating_boxes[13],
        17: operating_boxes[14],
    }
    for item_index, box in directional_boxes.items():
        crop(pages[1], box, f"vocabulary/items/ch37-v{item_index:03d}.webp")

    # Text-only related-word strips are cropped as isolated word cards.
    operating_related_boxes = [
        (245, 1505, 490, 1565), (500, 1505, 690, 1565), (685, 1505, 980, 1565),
        (985, 1505, 1205, 1565), (1200, 1505, 1435, 1565),
        (245, 1560, 490, 1625), (485, 1560, 750, 1625), (745, 1560, 955, 1625),
    ]
    for item_index, box in enumerate(operating_related_boxes, start=18):
        crop(pages[1], box, f"vocabulary/items/ch37-v{item_index:03d}.webp")

    # Page 80: tools, operations, machines, and their printed source cards.
    tools_boxes = [
        (125, 415, 455, 755), (485, 245, 775, 555), (825, 245, 1140, 555), (1180, 420, 1460, 720),
        (440, 550, 670, 860), (665, 550, 935, 860), (930, 550, 1180, 860),
        (165, 800, 450, 1100), (660, 850, 945, 1150), (1155, 800, 1450, 1100),
        (155, 1170, 405, 1540), (410, 1205, 650, 1540), (675, 1205, 940, 1540),
        (945, 1205, 1220, 1540), (1205, 1205, 1460, 1555),
    ]
    for item_index, box in enumerate(tools_boxes, start=26):
        crop(pages[4], box, f"vocabulary/items/ch37-v{item_index:03d}.webp")
    tools_related_boxes = [
        (160, 1578, 265, 1665), (270, 1578, 440, 1665), (435, 1578, 720, 1665),
        (740, 1578, 880, 1665), (890, 1578, 1090, 1665),
    ]
    for item_index, box in enumerate(tools_related_boxes, start=41):
        crop(pages[4], box, f"vocabulary/items/ch37-v{item_index:03d}.webp")

    # Focused page excerpts keep block illustrations legible while the full
    # source-page scans remain available alongside them.
    crops = [
        (1, (125, 1680, 1520, 2230), "practice/operating-machines-conversation-practice.webp"),
        (2, (120, 205, 1500, 835), "grammar/even-if-pattern.webp"),
        (2, (120, 865, 1500, 1370), "grammar/even-if-sentence-practice.webp"),
        (2, (120, 1385, 1500, 2215), "grammar/even-if-speaking-practice.webp"),
        (3, (120, 180, 1510, 1040), "conversation/machine-stoppage-dialogue.webp"),
        (3, (120, 1045, 1510, 1290), "practice/machine-stoppage-answer-me.webp"),
        (3, (120, 1295, 1510, 1795), "practice/machine-stoppage-speaking.webp"),
        (3, (120, 1795, 1510, 2220), "pronunciation/cluster-tensing-pattern.webp"),
        (4, (120, 1665, 1515, 2230), "practice/tools-related-matching.webp"),
        (5, (120, 190, 1510, 605), "grammar/suggestion-reporting-pattern.webp"),
        (5, (120, 600, 1510, 1465), "grammar/suggestion-sentence-practice.webp"),
        (5, (120, 1465, 1510, 2215), "grammar/suggestion-conversation-practice.webp"),
        (6, (120, 180, 1510, 1070), "conversation/drilling-machine-dialogue.webp"),
        (6, (120, 1060, 1510, 1395), "practice/drilling-machine-answer-me.webp"),
        (6, (120, 1390, 1510, 1890), "practice/drilling-machine-speaking.webp"),
        (6, (120, 1885, 1510, 2225), "useful-expression/still-have-much-to-learn.webp"),
        (7, (100, 85, 1535, 1870), "culture/korean-home-appliances.webp"),
        (7, (125, 1860, 1520, 2225), "practice/self-assessment.webp"),
        (8, (90, 85, 1540, 2220), "reading/eps-topik-reading.webp"),
        (9, (90, 85, 1540, 1625), "listening/eps-topik-listening.webp"),
        (9, (110, 1605, 1535, 2220), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in crops:
        crop(pages[page_index], box, relative_path)

    crop_count = (
        len(crops) + 5 + len(operating_boxes[:12]) + len(directional_boxes)
        + len(operating_related_boxes) + len(tools_boxes) + len(tools_related_boxes)
    )
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
