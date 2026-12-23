"""Render the supplied Chapter 38 PDF and save source-faithful WebP crops.

Usage: python scripts/generate-chapter-38-assets.py /path/to/38.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The PDF is not copied into the repository; only reviewed page scans and crops
are written to public/images/chapter-38/.
"""
from pathlib import Path
import argparse

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-38"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 38 source scans and image crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 38.pdf")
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
        save_webp(image, f"source-pages/page-{index + 85}.webp")

    # Chapter opener and complete source vocabulary spreads.
    crop(pages[0], (0, 40, 1655, 1510), "hero-machine-assembly.webp")
    crop(pages[1], (120, 70, 1535, 1320), "vocabulary/assembly-tools-and-parts.webp")
    crop(pages[1], (190, 1135, 1515, 1310), "vocabulary/assembly-tools-related-words.webp")
    crop(pages[4], (100, 70, 1535, 1320), "vocabulary/assembly-and-disassembly-process.webp")
    crop(pages[4], (120, 1150, 1515, 1310), "vocabulary/assembly-process-related-words.webp")

    # Page 87: fourteen illustrated assembly-tool and part headwords.
    assembly_tool_boxes = [
        (225, 235, 490, 545), (555, 235, 820, 545), (885, 235, 1150, 545), (1220, 235, 1485, 545),
        (185, 540, 450, 830), (465, 540, 720, 830), (730, 540, 995, 830),
        (990, 540, 1255, 830), (1260, 540, 1525, 830),
        (185, 830, 450, 1135), (465, 830, 720, 1135), (730, 830, 995, 1135),
        (990, 830, 1255, 1135), (1260, 830, 1525, 1135),
    ]
    for item_index, box in enumerate(assembly_tool_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch38-v{item_index:03d}.webp")

    # The eleven text-only terms in the page 87 blue related-word panel.
    assembly_related_boxes = [
        (210, 1165, 385, 1218), (400, 1165, 640, 1218), (650, 1165, 915, 1218),
        (915, 1165, 1165, 1218), (1165, 1165, 1510, 1218),
        (220, 1218, 465, 1260), (470, 1218, 865, 1260), (875, 1218, 1110, 1260),
        (1115, 1218, 1245, 1260), (1250, 1218, 1410, 1260),
        (215, 1260, 510, 1305),
    ]
    for item_index, box in enumerate(assembly_related_boxes, start=15):
        crop(pages[1], box, f"vocabulary/items/ch38-v{item_index:03d}.webp")

    # Page 90: eleven illustrated disassembly-process headwords.
    disassembly_boxes = [
        (170, 235, 450, 556), (500, 235, 775, 556), (825, 235, 1105, 556),
        (170, 565, 450, 859), (500, 565, 775, 859), (825, 565, 1105, 859), (1150, 565, 1430, 859),
        (105, 859, 395, 1152), (400, 859, 680, 1152), (675, 859, 945, 1152), (935, 859, 1485, 1152),
    ]
    for item_index, box in enumerate(disassembly_boxes, start=26):
        crop(pages[4], box, f"vocabulary/items/ch38-v{item_index:03d}.webp")

    # Ten text-only terms in the page 90 blue related-word panel.
    disassembly_related_boxes = [
        (165, 1208, 415, 1242), (435, 1208, 670, 1242), (685, 1208, 945, 1242),
        (955, 1208, 1095, 1242), (1095, 1208, 1270, 1242), (1275, 1208, 1435, 1242),
        (165, 1243, 370, 1285), (380, 1243, 600, 1285), (610, 1243, 735, 1285), (735, 1243, 960, 1285),
    ]
    for item_index, box in enumerate(disassembly_related_boxes, start=37):
        crop(pages[4], box, f"vocabulary/items/ch38-v{item_index:03d}.webp")

    # Page excerpts retain the printed prompts, examples, and unanswered state.
    crops = [
        (1, (120, 1350, 1535, 2205), "practice/assembly-tools-picture-conversations.webp"),
        (2, (100, 55, 1540, 835), "grammar/while-connecting-pattern.webp"),
        (2, (100, 820, 1540, 1375), "grammar/while-connecting-word-bank-practice.webp"),
        (2, (100, 1360, 1540, 2210), "grammar/while-connecting-matching-practice.webp"),
        (3, (100, 60, 1540, 1045), "conversation/assembly-tools-dialogue.webp"),
        (3, (100, 1035, 1540, 1285), "practice/assembly-tools-answer-me.webp"),
        (3, (100, 1275, 1540, 1770), "practice/assembly-tools-speaking-practice.webp"),
        (3, (100, 1755, 1540, 2230), "pronunciation/cluster-tensing-pattern.webp"),
        (4, (100, 1310, 1540, 2205), "practice/disassembly-picture-sentences.webp"),
        (5, (100, 55, 1540, 750), "grammar/in-progress-pattern.webp"),
        (5, (100, 740, 1540, 1420), "grammar/in-progress-sentence-practice.webp"),
        (5, (100, 1410, 1540, 2220), "grammar/in-progress-conversation-practice.webp"),
        (6, (100, 60, 1540, 990), "conversation/magnetic-screwdriver-dialogue.webp"),
        (6, (100, 970, 1540, 1255), "practice/magnetic-screwdriver-answer-me.webp"),
        (6, (100, 1250, 1540, 1835), "practice/assembly-tools-speaking-practice-page-92.webp"),
        (6, (100, 1840, 1540, 2225), "useful-expression/is-it-okay-to-call.webp"),
        (7, (75, 55, 1580, 1845), "culture/koreas-automobile-industry.webp"),
        (7, (100, 1835, 1540, 2220), "practice/self-assessment.webp"),
        (8, (75, 55, 1580, 2225), "reading/eps-topik-reading.webp"),
        (9, (75, 55, 1580, 1610), "listening/eps-topik-listening.webp"),
        (9, (90, 1595, 1570, 2225), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in crops:
        crop(pages[page_index], box, relative_path)

    crop_count = (
        5 + len(assembly_tool_boxes) + len(assembly_related_boxes)
        + len(disassembly_boxes) + len(disassembly_related_boxes) + len(crops)
    )
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
