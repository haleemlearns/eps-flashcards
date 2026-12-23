"""Render Chapter 41 source scans and source-faithful WebP crops.

Usage: python scripts/generate-chapter-41-assets.py /path/to/41.pdf
Requires PyMuPDF and Pillow in the local content-preparation environment.
The user-provided PDF is not copied into the repository.
"""
from pathlib import Path
import argparse

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "public" / "images" / "chapter-41"
SCALE = 2.78
WEBP_QUALITY = 90


def save_webp(image: Image.Image, relative_path: str) -> None:
    target = ASSET_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def crop(page: Image.Image, box: tuple[int, int, int, int], relative_path: str) -> None:
    save_webp(page.crop(box), relative_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Chapter 41 source pages and image crops.")
    parser.add_argument("source_pdf", type=Path, help="The supplied ten-page 41.pdf")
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
        save_webp(image, f"source-pages/page-{index + 115}.webp")

    # Opener and full vocabulary panels.
    crop(pages[0], (0, 30, 1655, 1585), "hero-textile-manufacturing.webp")
    crop(pages[1], (95, 85, 1550, 1330), "vocabulary/yarn-storage-and-management.webp")
    crop(pages[4], (95, 150, 1550, 1520), "vocabulary/dyeing-process.webp")

    # Page 117: twelve illustrated vocabulary terms, followed by two rows of related words.
    yarn_picture_boxes = [
        (235, 255, 495, 490),   # 원사
        (560, 255, 825, 490),   # 습도
        (890, 255, 1155, 490),  # 습하다
        (1215, 255, 1485, 490), # 건조하다
        (235, 555, 495, 800),   # 조절하다
        (560, 555, 825, 800),   # 측정하다
        (890, 555, 1155, 800),  # 유지하다
        (1215, 555, 1485, 800), # 일정하다
        (235, 870, 495, 1110),  # 직사광선을 피하다
        (560, 870, 825, 1110),  # 통풍이 잘되다
        (890, 870, 1155, 1110), # 변색되다
        (1215, 870, 1485, 1110),# 오염되다
    ]
    for item_index, box in enumerate(yarn_picture_boxes, start=1):
        crop(pages[1], box, f"vocabulary/items/ch41-v{item_index:03d}.webp")

    yarn_related_boxes = [
        (210, 1210, 450, 1260),  # 약해지다
        (460, 1210, 700, 1260),  # 장마철
        (710, 1210, 990, 1260),  # 민감하다
        (1000, 1210, 1190, 1260),# 주기적
        (1195, 1210, 1450, 1260),# 관리 대장
        (210, 1260, 540, 1310),  # 온습도계
        (550, 1260, 755, 1310),  # 적정
        (765, 1260, 885, 1310),  # 벌레
    ]
    for item_index, box in enumerate(yarn_related_boxes, start=13):
        crop(pages[1], box, f"vocabulary/items/ch41-v{item_index:03d}.webp")

    # Page 120: six fiber names, eight dyeing actions, and nine related words.
    fiber_boxes = [
        (185, 510, 385, 590),   # 면 / cotton
        (390, 510, 590, 590),   # 모 / wool
        (595, 510, 805, 590),   # 견 / silk
        (815, 510, 1020, 590),  # 나일론 / nylon
        (1025, 510, 1225, 590), # 아크릴 / acrylic
        (1235, 510, 1435, 590), # 폴리에스터 / polyester
    ]
    for item_index, box in enumerate(fiber_boxes, start=21):
        crop(pages[4], box, f"vocabulary/items/ch41-v{item_index:03d}.webp")

    dyeing_action_boxes = [
        (185, 690, 460, 925),   # 원단을 넣다
        (500, 690, 780, 925),   # 약품을 넣다
        (820, 690, 1100, 925),  # 표백하다
        (1135, 690, 1418, 925), # 원단을 펴다
        (185, 1015, 460, 1250), # 염료를 섞다
        (500, 1015, 780, 1250), # 염색하다
        (820, 1015, 1100, 1250),# 세척하다
        (1135, 1015, 1418, 1250),# 건조하다/말리다
    ]
    for item_index, box in enumerate(dyeing_action_boxes, start=27):
        crop(pages[4], box, f"vocabulary/items/ch41-v{item_index:03d}.webp")

    dyeing_related_boxes = [
        (160, 1400, 385, 1455),  # 하얗다
        (395, 1400, 605, 1455),  # 불순물
        (615, 1400, 850, 1455),  # 제거하다
        (860, 1400, 1090, 1455), # 탈수
        (1100, 1400, 1315, 1455),# 서두르다
        (160, 1455, 410, 1495),  # 고르다
        (415, 1455, 615, 1495),  # 엉키다
        (625, 1455, 775, 1495),  # 막대기
        (785, 1455, 930, 1495),  # 젓다
    ]
    for item_index, box in enumerate(dyeing_related_boxes, start=35):
        crop(pages[4], box, f"vocabulary/items/ch41-v{item_index:03d}.webp")

    # Practice, grammar, conversations, culture, and EPS-TOPIK excerpts.
    excerpts = [
        (1, (90, 1330, 1550, 2220), "practice/yarn-storage-sentences.webp"),
        (2, (90, 75, 1550, 920), "grammar/-(eu)geona-pattern.webp"),
        (2, (90, 920, 1550, 1500), "practice/-(eu)geona-sentences.webp"),
        (2, (90, 1490, 1550, 2220), "practice/-(eu)geona-conversations.webp"),
        (3, (85, 70, 1560, 1090), "conversation/yarn-storage-dialogue.webp"),
        (3, (90, 1080, 1550, 1345), "practice/yarn-storage-answer-me.webp"),
        (3, (90, 1330, 1550, 1795), "practice/yarn-storage-speaking.webp"),
        (3, (90, 1790, 1550, 2220), "pronunciation/eulge-tensing.webp"),
        (4, (90, 1430, 1550, 2220), "practice/dyeing-process-matching.webp"),
        (5, (90, 75, 1550, 820), "grammar/aya-eoya-pattern.webp"),
        (5, (90, 810, 1550, 1495), "practice/aya-eoya-sentence-rewrite.webp"),
        (5, (90, 1490, 1550, 2220), "practice/aya-eoya-conversations.webp"),
        (6, (85, 70, 1560, 1120), "conversation/dyeing-process-dialogue.webp"),
        (6, (90, 1110, 1550, 1430), "practice/dyeing-process-answer-me.webp"),
        (6, (90, 1420, 1550, 1840), "practice/dyeing-process-speaking.webp"),
        (6, (90, 1835, 1550, 2220), "useful-expression/please-teach-me-a-lot.webp"),
        (7, (75, 60, 1580, 1865), "culture/koreas-textile-fashion-industry.webp"),
        (7, (90, 1840, 1550, 2220), "practice/self-assessment.webp"),
        (8, (70, 60, 1580, 2230), "reading/eps-topik-reading.webp"),
        (9, (70, 60, 1580, 1570), "listening/eps-topik-listening.webp"),
        (9, (85, 1560, 1570, 2230), "listening/printed-listening-script.webp"),
    ]
    for page_index, box, relative_path in excerpts:
        crop(pages[page_index], box, relative_path)

    crop_count = (
        3
        + len(yarn_picture_boxes)
        + len(yarn_related_boxes)
        + len(fiber_boxes)
        + len(dyeing_action_boxes)
        + len(dyeing_related_boxes)
        + len(excerpts)
    )
    print(f"Rendered {len(pages)} source pages and {crop_count} reviewed crops in {ASSET_DIR}")


if __name__ == "__main__":
    main()
