"""Render Chapter 60 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-60-assets.py /path/to/60.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-60"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 60 source scans and image crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 60.pdf")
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
        save_webp(image, f"source-pages/page-{index + 305}.webp")

    # Chapter opener and page 307 / 310 vocabulary sections.
    crop(pages[0], (0, 30, 1655, 1570), "hero-employment-insurance.webp")
    crop(pages[1], (100, 145, 1525, 875), "vocabulary/insurance-benefits.webp")
    crop(pages[1], (120, 935, 1030, 1435), "vocabulary/four-major-social-insurances.webp")
    crop(pages[1], (1045, 940, 1490, 1435), "vocabulary/insurance-related-words.webp")
    crop(pages[4], (90, 140, 1455, 875), "vocabulary/foreign-worker-insurance-terms.webp")
    crop(pages[4], (75, 895, 975, 1420), "vocabulary/foreign-worker-insurance-types.webp")
    crop(pages[4], (990, 895, 1440, 1415), "vocabulary/foreign-worker-insurance-related-words.webp")

    # Page 307: seven illustrated terms, four social-insurance types, eight related words.
    # The seven item crops show only their picture panels; the verified labels and
    # English glosses remain available as text in the vocabulary cards.
    page307_boxes = [
        (225, 240, 505, 495),  # 보험에 가입하다
        (550, 240, 835, 495),  # 보험료를 내다/납입하다
        (875, 240, 1165, 495), # 보험금을 청구하다
        (1200, 240, 1495, 495),# 지급 심사를 받다
        (225, 560, 505, 815),  # 보험금을 받다/타다
        (550, 560, 835, 815),  # 휴업 급여
        (875, 560, 1165, 815), # 장애 보상금
    ]
    for item_index, box in enumerate(page307_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch60-v{item_index:03d}.webp")

    social_insurance_boxes = [
        (190, 920, 525, 1120),   # 국민연금 / National Pension
        (700, 920, 1065, 1120),  # 건강보험 / Health Insurance
        (190, 1230, 525, 1440),  # 고용보험 / Employment Insurance
        (700, 1230, 1065, 1440), # 산재보험 / Industrial Accident Compensation Insurance
    ]
    for item_index, box in enumerate(social_insurance_boxes, start=8):
        crop(pages[1], box, f"vocabulary/items/ch60-v{item_index:03d}.webp")

    page307_related_boxes = [
        (1045, 945, 1510, 995),
        (1045, 1000, 1510, 1050),
        (1045, 1045, 1510, 1095),
        (1045, 1090, 1510, 1140),
        (1045, 1135, 1510, 1185),
        (1045, 1180, 1510, 1230),
        (1045, 1225, 1510, 1275),
        (1045, 1275, 1510, 1330),
    ]
    for item_index, box in enumerate(page307_related_boxes, start=12):
        crop(pages[1], box, f"vocabulary/items/ch60-v{item_index:03d}.webp")

    # Page 310: eight illustrated terms, four foreign-worker insurance types, seven related words.
    # Keep each illustration inside its own printed picture panel; labels stay in text.
    page310_boxes = [
        (165, 245, 455, 495),  # 질병
        (490, 245, 785, 495),  # 상해
        (820, 245, 1110, 495), # 장애
        (1145, 245, 1440, 495),# 사망
        (165, 560, 455, 815),  # 재해
        (490, 560, 785, 815),  # 체불 임금
        (820, 560, 1110, 815), # 퇴직금
        (1145, 560, 1440, 815),# 벌금
    ]
    for item_index, box in enumerate(page310_boxes, start=20):
        crop(pages[4], box, f"vocabulary/items/ch60-v{item_index:03d}.webp")

    foreign_worker_insurance_boxes = [
        (75, 885, 495, 1070),   # 출국만기보험 / Departure Guarantee Insurance
        (610, 885, 1030, 1070), # 귀국비용보험 / Return Cost Insurance
        (75, 1220, 495, 1420),  # 임금체불보증보험 / Pay Guarantee Insurance
        (610, 1220, 1030, 1420),# 상해보험 / Personal Injury Insurance
    ]
    for item_index, box in enumerate(foreign_worker_insurance_boxes, start=28):
        crop(pages[4], box, f"vocabulary/items/ch60-v{item_index:03d}.webp")

    page310_related_boxes = [
        (1010, 920, 1460, 980),
        (1010, 985, 1460, 1035),
        (1010, 1030, 1460, 1080),
        (1010, 1075, 1460, 1125),
        (1010, 1120, 1460, 1170),
        (1010, 1170, 1460, 1255),
        (1010, 1260, 1460, 1390),
    ]
    for item_index, box in enumerate(page310_related_boxes, start=32):
        crop(pages[4], box, f"vocabulary/items/ch60-v{item_index:03d}.webp")

    excerpts = [
        (1, (90, 1440, 1550, 2225), "practice/insurance-benefits-word-bank.webp"),
        (2, (90, 135, 1560, 505), "grammar/cause-neun-baramye-pattern.webp"),
        (2, (90, 495, 1550, 1345), "practice/cause-neun-baramye-picture-sentences.webp"),
        (2, (90, 1325, 1550, 2225), "practice/cause-neun-baramye-conversation-completion.webp"),
        (3, (80, 75, 1560, 1080), "conversation/industrial-accident-insurance-dialogue.webp"),
        (3, (90, 1060, 1550, 1385), "practice/industrial-accident-insurance-answer-me.webp"),
        (3, (90, 1370, 1550, 1805), "practice/industrial-accident-insurance-speaking.webp"),
        (3, (90, 1800, 1550, 2225), "pronunciation/siot-i-pronunciation.webp"),
        (4, (90, 1435, 1550, 2225), "practice/foreign-worker-insurance-word-bank.webp"),
        (5, (90, 135, 1550, 570), "grammar/-(eu)ryeomyeon-pattern.webp"),
        (5, (90, 565, 1550, 1020), "practice/-(eu)ryeomyeon-sentences.webp"),
        (5, (90, 1010, 1550, 2225), "practice/-(eu)ryeomyeon-speaking.webp"),
        (6, (80, 75, 1560, 800), "conversation/return-cost-insurance-dialogue.webp"),
        (6, (90, 790, 1550, 1115), "practice/return-cost-insurance-answer-me.webp"),
        (6, (90, 1110, 1550, 1580), "practice/return-cost-insurance-speaking.webp"),
        (6, (90, 1570, 1550, 2140), "useful-expression/you-look-pleased.webp"),
        (7, (80, 70, 1575, 2230), "culture/insurance-related-to-foreign-workers.webp"),
        (7, (90, 1840, 1550, 2195), "practice/self-assessment.webp"),
        (8, (70, 60, 1580, 2230), "reading/eps-topik-reading.webp"),
        (9, (70, 60, 1580, 1090), "listening/eps-topik-listening.webp"),
        (9, (85, 1080, 1570, 2230), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 7 + len(page307_boxes) + len(social_insurance_boxes) + len(page307_related_boxes) + len(page310_boxes) + len(foreign_worker_insurance_boxes) + len(page310_related_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
