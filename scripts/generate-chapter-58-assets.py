"""Render Chapter 58 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-58-assets.py /path/to/58.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-58"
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
    parser = argparse.ArgumentParser(description="Render Chapter 58 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 58.pdf")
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
        save_webp(image, f"source-pages/page-{index + 285}.webp")

    # Chapter opener, including the two printed speech bubbles at the bottom of the photo.
    crop(pages[0], (0, 30, 1655, 1560), "hero-labor-standards-act.webp")

    # Page 287 working-conditions cartoons, in printed reading order.
    page_287_picture_boxes = [
        (250, 260, 500, 500),  # 근로 조건 · working conditions
        (580, 260, 835, 500),  # 근로 계약 기간 · period of employment
        (895, 260, 1155, 500),  # 수습 기간 · probationary period
        (1220, 260, 1480, 500),  # 근로 시간 · working hours
        (250, 585, 500, 805),  # 휴게 시간 · recess hours
        (580, 585, 835, 805),  # 임금 · payment
        (895, 585, 1155, 805),  # 임금 지급일 · payday
        (1220, 585, 1480, 805),  # 지급 방법 · payment method
        (250, 865, 500, 1105),  # 업무 내용 · job duties
        (580, 865, 835, 1105),  # 숙식 · room and board
        (895, 865, 1155, 1105),  # 제공하다 · to provide
        (1220, 865, 1480, 1105),  # 부담하다 · to bear a responsibility
    ]
    # Page 287 blue strip: related words printed as words, so the crops show the printed lines.
    page_287_related_boxes = [
        (168, 1218, 755, 1262),  # 월급이 들어오다 · to receive one's monthly salary
        (770, 1218, 960, 1262),  # 야간 · night-time
        (978, 1218, 1135, 1262),  # 휴일 · holiday
        (1145, 1218, 1410, 1262),  # 궁금하다 · to be curious
        (168, 1272, 350, 1312),  # 기본 · basic
        (352, 1272, 540, 1312),  # 수당 · extra pay
    ]
    # Page 290 pay stub: the item labels in the payment (left) and deduction (right) columns.
    page_290_left_boxes = [
        (195, 618, 470, 702),  # 기본급 · base pay
        (195, 708, 470, 792),  # 연장 근로 수당 · overtime pay
        (195, 792, 470, 872),  # 야간 근로 수당 · night work allowance
        (195, 872, 470, 952),  # 휴일 근로 수당 · holiday pay
        (195, 952, 470, 1022),  # 식대 · meal expense
        (195, 1024, 470, 1107),  # 상여금 · bonus
        (195, 1107, 470, 1197),  # 지급액 합계 · total payment
    ]
    page_290_right_boxes = [
        (808, 618, 1160, 702),  # 소득세 · income tax
        (808, 708, 1160, 792),  # 주민세 · resident tax
        (808, 792, 1160, 872),  # 국민연금 · national pension
        (808, 872, 1160, 952),  # 건강보험 · health insurance
        (808, 952, 1160, 1022),  # 고용보험 · employment insurance
        (808, 1024, 1160, 1107),  # 연말정산 환급 · year-end tax refund
        (808, 1107, 1160, 1197),  # 공제액 합계 · total deductible
    ]
    page_290_net_box = [
        (408, 1200, 650, 1282),  # 실수령액 · net pay
    ]
    # Page 290 blue strip: related words printed as words.
    page_290_related_boxes = [
        (175, 1392, 345, 1435),  # 실제로 · in reality
        (355, 1392, 475, 1435),  # 세금 · tax
        (470, 1392, 665, 1435),  # 보험 · insurance
        (150, 1442, 335, 1485),  # 금액 · amount
        (312, 1442, 615, 1485),  # 떨어지다 · to run out (of)
    ]
    vocabulary_boxes = [
        (1, page_287_picture_boxes),
        (1, page_287_related_boxes),
        (4, page_290_left_boxes),
        (4, page_290_right_boxes),
        (4, page_290_net_box),
        (4, page_290_related_boxes),
    ]
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            picture = render_large(document[page_index], box)
            save_webp(picture, f"vocabulary/items/ch58-v{item_index:03d}.webp")

    excerpts = [
        (1, (190, 260, 1465, 1320), "vocabulary/working-conditions.webp"),
        (1, (190, 1530, 1465, 2210), "practice/working-conditions-conversations.webp"),
        (2, (140, 230, 1461, 780), "grammar/ppunman-anira-pattern.webp"),
        (2, (140, 790, 1461, 1345), "practice/ppunman-anira-sentences.webp"),
        (2, (140, 1340, 1461, 2210), "practice/ppunman-anira-conversations.webp"),
        (3, (195, 240, 1536, 1020), "conversation/probationary-period.webp"),
        (3, (195, 1030, 1516, 1320), "practice/probationary-period-answer-me.webp"),
        (3, (195, 1330, 1516, 1740), "practice/workplace-speaking.webp"),
        (3, (195, 1750, 1516, 2210), "pronunciation/sai-siot-tensing.webp"),
        (4, (188, 300, 1516, 1310), "vocabulary/pay-stub.webp"),
        (4, (185, 1340, 1465, 1700), "vocabulary/pay-stub-related-words.webp"),
        (4, (190, 1720, 1465, 2210), "practice/pay-stub-matching.webp"),
        (5, (140, 230, 1461, 840), "grammar/eumyeon-joketda-pattern.webp"),
        (5, (140, 850, 1461, 1700), "practice/eumyeon-joketda-sentences.webp"),
        (5, (140, 1720, 1461, 2210), "practice/eumyeon-joketda-conversations.webp"),
        (6, (140, 240, 1529, 1050), "conversation/more-salary-this-month.webp"),
        (6, (140, 1070, 1461, 1310), "practice/more-salary-answer-me.webp"),
        (6, (140, 1330, 1461, 1920), "practice/salary-speaking.webp"),
        (6, (140, 1940, 1461, 2190), "useful-expression/stay-alert.webp"),
        (7, (188, 300, 1516, 1900), "culture/standard-labor-contract-explained.webp"),
        (7, (195, 1880, 1516, 2190), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2189), "reading/labor-standards-reading.webp"),
        (9, (195, 114, 1516, 1420), "listening/labor-standards-listening.webp"),
        (9, (195, 1440, 1516, 2100), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
