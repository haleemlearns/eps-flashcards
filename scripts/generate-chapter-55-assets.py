"""Render Chapter 55 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-55-assets.py /path/to/55.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-55"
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
    parser = argparse.ArgumentParser(description="Render Chapter 55 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 55.pdf")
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
        save_webp(image, f"source-pages/page-{index + 255}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1590), "hero-industrial-safety-and-hygiene-equipment.webp")

    # Each equipment entry on pages 257 and 260 is cropped from its picture. Group headings show
    # pictures from the group, and the related words are cropped as printed words.
    page_257_general_boxes = [
        (761, 389, 952, 852),  # 공통 안전 장비 · general safety equipment
        (721, 324, 854, 411),  # 안전모 · safety helmet
        (264, 516, 450, 649),  # 안전장갑 · safety gloves
        (1349, 508, 1510, 679),  # 작업복 · work clothes
        (286, 685, 474, 806),  # 안전화 · safety shoes
        (1208, 660, 1328, 858),  # 안전대 · safety harness
    ]
    page_257_specialized_boxes = [
        (823, 970, 1429, 1153),  # 특화 안전 장비 · specialized safety equipment
        (283, 970, 466, 1153),  # 농약 방제복 · pesticide protection suit
        (496, 970, 678, 1153),  # 축산 작업복 · livestock work clothes
        (823, 970, 1005, 1153),  # 안면 보호구 · face protection equipment
        (1034, 970, 1217, 1153),  # 용접면 · welding face shield
        (1246, 970, 1429, 1153),  # 보안경 · safety goggles
        (282, 1299, 465, 1481),  # 방진 마스크 · dust mask
        (495, 1299, 677, 1481),  # 방독 마스크 · gas mask
        (706, 1299, 888, 1481),  # 송기 마스크 · air supply mask
        (1033, 1299, 1216, 1481),  # 귀마개 · earplugs
        (1245, 1299, 1428, 1481),  # 귀덮개 · earmuffs
    ]
    page_257_related_boxes = [
        (218, 1622, 457, 1662),  # 진행하다 · to proceed
    ]
    page_260_specialized_boxes = [
        (149, 350, 363, 532),  # 무릎보호대 · knee pad
        (390, 350, 573, 532),  # 구명조끼 · life jacket
        (601, 350, 783, 532),  # 오븐 장갑 · oven mitts
        (830, 350, 1012, 532),  # 절단방지 장갑 · cut-resistant gloves
        (1061, 350, 1243, 532),  # 방수 앞치마 · waterproof apron
        (1270, 350, 1453, 532),  # LED 램프 · led lamp
    ]
    page_260_insulating_boxes = [
        (816, 630, 1458, 821),  # 절연용 보호구 · insulating protective gear
        (822, 635, 1004, 816),  # 절연 안전모 · insulating helmet
        (1046, 635, 1228, 816),  # 절연 장화 · insulating boots
        (1270, 635, 1453, 816),  # 절연 장갑 · insulating gloves
    ]
    page_260_heat_resistant_boxes = [
        (159, 1100, 780, 1688),  # 방열 보호구 · heat-resistant protective equipment
        (407, 1102, 550, 1250),  # 방열두건 · heat-resistant hood
        (307, 1195, 609, 1417),  # 방열상의 · heat-resistant jacket
        (571, 1290, 679, 1417),  # 방열장갑 · heat-resistant gloves
        (383, 1401, 571, 1610),  # 방열하의 · heat-resistant pants
        (387, 1590, 565, 1671),  # 방열장화 · heat-resistant boots
    ]
    page_260_hygiene_boxes = [
        (829, 1163, 1438, 1345),  # 위생 보호구 · hygiene protective equipment
        (829, 1163, 1023, 1345),  # 위생복 · sanitary clothing
        (1037, 1163, 1230, 1345),  # 위생장갑 · sanitary gloves
        (1245, 1163, 1438, 1345),  # 위생장화 · sanitary boots
        (931, 1430, 1127, 1612),  # 위생모 · sanitary hat
        (1146, 1430, 1343, 1612),  # 위생마스크 · sanitary mask
    ]
    page_260_related_boxes = [
        (163, 1753, 478, 1794),  # 열처리 작업 · heat treatment
        (493, 1753, 793, 1794),  # 화상을 입다 · to get burned
        (808, 1753, 937, 1794),  # 평소 · usual
    ]
    vocabulary_boxes = [
        (1, page_257_general_boxes),
        (1, page_257_specialized_boxes),
        (1, page_257_related_boxes),
        (4, page_260_specialized_boxes),
        (4, page_260_insulating_boxes),
        (4, page_260_heat_resistant_boxes),
        (4, page_260_hygiene_boxes),
        (4, page_260_related_boxes),
    ]
    # Parts of the helmet photo and its label reach into the corners of the first drawing.
    neighbor_boxes = {1: [(761, 389, 835, 410), (835, 389, 847, 400), (898, 389, 902, 403), (901, 389, 952, 406)]}
    item_index = 0
    for page_index, boxes in vocabulary_boxes:
        for box in boxes:
            item_index += 1
            picture = render_large(document[page_index], box)
            for x0, y0, x1, y1 in neighbor_boxes.get(item_index, []):
                # Hide the edge of the next picture or label on the white background, at the large scale.
                corner = ((x0 - box[0]) * 2, (y0 - box[1]) * 2, (x1 - box[0]) * 2, (y1 - box[1]) * 2)
                picture.paste((255, 255, 255), corner)
            save_webp(picture, f"vocabulary/items/ch55-v{item_index:03d}.webp")

    excerpts = [
        (1, (195, 114, 1516, 1694), "vocabulary/safety-equipment.webp"),
        (1, (195, 1722, 1531, 2183), "practice/safety-equipment-conversations.webp"),
        (2, (140, 114, 1461, 1049), "grammar/daero-pattern.webp"),
        (2, (140, 1062, 1461, 1476), "practice/daero-sentences.webp"),
        (2, (140, 1495, 1461, 2189), "practice/daero-picture-sentences.webp"),
        (3, (195, 114, 1536, 924), "conversation/welding-protective-gear-dialogue.webp"),
        (3, (195, 927, 1516, 1151), "practice/welding-protective-gear-answer-me.webp"),
        (3, (195, 1214, 1516, 1650), "practice/protective-gear-speaking.webp"),
        (3, (195, 1684, 1516, 2183), "pronunciation/n-insertion-after-obstruent.webp"),
        (4, (140, 114, 1461, 1825), "vocabulary/safety-and-hygiene-equipment.webp"),
        (4, (140, 1897, 1461, 2159), "practice/hygiene-equipment-sentences.webp"),
        (5, (195, 114, 1516, 863), "grammar/tenikka-pattern.webp"),
        (5, (195, 884, 1516, 1565), "practice/tenikka-matching-sentences.webp"),
        (5, (195, 1582, 1516, 2191), "practice/tenikka-conversations.webp"),
        (6, (140, 114, 1529, 1096), "conversation/heat-treatment-dialogue.webp"),
        (6, (140, 1100, 1461, 1360), "practice/heat-treatment-answer-me.webp"),
        (6, (140, 1394, 1461, 1868), "practice/missing-gear-speaking.webp"),
        (6, (140, 1884, 1461, 2183), "useful-expression/get-some-fresh-air.webp"),
        (7, (188, 114, 1516, 1815), "culture/directive-signs.webp"),
        (7, (195, 1821, 1516, 2185), "practice/self-assessment.webp"),
        (8, (140, 114, 1461, 2189), "reading/eps-topik-reading.webp"),
        (9, (195, 114, 1516, 1392), "listening/eps-topik-listening.webp"),
        (9, (195, 1635, 1516, 2183), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + item_index + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
