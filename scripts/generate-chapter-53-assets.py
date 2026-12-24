"""Render Chapter 53 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-53-assets.py /path/to/53.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-53"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def render_large(pdf_page: pymupdf.Page, box: tuple[int, int, int, int]) -> Image.Image:
    """Render one box at twice the page scale. The printed signs are small, so this keeps them sharp on a card."""
    clip = pymupdf.Rect(*(value / SCALE for value in box))
    pixmap = pdf_page.get_pixmap(matrix=pymupdf.Matrix(SCALE * 2, SCALE * 2), clip=clip, alpha=False)
    return Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 53 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 53.pdf")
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
        save_webp(image, f"source-pages/page-{index + 235}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1590), "hero-industrial-safety-and-health-signs.webp")

    # The signs on pages 237, 238, 240, and 241 are cropped without their captions, so the symbol
    # stays large on a card. The related words are cropped as printed words.
    page_237_warning_boxes = [
        (402, 292, 630, 489),  # 일반 경고표지 · general warning sign
        (1081, 292, 1309, 489),  # 경고: 방사능 물질 또는 이온화 방사선 · radioactive materials or ionizing radiation
        (402, 661, 630, 858),  # 경고: 바닥면 장애물 · obstacle on floor
        (1081, 661, 1309, 858),  # 경고: 추락 · fall
        (402, 1030, 630, 1227),  # 경고: 전기 · electricity
        (1081, 1030, 1309, 1227),  # 경고: 미끄러운 표면 · slippery surface
        (402, 1400, 630, 1596),  # 경고: 생물학적 위해 · biological hazard
        (1081, 1400, 1309, 1596),  # 경고: 지게차와 산업용 운반기계 · forklift trucks and other industrial vehicles
        (402, 1833, 630, 2028),  # 경고: 독성 물질 · toxic substances
        (1081, 1833, 1309, 2028),  # 경고: 뜨거운 표면 · hot surface
    ]
    page_238_warning_boxes = [
        (347, 114, 575, 315),  # 경고: 인화 물질 · flammable materials
        (1026, 114, 1254, 315),  # 경고: 낙하물 · falling objects
    ]
    page_238_related_boxes = [
        (162, 535, 433, 582),  # 미끄럽다 · to be slippery
        (444, 535, 558, 582),  # 그냥 · just
        (570, 535, 869, 582),  # 위험하다 · to be dangerous
        (881, 535, 1049, 582),  # 상황 · situation
        (1061, 535, 1252, 582),  # 알리다 · to notify
        (162, 581, 387, 626),  # 취급하다 · to handle
        (399, 581, 622, 626),  # 데다 · to get burned
    ]
    page_240_prohibition_boxes = [
        (253, 301, 475, 523),  # 일반적인 금지표지 · general prohibition sign
        (689, 301, 912, 523),  # 금연 · no smoking
        (1126, 301, 1348, 523),  # 착화 금지 · no ignition
        (253, 747, 475, 969),  # 통행 금지 · no thoroughfare
        (689, 747, 912, 969),  # 장갑을 착용하지 마시오 · do not wear gloves
        (1126, 747, 1348, 969),  # 물로 불을 끄지 마시오 · do not extinguish with water
        (253, 1163, 475, 1385),  # 손을 넣지 마시오 · do not insert hand
        (689, 1163, 912, 1385),  # 지게차, 산업용 차량 접근 금지 · forklift and industrial vehicle access prohibited
        (1126, 1163, 1348, 1385),  # 스위치의 상태를 바꾸지 마시오 · do not move the switch
        (253, 1672, 475, 1894),  # 휴대용 그라인더에 사용하지 마시오 · do not use with hand-held grinding machine
        (689, 1672, 912, 1894),  # 이 승강기를 승객용으로 사용하지 마시오 · do not use this lift for people
        (1126, 1672, 1348, 1894),  # 야외용 신발 금지 · outdoor footwear prohibited
    ]
    page_241_prohibition_boxes = [
        (308, 115, 530, 337),  # 만지지 마시오 · do not touch
        (744, 115, 967, 337),  # 기대지 마시오 · no leaning
    ]
    page_241_related_boxes = [
        (1150, 331, 1310, 376),  # 통로 · passage
        (1150, 373, 1442, 419),  # 지나가다 · to pass through
    ]
    vocabulary_boxes = [
        (1, page_237_warning_boxes),
        (2, page_238_warning_boxes),
        (2, page_238_related_boxes),
        (4, page_240_prohibition_boxes),
        (5, page_241_prohibition_boxes),
        (5, page_241_related_boxes),
    ]
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            save_webp(render_large(document[page_index], box), f"vocabulary/items/ch53-v{item_index:03d}.webp")

    excerpts = [
        (1, (195, 226, 1516, 2202), "vocabulary/warning-signs.webp"),
        (2, (140, 114, 1461, 651), "vocabulary/more-warning-signs.webp"),
        (2, (140, 715, 1461, 1282), "practice/warning-signs-matching.webp"),
        (2, (140, 1605, 1461, 2183), "grammar/eotdeoni-pattern.webp"),
        (3, (195, 114, 1525, 967), "conversation/warning-sign-dialogue.webp"),
        (3, (195, 1000, 1516, 1265), "practice/warning-sign-answer-me.webp"),
        (3, (195, 1345, 1516, 1787), "practice/be-careful-speaking.webp"),
        (3, (195, 1855, 1516, 2183), "pronunciation/digeut-hi-as-chi.webp"),
        (4, (140, 224, 1461, 2181), "vocabulary/prohibition-signs.webp"),
        (5, (195, 114, 1516, 522), "vocabulary/more-prohibition-signs.webp"),
        (5, (195, 565, 1516, 1351), "practice/prohibition-signs-matching.webp"),
        (5, (195, 1605, 1516, 2183), "grammar/a-eo-itda-pattern.webp"),
        (6, (140, 114, 1470, 1041), "conversation/forklift-not-allowed-dialogue.webp"),
        (6, (140, 1079, 1461, 1341), "practice/forklift-not-allowed-answer-me.webp"),
        (6, (140, 1428, 1461, 1853), "practice/prohibited-action-speaking.webp"),
        (6, (140, 1880, 1461, 2183), "useful-expression/i-have-gotten-used-to-it.webp"),
        (7, (195, 114, 1516, 1753), "culture/prohibition-signs-2.webp"),
        (7, (195, 1783, 1516, 2185), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 1975), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1404), "listening/eps-topik-listening.webp"),
        (9, (195, 1635, 1516, 2183), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
