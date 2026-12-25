"""Render Chapter 59 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-59-assets.py /path/to/59.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-59"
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
    parser = argparse.ArgumentParser(description="Render Chapter 59 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 59.pdf")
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
        save_webp(image, f"source-pages/page-{index + 295}.webp")

    # Chapter opener, including the two printed speech bubbles at the bottom of the photo.
    crop(pages[0], (0, 30, 1655, 1560), "hero-immigration-act.webp")

    # Page 297 documents needed for foreigner registration.
    page_297_document_boxes = [
        (458, 330, 712, 665),  # 통합신청서(신고서) · (integrated) application form
        (709, 330, 979, 665),  # 마약 검사 확인서 · drug test confirmation form
        (436, 683, 718, 958),  # 체류지 입증 서류 · proof of residency
        (714, 683, 968, 958),  # 사업자등록증 사본 · copy of business license
        (1280, 288, 1478, 522),  # 여권 · passport
        (1258, 524, 1498, 788),  # 여권용 사진 · passport-sized photo
        (1255, 772, 1499, 971),  # 수수료 · processing fees
    ]
    # Page 297 foreigner registration procedure steps, in printed flow order.
    page_297_procedure_boxes = [
        (190, 1138, 652, 1350),  # 서류를 작성하다 · to fill out the form
        (635, 1138, 1092, 1350),  # 방문 예약을 신청하다 · to make an appointment for a visit
        (1084, 1138, 1532, 1350),  # 출입국·외국인 사무소에 방문하다 · to visit the immigration office
        (1084, 1366, 1532, 1578),  # 서류를 제출하다 · to submit the documents
        (643, 1366, 1092, 1578),  # 체류허가 신청 확인서를 받다 · to receive the certificate of application for permit of stay
        (210, 1366, 652, 1578),  # 외국인 등록증을 발급받다/수령하다 · to be issued/receive the residence card
    ]
    # Page 297 blue strip: related words printed as words, so the crops show the printed lines.
    page_297_related_boxes = [
        (189, 1618, 440, 1722),  # 반복하다 · to repeat
        (449, 1618, 558, 1722),  # 목록 · list
        (568, 1618, 812, 1722),  # 비회원 · non-member
        (822, 1618, 965, 1722),  # 이내 · within
        (975, 1618, 1169, 1722),  # 고치다 · to revise
        (1179, 1618, 1390, 1722),  # 정확히 · accurately
    ]
    # Page 300 extension-of-stay cartoons, in printed reading order.
    page_300_picture_boxes = [
        (183, 250, 435, 565),  # 체류하다 · to stay/sojourn
        (511, 250, 763, 565),  # 체류 기간 · period of stay
        (825, 250, 1105, 565),  # 체류 가능 기간 · permitted length of stay
        (1152, 250, 1433, 592),  # 체류 기간 만료일 · expiration date of period of stay
        (183, 586, 435, 837),  # 구직자 · job seeker
        (511, 586, 763, 922),  # 구직등록필증 · job seeker registration certificate
        (824, 586, 1105, 840),  # 자진 출국 각서 · voluntary departure form
        (1152, 584, 1433, 866),  # 사업장 변경 가능 횟수 · number of times permitted to change workplace
        (179, 923, 440, 1176),  # 연장하다 · to extend
        (511, 923, 763, 1175),  # 허가를 받다 · to receive permission
    ]
    # Page 300 blue strip: related words printed as words, in three printed lines.
    page_300_related_boxes = [
        (161, 1273, 444, 1318),  # 이직하다 · to change jobs
        (453, 1273, 586, 1318),  # 소식 · news
        (595, 1273, 769, 1318),  # 차다 · to be full
        (779, 1273, 937, 1318),  # 연락 · contact
        (947, 1273, 1168, 1318),  # 만료되다 · to expire
        (1178, 1273, 1368, 1318),  # 여유 · spare time
        (160, 1314, 632, 1359),  # 귀국하다 · to return to one's home country
        (641, 1314, 1269, 1359),  # 지방고용노동관서 · regional employment and labor office
        (160, 1356, 351, 1400),  # 물어보다 · to ask
        (360, 1356, 607, 1400),  # 불만 · discontentment
    ]
    vocabulary_boxes = [
        (1, page_297_document_boxes),
        (1, page_297_procedure_boxes),
        (1, page_297_related_boxes),
        (4, page_300_picture_boxes),
        (4, page_300_related_boxes),
    ]
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            picture = render_large(document[page_index], box)
            save_webp(picture, f"vocabulary/items/ch59-v{item_index:03d}.webp")

    excerpts = [
        (1, (180, 260, 1510, 1710), "vocabulary/foreigner-registration-documents-and-procedure.webp"),
        (1, (180, 1780, 1510, 2210), "practice/foreigner-registration-text.webp"),
        (2, (140, 230, 1461, 750), "grammar/deorado-pattern.webp"),
        (2, (140, 770, 1461, 1560), "practice/deorado-conversations.webp"),
        (2, (140, 1575, 1461, 2210), "practice/deorado-speaking.webp"),
        (3, (170, 240, 1540, 1120), "conversation/how-to-get-residence-card.webp"),
        (3, (170, 1130, 1540, 1355), "practice/residence-card-answer-me.webp"),
        (3, (195, 1362, 1516, 1892), "practice/annual-leave-speaking.webp"),
        (3, (195, 1898, 1516, 2210), "pronunciation/sai-siot-nasal.webp"),
        (4, (190, 260, 1465, 1420), "vocabulary/extension-of-stay.webp"),
        (4, (190, 1480, 1465, 2210), "practice/extension-of-stay-conversations.webp"),
        (5, (140, 230, 1625, 875), "grammar/neunji-pattern.webp"),
        (5, (140, 885, 1625, 1565), "practice/neunji-sentences.webp"),
        (5, (125, 1585, 1625, 2225), "practice/neunji-speaking.webp"),
        (6, (140, 240, 1529, 1005), "conversation/extension-of-stay-help.webp"),
        (6, (140, 1070, 1461, 1310), "practice/extension-of-stay-answer-me.webp"),
        (6, (140, 1330, 1461, 1920), "practice/workplace-change-speaking.webp"),
        (6, (140, 1940, 1461, 2190), "useful-expression/do-not-get-distracted.webp"),
        (7, (188, 300, 1516, 1875), "culture/foreigner-registration-explained.webp"),
        (7, (195, 1880, 1516, 2190), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2205), "reading/immigration-act-reading.webp"),
        (9, (140, 110, 1625, 1540), "listening/immigration-act-listening.webp"),
        (9, (140, 1550, 1625, 2295), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
