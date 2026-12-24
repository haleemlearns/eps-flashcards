"""Render Chapter 50 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-50-assets.py /path/to/50.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-50"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 50 source pages and crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 50.pdf")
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
        save_webp(image, f"source-pages/page-{index + 205}.webp")

    # Chapter opener.
    crop(pages[0], (0, 30, 1655, 1590), "hero-forest-resource-management.webp")

    # Page 207: the labeled tree drawing, four tools, two heading terms, six pictured steps,
    # then ten related words.
    tree_boxes = [
        (410, 260, 899, 749),  # 나무 · tree (the whole labeled drawing)
        (480, 266, 776, 417),  # 잎 · leaf
        (528, 393, 853, 528),  # 가지 · branch
        (468, 528, 728, 663),  # 줄기 · trunk
        (470, 646, 895, 747),  # 뿌리 · root
    ]
    tool_boxes = [
        (946, 258, 1169, 497),  # 톱 · saw
        (1181, 258, 1405, 497),  # 뿌리 가위 · root shears
        (946, 514, 1169, 754),  # 마대 · burlap bag
        (1181, 514, 1405, 754),  # 소형 굴착기 · small excavator
    ]
    heading_term_boxes = [
        (726, 148, 796, 198),  # 굴취 · trenching
        (823, 148, 922, 198),  # 분 감기 · root ball wrapping
    ]
    step_boxes = [
        (328, 854, 598, 1077),  # ① 나무 밑동 지름의 2~3배 정도 거리에 원을 그려요.
        (802, 854, 1072, 1077),  # ② 삽으로 원을 따라 땅을 파요.
        (1195, 854, 1465, 1077),  # ③ 뿌리 가위로 잔뿌리를 정리해요.
        (1152, 1225, 1422, 1448),  # ④ 분(뿌리의 덩어리)을 둥글게 만들어요.
        (731, 1225, 1002, 1448),  # ⑤ 분을 마대로 한 번 감아요.
        (301, 1225, 571, 1448),  # ⑥ 밴드로 분(뿌리의 덩어리)을 여러 번 감아요.
    ]
    wrapping_related_boxes = [
        (221, 1594, 448, 1637),  # 아랫부분 · lower part
        (467, 1594, 667, 1637),  # 표시하다 · to mark
        (685, 1594, 881, 1637),  # 잔뿌리 · fine roots
        (900, 1594, 1033, 1637),  # 분 · root ball
        (1051, 1594, 1271, 1637),  # 둥글다 · to be round
        (1289, 1594, 1441, 1637),  # 감다 · to wrap
        (221, 1639, 342, 1681),  # 밴드 · band
        (360, 1639, 500, 1681),  # 쏟다 · to spill
        (518, 1639, 711, 1681),  # 풀리다 · to loosen
        (728, 1639, 960, 1681),  # 부러뜨리다 · to break
    ]

    # Page 210: four logging steps, two machines, two tasks, then five related words.
    logging_step_boxes = [
        (455, 282, 820, 552),  # 벌목 · felling
        (946, 282, 1311, 552),  # 조재 · bucking
        (781, 653, 1146, 924),  # 집재 · log gathering
        (290, 653, 655, 924),  # 운재 · log transporting
    ]
    logging_machine_boxes = [
        (178, 1062, 434, 1360),  # 체인톱 · chainsaw
        (501, 1062, 757, 1360),  # 하베스터 · harvester
        (844, 1062, 1100, 1360),  # 가지를 치다 · to trim branches
        (1167, 1062, 1424, 1360),  # 토막을 내다 · to cut into pieces
    ]
    logging_related_boxes = [
        (166, 1429, 337, 1471),  # 챙기다 · to pack
        (356, 1429, 480, 1471),  # 말뚝 · stake
        (499, 1429, 687, 1471),  # 톱질하다 · to saw
        (706, 1429, 921, 1471),  # 벌채지 · logging site
        (939, 1429, 1119, 1471),  # 집재장 · log yard
    ]
    page_207_boxes = tree_boxes + tool_boxes + heading_term_boxes + step_boxes + wrapping_related_boxes
    page_210_boxes = logging_step_boxes + logging_machine_boxes + logging_related_boxes
    for item_index, box in enumerate(page_207_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch50-v{item_index:03d}.webp")
    for item_index, box in enumerate(page_210_boxes, start=len(page_207_boxes) + 1):
        crop(pages[4], box, f"vocabulary/items/ch50-v{item_index:03d}.webp")

    excerpts = [
        (1, (194, 251, 1518, 760), "vocabulary/tree-and-tools.webp"),
        (1, (194, 771, 1518, 1559), "vocabulary/root-ball-wrapping-steps.webp"),
        (1, (194, 1727, 1518, 2173), "practice/root-ball-picture-conversations.webp"),
        (2, (137, 253, 1463, 714), "grammar/daga-pattern.webp"),
        (2, (137, 768, 1463, 1485), "practice/daga-sentences.webp"),
        (2, (137, 1537, 1463, 2183), "practice/daga-speaking.webp"),
        (3, (194, 114, 1522, 1110), "conversation/root-ball-wrapping-dialogue.webp"),
        (3, (194, 1125, 1518, 1352), "practice/root-ball-wrapping-answer-me.webp"),
        (3, (194, 1373, 1518, 1854), "practice/trenching-speaking.webp"),
        (3, (194, 1869, 1518, 2200), "pronunciation/nieun-next-to-rieul.webp"),
        (4, (137, 253, 1463, 1385), "vocabulary/logging-work.webp"),
        (4, (137, 1540, 1463, 2183), "practice/logging-work-matching.webp"),
        (5, (194, 253, 1518, 749), "grammar/indirect-quotation-short-forms.webp"),
        (5, (194, 794, 1518, 1544), "practice/indirect-quotation-sentences.webp"),
        (5, (194, 1597, 1518, 2185), "practice/phone-message.webp"),
        (6, (137, 114, 1471, 1045), "conversation/bucking-work-dialogue.webp"),
        (6, (137, 1055, 1463, 1286), "practice/bucking-work-answer-me.webp"),
        (6, (137, 1318, 1463, 1854), "practice/text-message-speaking.webp"),
        (6, (137, 1882, 1463, 2183), "useful-expression/i-feel-motivated-to-work.webp"),
        (7, (194, 114, 1518, 1799), "culture/korea-forest-resources.webp"),
        (7, (194, 1816, 1518, 2183), "practice/self-assessment.webp"),
        (8, (137, 114, 1463, 2179), "reading/eps-topik-reading.webp"),
        (9, (194, 114, 1518, 1514), "listening/eps-topik-listening.webp"),
        (9, (194, 1601, 1518, 2183), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = 1 + len(page_207_boxes) + len(page_210_boxes) + len(excerpts)
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
