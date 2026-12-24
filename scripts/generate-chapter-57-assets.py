"""Render Chapter 57 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-57-assets.py /path/to/57.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-57"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def render_large(pdf_page: pymupdf.Page, box: tuple[int, int, int, int]) -> Image.Image:
    """Render one box at twice the page scale. The printed pictures are small, so this keeps them sharp on a card."""
    clip = pymupdf.Rect(*(value / SCALE for value in box))
    pixmap = pdf_page.get_pixmap(matrix=pymupdf.Matrix(SCALE * 2, SCALE * 2), clip=clip, alpha=False)
    return Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 57 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 57.pdf")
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
        save_webp(image, f"source-pages/page-{index + 275}.webp")

    # Chapter opener, including the two printed speech bubbles at the bottom of the photo.
    crop(pages[0], (0, 30, 1655, 1560), "hero-employment-permit-system.webp")

    # Page 277 industry cartoons, in printed reading order.
    page_277_industry_boxes = [
        (250, 255, 485, 480),  # 제조업 · manufacturing
        (570, 255, 810, 480),  # 건설업 · construction
        (895, 255, 1135, 480),  # 농업 · agriculture
        (1220, 255, 1460, 480),  # 축산업 · livestock
        (250, 575, 485, 800),  # 어업 · fishery
        (570, 575, 810, 800),  # 조선업 · shipbuilding
        (895, 575, 1135, 800),  # 임업 · forestry
        (1220, 575, 1460, 800),  # 광업 · mining
        (295, 885, 540, 1090),  # 서비스업 · service
        (730, 885, 970, 1090),  # 호텔·콘도업 · hotel and condo business
        (1170, 885, 1460, 1090),  # 음식서비스업 · food service
    ]
    # Page 277 blue strip: related words printed as words, so the crops show the printed lines.
    page_277_related_boxes = [
        (225, 1215, 445, 1270),  # 업종 · industry type
        (450, 1215, 665, 1270),  # 가산점 · extra point
    ]
    # Page 280 procedure steps: the blue term boxes in the left column of the flow.
    page_280_procedure_boxes = [
        (195, 335, 655, 448),  # 한국어능력시험(EPS-TOPIK)
        (195, 550, 655, 622),  # 기능 시험 · skills test
        (185, 682, 655, 775),  # 구직자 명부 작성 및 송부
        (195, 840, 655, 925),  # 표준근로계약 체결
        (195, 990, 655, 1120),  # 사전 취업 교육 · pre-employment training
        (195, 1200, 655, 1335),  # 입국 및 취업 교육 · arrival and employment training
        (195, 1375, 655, 1485),  # 사업장 배치 · job placement
    ]
    # Page 280 blue strip: related words printed as words.
    page_280_related_boxes = [
        (165, 1545, 300, 1625),  # 비자 · visa
        (300, 1545, 568, 1625),  # 신입 사원 · new employee
        (575, 1545, 735, 1625),  # 공지 · notice
        (740, 1545, 975, 1625),  # 훨씬 · much (more)
    ]
    vocabulary_boxes = [
        (1, page_277_industry_boxes),
        (1, page_277_related_boxes),
        (4, page_280_procedure_boxes),
        (4, page_280_related_boxes),
    ]
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            picture = render_large(document[page_index], box)
            save_webp(picture, f"vocabulary/items/ch57-v{item_index:03d}.webp")

    excerpts = [
        (1, (190, 260, 1465, 1320), "vocabulary/employment-permit-industries.webp"),
        (1, (190, 1330, 1465, 2210), "practice/industry-conversations.webp"),
        (2, (140, 230, 1461, 1070), "grammar/jul-alatda-pattern.webp"),
        (2, (140, 1100, 1461, 1670), "practice/jul-alatda-sentences.webp"),
        (2, (140, 1690, 1461, 2210), "practice/jul-alatda-conversations.webp"),
        (3, (195, 240, 1536, 1020), "conversation/want-to-work-in-korea.webp"),
        (3, (195, 1030, 1516, 1320), "practice/want-to-work-answer-me.webp"),
        (3, (195, 1330, 1516, 1740), "practice/shipbuilding-speaking.webp"),
        (3, (195, 1750, 1516, 2210), "pronunciation/n-insertion-general.webp"),
        (4, (190, 260, 1465, 1560), "vocabulary/employment-procedures.webp"),
        (4, (190, 1620, 1465, 2210), "practice/procedure-matching.webp"),
        (5, (140, 230, 1461, 790), "grammar/ge-doeda-pattern.webp"),
        (5, (140, 760, 1461, 1250), "practice/ge-doeda-sentences.webp"),
        (5, (140, 1280, 1461, 2210), "practice/ge-doeda-conversations.webp"),
        (6, (140, 240, 1529, 1050), "conversation/going-to-work-in-korea.webp"),
        (6, (140, 1070, 1461, 1310), "practice/going-to-korea-answer-me.webp"),
        (6, (140, 1330, 1461, 1920), "practice/livestock-speaking.webp"),
        (6, (140, 1940, 1461, 2190), "useful-expression/close-call.webp"),
        (7, (188, 300, 1516, 1900), "culture/employment-permit-system-explained.webp"),
        (7, (195, 1880, 1516, 2190), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2189), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1420), "listening/eps-topik-listening.webp"),
        (9, (195, 1440, 1516, 2100), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
