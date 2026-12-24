"""Render Chapter 54 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-54-assets.py /path/to/54.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-54"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def render_large(pdf_page: pymupdf.Page, box: tuple[int, int, int, int]) -> Image.Image:
    """Render one box at twice the page scale. The printed drawings are small, so this keeps them sharp on a card."""
    clip = pymupdf.Rect(*(value / SCALE for value in box))
    pixmap = pdf_page.get_pixmap(matrix=pymupdf.Matrix(SCALE * 2, SCALE * 2), clip=clip, alpha=False)
    return Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 54 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 54.pdf")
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
        save_webp(image, f"source-pages/page-{index + 245}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1590), "hero-industrial-safety-and-health-regulations.webp")

    # Entries drawn on pages 247 and 250 are cropped from the drawings. Entries without a drawing
    # of their own, and the related words, are cropped as printed words.
    page_247_hazard_boxes = [
        (660, 606, 844, 730),  # 화학물질 · chemical substances
        (867, 608, 1051, 731),  # 석면 · asbestos
        (660, 754, 844, 879),  # 소음 · noise
        (867, 754, 1051, 879),  # 밀폐공간 · confined spaces
    ]
    page_247_rule_boxes = [
        (1058, 637, 1220, 720),  # 흡연이나 음식물 섭취를 하지 않다 · to not smoke or eat
        (588, 379, 788, 606),  # 환기 장치를 켜다 · to turn on the ventilation system
        (457, 516, 637, 719),  # 작업 후에 샤워하다 · to shower after work
        (1275, 273, 1476, 503),  # 개인 보호구를 착용하다 · to wear personal protective equipment
        (1068, 762, 1312, 897),  # 출입 금지 장소에 들어가지 않다 · to not enter restricted areas
        (438, 916, 730, 1195),  # 귀마개를 착용하다 · to wear earplugs
        (977, 1008, 1233, 1206),  # 산소 부족 시 작업을 중단하고 대피하다 · to stop work and evacuate in the case of insufficient oxygen
    ]
    page_247_related_boxes = [
        (218, 1286, 592, 1328),  # 수칙을 지키다 · to follow the rules
        (605, 1286, 975, 1328),  # 수칙을 어기다 · to break the rules
    ]
    page_250_prevention_boxes = [
        (530, 461, 786, 721),  # 정비, 수리, 교체 작업 · maintenance, repairs, and replacements
        (195, 370, 723, 462),  # 안전보건교육 실시 · implementation of safety and health prevention education
        (624, 497, 786, 721),  # 점검 수리 중 전원 차단 · power cut-off during inspection or repair
        (195, 584, 512, 683),  # 스위치 잠금장치 설치 · installation of switch locking device
        (719, 613, 786, 689),  # 안전보건표지판 설치 등 작업 수칙 준수 · adherence to work regulations
        (1191, 535, 1438, 814),  # 끼일 수 있는 곳 · places where hands or feet could be trapped
        (1195, 594, 1330, 719),  # 방호덮개 설치 · installation of protective covers
        (861, 444, 1305, 518),  # 방호장치 해체 금지 · dismantling of safety devices prohibited
        (861, 525, 1174, 626),  # 동작 중인 기계에 접촉 금지 · approaching running machinery prohibited
        (476, 1071, 786, 1381),  # 떨어질 수 있는 곳 · places one could fall
        (476, 1071, 700, 1218),  # 작업 발판, 안전 난간 설치 · installation of work platforms, safety rails
        (195, 1053, 470, 1155),  # 개구부 방호덮개 설치 · installation of protective covers on openings
        (537, 1070, 635, 1208),  # 안전대 착용 · safety harness use
        (1174, 1225, 1440, 1376),  # 개인 보호구 착용 · wearing personal protective equipment
        (1203, 1227, 1275, 1349),  # 안전모 · safety helmet
        (1292, 1102, 1371, 1218),  # 안전대 · safety harness
        (1277, 1256, 1413, 1368),  # 안전화 · safety shoes
    ]
    page_250_related_boxes = [
        (169, 1447, 544, 1487),  # 사고를 막다 · to prevent accidents
        (558, 1447, 945, 1487),  # 사고를 줄이다 · to reduce accidents
        (960, 1447, 1195, 1487),  # 조작하다 · to operate
        (1208, 1447, 1417, 1487),  # 반드시 · absolutely
    ]
    vocabulary_boxes = [
        (1, page_247_hazard_boxes),
        (1, page_247_rule_boxes),
        (1, page_247_related_boxes),
        (4, page_250_prevention_boxes),
        (4, page_250_related_boxes),
    ]
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            save_webp(render_large(document[page_index], box), f"vocabulary/items/ch54-v{item_index:03d}.webp")

    excerpts = [
        (1, (195, 114, 1516, 1358), "vocabulary/safety-and-health-rules.webp"),
        (1, (195, 1394, 1516, 2189), "practice/safety-rule-conversations.webp"),
        (2, (140, 114, 1461, 899), "grammar/dorok-hada-pattern.webp"),
        (2, (140, 922, 1461, 1527), "practice/dorok-hada-phrases.webp"),
        (2, (140, 1586, 1461, 2189), "practice/suffocation-sign-sentences.webp"),
        (3, (195, 114, 1525, 922), "conversation/mixing-chemicals-dialogue.webp"),
        (3, (195, 935, 1516, 1199), "practice/mixing-chemicals-answer-me.webp"),
        (3, (195, 1242, 1516, 1726), "practice/before-work-speaking.webp"),
        (3, (195, 1747, 1516, 2183), "pronunciation/n-insertion-after-nasal.webp"),
        (4, (140, 114, 1461, 1519), "vocabulary/accident-prevention.webp"),
        (4, (140, 1597, 1461, 2195), "practice/accident-prevention-sentences.webp"),
        (5, (195, 114, 1516, 753), "grammar/gi-wihae-pattern.webp"),
        (5, (195, 785, 1516, 1212), "practice/gi-wihae-phrases.webp"),
        (5, (195, 1273, 1516, 2193), "practice/gi-wihae-matching-conversations.webp"),
        (6, (140, 114, 1481, 1013), "conversation/safety-training-talk.webp"),
        (6, (140, 1041, 1461, 1343), "practice/safety-training-answer-me.webp"),
        (6, (140, 1402, 1461, 1851), "practice/why-install-this-speaking.webp"),
        (6, (140, 1880, 1461, 2183), "useful-expression/a-fast-worker.webp"),
        (7, (188, 114, 1516, 1751), "culture/evacuation-route-signs.webp"),
        (7, (195, 1783, 1516, 2185), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2189), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1265), "listening/eps-topik-listening.webp"),
        (9, (195, 1635, 1516, 2183), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
