"""Generate Chapter 40 learner data and its verified source-book sidecar.

Run generate-chapter-40-assets.py against the supplied 40.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-40/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-40"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"
AUDIO_NOTE = (
    "No playable recording was supplied or found in the repository or user-upload directory. "
    "No generated speech is presented as textbook audio."
)


def text(korean=None, sourceEnglish=None, learnerEnglish=None, learnerTamil=None):
    """Keep printed English separate from supplementary learner support."""
    return {
        key: value
        for key, value in {
            "korean": korean,
            "sourceEnglish": sourceEnglish,
            "learnerEnglish": learnerEnglish,
            "learnerTamil": learnerTamil,
        }.items()
        if value is not None
    }


def source_ref(pdf, printed, note=None):
    result = {"pdfPage": pdf, "printedPage": printed, "verification": "verified"}
    if note:
        result["note"] = note
    return result


def illustration(rel, alt, caption=None):
    path = ASSETS / rel
    with Image.open(path) as image:
        result = {
            "src": "/images/chapter-40/" + rel,
            "alt": alt,
            "width": image.width,
            "height": image.height,
        }
    if caption:
        result["caption"] = caption
    return result


def block(block_id, kind, title, pdf, printed, source_note=None, **extra):
    return {
        "id": block_id,
        "kind": kind,
        "title": title,
        "source": source_ref(pdf, printed, source_note),
        **extra,
    }


def page(pdf, printed, title, blocks):
    return {
        "pdfPage": pdf,
        "printedPage": printed,
        "title": title,
        "image": f"/images/chapter-40/source-pages/page-{printed}.webp",
        "verification": "verified",
        "blocks": blocks,
    }


def activity(activity_id, kind, instructions, prompt_items=None, questions=None, note=None):
    result = {
        "id": activity_id,
        "kind": kind,
        "instructions": instructions,
        "answerKeyStatus": "not-provided",
    }
    if prompt_items is not None:
        result["promptItems"] = prompt_items
    if questions is not None:
        result["questions"] = questions
    if note:
        result["note"] = note
    return result


def option(option_id, korean=None, english=None, tamil=None):
    return {
        "id": option_id,
        "text": text(korean=korean, learnerEnglish=english, learnerTamil=tamil),
    }


def question(question_id, prompt, options=None, stimulus=None):
    result = {"id": question_id, "prompt": prompt}
    if options is not None:
        result["options"] = options
    if stimulus is not None:
        result["stimulus"] = stimulus
    return result


# Printed Korean terms and source-English glosses are transcribed from pp. 107 and 110.
# Tamil meanings, romanization, and example sentences are supplementary learner support.
vocabulary_source = [
    # Page 107: mixing terms.
    ("혼합하다", "honhaphada", "கலக்குதல்.", "to mix", "Mixing", 107,
     "원재료와 첨가제를 혼합해요.", "Wonjaeryowa cheomgajereul honhaphaeyo.",
     "மூலப்பொருளையும் சேர்க்கைப் பொருளையும் கலக்கிறோம்.", "Mix the raw material and additive.", "easy"),
    ("원재료", "wonjaeryo", "மூலப்பொருள்.", "raw material", "Mixing", 107,
     "원재료를 전자 저울로 측정해요.", "Wonjaeryoreul jeonja jeoullo cheukjeonghaeyo.",
     "மூலப்பொருளை மின்னணு தராசால் அளவிடுகிறோம்.", "Measure the raw material with an electronic scale.", "easy"),
    ("첨가제", "cheomgaje", "சேர்க்கைப் பொருள்.", "additive", "Mixing", 107,
     "첨가제의 비율을 먼저 확인해요.", "Cheomgajeui biyureul meonjeo hwaginhaeyo.",
     "சேர்க்கைப் பொருளின் விகிதத்தை முதலில் சரிபார்க்கிறோம்.", "Check the additive ratio first.", "medium"),
    ("혼합기", "honhapgi", "கலக்கும் இயந்திரம்.", "mixer", "Mixing", 107,
     "작업이 끝나면 혼합기를 청소해요.", "Jageobi kkeunnamyeon honhapgireul cheongsohaeyo.",
     "வேலை முடிந்ததும் கலக்கும் இயந்திரத்தைச் சுத்தம் செய்கிறோம்.", "Clean the mixer when the work is finished.", "easy"),
    # Page 107: measuring terms.
    ("측정하다", "cheukjeonghada", "அளவிடுதல்.", "to measure", "Measuring", 107,
     "제품의 무게를 정확하게 측정해요.", "Jepumui muge-reul jeonghwakhage cheukjeonghaeyo.",
     "தயாரிப்பின் எடையைத் துல்லியமாக அளவிடுகிறோம்.", "Measure the product's weight accurately.", "easy"),
    ("접시 저울", "jeopsi jeoul", "தட்டு தராசு.", "pan scale", "Measuring", 107,
     "접시 저울로 재료의 무게를 재요.", "Jeopsi jeoullo jaeryoui muge-reul jaeyo.",
     "தட்டு தராசால் பொருளின் எடையை அளக்கிறோம்.", "Weigh the material with a pan scale.", "easy"),
    ("전자 저울", "jeonja jeoul", "மின்னணு தராசு.", "electronic scale", "Measuring", 107,
     "전자 저울로 중량을 측정하세요.", "Jeonja jeoullo jungnyangeul cheukjeonghaseyo.",
     "மின்னணு தராசால் நிறையை அளவிடுங்கள்.", "Measure the weight with an electronic scale.", "easy"),
    ("무게를 재다, 중량을 측정하다", "muge-reul jaeda, jungnyangeul cheukjeonghada",
     "எடையை அளத்தல்; நிறையை அளவிடுதல்.", "to weigh, to measure weight", "Measuring", 107,
     "원재료의 중량을 먼저 재요.", "Wonjaeryoui jungnyangeul meonjeo jaeyo.",
     "மூலப்பொருளின் நிறையை முதலில் அளக்கிறோம்.", "Weigh the raw material first.", "easy"),
    ("가로", "garo", "அகலம்.", "width", "Measuring", 107,
     "제품의 가로를 재요.", "Jepumui garoreul jaeyo.",
     "தயாரிப்பின் அகலத்தை அளக்கிறோம்.", "Measure the product's width.", "easy"),
    ("세로", "sero", "செங்குத்து நீளம்.", "vertical length", "Measuring", 107,
     "제품의 세로를 재요.", "Jepumui seroreul jaeyo.",
     "தயாரிப்பின் செங்குத்து நீளத்தை அளக்கிறோம்.", "Measure the product's vertical length.", "easy"),
    ("자", "ja", "அளவுகோல்.", "ruler", "Measuring", 107,
     "자로 길이를 재요.", "Jaro gireul jaeyo.",
     "அளவுகோலால் நீளத்தை அளக்கிறோம்.", "Measure the length with a ruler.", "easy"),
    ("줄자", "julja", "அளவிடும் நாடா.", "tape measure", "Measuring", 107,
     "줄자로 부품의 길이를 재요.", "Juljaro bupumui gireul jaeyo.",
     "அளவிடும் நாடாவால் பாகத்தின் நீளத்தை அளக்கிறோம்.", "Measure the part's length with a tape measure.", "easy"),
    ("버니어 캘리퍼스", "beonieo kaellipeoseu", "வெர்னியர் கலிப்பர்.", "vernier calipers", "Measuring", 107,
     "버니어 캘리퍼스로 길이를 측정해요.", "Beonieo kaellipeoseuro gireul cheukjeonghaeyo.",
     "வெர்னியர் கலிப்பரால் நீளத்தை அளவிடுகிறோம்.", "Measure the length with vernier calipers.", "medium"),
    ("길이를 측정하다", "gireul cheukjeonghada", "நீளத்தை அளவிடுதல்.", "to measure length", "Measuring", 107,
     "부품의 길이를 정확하게 측정해요.", "Bupumui gireul jeonghwakhage cheukjeonghaeyo.",
     "பாகத்தின் நீளத்தைத் துல்லியமாக அளவிடுகிறோம்.", "Measure the part's length accurately.", "medium"),
    # Page 107: related words.
    ("비율", "biyul", "விகிதம்.", "ratio", "Mixing and Measuring Related Words", 107,
     "원재료와 첨가제의 비율을 확인해요.", "Wonjaeryowa cheomgajeui biyureul hwaginhaeyo.",
     "மூலப்பொருள் மற்றும் சேர்க்கைப் பொருளின் விகிதத்தைச் சரிபார்க்கிறோம்.", "Check the ratio of raw material to additive.", "medium"),
    ("투입하다", "tuiphada", "உள்ளிடுதல்; சேர்த்தல்.", "to insert", "Mixing and Measuring Related Words", 107,
     "원재료를 혼합기에 투입해요.", "Wonjaeryoreul honhapgie tuiphaeyo.",
     "மூலப்பொருளை கலக்கும் இயந்திரத்தில் சேர்க்கிறோம்.", "Insert the raw material into the mixer.", "medium"),
    # Page 110: product-defect terms.
    ("검사하다", "geomsahada", "ஆய்வு செய்தல்.", "to inspect", "Product Defects", 110,
     "제품에 불량이 있는지 검사해요.", "Jepume bullyangi inneunji geomsa-haeyo.",
     "தயாரிப்பில் குறைபாடு உள்ளதா என ஆய்வு செய்கிறோம்.", "Inspect the product for defects.", "easy"),
    ("불량품이 나오다", "bullyangpumi naoda", "குறைபாடுள்ள பொருள் வெளிவருதல்.",
     "to come out as a defective product", "Product Defects", 110,
     "기계에서 불량품이 나왔어요.", "Gigyeeseo bullyangpumi nawasseoyo.",
     "இயந்திரத்திலிருந்து குறைபாடுள்ள பொருள் வெளியானது.", "A defective product came out of the machine.", "medium"),
    ("휘다", "hwida", "வளைதல்.", "to bend, to be bent", "Product Defects", 110,
     "온도가 너무 낮으면 제품이 휠 수 있어요.", "Ondoga neomu naj-eumyeon jepumi hwil su isseoyo.",
     "வெப்பநிலை மிகவும் குறைந்தால் தயாரிப்பு வளைந்து போகலாம்.", "If the temperature is too low, the product may bend.", "medium"),
    ("성형이 덜 되다", "seonghyeongi deol doeda", "முழுமையற்ற வார்ப்பாக உருவாகுதல்.",
     "to have incomplete molding", "Product Defects", 110,
     "제품의 성형이 덜 됐어요.", "Jepumui seonghyeongi deol dwaesseoyo.",
     "தயாரிப்பின் வார்ப்பு முழுமையடையவில்லை.", "The product was not molded completely.", "medium"),
    ("깨지다", "kkaejida", "உடைதல்.", "to break", "Product Defects", 110,
     "압력이 너무 높으면 제품이 깨질 수 있어요.", "Amnyeogi neomu nopeumyeon jepumi kkaejil su isseoyo.",
     "அழுத்தம் மிகவும் அதிகமாக இருந்தால் தயாரிப்பு உடையலாம்.", "If the pressure is too high, the product may break.", "easy"),
    ("검은 점이 생기다", "geomeun jeomi saenggida", "கருப்புப் புள்ளிகள் தோன்றுதல்.",
     "to have black spots appear", "Product Defects", 110,
     "제품 표면에 검은 점이 생겼어요.", "Jepum pyomyeone geomeun jeomi saenggyeosseoyo.",
     "தயாரிப்பின் மேற்பரப்பில் கருப்புப் புள்ளிகள் தோன்றின.", "Black spots appeared on the product's surface.", "medium"),
    ("검은 줄이 생기다", "geomeun juli saenggida", "கருப்புக் கோடுகள் தோன்றுதல்.",
     "to have black lines appear", "Product Defects", 110,
     "제품에 검은 줄이 생겼어요.", "Jepume geomeun juli saenggyeosseoyo.",
     "தயாரிப்பில் கருப்புக் கோடுகள் தோன்றின.", "Black lines appeared on the product.", "medium"),
    # Page 110: actions used when defects occur.
    ("작동을 중지하다", "jakdongeul jungjihada", "இயக்கத்தை நிறுத்துதல்.",
     "to stop the operation", "Actions", 110,
     "불량품이 나오면 기계 작동을 중지하세요.", "Bullyangpumi naomyeon gigye jakdongeul jungjihaseyo.",
     "குறைபாடுள்ள பொருள் வந்தால் இயந்திரத்தின் இயக்கத்தை நிறுத்துங்கள்.", "Stop the machine if a defective product comes out.", "medium"),
    ("살펴보다", "salpyeoboda", "கவனமாகப் பார்த்தல்.", "to take a look", "Actions", 110,
     "기계에 다른 원인이 있는지 살펴봅시다.", "Gigyee dareun wonini inneunji salpyeobopsida.",
     "இயந்திரத்தில் வேறு காரணம் உள்ளதா என்று கவனமாகப் பார்ப்போம்.", "Let's take a look to see if there is another cause in the machine.", "easy"),
    ("압력", "amnyeok", "அழுத்தம்.", "pressure", "Actions", 110,
     "압력이 너무 높아요.", "Amnyeogi neomu nopayo.",
     "அழுத்தம் மிகவும் அதிகமாக உள்ளது.", "The pressure is too high.", "easy"),
    ("압력을 낮추다", "amnyeogeul natchuda", "அழுத்தத்தைக் குறைத்தல்.",
     "to lower the pressure", "Actions", 110,
     "압력을 조금 낮추세요.", "Amnyeogeul jogeum natchuseyo.",
     "அழுத்தத்தைச் சிறிது குறையுங்கள்.", "Lower the pressure a little.", "medium"),
    ("압력을 높이다", "amnyeogeul nopida", "அழுத்தத்தை உயர்த்துதல்.",
     "to raise the pressure", "Actions", 110,
     "필요하면 압력을 높여요.", "Piryohamyeon amnyeogeul nopyeoyo.",
     "தேவைப்பட்டால் அழுத்தத்தை உயர்த்துகிறோம்.", "Raise the pressure if needed.", "medium"),
    ("온도를 조절하다", "ondoreul jojeolhada", "வெப்பநிலையைச் சரிசெய்தல்.",
     "to adjust the temperature", "Actions", 110,
     "제품에 맞게 온도를 조절하세요.", "Jepume matge ondoreul jojeolhaseyo.",
     "தயாரிப்புக்கு ஏற்றவாறு வெப்பநிலையைச் சரிசெய்யுங்கள்.", "Adjust the temperature to suit the product.", "medium"),
    ("온도를 낮추다", "ondoreul natchuda", "வெப்பநிலையைக் குறைத்தல்.",
     "to lower the temperature", "Actions", 110,
     "온도가 너무 높으면 온도를 낮추세요.", "Ondoga neomu nopeumyeon ondoreul natchuseyo.",
     "வெப்பநிலை மிகவும் அதிகமாக இருந்தால் அதைக் குறையுங்கள்.", "Lower the temperature if it is too high.", "medium"),
    ("온도를 높이다", "ondoreul nopida", "வெப்பநிலையை உயர்த்துதல்.",
     "to raise the temperature", "Actions", 110,
     "필요하면 온도를 조금 높이세요.", "Piryohamyeon ondoreul jogeum nopyeuseyo.",
     "தேவைப்பட்டால் வெப்பநிலையைச் சிறிது உயர்த்துங்கள்.", "Raise the temperature a little if needed.", "medium"),
    # Page 110: related words.
    ("제품", "jepum", "தயாரிப்பு.", "product", "Product Defect Related Words", 110,
     "제품의 표면을 검사해요.", "Jepumui pyomyeoneul geomsa-haeyo.",
     "தயாரிப்பின் மேற்பரப்பை ஆய்வு செய்கிறோம்.", "Inspect the product's surface.", "easy"),
    ("이상이 있다", "isangi itda", "கோளாறு இருத்தல்.", "to have an issue", "Product Defect Related Words", 110,
     "제품에 이상이 있어요.", "Jepume isangi isseoyo.",
     "தயாரிப்பில் கோளாறு உள்ளது.", "There is an issue with the product.", "medium"),
    ("표면", "pyomyeon", "மேற்பரப்பு.", "surface", "Product Defect Related Words", 110,
     "제품 표면을 잘 살펴보세요.", "Jepum pyomyeoneul jal salpyeoboseyo.",
     "தயாரிப்பின் மேற்பரப்பை நன்றாகப் பாருங்கள்.", "Take a careful look at the product's surface.", "easy"),
    ("원인", "wonin", "காரணம்.", "cause", "Product Defect Related Words", 110,
     "불량품이 나온 원인을 찾아요.", "Bullyangpumi naon wonineul chajayo.",
     "குறைபாடுள்ள பொருள் வந்ததற்கான காரணத்தைக் கண்டறிகிறோம்.", "Find the cause of the defective product.", "easy"),
    ("조치를 취하다", "jochireul chwihada", "நடவடிக்கை எடுத்தல்.", "to take action", "Product Defect Related Words", 110,
     "문제가 생기면 필요한 조치를 취하세요.", "Munje-ga saenggimyeon piryohan jochireul chwihaseyo.",
     "பிரச்சினை ஏற்பட்டால் தேவையான நடவடிக்கையை எடுங்கள்.", "Take the necessary action if a problem occurs.", "medium"),
]

category_tags = {
    "Mixing": "mixing",
    "Measuring": "measuring",
    "Mixing and Measuring Related Words": "mixing-measuring-related",
    "Product Defects": "product-defects",
    "Actions": "product-defect-actions",
    "Product Defect Related Words": "product-defect-related",
}
vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    item_id = f"ch40-v{index:03d}"
    image_path = ASSETS / "vocabulary" / "items" / f"{item_id}.webp"
    if not image_path.is_file():
        raise FileNotFoundError(f"Missing source vocabulary crop: {image_path}")
    vocabulary.append({
        "id": item_id,
        "chapter": 40,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-40/vocabulary/items/{item_id}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-40", category_tags[category]],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 40,
    "slug": "chapter-40",
    "title": "플라스틱 고무 성형",
    "englishTitle": "Plastic and Rubber Molding",
    "description": "Use expressions for mixing and measuring, describe product defects and corrective actions, use -는 대신에 and -나/(으)ㄴ가 보다, and learn about eco-friendly energy.",
    "heroImage": "/images/chapter-40/hero-plastic-rubber-molding.webp",
    "categoryDescriptions": {
        "Mixing": "Four illustrated mixing words printed on page 107.",
        "Measuring": "Ten illustrated measuring words and tools printed on page 107.",
        "Mixing and Measuring Related Words": "Two related words printed in the page 107 blue strip.",
        "Product Defects": "Seven illustrated product-defect terms printed on page 110.",
        "Actions": "Eight illustrated actions for responding to defects printed on page 110.",
        "Product Defect Related Words": "Five related words printed in the page 110 blue strip.",
    },
    "practicePattern": {
        "korean": "온도가 너무 높은가 봐요.",
        "romanization": "Ondoga neomu nopeunga bwayo.",
        "tamilMeaning": "வெப்பநிலை மிகவும் அதிகமாக இருப்பதாகத் தெரிகிறது.",
        "englishMeaning": "It seems the temperature is too high.",
        "note": "Printed in the chapter-opening speech bubble. Romanization, Tamil, and English are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "instead-of-neun-daesine",
            "koreanPattern": "-는 대신에",
            "tamilTitle": "ஒரு செயலுக்குப் பதிலாக மற்றொரு செயலைச் சொல்லும் -는 대신에",
            "beginnerSummaryTamil": "ஒரு செயலைச் செய்வதற்குப் பதிலாக வேறொரு செயலைச் செய்வதைக் குறிக்க, வினைச்சொல்லுடன் ‘-는 대신에’ சேர்க்கப்படுகிறது. பெயர்ச்சொல்லுக்குப் பின் ‘대신에’ பயன்படுத்தப்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "வினைச்சொல்லுடன் -는 대신에",
                    "formula": "동사 어간 + -는 대신에 · 가다 → 가는 대신에",
                    "explanationTamil": "ஒரு செயலைச் செய்யாமல், அதற்குப் பதிலாக அடுத்த செயலைச் செய்வதைச் சொல்ல வினைச்சொல்லுடன் -는 대신에 சேர்க்கவும்.",
                },
                {
                    "titleTamil": "பெயர்ச்சொல்லுடன் 대신에",
                    "formula": "명사 + 대신에 · 절단 가위 대신에",
                    "explanationTamil": "ஒரு பொருளுக்குப் பதிலாக வேறொரு பொருளைப் பயன்படுத்தும்போது பெயர்ச்சொல்லுக்குப் பின் 대신에 சேர்க்கவும்.",
                },
            ],
            "examples": [
                {
                    "korean": "망치로 두드리는 대신에 드라이버로 조여 보세요.",
                    "romanization": "Mangchiro dudeurineun daesine deuraibeoro joyeo boseyo.",
                    "tamilMeaning": "சுத்தியலால் அடிப்பதற்குப் பதிலாக ஸ்க்ரூடிரைவரால் இறுக்கிப் பாருங்கள்.",
                    "source": "textbook",
                    "sourcePage": 108,
                },
                {
                    "korean": "오늘 자하라 씨를 못 만나는 대신에 주말에 만나기로 했어요.",
                    "romanization": "Oneul Jahara ssireul mot mannaneun daesine jumare mannagiro haesseoyo.",
                    "tamilMeaning": "இன்று ஜஹாராவைச் சந்திக்க முடியாததால், அதற்குப் பதிலாக வார இறுதியில் சந்திக்க முடிவு செய்தோம்.",
                    "source": "textbook",
                    "sourcePage": 108,
                },
                {
                    "korean": "휴가 때 고향에 가는 대신에 동료들과 여행을 가려고 합니다.",
                    "romanization": "Hyuga ttae gohyange ganeun daesine dongnyodeulgwa yeohaengeul garyeogo hamnida.",
                    "tamilMeaning": "விடுமுறையில் சொந்த ஊருக்குச் செல்வதற்குப் பதிலாக, சக ஊழியர்களுடன் பயணம் செல்லத் திட்டமிடுகிறேன்.",
                    "source": "textbook",
                    "sourcePage": 108,
                },
                {
                    "korean": "절단 가위 대신에 전기 절단기를 사용해 보세요.",
                    "romanization": "Jeoldan gaw wi daesine jeongi jeoldangireul sayonghae boseyo.",
                    "tamilMeaning": "வெட்டுக் கத்தரிக்குப் பதிலாக மின்சார வெட்டுக் கருவியைப் பயன்படுத்திப் பாருங்கள்.",
                    "source": "textbook",
                    "sourcePage": 108,
                },
                {
                    "korean": "내일은 닛차난 씨 대신에 자하라 씨가 혼합 작업을 할 거예요.",
                    "romanization": "Naeireun Nitchanan ssi daesine Jahara ssiga honhap jageobeul hal geoyeyo.",
                    "tamilMeaning": "நாளை நிட்சனனுக்குப் பதிலாக ஜஹாரா கலக்கும் வேலையைச் செய்வார்.",
                    "source": "textbook",
                    "sourcePage": 108,
                },
            ],
            "tipTamil": "வினைச்சொல்லுக்குப் பிறகு வரும் 대신에-க்கு முன் -는 சேர்க்கப்படுகிறது; பெயர்ச்சொல்லுக்குப் பின் நேரடியாக 대신에 வருகிறது.",
            "sourcePages": [108],
        },
        {
            "id": "speculation-na-(eu)n-ga-boda",
            "koreanPattern": "-나/(으)ㄴ가 보다",
            "tamilTitle": "ஒரு சூழலை வைத்து ஊகிப்பதைக் குறிக்கும் -나/(으)ㄴ가 보다",
            "beginnerSummaryTamil": "ஒரு உண்மை அல்லது சூழலை அடிப்படையாகக் கொண்டு ஊகத்தைச் சொல்ல, வினைச்சொல் அல்லது பெயரடையுடன் ‘-나/(으)ㄴ가 보다’ சேர்க்கப்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "வினைச்சொற்கள் மற்றும் 있다/없다",
                    "formula": "동사, 있다/없다 + -나 보다 · 먹다 → 먹나 보다 · 일하다 → 일하나 보다",
                    "explanationTamil": "வினைச்சொல் அல்லது 있다/없다 உடன் -나 보다 சேர்த்து சூழலிலிருந்து ஊகத்தைச் சொல்லுங்கள்.",
                },
                {
                    "titleTamil": "மெய்யெழுத்தில் முடியும் பெயரடைகள்",
                    "formula": "받침 O → -은가 보다 · 많다 → 많은가 보다",
                    "explanationTamil": "பெயரடை வேரில் இறுதி மெய் இருந்தால் -은가 보다 சேர்க்கவும்.",
                },
                {
                    "titleTamil": "உயிரெழுத்து அல்லது ㄹ-இல் முடியும் பெயரடைகள்",
                    "formula": "받침 X, ㄹ → -ㄴ가 보다 · 바쁘다 → 바쁜가 보다 · 힘들다 → 힘든가 보다",
                    "explanationTamil": "பெயரடை வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -ㄴ가 보다 சேர்க்கவும்.",
                },
            ],
            "examples": [
                {
                    "korean": "밤 9시인데 아직도 사람들이 일하나 봐요.",
                    "romanization": "Bam ahopsi-inde ajikdo saramdeuri ilhana bwayo.",
                    "tamilMeaning": "இரவு ஒன்பது மணி; மக்கள் இன்னும் வேலை செய்கிறார்கள் போலிருக்கிறது.",
                    "source": "textbook",
                    "sourcePage": 111,
                },
                {
                    "korean": "오늘도 야근을 해요? 일이 많은가 봐요.",
                    "romanization": "Oneuldo yageuneul haeyo? Iri maneunga bwayo.",
                    "tamilMeaning": "இன்றும் கூடுதல் நேரம் வேலை செய்கிறீர்களா? வேலை அதிகமாக இருக்கிறது போலிருக்கிறது.",
                    "source": "textbook",
                    "sourcePage": 111,
                },
                {
                    "korean": "칼로 씨가 오늘도 출근을 안 했어요. 많이 아픈가 봐요.",
                    "romanization": "Kallo ssiga oneuldo chulgeuneul an haesseoyo. Mani apeunga bwayo.",
                    "tamilMeaning": "காலோ இன்று கூட வேலைக்கு வரவில்லை. மிகவும் உடல்நலமில்லாமல் இருக்கிறார் போலிருக்கிறது.",
                    "source": "textbook",
                    "sourcePage": 111,
                },
            ],
            "tipTamil": "வினைச்சொற்களுக்கு -나 보다; பெயரடைகளுக்கு 받침 உள்ளதா என்பதைப் பார்த்து -은가 보다 அல்லது -ㄴ가 보다 பயன்படுத்துங்கள்.",
            "sourcePages": [111],
        },
    ],
    "source": {
        "file": "40.pdf (user-provided source)",
        "pages": "Printed pages 106–115",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 106–115. The chapter opener and objectives, page 107 mixing/measuring vocabulary and unanswered matching task, both grammar lessons and their unanswered exercises, both conversations and speaking prompts, pronunciation rule and examples, page 110 defect vocabulary and unanswered picture dialogues, eco-friendly-energy article, three unmarked self-assessment statements, five reading questions, five listening questions, and all five printed listening-script items are represented in the source-book sidecar.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(106, 116)),
        "limitations": [
            "Tracks 223, 224, 225, 226, and 227 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. Matching tasks, workbook blanks, reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
            "Tamil meanings and translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Mixing",
        "Measuring",
        "Mixing and Measuring Related Words",
        "Product Defects",
        "Actions",
        "Product Defect Related Words",
    ],
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 106,
    text("플라스틱 고무 성형", "Plastic and Rubber Molding", learnerTamil="பிளாஸ்டிக் மற்றும் ரப்பர் வார்ப்பு"),
    [
        block("chapter-opening", "chapter-intro", text("플라스틱 고무 성형", "Plastic and Rubber Molding", learnerTamil="பிளாஸ்டிக் மற்றும் ரப்பர் வார்ப்பு"), 1, 106,
            illustration=illustration("hero-plastic-rubber-molding.webp", "Printed page 106 chapter opener showing plastic molding machinery, the chapter title, and the opening speech bubbles."),
            paragraphs=[
                text("문법: -는 대신에 · -나/(으)ㄴ가 보다", learnerEnglish="Grammar: -는 대신에 · -나/(으)ㄴ가 보다"),
                text("어휘: 혼합 및 측정 관련 어휘 · 제품 불량 관련 어휘", learnerEnglish="Vocabulary: Mixing and Measuring · Product Defects"),
                text("문화와 정보: 친환경 에너지", "Culture & Information: Eco-friendly Energy"),
            ],
            examples=[
                text("불량이 발생했어요.", learnerEnglish="A defect occurred.", learnerTamil="குறைபாடு ஏற்பட்டது."),
                text("온도가 너무 높은가 봐요. 온도를 조절하세요.", learnerEnglish="It seems the temperature is too high. Adjust the temperature.", learnerTamil="வெப்பநிலை மிகவும் அதிகமாக இருப்பதாகத் தெரிகிறது. வெப்பநிலையைச் சரிசெய்யுங்கள்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 106,
            paragraphs=[
                text("혼합과 측정에 필요한 표현을 사용할 수 있다.", "Can use expressions needed for mixing and measuring.", learnerTamil="கலத்தல் மற்றும் அளவிடுதலுக்குத் தேவையான சொற்றொடர்களைப் பயன்படுத்த முடியும்."),
                text("불량 발생에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the occurrence of defects.", learnerTamil="குறைபாடுகள் ஏற்படுவது குறித்து கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 107,
    text("어휘 1 · 혼합 및 측정", "Vocabulary 1 · Mixing and Measuring", learnerTamil="சொற்கள் 1 · கலத்தல் மற்றும் அளவிடுதல்"),
    [
        block("mixing-vocabulary", "vocabulary", text("혼합하다", learnerEnglish="Mixing", learnerTamil="கலத்தல்"), 2, 107,
            illustration=illustration("vocabulary/mixing-terms.webp", "Printed page 107 mixing panel with the mix heading, raw material, additive, and mixer."),
            vocabularyIds=[f"ch40-v{index:03d}" for index in range(1, 5)]),
        block("measuring-vocabulary", "vocabulary", text("측정하다", learnerEnglish="Measuring", learnerTamil="அளவிடுதல்"), 2, 107,
            illustration=illustration("vocabulary/measuring-terms.webp", "Printed page 107 measuring panel with scales, dimensions, rulers, tape measure, and vernier calipers."),
            vocabularyIds=[f"ch40-v{index:03d}" for index in range(5, 15)]),
        block("mixing-measuring-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 107,
            source_note="The two Korean terms and printed English glosses appear in the blue related-word strip.",
            illustration=illustration("vocabulary/mixing-measuring-related-words.webp", "Printed page 107 blue related-word strip with ratio and to insert."),
            vocabularyIds=["ch40-v015", "ch40-v016"]),
        block("mixing-measuring-matching-practice", "activity", text("관계있는 것을 연결하고 [보기]와 같이 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்."), 2, 107,
            illustration=illustration("practice/mixing-measuring-matching.webp", "Printed page 107 matching exercise; the ruler-to-length example is complete and four response lines remain blank."),
            examples=[text("[보기] 자로 길이를 재요.", learnerTamil="[எடுத்துக்காட்டு] அளவுகோலால் நீளத்தை அளக்கிறோம்.")],
            activities=[activity("mixing-measuring-matching", "matching",
                text("관계있는 것을 연결하고 [보기]와 같이 문장을 쓰세요.", learnerEnglish="Connect the related items and write the sentences as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்."),
                prompt_items=[
                    text("(1) 줄자", learnerEnglish="(1) tape measure", learnerTamil="(1) அளவிடும் நாடா"),
                    text("(2) 전자 저울", learnerEnglish="(2) electronic scale", learnerTamil="(2) மின்னணு தராசு"),
                    text("(3) 버니어 캘리퍼스", learnerEnglish="(3) vernier calipers", learnerTamil="(3) வெர்னியர் கலிப்பர்"),
                    text("(4) 접시 저울", learnerEnglish="(4) pan scale", learnerTamil="(4) தட்டு தராசு"),
                    text("무게", learnerEnglish="weight", learnerTamil="எடை"),
                    text("길이", learnerEnglish="length", learnerTamil="நீளம்"),
                ],
                questions=[
                    question("mixing-measuring-match-1", text("(1) ______________________________를 재요.", learnerEnglish="(1) ______________________________ Measure it.", learnerTamil="(1) ______________________________ஐ அளக்கிறோம்.")),
                    question("mixing-measuring-match-2", text("(2) ______________________________를 재요.", learnerEnglish="(2) ______________________________ Measure it.", learnerTamil="(2) ______________________________ஐ அளக்கிறோம்.")),
                    question("mixing-measuring-match-3", text("(3) ______________________________를 재요.", learnerEnglish="(3) ______________________________ Measure it.", learnerTamil="(3) ______________________________ஐ அளக்கிறோம்.")),
                    question("mixing-measuring-match-4", text("(4) ______________________________를 재요.", learnerEnglish="(4) ______________________________ Measure it.", learnerTamil="(4) ______________________________ஐ அளக்கிறோம்.")),
                ],
                note="The printed ruler-to-length example is complete; all four remaining matches and sentences remain unanswered.")]),
    ]))

pages.append(page(3, 108,
    text("문법 1 · -는 대신에", "Grammar 1 · -는 대신에", learnerTamil="இலக்கணம் 1 · -는 대신에"),
    [
        block("instead-of-grammar", "grammar", text("-는 대신에", learnerEnglish="-는 대신에", learnerTamil="ஒரு செயலுக்குப் பதிலாக மற்றொரு செயலைக் குறிக்கும் -는 대신에"), 3, 108,
            illustration=illustration("grammar/instead-of-pattern.webp", "Printed page 108 -는 대신에 explanation, verb examples, and noun 대신에 usage."),
            paragraphs=[
                text("‘-는 대신에’는 동사에 붙어 앞 절의 행위를 하지 않고 뒤 절의 행위로 바꾸어 함을 나타낸다.", "‘-는 대신에’ is attached to a verb to indicate doing the following action instead of the preceding action.", learnerTamil="முன்னர் கூறிய செயலைச் செய்வதற்குப் பதிலாக அடுத்த செயலைச் செய்வதைக் குறிக்க வினைச்சொல்லுடன் ‘-는 대신에’ சேர்க்கப்படுகிறது."),
                text("명사와 함께 사용할 때는 ‘명사 대신에’의 구성으로 사용한다.", "When used with nouns it takes the form ‘noun 대신에’.", learnerTamil="பெயர்ச்சொல்லுடன் பயன்படுத்தும்போது ‘பெயர்ச்சொல் + 대신에’ என்ற அமைப்பு வருகிறது."),
            ],
            examples=[
                text("망치로 두드리는 대신에 드라이버로 조여 보세요.", learnerTamil="சுத்தியலால் அடிப்பதற்குப் பதிலாக ஸ்க்ரூடிரைவரால் இறுக்கிப் பாருங்கள்."),
                text("오늘 자하라 씨를 못 만나는 대신에 주말에 만나기로 했어요.", learnerTamil="இன்று ஜஹாராவைச் சந்திக்க முடியாததால், அதற்குப் பதிலாக வார இறுதியில் சந்திக்க முடிவு செய்தோம்."),
                text("휴가 때 고향에 가는 대신에 동료들과 여행을 가려고 합니다.", learnerTamil="விடுமுறையில் சொந்த ஊருக்குச் செல்வதற்குப் பதிலாக, சக ஊழியர்களுடன் பயணம் செல்லத் திட்டமிடுகிறேன்."),
                text("절단 가위 대신에 전기 절단기를 사용해 보세요.", learnerTamil="வெட்டுக் கத்தரிக்குப் பதிலாக மின்சார வெட்டுக் கருவியைப் பயன்படுத்திப் பாருங்கள்."),
                text("내일은 닛차난 씨 대신에 자하라 씨가 혼합 작업을 할 거예요.", learnerTamil="நாளை நிட்சனனுக்குப் பதிலாக ஜஹாரா கலக்கும் வேலையைச் செய்வார்."),
            ]),
        block("instead-of-word-bank-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 108,
            illustration=illustration("practice/instead-of-word-bank.webp", "Printed page 108 -는 대신에 word bank and one completed example, followed by three unanswered sentences."),
            examples=[text("[보기] 길이를 정확히 재야 하니까 자로 재는 대신에 버니어 캘리퍼스로 측정하세요.", learnerTamil="[எடுத்துக்காட்டு] நீளத்தைத் துல்லியமாக அளக்க வேண்டியதால், அளவுகோலால் அளப்பதற்குப் பதிலாக வெர்னியர் கலிப்பரால் அளவிடுங்கள்.")],
            activities=[activity("instead-of-word-bank-sentences", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("자로 재다", learnerEnglish="measure with a ruler", learnerTamil="அளவுகோலால் அளத்தல்"),
                    text("망치로 박다", learnerEnglish="hammer in with a hammer", learnerTamil="சுத்தியலால் அடித்தல்"),
                    text("덮개로 덮어 놓다", learnerEnglish="cover with a lid", learnerTamil="மூடியால் மூடி வைத்தல்"),
                    text("핸드 카트로 옮기다", learnerEnglish="move with a hand cart", learnerTamil="கை வண்டியால் நகர்த்துதல்"),
                ],
                questions=[
                    question("instead-of-word-bank-1", text("(1) 이건 너무 무거우니까 ______________________________ 지게차로 운반하세요.", learnerEnglish="(1) This is too heavy, so ______________________________ transport it with a forklift.", learnerTamil="(1) இது மிகவும் கனமாக இருப்பதால் ______________________________ ஃபோர்க்லிஃப்டால் எடுத்துச் செல்லுங்கள்.")),
                    question("instead-of-word-bank-2", text("(2) 이건 나사못이니까 ______________________________ 드라이버로 조여야 돼요.", learnerEnglish="(2) This is a screw, so ______________________________ tighten it with a screwdriver.", learnerTamil="(2) இது திருகு என்பதால் ______________________________ ஸ்க்ரூடிரைவரால் இறுக்க வேண்டும்.")),
                    question("instead-of-word-bank-3", text("(3) 비가 많이 올 것 같으니까 제품을 ______________________________ 모두 창고 안으로 옮기는 게 좋겠어요.", learnerEnglish="(3) It looks like it will rain a lot, so it would be good to move all the products inside the warehouse ______________________________.", learnerTamil="(3) அதிகமாக மழை பெய்யும் போலிருப்பதால், தயாரிப்புகளை ______________________________ கிடங்குக்குள் நகர்த்துவது நல்லது.")),
                ],
                note="The printed example is complete; all three word-bank sentences remain unanswered.")]),
        block("instead-of-picture-sentences", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 108,
            illustration=illustration("practice/instead-of-picture-sentences.webp", "Printed page 108 picture exercise with one completed example and three unanswered instead-of sentences."),
            examples=[text("[보기] 접시 저울 대신에 전자 저울로 중량을 재세요.", learnerTamil="[எடுத்துக்காட்டு] தட்டு தராசுக்குப் பதிலாக மின்னணு தராசால் நிறையை அளவிடுங்கள்.")],
            activities=[activity("instead-of-picture-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("(1) 자 · 버니어 캘리퍼스", learnerEnglish="(1) ruler · vernier calipers", learnerTamil="(1) அளவுகோல் · வெர்னியர் கலிப்பர்"),
                    text("(2) 펜치 · 니퍼", learnerEnglish="(2) pliers · nippers", learnerTamil="(2) இடுக்கி · நிப்பர்"),
                    text("(3) 스패너 · 파이프 렌치", learnerEnglish="(3) spanner · pipe wrench", learnerTamil="(3) ஸ்பானர் · குழாய் ரெஞ்சு"),
                ],
                questions=[
                    question("instead-of-picture-1", text("(1) ______________________________로 길이를 측정하세요.", learnerEnglish="(1) Measure the length with ______________________________.", learnerTamil="(1) ______________________________ கொண்டு நீளத்தை அளவிடுங்கள்.")),
                    question("instead-of-picture-2", text("(2) ______________________________로 철사를 자르세요.", learnerEnglish="(2) Cut the wire with ______________________________.", learnerTamil="(2) ______________________________ கொண்டு கம்பியை வெட்டுங்கள்.")),
                    question("instead-of-picture-3", text("(3) ______________________________로 볼트를 조이세요.", learnerEnglish="(3) Tighten the bolt with ______________________________.", learnerTamil="(3) ______________________________ கொண்டு போல்ட்டை இறுக்குங்கள்.")),
                ],
                note="The printed pan-scale/electronic-scale example is complete; the three picture-based sentences remain unanswered.")]),
    ]))

pages.append(page(4, 109,
    text("대화 1 · 혼합 및 측정", "Conversation 1 · Mixing and Measuring", learnerTamil="உரையாடல் 1 · கலத்தல் மற்றும் அளவிடுதல்"),
    [
        block("mixing-measuring-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 109,
            illustration=illustration("conversation/mixing-measuring-dialogue.webp", "Printed page 109 conversation about weighing raw materials, measuring additive ratios, and cleaning a mixer."),
            audio={"track": 223, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "자하라", "speakerEnglish": "Jahara", "lines": [text("마두 씨, 혼합기에 넣을 원재료의 중량 쟀어요?", "Madhu, have you weighed the raw materials for the mixer?")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("지금 측정하려고 해요.", "I’m about to measure it now.")]},
                {"speaker": "자하라", "speakerEnglish": "Jahara", "lines": [text("중량이 정확해야 되니까 접시 저울로 재는 대신에 전자 저울로 측정하세요.", "Since the weight needs to be accurate, use the electronic scale instead of the pan scale to measure it.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("네, 원재료 중량을 재고 나서 첨가제 비율을 확인하면 되지요?", "Yes, after I weigh the raw materials, should I check the additive ratio?")]},
                {"speaker": "자하라", "speakerEnglish": "Jahara", "lines": [text("맞아요. 그런데 혼합기 청소도 중요해요. 혼합기가 깨끗하지 않으면 원하는 색이 나오지 않아요.", "That’s right. But it’s also important to clean the mixer. If the mixer isn’t clean, the desired color won’t come out.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("그럼 혼합기 청소 먼저 할게요.", "I’ll clean the mixer first then.")]},
            ]),
        block("mixing-measuring-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 109,
            illustration=illustration("practice/mixing-measuring-answer-me.webp", "Printed page 109 Answer Me box with two unanswered comprehension questions."),
            activities=[activity("mixing-measuring-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("mixing-measuring-question-1", text("중량은 무엇으로 측정해야 돼요?", "What should be used to measure the weight?", learnerTamil="நிறையை எதைக் கொண்டு அளவிட வேண்டும்?")),
                    question("mixing-measuring-question-2", text("마두 씨는 무슨 일을 먼저 할 거예요?", "What will Madhu do first?", learnerTamil="மாது முதலில் என்ன செய்யப் போகிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("mixing-measuring-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 109,
            illustration=illustration("practice/mixing-measuring-speaking.webp", "Printed page 109 speaking activity with a completed example dialogue and measuring-expression cues."),
            examples=[text("가: 무슨 작업을 할 거예요?\n나: 부품의 길이를 재려고 해요.\n가: 그럼 자로 재는 대신 버니어 캘리퍼스로 측정해 보세요.\n나: 네, 알겠습니다.", learnerTamil="அ: என்ன வேலையைச் செய்யப் போகிறீர்கள்? ஆ: பாகத்தின் நீளத்தை அளக்கப் போகிறேன். அ: அப்படியானால் அளவுகோலால் அளப்பதற்குப் பதிலாக வெர்னியர் கலிப்பரால் அளவிடுங்கள். ஆ: சரி, புரிந்தது.")],
            activities=[activity("mixing-measuring-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", learnerEnglish="Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("길이를 재다, 자로 재다, 버니어 캘리퍼스", learnerEnglish="measure length; measure with a ruler; vernier calipers", learnerTamil="நீளத்தை அளத்தல்; அளவுகோலால் அளத்தல்; வெர்னியர் கலிப்பர்"),
                    text("중량을 측정하다, 접시 저울로 측정하다, 전자 저울", learnerEnglish="measure weight; measure with a pan scale; electronic scale", learnerTamil="நிறையை அளவிடுதல்; தட்டு தராசால் அளவிடுதல்; மின்னணு தராசு"),
                ],
                note="The printed first dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("adnominal-r-tensing-pronunciation", "pronunciation", text("발음 · 된소리되기", "PRONUNCIATION", learnerTamil="உச்சரிப்பு · வலியொலியாக மாறுதல்"), 4, 109,
            illustration=illustration("pronunciation/adnominal-r-tensing.webp", "Printed page 109 pronunciation rule for ㄱ, ㄷ, ㅂ, ㅅ, and ㅈ after the adnominal ending -(으)ㄹ, with five examples."),
            audio={"track": 224, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[text("관형사형어미 ‘-(으)ㄹ’ 뒤에 연결되는 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’는 된소리로 발음한다.", "When ㄱ, ㄷ, ㅂ, ㅅ, and ㅈ come after the adnominal ending ‘-(으)ㄹ’, they are pronounced as tense consonants.", learnerTamil="பெயரடை விகுதி ‘-(으)ㄹ’-ஐத் தொடர்ந்து வரும் ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ வலியொலிகளாக உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("(1) 할 것을[할꺼슬] · 갈 데가[갈떼가] · 갈 곳[갈꼳]"),
                text("(2) 먹을 것[머글껏] · 만날 사람[만날싸람]"),
            ]),
    ]))

pages.append(page(5, 110,
    text("어휘 2 · 제품 불량", "Vocabulary 2 · Product Defects", learnerTamil="சொற்கள் 2 · தயாரிப்புக் குறைபாடுகள்"),
    [
        block("product-defects-vocabulary", "vocabulary", text("불량품", "defective product", learnerTamil="குறைபாடுள்ள தயாரிப்பு"), 5, 110,
            illustration=illustration("vocabulary/product-defects.webp", "Printed page 110 Product Defects panel with seven illustrated defects and inspection terms."),
            vocabularyIds=[f"ch40-v{index:03d}" for index in range(17, 24)]),
        block("product-defect-actions-vocabulary", "vocabulary", text("조치", "action", learnerTamil="நடவடிக்கை"), 5, 110,
            illustration=illustration("vocabulary/product-defect-actions.webp", "Printed page 110 action panel with machine-stop, inspection, pressure, and temperature terms."),
            vocabularyIds=[f"ch40-v{index:03d}" for index in range(24, 32)]),
        block("product-defect-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 110,
            source_note="The five Korean terms and printed English glosses appear in the blue related-word strip.",
            illustration=illustration("vocabulary/product-defect-related-words.webp", "Printed page 110 blue related-word strip with product, issue, surface, cause, and take action."),
            vocabularyIds=[f"ch40-v{index:03d}" for index in range(32, 37)]),
        block("product-defects-picture-dialogues", "activity", text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 5, 110,
            illustration=illustration("practice/product-defects-picture-dialogues.webp", "Printed page 110 product-defect picture dialogue exercise; one example is complete and four answers remain blank."),
            examples=[text("[보기] 가: 어떤 불량이 발생했어요?\n나: 제품에 검은 점이 생겼어요.", learnerTamil="[எடுத்துக்காட்டு] அ: என்ன குறைபாடு ஏற்பட்டது? ஆ: தயாரிப்பில் கருப்புப் புள்ளிகள் தோன்றின.")],
            activities=[activity("product-defects-picture-dialogues", "open-response",
                text("그림을 보고 [보기]와 같이 대화를 완성하세요.", learnerEnglish="Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("product-defect-dialogue-1", text("(1) 가: 어떤 불량이 발생했어요?\n나: 제품이 ______________________________.", learnerEnglish="(1) A: What defect occurred? B: The product ______________________________.", learnerTamil="(1) அ: என்ன குறைபாடு ஏற்பட்டது? ஆ: தயாரிப்பு ______________________________.")),
                    question("product-defect-dialogue-2", text("(2) 가: 어떤 불량이 발생했어요?\n나: 제품이 ______________________________.", learnerEnglish="(2) A: What defect occurred? B: The product ______________________________.", learnerTamil="(2) அ: என்ன குறைபாடு ஏற்பட்டது? ஆ: தயாரிப்பு ______________________________.")),
                    question("product-defect-dialogue-3", text("(3) 가: 어떤 불량이 발생했어요?\n나: 제품이 ______________________________.", learnerEnglish="(3) A: What defect occurred? B: The product ______________________________.", learnerTamil="(3) அ: என்ன குறைபாடு ஏற்பட்டது? ஆ: தயாரிப்பு ______________________________.")),
                    question("product-defect-dialogue-4", text("(4) 가: 어떤 불량이 발생했어요?\n나: 제품에 ______________________________.", learnerEnglish="(4) A: What defect occurred? B: On the product ______________________________.", learnerTamil="(4) அ: என்ன குறைபாடு ஏற்பட்டது? ஆ: தயாரிப்பில் ______________________________.")),
                ],
                note="The printed black-spots example is complete; the four picture-based dialogues remain unanswered.")]),
    ]))

pages.append(page(6, 111,
    text("문법 2 · -나/(으)ㄴ가 보다", "Grammar 2 · -나/(으)ㄴ가 보다", learnerTamil="இலக்கணம் 2 · -나/(으)ㄴ가 보다"),
    [
        block("speculation-grammar", "grammar", text("-나/(으)ㄴ가 보다", learnerEnglish="-나/(으)ㄴ가 보다", learnerTamil="சூழலை வைத்து ஊகிப்பதைக் குறிக்கும் -나/(으)ㄴ가 보다"), 6, 111,
            illustration=illustration("grammar/speculation-pattern.webp", "Printed page 111 -나/(으)ㄴ가 보다 rule, conjugation table, and three examples."),
            paragraphs=[
                text("‘-나/(으)ㄴ가 보다’는 동사, 형용사에 붙여 어떤 사실이나 상황을 근거로 추측할 때 사용한다.", "‘-나/(으)ㄴ가 보다’ is attached to a verb or adjective to express speculation based on a certain fact or situation.", learnerTamil="ஒரு உண்மை அல்லது சூழலை அடிப்படையாகக் கொண்டு ஊகத்தைச் சொல்ல வினைச்சொல் அல்லது பெயரடையுடன் ‘-나/(으)ㄴ가 보다’ சேர்க்கப்படுகிறது."),
                text("동사, 있다/없다: -나 보다 · 형용사 받침 O: -은가 보다 · 받침 X, ㄹ: -ㄴ가 보다", learnerTamil="வினைச்சொற்கள் மற்றும் 있다/없다: -나 보다 · மெய்யெழுத்தில் முடியும் பெயரடைகள்: -은가 보다 · உயிரெழுத்து அல்லது ㄹ-இல் முடியும் பெயரடைகள்: -ㄴ가 보다"),
            ],
            examples=[
                text("밤 9시인데 아직도 사람들이 일하나 봐요.", learnerTamil="இரவு ஒன்பது மணி; மக்கள் இன்னும் வேலை செய்கிறார்கள் போலிருக்கிறது."),
                text("오늘도 야근을 해요? 일이 많은가 봐요.", learnerTamil="இன்றும் கூடுதல் நேரம் வேலை செய்கிறீர்களா? வேலை அதிகமாக இருக்கிறது போலிருக்கிறது."),
                text("칼로 씨가 오늘도 출근을 안 했어요. 많이 아픈가 봐요.", learnerTamil="காலோ இன்று கூட வேலைக்கு வரவில்லை. மிகவும் உடல்நலமில்லாமல் இருக்கிறார் போலிருக்கிறது."),
            ]),
        block("speculation-picture-sentences", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 6, 111,
            illustration=illustration("practice/speculation-picture-sentences.webp", "Printed page 111 speculation word bank and picture sentences; the temperature example is complete and three responses remain blank."),
            examples=[text("[보기] 온도가 높은가 봐요. 온도를 낮춰야겠어요.", learnerTamil="[எடுத்துக்காட்டு] வெப்பநிலை அதிகமாக இருக்கிறது போலிருக்கிறது. வெப்பநிலையைக் குறைக்க வேண்டும்.")],
            activities=[activity("speculation-picture-sentences", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("높다", learnerEnglish="to be high", learnerTamil="அதிகமாக இருத்தல்"),
                    text("좋다", learnerEnglish="to be good", learnerTamil="நன்றாக இருத்தல்"),
                    text("낮다", learnerEnglish="to be low", learnerTamil="குறைவாக இருத்தல்"),
                    text("있다", learnerEnglish="to exist; to have", learnerTamil="இருத்தல்"),
                ],
                questions=[
                    question("speculation-picture-sentence-1", text("(1) 압력이 ______________________________.\n압력을 높여야겠어요.", learnerEnglish="(1) The pressure ______________________________.\nI should raise the pressure.", learnerTamil="(1) அழுத்தம் ______________________________.\nஅழுத்தத்தை உயர்த்த வேண்டும்.")),
                    question("speculation-picture-sentence-2", text("(2) 기계에 이상이 ______________________________.\n작동을 중지해야겠어요.", learnerEnglish="(2) There ______________________________ something wrong with the machine.\nI should stop the operation.", learnerTamil="(2) இயந்திரத்தில் ஏதோ கோளாறு ______________________________.\nஇயக்கத்தை நிறுத்த வேண்டும்.")),
                    question("speculation-picture-sentence-3", text("(3) 디안 씨 기분이 안 ______________________________.\n이야기를 안 해요.", learnerEnglish="(3) Dian ______________________________ in a bad mood.\nShe is not talking.", learnerTamil="(3) தியான் மனநிலை நன்றாக ______________________________.\nஅவர் பேசவில்லை.")),
                ],
                note="The printed temperature example is complete; the three picture sentences remain unanswered.")]),
        block("speculation-conversation-completion", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 111,
            illustration=illustration("practice/speculation-conversation-completion.webp", "Printed page 111 speculation conversation word bank, one complete example, and three unanswered conversation blanks."),
            examples=[text("[보기] 가: 작업대가 깨끗하네요.\n나: 아미나 씨가 정리했나 봐요.", learnerTamil="[எடுத்துக்காட்டு] அ: வேலை மேசை சுத்தமாக இருக்கிறது. ஆ: அமினா ஒழுங்குபடுத்தியிருக்கிறார் போலிருக்கிறது.")],
            activities=[activity("speculation-conversation-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", learnerEnglish="Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("정리했다", learnerEnglish="organized", learnerTamil="ஒழுங்குபடுத்தினார்"),
                    text("야근을 하다", learnerEnglish="to work overtime", learnerTamil="கூடுதல் நேரம் வேலை செய்தல்"),
                    text("냄새가 심하다", learnerEnglish="to smell strong", learnerTamil="கடுமையான மணம் வீசுதல்"),
                    text("포장 작업에 사용하다", learnerEnglish="to use in packaging work", learnerTamil="பொதியிடும் வேலையில் பயன்படுத்துதல்"),
                ],
                questions=[
                    question("speculation-conversation-1", text("(1) 가: 사람들이 아직 퇴근을 안 했네요.\n나: 오늘 ______________________________.", learnerEnglish="(1) A: The people have not left work yet.\nB: Today ______________________________.", learnerTamil="(1) அ: மக்கள் இன்னும் வேலையிலிருந்து செல்லவில்லை.\nஆ: இன்று ______________________________.")),
                    question("speculation-conversation-2", text("(2) 가: 완충재가 없네요.\n나: 아궁 씨가 ______________________________.", learnerEnglish="(2) A: There is no cushioning material.\nB: Agung ______________________________.", learnerTamil="(2) அ: பாதுகாப்பு நிரப்புப் பொருள் இல்லை.\nஆ: அகுங் ______________________________.")),
                    question("speculation-conversation-3", text("(3) 가: 저 작업장은 창문을 열어 놓았네요.\n나: 페인트 작업을 해서 ______________________________.", learnerEnglish="(3) A: The windows in that workplace have been left open.\nB: Because of the painting work, ______________________________.", learnerTamil="(3) அ: அந்த வேலைப்பகுதியின் ஜன்னல்கள் திறந்து வைக்கப்பட்டுள்ளன.\nஆ: வண்ணம் பூசும் வேலை காரணமாக ______________________________.")),
                ],
                note="The printed example is complete; all three conversation blanks remain unanswered.")]),
    ]))

pages.append(page(7, 112,
    text("대화 2 · 제품 불량", "Conversation 2 · Product Defects", learnerTamil="உரையாடல் 2 · தயாரிப்புக் குறைபாடுகள்"),
    [
        block("product-defects-conversation", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 112,
            illustration=illustration("conversation/product-defects-dialogue.webp", "Printed page 112 workplace conversation about a defective product, pressure, stopping the machine, and inspecting it."),
            audio={"track": 225, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "자하라", "speakerEnglish": "Jahara", "lines": [text("반장님, 불량품이 나왔어요. 어떻게 할까요?", "Banjangnim, a defective product came out. What should we do?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("일단 기계 작동을 중지하세요.", "First, stop the machine.")]},
                {"speaker": "자하라", "speakerEnglish": "Jahara", "lines": [text("네, 알겠습니다. 왜 이런 불량이 발생하지요?", "Yes, understood. Why did this defect occur?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("압력이 높은가 봐요. 물건을 만들 때 압력이 너무 높으면 이렇게 깨져요.", "It seems the pressure is too high. When the pressure is too high during production, breaks like this occur.")]},
                {"speaker": "자하라", "speakerEnglish": "Jahara", "lines": [text("그럼 압력을 낮출까요?", "Should we lower the pressure then?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("네. 그리고 다른 원인이 있을 수도 있으니까 기계를 잘 살펴봅시다.", "Yes. And since there might be another cause too, let’s take a careful look at the machine.")]},
            ]),
        block("product-defects-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 112,
            illustration=illustration("practice/product-defects-answer-me.webp", "Printed page 112 Answer Me box with two unanswered comprehension questions."),
            activities=[activity("product-defects-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("product-defects-question-1", text("제품에 어떤 문제가 생겼어요?", "What problem occurred with the product?", learnerTamil="தயாரிப்பில் என்ன பிரச்சினை ஏற்பட்டது?")),
                    question("product-defects-question-2", text("불량품이 나온 이유는 뭐예요?", "What is the reason for the defective product?", learnerTamil="குறைபாடுள்ள தயாரிப்பு வந்ததற்கான காரணம் என்ன?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("product-defects-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 112,
            illustration=illustration("practice/product-defects-speaking.webp", "Printed page 112 speaking activity with a completed example and two product-defect cue sets."),
            examples=[text("가: 불량품이 나왔어요.\n나: 어떤 이상이 있어요?\n가: 제품이 깨졌어요. 왜 이럴까요?\n나: 압력이 높은가 봐요.", learnerTamil="அ: குறைபாடுள்ள தயாரிப்பு வந்தது. ஆ: என்ன கோளாறு? அ: தயாரிப்பு உடைந்துவிட்டது. ஏன் இப்படி? ஆ: அழுத்தம் அதிகமாக இருக்கிறது போலிருக்கிறது.")],
            activities=[activity("product-defects-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", learnerEnglish="Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("제품이 깨지다, 압력이 높다", learnerEnglish="the product breaks; the pressure is high", learnerTamil="தயாரிப்பு உடைதல்; அழுத்தம் அதிகமாக இருத்தல்"),
                    text("제품이 휘다, 온도가 낮다", learnerEnglish="the product bends; the temperature is low", learnerTamil="தயாரிப்பு வளைதல்; வெப்பநிலை குறைவாக இருத்தல்"),
                ],
                note="The printed first conversation is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-put-it-anywhere", "useful-expression", text("아무 데나 두세요.", "Put it anywhere.", learnerTamil="எங்கே வேண்டுமானாலும் வையுங்கள்."), 7, 112,
            source_note="Audio track 226 accompanies the useful expression; the printed two-line dialogue is preserved here.",
            illustration=illustration("useful-expression/put-it-anywhere.webp", "Printed page 112 useful expression 아무 데나 두세요 and its short dialogue."),
            audio={"track": 226, "status": "unavailable", "note": AUDIO_NOTE},
            examples=[
                text("가: 이거 어디다가 둘까요?", "A: Where should I put this?", learnerTamil="அ: இதை எங்கே வைக்கலாம்?"),
                text("나: 거기 아무 데나 두세요. 이따가 내가 치울게요.", "B: Just put it anywhere over there. I’ll move it later.", learnerTamil="ஆ: அங்கே எங்கே வேண்டுமானாலும் வையுங்கள். பிறகு நான் அதை அகற்றுகிறேன்."),
            ]),
    ]))

pages.append(page(8, 113,
    text("친환경 에너지", "Eco-friendly Energy", learnerTamil="சுற்றுச்சூழலுக்கு உகந்த ஆற்றல்"),
    [
        block("eco-friendly-energy-article", "culture", text("친환경 에너지", "Eco-friendly Energy", learnerTamil="சுற்றுச்சூழலுக்கு உகந்த ஆற்றல்"), 8, 113,
            illustration=illustration("culture/eco-friendly-energy.webp", "Printed page 113 eco-friendly-energy article with Korean and English paragraphs and renewable-energy illustrations."),
            paragraphs=[
                text("친환경 에너지는 환경에 미치는 영향을 최소화하여 환경을 보호하는 데 도움을 주는 에너지로, 자연에서 얻을 수 있는 자원을 이용하여 지속 가능한 방식으로 생산합니다. 세계 각국은 석유, 석탄, 가스 등의 화석 연료의 사용으로 인한 환경 파괴와 기후 변화에 대응하기 위하여 친환경 에너지 개발에 힘쓰고 있습니다.", "Eco-friendly energy refers to energy that minimizes environmental impact and helps protect the environment by using natural resources that are produced in a sustainable manner. Countries around the world are focusing on the development of eco-friendly energy to address environmental degradation and climate change caused by the use of fossil fuels such as oil, coal, and gas."),
                text("친환경 에너지에는 태양의 빛을 활용하는 태양광 에너지, 바람의 운동 에너지를 활용하는 풍력 에너지, 물의 흐름을 활용하는 수력 에너지, 바다의 조류나 파도 등을 이용하는 해양 에너지, 지구 내부의 열을 이용하는 지열 에너지 등이 있습니다.", "There are many types of eco-friendly energy. Solar energy utilizes sunlight, wind energy harnesses the kinetic energy of wind, hydropower uses the flow of water, marine energy makes use of ocean currents and waves, and geothermal energy exploits the heat from within the Earth."),
                text("친환경 에너지는 초기 설치 비용이 높아 경제적으로 부담이 될 수 있지만, 운영 비용이 낮고 무제한으로 사용할 수 있다는 장점이 있습니다. 또한 화석 연료의 고갈을 막고 온실가스를 줄여 급격한 기후 변화에 따른 재난에 대비할 수 있게 해 줍니다.", "Eco-friendly energy can be economically burdensome due to high initial installation costs, but it has the advantage of having low operating costs and the ability to be used indefinitely. Additionally, it helps prevent the depletion of fossil fuels and reduces greenhouse gases, which then helps in preparing for disasters caused by rapid climate change."),
                text("전 세계는 재생에너지 개발과 같은 저탄소 정책으로 지구 온난화의 주범인 탄소의 배출을 줄이기 위해 노력하고 있습니다. 이에 부응하여 기업들도 ESG 경영을 통하여, 탄소 배출이나 자원 사용 등에서 기업이 환경에 미치는 부정적 영향을 최소화하고 있습니다.", "The world is working to reduce carbon emissions, the primary cause of global warming, through low-carbon policies such as the development of renewable energy. In response, companies are minimizing their negative environmental impact by focusing on Environmental, Social, and Governance (ESG) management, which addresses issues like carbon emissions and resource use."),
            ]),
        block("plastic-rubber-molding-self-assessment", "self-assessment", text("확인해요", "self assessment", learnerTamil="சுய மதிப்பீடு"), 8, 113,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 113 self-assessment panel with all three checkboxes unmarked."),
            selfAssessmentIds=["use-measurement-expressions", "ask-about-product-defects", "use-speculative-expressions"],
            paragraphs=[
                text("측정에 필요한 표현을 사용할 수 있다.", "I can use expressions needed for measurement.", learnerTamil="அளவிடுவதற்குத் தேவையான சொற்றொடர்களைப் பயன்படுத்த முடியும்."),
                text("불량 발생에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the occurrence of defects.", learnerTamil="குறைபாடுகள் ஏற்படுவது குறித்து கேட்டு பதிலளிக்க முடியும்."),
                text("추측 표현을 사용하여 대화할 수 있다.", "I can have a conversation using speculative expressions.", learnerTamil="ஊகச் சொற்றொடர்களைப் பயன்படுத்தி உரையாட முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 그림과 관계있는 내용은 무엇입니까?", learnerEnglish="Which statement is related to the picture?", learnerTamil="படத்துடன் தொடர்புடைய கூற்று எது?"),
        options=[
            option("reading-question-1-option-1", "① 저울 - 무게를 재요.", "① Scale — weigh something.", "① தராசு — எடையை அளக்கிறது."),
            option("reading-question-1-option-2", "② 저울 - 철사를 펴요.", "② Scale — straighten a wire.", "② தராசு — கம்பியை நேராக்குகிறது."),
            option("reading-question-1-option-3", "③ 줄자 - 무게를 재요.", "③ Tape measure — weigh something.", "③ அளவிடும் நாடா — எடையை அளக்கிறது."),
            option("reading-question-1-option-4", "④ 줄자 - 철사를 펴요.", "④ Tape measure — straighten a wire.", "④ அளவிடும் நாடா — கம்பியை நேராக்குகிறது."),
        ]),
    question("reading-question-2",
        text("다음 단어와 의미가 비슷한 말은 무엇입니까?", learnerEnglish="Which word has a similar meaning to the following word?", learnerTamil="பின்வரும் சொல்லுக்கு ஒத்த பொருளுடைய சொல் எது?"),
        stimulus=[text("혼합하다", learnerEnglish="to mix", learnerTamil="கலத்தல்")],
        options=[
            option("reading-question-2-option-1", "① 담다", "① to put in; to contain", "① வைக்குதல்; உள்ளடக்குதல்"),
            option("reading-question-2-option-2", "② 묶다", "② to tie", "② கட்டுதல்"),
            option("reading-question-2-option-3", "③ 섞다", "③ to mix", "③ கலத்தல்"),
            option("reading-question-2-option-4", "④ 쌓다", "④ to stack", "④ அடுக்குதல்"),
        ]),
    question("reading-question-3",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-3-option-1", "① 불꽃의 크기를 절단해요.", "① Cut the size of the flame.", "① சுடரின் அளவை வெட்டுங்கள்."),
            option("reading-question-3-option-2", "② 기계의 압력을 조절해요.", "② Adjust the machine's pressure.", "② இயந்திரத்தின் அழுத்தத்தைச் சரிசெய்யுங்கள்."),
            option("reading-question-3-option-3", "③ 창고의 온도를 보관해요.", "③ Store the warehouse's temperature.", "③ கிடங்கின் வெப்பநிலையைச் சேமியுங்கள்."),
            option("reading-question-3-option-4", "④ 작업장의 창문을 지시해요.", "④ Instruct the workplace's windows.", "④ வேலைப்பகுதியின் ஜன்னல்களுக்கு அறிவுறுத்துங்கள்."),
        ]),
    question("reading-question-4",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("____________________이 나왔습니다. 제품의 생산을 중지하고 원인을 찾아야 합니다.", learnerEnglish="____________________ came out. We should stop production of the product and find the cause.", learnerTamil="____________________ வெளியானது. தயாரிப்பின் உற்பத்தியை நிறுத்தி காரணத்தைக் கண்டறிய வேண்டும்.")],
        options=[
            option("reading-question-4-option-1", "① 소모품", "① consumables", "① நுகர்பொருட்கள்"),
            option("reading-question-4-option-2", "② 신제품", "② new product", "② புதிய தயாரிப்பு"),
            option("reading-question-4-option-3", "③ 생산품", "③ manufactured product", "③ உற்பத்திப் பொருள்"),
            option("reading-question-4-option-4", "④ 불량품", "④ defective product", "④ குறைபாடுள்ள தயாரிப்பு"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("세계 각국은 화석 연료의 사용으로 인한 환경 파괴와 기후 변화에 대응하기 위하여 친환경 에너지 개발에 힘쓰고 있습니다. 친환경 에너지는 초기 설치 비용이 높아 경제적으로 부담이 될 수 있지만, 운영 비용이 낮고 무제한으로 사용할 수 있다는 장점이 있습니다. 또한 화석 연료의 고갈을 막고 온실가스를 줄여 급격한 기후 변화에 따른 재난에 대비할 수 있게 해 줍니다.", learnerEnglish="Countries around the world are developing eco-friendly energy to address environmental destruction and climate change caused by fossil fuels. Although the initial installation cost can be high, eco-friendly energy has low operating costs and can be used indefinitely. It also helps prevent fossil-fuel depletion, reduce greenhouse gases, and prepare for disasters caused by rapid climate change.", learnerTamil="புதைபடிவ எரிபொருள் பயன்பாட்டால் ஏற்படும் சுற்றுச்சூழல் அழிவையும் காலநிலை மாற்றத்தையும் எதிர்கொள்ள உலக நாடுகள் சுற்றுச்சூழலுக்கு உகந்த ஆற்றலை உருவாக்க முயல்கின்றன. தொடக்க நிறுவல் செலவு அதிகமாக இருந்தாலும், இயக்கச் செலவு குறைவு; அதை முடிவில்லாமல் பயன்படுத்தலாம். புதைபடிவ எரிபொருள் தீர்வதைத் தடுக்கவும், பசுமைக் குடில் வாயுக்களைக் குறைக்கவும், வேகமான காலநிலை மாற்றத்தால் ஏற்படும் பேரிடர்களுக்குத் தயாராகவும் இது உதவுகிறது.")],
        options=[
            option("reading-question-5-option-1", "① 세계 각국은 화석 연료 개발에 힘쓰고 있습니다.", "① Countries around the world are working to develop fossil fuels.", "① உலக நாடுகள் புதைபடிவ எரிபொருளை உருவாக்க முயல்கின்றன."),
            option("reading-question-5-option-2", "② 화석 연료 사용으로 기후 변화에 대비할 수 있습니다.", "② The use of fossil fuels helps prepare for climate change.", "② புதைபடிவ எரிபொருள் பயன்பாடு காலநிலை மாற்றத்திற்குத் தயாராக உதவும்."),
            option("reading-question-5-option-3", "③ 친환경 에너지 사용으로 온실가스를 줄일 수 있습니다.", "③ Greenhouse gases can be reduced by using eco-friendly energy.", "③ சுற்றுச்சூழலுக்கு உகந்த ஆற்றலைப் பயன்படுத்துவதால் பசுமைக் குடில் வாயுக்களைக் குறைக்கலாம்."),
            option("reading-question-5-option-4", "④ 친환경 에너지는 설치에 대한 경제적 부담이 적습니다.", "④ Eco-friendly energy has a low financial burden for installation.", "④ சுற்றுச்சூழலுக்கு உகந்த ஆற்றலை நிறுவுவதற்கான பொருளாதாரச் சுமை குறைவு."),
        ]),
]
pages.append(page(9, 114,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 114,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 114 EPS-TOPIK reading exercise with five unanswered questions and their choices."),
            paragraphs=[text("다음 그림과 관계있는 내용은 무엇입니까?", learnerEnglish="Which statement is related to the picture?", learnerTamil="படத்துடன் தொடர்புடைய கூற்று எது?")],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 3's printed underlining is preserved in the source illustration; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 네, 전원을 켰어요.", "① Yes, I turned on the power.", "① ஆம், மின்சாரத்தை இயக்கினேன்."),
            option("listening-question-2-option-2", "② 네, 전원을 공급해요.", "② Yes, it supplies power.", "② ஆம், மின்சாரத்தை வழங்குகிறது."),
            option("listening-question-2-option-3", "③ 아니요, 작동하지 않아요.", "③ No, it does not operate.", "③ இல்லை, அது இயங்கவில்லை."),
            option("listening-question-2-option-4", "④ 아니요, 작동을 중지했어요.", "④ No, I stopped the operation.", "④ இல்லை, இயக்கத்தை நிறுத்தினேன்."),
        ]),
    question("listening-question-3",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-3-option-1", "① 자하라 씨가 했어요.", "① Jahara did it.", "① ஜஹாரா செய்தார்."),
            option("listening-question-3-option-2", "② 한 시간 동안 했어요.", "② I did it for an hour.", "② ஒரு மணி நேரம் செய்தேன்."),
            option("listening-question-3-option-3", "③ 출근하고 나서 했어요.", "③ I did it after coming to work.", "③ வேலைக்கு வந்த பிறகு செய்தேன்."),
            option("listening-question-3-option-4", "④ 혼합기가 더러워서 했어요.", "④ I did it because the mixer was dirty.", "④ கலக்கும் இயந்திரம் அழுக்காக இருந்ததால் செய்தேன்."),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 휴일에는 좀 쉬세요.", "① Get some rest on your day off.", "① விடுமுறை நாளில் கொஞ்சம் ஓய்வெடுங்கள்."),
            option("listening-question-4-option-2", "② 이제 출발하시면 돼요.", "② You can leave now.", "② இப்போது புறப்படலாம்."),
            option("listening-question-4-option-3", "③ 단단히 고정되어 있어요.", "③ It is firmly secured.", "③ அது உறுதியாகப் பொருத்தப்பட்டுள்ளது."),
            option("listening-question-4-option-4", "④ 제가 한번 살펴볼게요.", "④ I’ll take a look.", "④ நான் ஒருமுறை பார்த்துவிடுகிறேன்."),
        ]),
    question("listening-question-5",
        text("남자가 이어서 할 행동은 무엇입니까?", learnerEnglish="What will the man do next?", learnerTamil="ஆண் அடுத்து என்ன செய்வார்?"),
        options=[
            option("listening-question-5-option-1", "① 첨가제를 가지러 갑니다.", "① He goes to get the additive.", "① சேர்க்கைப் பொருளை எடுக்கச் செல்கிறார்."),
            option("listening-question-5-option-2", "② 혼합기에 첨가제를 넣습니다.", "② He puts the additive into the mixer.", "② கலக்கும் இயந்திரத்தில் சேர்க்கைப் பொருளை இடுகிறார்."),
            option("listening-question-5-option-3", "③ 첨가제의 무게를 측정합니다.", "③ He measures the weight of the additive.", "③ சேர்க்கைப் பொருளின் எடையை அளவிடுகிறார்."),
            option("listening-question-5-option-4", "④ 혼합기를 깨끗하게 청소합니다.", "④ He cleans the mixer thoroughly.", "④ கலக்கும் இயந்திரத்தை நன்றாகச் சுத்தம் செய்கிறார்."),
        ]),
]

listening_script = [
    text("1. 남: 반장님, 이제 뭘 할까요?\n여: 여기 있는 부품의 길이를 재 주세요.", learnerEnglish="1. Man: Banjangnim, what should I do now?\nWoman: Please measure the length of the part here.", learnerTamil="1. ஆண்: மேற்பார்வையாளரே, இப்போது என்ன செய்ய வேண்டும்?\nபெண்: இங்கே உள்ள பாகத்தின் நீளத்தை அளவிடுங்கள்."),
    text("2. 남: 기계 작동을 중지했어요?", learnerEnglish="2. Man: Did you stop the machine?", learnerTamil="2. ஆண்: இயந்திரத்தின் இயக்கத்தை நிறுத்தினீர்களா?"),
    text("3. 여: 누가 혼합기를 청소했어요?", learnerEnglish="3. Woman: Who cleaned the mixer?", learnerTamil="3. பெண்: கலக்கும் இயந்திரத்தை யார் சுத்தம் செய்தார்?"),
    text("4. 남: 제품에 검은 줄이 생겼어요. 어떡하죠?", learnerEnglish="4. Man: Black lines appeared on the product. What should I do?", learnerTamil="4. ஆண்: தயாரிப்பில் கருப்புக் கோடுகள் தோன்றின. என்ன செய்வது?"),
    text("5. 여: 혼합기에 첨가제를 넣었어요?\n남: 아직 안 넣었어요. 지금 비율을 계산하는 중이에요.\n여: 비율도 중요하지만 혼합기가 깨끗해야 정확한 색깔이 나올 수 있어요.\n남: 그럼 첨가제 무게를 재고 나서 혼합기를 청소할게요.", learnerEnglish="5. Woman: Have you put the additive into the mixer?\nMan: Not yet. I’m calculating the ratio now.\nWoman: The ratio is important, but the mixer must be clean to get the correct color.\nMan: Then I’ll weigh the additive and clean the mixer afterward.", learnerTamil="5. பெண்: கலக்கும் இயந்திரத்தில் சேர்க்கைப் பொருளை இட்டீர்களா?\nஆண்: இன்னும் இடவில்லை. இப்போது விகிதத்தைக் கணக்கிடுகிறேன்.\nபெண்: விகிதமும் முக்கியம்; ஆனால் சரியான நிறம் கிடைக்க கலக்கும் இயந்திரம் சுத்தமாக இருக்க வேண்டும்.\nஆண்: அப்படியானால் சேர்க்கைப் பொருளின் எடையை அளந்த பிறகு இயந்திரத்தைச் சுத்தம் செய்கிறேன்."),
]
pages.append(page(10, 115,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 115,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 115 EPS-TOPIK listening exercise with four picture choices, four multiple-choice groups, and no marked answers."),
            audio={"track": 227, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="[2–3] Listen and choose the answer that fits each question.", learnerTamil="[2–3] கேட்டு ஒவ்வொரு வினாவுக்கும் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("남자가 이어서 할 행동은 무엇입니까?", learnerEnglish="What will the man do next?", learnerTamil="ஆண் அடுத்து என்ன செய்வார்?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are preserved in the source illustration; no response or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 115,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 115 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 40,
    "sourceFile": "40.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 106–115. The sidecar preserves the opener and objectives, page 107 mixing/measuring vocabulary and unanswered matching task, both grammar explanations and unanswered exercises, both conversations and speaking prompts, pronunciation rule and examples, page 110 product-defect vocabulary and unanswered picture dialogues, the eco-friendly-energy article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 223–227 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": chapter_content["source"]["limitations"],
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-40.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-40-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-40.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-40-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
