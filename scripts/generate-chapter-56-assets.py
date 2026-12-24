"""Render Chapter 56 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-56-assets.py /path/to/56.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-56"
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
    parser = argparse.ArgumentParser(description="Render Chapter 56 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 56.pdf")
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
        save_webp(image, f"source-pages/page-{index + 265}.webp")

    # Chapter opener, including the two printed speech bubbles at the bottom of the photo.
    crop(pages[0], (0, 30, 1655, 1560), "hero-industrial-accidents-and-first-aid.webp")

    # Page 267 fire safety equipment signs: the seven red sign squares in the top row.
    page_267_sign_boxes = [
        (198, 335, 377, 514),  # 소화기 · fire extinguisher
        (387, 335, 566, 514),  # 소방 호스릴 (소화전) · fire hose station
        (577, 335, 756, 514),  # 소방 사다리 · fire ladder
        (766, 335, 945, 514),  # 소방장비 · firefighting equipment
        (955, 335, 1135, 514),  # 화재 경보기 · fire alarm
        (1145, 335, 1324, 514),  # 화재 비상 전화 · fire emergency phone
        (1335, 335, 1514, 514),  # 방화문 · fire door
    ]
    # Page 267 accident icons: the left-hand icon of each cell in the initial-response table.
    page_267_accident_boxes = [
        (238, 735, 342, 838),  # 감전 · electric shock
        (212, 883, 332, 972),  # 질식 · suffocation
        (238, 1018, 332, 1108),  # 화재 · fire
        (228, 1140, 335, 1248),  # 무너짐 · collapse
        (818, 740, 938, 858),  # 기계 재해 · machinery accident
        (828, 903, 962, 1018),  # 유해 물질 유출 · hazardous material spill
        (828, 1108, 968, 1212),  # 인화성·산화성 물질 유출 · flammable and oxidizing material spill
    ]
    # Page 267 blue strip: related words printed as words, so the crops show the printed lines.
    page_267_related_boxes = [
        (208, 1296, 398, 1338),  # 삐다 · to sprain
        (403, 1296, 612, 1338),  # 베이다 · to get cut
    ]
    # Page 270 emergency steps: the three flow boxes, then the numbered cartoon panels.
    page_270_step_boxes = [
        (372, 438, 692, 588),  # 작업 중지 및 긴급 대피 · stop work and urgently evacuate
        (775, 440, 1058, 585),  # 신고 및 응급조치 · report and take emergency measures
        (1172, 462, 1452, 555),  # 현장 보존 · preserve the site
        (635, 825, 862, 1025),  # 소화기로 진화하기 · put out the fire with a fire extinguisher
        (930, 825, 1170, 1025),  # 진화가 어려우면 대피하기 · if it's difficult to put out, evacuate
        (432, 1268, 545, 1482),  # 상태 파악하기 · assess the situation (overturned forklift panel)
        (322, 1280, 442, 1482),  # 도움 요청하기 · call for help (helpers in the same panel)
        (930, 1265, 1148, 1488),  # 응급 처치하기 · administer first aid
        (1230, 825, 1465, 1025),  # 소방서(119)에 신고하기 · report to the fire department (119)
    ]
    vocabulary_boxes = [
        (1, page_267_sign_boxes),
        (1, page_267_accident_boxes),
        (1, page_267_related_boxes),
        (4, page_270_step_boxes),
    ]
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            picture = render_large(document[page_index], box)
            save_webp(picture, f"vocabulary/items/ch56-v{item_index:03d}.webp")

    excerpts = [
        (1, (190, 265, 1490, 625), "vocabulary/fire-safety-equipment-signs.webp"),
        (1, (190, 640, 1490, 1270), "vocabulary/accident-initial-response.webp"),
        (1, (190, 1395, 1490, 2180), "practice/fire-sign-connection.webp"),
        (2, (140, 240, 1461, 790), "grammar/ppeonhada-pattern.webp"),
        (2, (140, 930, 1461, 1470), "practice/ppeonhada-picture-sentences.webp"),
        (2, (140, 1600, 1461, 2190), "practice/ppeonhada-dangerous-day-story.webp"),
        (3, (195, 240, 1536, 1030), "conversation/near-fire-call.webp"),
        (3, (195, 1050, 1516, 1310), "practice/near-fire-answer-me.webp"),
        (3, (195, 1330, 1516, 1720), "practice/slippery-floor-speaking.webp"),
        (3, (195, 1740, 1516, 2185), "pronunciation/n-insertion-after-r.webp"),
        (4, (190, 255, 1465, 705), "vocabulary/accident-response-guidelines.webp"),
        (4, (190, 715, 1465, 1645), "vocabulary/emergency-response-guidelines.webp"),
        (4, (190, 1685, 1465, 2145), "practice/fire-response-picture-text.webp"),
        (5, (140, 240, 1461, 810), "grammar/jamaja-pattern.webp"),
        (5, (140, 880, 1461, 1380), "practice/jamaja-sentences.webp"),
        (5, (140, 1400, 1461, 2180), "practice/jamaja-matching-sentences.webp"),
        (6, (140, 240, 1529, 1020), "conversation/accident-response-lecture.webp"),
        (6, (140, 1040, 1461, 1310), "practice/accident-response-answer-me.webp"),
        (6, (140, 1330, 1461, 1900), "practice/fire-emergency-speaking.webp"),
        (6, (140, 1910, 1461, 2190), "useful-expression/understaffed.webp"),
        (7, (188, 260, 1516, 1790), "culture/emergency-situation-signs.webp"),
        (7, (195, 1790, 1516, 2190), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2189), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1400), "listening/eps-topik-listening.webp"),
        (9, (195, 1420, 1516, 2100), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
