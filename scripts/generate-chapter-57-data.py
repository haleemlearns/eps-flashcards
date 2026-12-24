"""Generate Chapter 57 learner data and its verified source-book sidecar.

Run generate-chapter-57-assets.py against the supplied 57.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-57/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-57"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "57.pdf (user-provided source)"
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
            "src": "/images/chapter-57/" + rel,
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
    image_path = f"/images/chapter-57/source-pages/page-{printed}.webp"
    with Image.open(ROOT / "public" / image_path.lstrip("/")) as image:
        image_width, image_height = image.size
    return {
        "pdfPage": pdf,
        "printedPage": printed,
        "title": title,
        "image": image_path,
        "imageWidth": image_width,
        "imageHeight": image_height,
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


def vocab(korean, romanization, tamil, english, category, source_page,
          example_korean, example_romanization, example_tamil, example_english,
          difficulty="easy", source_english=None):
    return (
        korean, romanization, tamil, english, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english or english,
    )


# Printed English glosses and Korean vocabulary are transcribed from pp. 277 and 280.
# Tamil meanings, romanization, and the example sentences are supplementary learner support.
INDUSTRIES = "EPS Industries"
INDUSTRY_WORDS = "EPS Industry Words"
PROCEDURES = "EPS Job Procedures"
PROCEDURE_WORDS = "EPS Procedure Words"

vocabulary_source = [
    vocab("제조업", "jejoyeop", "உற்பத்தித் தொழில்.", "manufacturing", INDUSTRIES, 277,
          "저는 제조업을 신청하려고 해요.", "Jeoneun jejoyeobeul sincheongharyeogo haeyo.", "நான் உற்பத்தித் தொழிலுக்கு விண்ணப்பிக்கப் போகிறேன்.", "I'm going to apply for manufacturing."),
    vocab("건설업", "geonseoreop", "கட்டுமானத் தொழில்.", "construction", INDUSTRIES, 277,
          "저는 건설업을 신청하고 싶어요.", "Jeoneun geonseoreobeul sincheonghago sipeoyo.", "நான் கட்டுமானத் தொழிலுக்கு விண்ணப்பிக்க விரும்புகிறேன்.", "I want to apply for construction."),
    vocab("농업", "nongeop", "விவசாயம்.", "agriculture", INDUSTRIES, 277,
          "저는 농업을 신청했어요.", "Jeoneun nongeobeul sincheonghaesseoyo.", "நான் விவசாயத்திற்கு விண்ணப்பித்தேன்.", "I applied for agriculture."),
    vocab("축산업", "chuksaneop", "கால்நடை வளர்ப்பு.", "livestock", INDUSTRIES, 277,
          "저는 축산업을 신청했어요.", "Jeoneun chuksaneobeul sincheonghaesseoyo.", "நான் கால்நடை வளர்ப்பிற்கு விண்ணப்பித்தேன்.", "I applied for livestock."),
    vocab("어업", "eoreop", "மீன்பிடித் தொழில்.", "fishery", INDUSTRIES, 277,
          "저는 어업을 신청할 거예요.", "Jeoneun eoreobeul sincheonghal geoyeyo.", "நான் மீன்பிடித் தொழிலுக்கு விண்ணப்பிக்கப் போகிறேன்.", "I'm going to apply for fishery."),
    vocab("조선업", "joseoneop", "கப்பல் கட்டும் தொழில்.", "shipbuilding", INDUSTRIES, 277,
          "저는 조선업을 신청하려고 해요.", "Jeoneun joseoneobeul sincheongharyeogo haeyo.", "நான் கப்பல் கட்டும் தொழிலுக்கு விண்ணப்பிக்கப் போகிறேன்.", "I'm going to apply for shipbuilding."),
    vocab("임업", "imeop", "மரம் வளர்ப்புத் தொழில் (வனத்துறை).", "forestry", INDUSTRIES, 277,
          "친구는 임업을 신청했어요.", "Chinguneun imeobeul sincheonghaesseoyo.", "நண்பர் மரம் வளர்ப்புத் தொழிலுக்கு விண்ணப்பித்தார்.", "My friend applied for forestry."),
    vocab("광업", "gwangeop", "சுரங்கத் தொழில்.", "mining", INDUSTRIES, 277,
          "저는 광업을 신청할 거예요.", "Jeoneun gwangeobeul sincheonghal geoyeyo.", "நான் சுரங்கத் தொழிலுக்கு விண்ணப்பிக்கப் போகிறேன்.", "I'm going to apply for mining."),
    vocab("서비스업", "seobiseueop", "சேவைத் தொழில்.", "service", INDUSTRIES, 277,
          "저는 서비스업을 신청했어요.", "Jeoneun seobiseueobeul sincheonghaesseoyo.", "நான் சேவைத் தொழிலுக்கு விண்ணப்பித்தேன்.", "I applied for service."),
    vocab("호텔·콘도업", "hotel·kondo-eop", "ஹோட்டல்·கான்டோ தொழில்.", "hotel and condo business", INDUSTRIES, 277,
          "저는 호텔·콘도업을 신청했어요.", "Jeoneun hotel·kondo-eobeul sincheonghaesseoyo.", "நான் ஹோட்டல்·கான்டோ தொழிலுக்கு விண்ணப்பித்தேன்.", "I applied for the hotel and condo business."),
    vocab("음식서비스업", "eumsik seobiseueop", "உணவுச் சேவைத் தொழில்.", "food service", INDUSTRIES, 277,
          "저는 음식서비스업을 신청하고 싶어요.", "Jeoneun eumsik seobiseueobeul sincheonghago sipeoyo.", "நான் உணவுச் சேவைத் தொழிலுக்கு விண்ணப்பிக்க விரும்புகிறேன்.", "I want to apply for food service."),
    vocab("업종", "eopjong", "தொழில் வகை.", "industry type", INDUSTRY_WORDS, 277,
          "무슨 업종을 신청했어요?", "Museun eopjongeul sincheonghaesseoyo?", "எந்தத் தொழில் வகைக்கு விண்ணப்பித்தீர்கள்?", "What industry did you apply for?"),
    vocab("가산점", "gasanjeom", "கூடுதல் மதிப்பெண் (போனஸ் புள்ளி).", "extra point", INDUSTRY_WORDS, 277,
          "경험이 있으면 가산점을 받을 수 있어요.", "Gyeongheomi isseumyeon gasanjeomeul badeul su isseoyo.", "அனுபவம் இருந்தால் கூடுதல் மதிப்பெண் பெறலாம்.", "If you have experience, you can get extra points."),
    vocab("한국어능력시험(EPS-TOPIK)", "hangugeo neungnyeok siheom (EPS-TOPIK)", "கொரிய மொழித் திறன் தேர்வு (EPS-TOPIK).", "Employment Permit System - Test of Proficiency in Korean (EPS-TOPIK)", PROCEDURES, 280,
          "구직자는 한국어능력시험(EPS-TOPIK)을 봅니다.", "Gujikjaneun hangugeo neungnyeok siheom(EPS-TOPIK)eul bomnida.", "வேலை தேடுபவர் கொரிய மொழித் திறன் தேர்வை (EPS-TOPIK) எழுதுகிறார்.", "Job seekers take the Employment Permit System - Test of Proficiency in Korean (EPS-TOPIK).", "medium"),
    vocab("기능 시험", "gineung siheom", "திறன் தேர்வு.", "skills test", PROCEDURES, 280,
          "저는 기능 시험을 통과했어요.", "Jeoneun gineung siheomeul tonggwahaesseoyo.", "நான் திறன் தேர்வில் தேறினேன்.", "I passed the skills test."),
    vocab("구직자 명부 작성 및 송부", "gujikja myeongbu jakseong mit songbu", "வேலை தேடுவோர் பட்டியல் தயாரித்தல் மற்றும் அனுப்புதல்.", "request and forwarding of job seekers roster", PROCEDURES, 280,
          "합격한 사람들의 명부를 한국에 보내요.", "Hapgyeokhan saramdeuri myeongbureul hanguge bonaeyo.", "தேறியவர்களின் பட்டியலை கொரியாவுக்கு அனுப்புகிறார்கள்.", "They send the roster of people who passed to Korea.", "medium"),
    vocab("표준근로계약 체결", "pyojun geunro gyeyak chegyeol", "நிலையான தொழிலாளர் ஒப்பந்தம் செய்தல்.", "signing of a standard labor contract", PROCEDURES, 280,
          "한국 회사와 근로 계약을 했어요.", "Hanguk hoesawa geunro gyeyageul haesseoyo.", "கொரிய நிறுவனத்துடன் தொழிலாளர் ஒப்பந்தம் செய்தேன்.", "I signed a labor contract with a company in Korea.", "medium"),
    vocab("사전 취업 교육", "sajeon chwieop gyoyuk", "வேலைக்கு முந்தைய பயிற்சி.", "pre-employment training", PROCEDURES, 280,
          "한국에 가기 전에 교육을 받아요.", "Hanguge gagi jeone gyoyugeul badayo.", "கொரியாவுக்குப் போவதற்கு முன் பயிற்சி பெறுகிறேன்.", "I receive training before going to Korea."),
    vocab("입국 및 취업 교육", "ipguk mit chwieop gyoyuk", "நாட்டிற்குள் நுழைந்த பிறகான வேலை பயிற்சி.", "arrival and employment training", PROCEDURES, 280,
          "입국한 다음 교육을 받아요.", "Ipgukhan daeum gyoyugeul badayo.", "நாட்டிற்குள் நுழைந்த பிறகு பயிற்சி பெறுகிறேன்.", "After arriving, I receive training.", "medium"),
    vocab("사업장 배치", "saeopjang baechi", "பணியிட நியமனம்.", "job placement", PROCEDURES, 280,
          "계약한 회사에 배치되어 일을 시작해요.", "Gyeyakhan hoesae baechidoeeo ireul sijakaeyo.", "ஒப்பந்தம் செய்த நிறுவனத்தில் நியமிக்கப்பட்டு வேலையைத் தொடங்குகிறேன்.", "I am assigned to the contracted company and start working."),
    vocab("비자", "bija", "விசா.", "visa", PROCEDURE_WORDS, 280,
          "비자를 신청해야 해요.", "Bijareul sincheonghaeya haeyo.", "விசாவிற்கு விண்ணப்பிக்க வேண்டும்.", "I have to apply for a visa."),
    vocab("신입 사원", "sinip sawon", "புதிய ஊழியர்.", "new employee", PROCEDURE_WORDS, 280,
          "신입 사원은 교육을 받아야 해요.", "Sinip sawoneun gyoyugeul badaya haeyo.", "புதிய ஊழியர் பயிற்சி பெற வேண்டும்.", "New employees have to receive training."),
    vocab("공지", "gongji", "அறிவிப்பு.", "notice", PROCEDURE_WORDS, 280,
          "홈페이지 공지를 봤어요.", "Homepage gongjireul bwasseoyo.", "இணையதள அறிவிப்பைப் பார்த்தேன்.", "I saw the notice on the homepage."),
    vocab("훨씬", "hwolssin", "மிகவும் அதிகம்.", "much (more)", PROCEDURE_WORDS, 280,
          "지금보다 훨씬 잘하게 될 거예요.", "Jigeumboda hwolssin jalhage doel geoyeyo.", "இப்போதைவிட மிகவும் நன்றாகச் செய்வீர்கள்.", "You will do much better than now."),
]

category_descriptions = {
    INDUSTRIES: "Eleven Employment Permit System industries pictured on page 277.",
    INDUSTRY_WORDS: "Two related words from the strip on page 277.",
    PROCEDURES: "Seven steps to gain employment through the Employment Permit System on page 280.",
    PROCEDURE_WORDS: "Four related words from the strip on page 280.",
}
categories = list(category_descriptions)
category_tags = {
    INDUSTRIES: "eps-industries",
    INDUSTRY_WORDS: "eps-industry-words",
    PROCEDURES: "eps-job-procedures",
    PROCEDURE_WORDS: "eps-procedure-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch57-v{item_index:03d}",
        "chapter": 57,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-57/vocabulary/items/ch57-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-57", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "jul-alatda-mollatda",
        "koreanPattern": "-는/(으)ㄴ 줄 알았다, 몰랐다",
        "tamilTitle": "நினைத்ததற்கு மாறாக உணர்ந்தது: ‘-는 줄 알았다/몰랐다’",
        "beginnerSummaryTamil": "எதிர்பார்த்ததற்கு மாறாக உண்மை வேறாக இருந்ததைப் பிறகு உணர்ந்தபோது, வினைச்சொல் அல்லது பண்புச்சொல்லுடன் -는/(으)ㄴ 줄 알았다(என்று நினைத்தேன்) அல்லது -는/(으)ㄴ 줄 몰랐다(என்று தெரியாது) என்று சொல்லுங்கள். நிகழ்காலத்திற்கு -는 줄, கடந்த காலத்திற்கும் பண்புச்சொல்லுக்கும் 받침 இருந்தால் -은 줄, 받침 இல்லாவிட்டால் அல்லது ㄹ-இல் முடிந்தால் -ㄴ 줄 சேர்க்கவும்.",
        "rules": [
            {
                "titleTamil": "நிகழ்காலம்: -는 줄",
                "formula": "현재 · 동사 → -는 줄 알았다/몰랐다 · 오다 → 오는 줄 알았다",
                "explanationTamil": "நிகழ்காலச் செயலைச் சொல்லும்போது வினைச்சொல்லுடன் -는 줄 சேர்க்கவும்.",
            },
            {
                "titleTamil": "கடந்த காலம், 받침 ○: -은 줄",
                "formula": "과거 · 받침 ○ → -은 줄 알았다/몰랐다 · 먹다 → 먹은 줄 알았다",
                "explanationTamil": "கடந்த காலத்தில் வேர் மெய்யெழுத்தில் (받침) முடிந்தால் -은 줄 சேர்க்கவும்.",
            },
            {
                "titleTamil": "கடந்த காலம், 받침 × அல்லது ㄹ: -ㄴ 줄",
                "formula": "과거 · 받침 ×, 받침 ‘ㄹ’ → -ㄴ 줄 알았다/몰랐다 · 보다 → 본 줄 알았다 · 팔다 → 판 줄 알았다",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -ㄴ 줄, ㄹ-இல் முடிந்தால் ㄹ ஒருமுறை மட்டும்: -ㄴ 줄 சேர்க்கவும்.",
            },
            {
                "titleTamil": "பண்புச்சொல், 받침 ○: -은 줄",
                "formula": "형용사 · 받침 ○ → -은 줄 알았다/몰랐다 · 작다 → 작은 줄 알았다",
                "explanationTamil": "பண்புச்சொல் மெய்யெழுத்தில் முடிந்தால் -은 줄 சேர்க்கவும்.",
            },
            {
                "titleTamil": "பண்புச்சொல், 받침 × அல்லது ㄹ: -ㄴ 줄",
                "formula": "형용사 · 받침 ×, 받침 ‘ㄹ’ → -ㄴ 줄 알았다/몰랐다 · 크다 → 큰 줄 알았다 · 멀다 → 먼 줄 알았다",
                "explanationTamil": "பண்புச்சொல் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -ㄴ 줄 சேர்க்கவும்: 멀다 → 먼 줄.",
            },
        ],
        "examples": [
            {
                "korean": "택배 일이 서비스업에 포함되는 줄 몰랐어요.",
                "romanization": "Taekbae iri seobiseueoe pohandoeneun jul mollasseoyo.",
                "tamilMeaning": "டெலிவரி வேலை சேவைத் தொழிலில் அடங்கும் என்று தெரியாது.",
                "source": "textbook",
                "sourcePage": 278,
            },
            {
                "korean": "칼로 씨가 조선업을 신청한 줄 알았어요.",
                "romanization": "Kallo ssiga joseoneobeul sincheonghan jul arasseoyo.",
                "tamilMeaning": "கார்லோ அவர்கள் கப்பல் தொழிலுக்கு விண்ணப்பித்தார் என்று நினைத்தேன்.",
                "source": "textbook",
                "sourcePage": 278,
            },
            {
                "korean": "한국의 여름이 이렇게 더운 줄 몰랐어요.",
                "romanization": "Hangugui yeoreumi ireoke deoun jul mollasseoyo.",
                "tamilMeaning": "கொரியக் கோடை இவ்வளவு வெப்பமாக இருக்கும் என்று தெரியாது.",
                "source": "textbook",
                "sourcePage": 278,
            },
        ],
        "tipTamil": "‘-는 줄 알았다’는 தான் நினைத்தது தவறு என்று பிறகு உணர்ந்தபோது, ‘-는 줄 몰랐다’는 அந்த நிலைமை இருந்ததே தெரியாமல் இருந்ததைப் பிறகு உணர்ந்தபோது பயன்படுத்தப்படுகிறது. ㄹ-இல் முடியும் வேர்களில் ㄹ-ஐ மீண்டும் சேர்க்காதீர்கள்: 보다 → 본 줄, 팔다 → 판 줄.",
        "sourcePages": [278],
    },
    {
        "id": "ge-doeda",
        "koreanPattern": "-게 되다",
        "tamilTitle": "வெளிக் காரணத்தால் மாறியது: ‘…하게 되었어요’",
        "beginnerSummaryTamil": "வெளி நிகழ்வுகளால் நிலைமை மாறி ஒரு முடிவு ஏற்பட்டதைச் சொல்ல, பொதுவாக வினைச்சொல்லுடன் -게 되다 சேர்க்கப்படுகிறது. ‘…하게 되었어요’ என்று சொன்னால், தானாகவே அல்லாமல், வெளிக் காரணத்தால் அப்படி ஆனது என்று பொருள்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல்லுடன் -게 되다",
                "formula": "동사 → -게 되다 · 살다 → 살게 되다 · 일하다 → 일하게 되다 · 알다 → 알게 되다",
                "explanationTamil": "-게 되다 பொதுவாக வினைச்சொல்லுடன் சேரும்: 뒤에 오는 வடிவம் மாறாது, -게 என்று மட்டும் சேர்க்கவும்.",
            },
            {
                "titleTamil": "வெளிக் காரணத்தால் ஏற்பட்ட மாற்றம்",
                "formula": "포스터를 보고 신청하게 되었어요 = 포스터 때문에 신청하게 되었어요",
                "explanationTamil": "வெளிப்புற நிகழ்வு அல்லது சூழ்நிலை காரணமாக நிலை மாறியதைச் சொல்லவே இது பயன்படுகிறது; திட்டமிட்டுச் செய்வதைச் சொல்ல -려고 하다, -기로 하다 பயன்படுத்தப்படும்.",
            },
        ],
        "examples": [
            {
                "korean": "디안 씨 옆 방에서 살게 되었어요.",
                "romanization": "Dian ssi yeop bangeseo salge doeeosseoyo.",
                "tamilMeaning": "டியான் அவர்களின் அருகிலுள்ள அறையில் வாழும்படி ஆயிற்று.",
                "source": "textbook",
                "sourcePage": 281,
            },
            {
                "korean": "프엉 씨하고 같은 회사에서 일하게 되었어요.",
                "romanization": "Peuong ssihago gateun hoesaeseo ilhage doeeosseoyo.",
                "tamilMeaning": "புவோங் அவர்களுடன் ஒரே நிறுவனத்தில் வேலை செய்யும்படி ஆயிற்று.",
                "source": "textbook",
                "sourcePage": 281,
            },
            {
                "korean": "한국에 온 후 한국에 대해 더 많이 알게 되었습니다.",
                "romanization": "Hanguge on hu hanguge daehae deo mani alge doeeotseumnida.",
                "tamilMeaning": "கொரியாவுக்கு வந்த பிறகு கொரியாவைப் பற்றி மேலும் நிறையத் தெரிந்துகொள்ளும்படி ஆனது.",
                "source": "textbook",
                "sourcePage": 281,
            },
        ],
        "tipTamil": "பாடத்தின் தொடக்க வாக்கியம் ‘한국에 일하러 가게 되었어요’ போல, தன் விருப்பம் மட்டுமல்லாமல் நிலைமை காரணமாக ஆன செயலைச் சொல்லும்போது இது அடிக்கடிப் பயன்படும். சாதாரண நிகழ்காலச் செயலுக்கு -게 되다-ஐச் சேர்க்காதீர்கள்.",
        "sourcePages": [281],
    },
]

source_limitations = [
    "Tracks 308, 309, 310, 311, and 312 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. The picture conversations, sentence and conversation completions, the procedure matching exercise, the conversation questions, the speaking prompts, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Related words in the blue strips on pages 277 and 280 are printed without pictures, so their flashcards show the printed lines.",
    "The printed English on page 280 reads ‘request and forwarding of job seekers roster’ for 구직자 명부 작성 및 송부 and ‘Roaster of job seekers who passed is requested and sent to Korea.’ for its explanation. Both printed forms are kept exactly as printed.",
    "In Conversation 1's Answer Me box, the printed English for question 2 reads ‘Where has Yusuf worked before?’ although the Korean asks 무슨 일을 해 본 적이 있어요. The printed English is kept as printed.",
    "The names 유수프, 직원, 칼로, and 선생님 are printed in Korean only. The English forms ‘Yusuf’, ‘official’, ‘Carlo’, and ‘Teacher’ used for the dialogue speakers are learner support, although Yusuf and Carlo also appear in the printed Answer Me English.",
    "In Reading question 1, the underlined parts differ by option. The sentences are transcribed as printed; the underlining is visible in the source scan.",
    "Tamil translations, romanization, grammar explanations, and all flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 57,
    "slug": "chapter-57",
    "title": "고용허가제",
    "englishTitle": "Employment Permit System",
    "description": "Learn the industries and job procedures of Korea's Employment Permit System (EPS), how to say you realised something was different from what you thought with -는/(으)ㄴ 줄 알았다/몰랐다, how to say you came to do something with -게 되다, and how the EPS system works.",
    "heroImage": "/images/chapter-57/hero-employment-permit-system.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "한국에 일하러 가게 되었어요.",
        "romanization": "Hanguge ilhareo gage doeeosseoyo.",
        "tamilMeaning": "கொரியாவில் வேலை செய்யப் போகும்படி ஆனேன்.",
        "englishMeaning": "I came to go to Korea to work.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 276–285",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 276–285. The source-book sidecar preserves the opener and objectives, the eleven industry pictures and related-word strip with their unanswered picture-conversation exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the seven employment procedures with their printed explanations and unanswered matching exercise, the useful expression, the Employment Permit System culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(276, 286)),
        "limitations": source_limitations,
    },
    "categories": categories,
    "vocabulary": vocabulary,
}

BLANK = "____________________"
SPEAK_TAMIL = "கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."
ANSWER_INSTRUCTIONS = text(
    "대화 내용을 생각하며 대답해 보세요.",
    learnerEnglish="Answer the questions using the conversation.",
    learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்.",
)
SPEAK_INSTRUCTIONS = text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL)
CONNECT_RELATED = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணையுங்கள்.")
CHOOSE_AND_COMPLETE = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_AND_COMPLETE_CONVERSATIONS = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
COMPLETE_AS_EXAMPLE = text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch57-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 276,
    text("고용허가제", "Employment Permit System", learnerTamil="வேலை அனுமதி முறை (EPS)"),
    [
        block("chapter-opening", "chapter-intro", text("고용허가제", "Employment Permit System", learnerTamil="வேலை அனுமதி முறை (EPS)"), 1, 276,
            illustration=illustration("hero-employment-permit-system.webp", "Printed page 276 Chapter 57 opener showing a worker in a hard hat and ear protectors operating a drill press, plus two speech bubbles about going to work in Korea and congratulations."),
            paragraphs=[
                text("문법: -는/(으)ㄴ 줄 알았다, 몰랐다 · -게 되다", learnerEnglish="Grammar: -는/(으)ㄴ 줄 알았다, 몰랐다 · -게 되다", learnerTamil="இலக்கணம்: -는/(으)ㄴ 줄 알았다, 몰랐다 · -게 되다"),
                text("고용허가제의 업종", "Employment Permit System Industries", learnerTamil="EPS தொழில் வகைகள்"),
                text("고용허가제 취업 절차", "Procedures to Gain Employment through the Employment Permit System", learnerTamil="EPS வேலை பெறும் நடைமுறைகள்"),
                text("문화와 정보: 고용허가제", "Culture & Information: Employment Permit System", learnerTamil="கலாச்சாரமும் தகவலும்: EPS"),
            ],
            examples=[
                text("한국에 일하러 가게 되었어요.", learnerEnglish="I came to go to Korea to work.", learnerTamil="கொரியாவில் வேலை செய்யப் போகும்படி ஆனேன்."),
                text("정말 축하해요.", learnerEnglish="Congratulations.", learnerTamil="உண்மையிலேயே வாழ்த்துக்கள்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 276,
            paragraphs=[
                text("고용허가제의 업종에 대해 말할 수 있다.", "Can talk about the industries under the employment permit system.", learnerTamil="EPS-இன் தொழில் வகைகள் பற்றிச் சொல்ல முடியும்."),
                text("고용허가제 취업 절차에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the employment permit system job procedures.", learnerTamil="EPS வேலை நடைமுறைகள் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 277,
    text("어휘 1 · 고용허가제의 업종", "VOCABULARY 1 · Employment Permit System Industries", learnerTamil="சொற்கள் 1 · EPS தொழில் வகைகள்"),
    [
        block("employment-permit-industries", "vocabulary", text("고용허가제의 업종", "Employment Permit System Industries", learnerTamil="EPS தொழில் வகைகள்"), 2, 277,
            illustration=illustration("vocabulary/employment-permit-industries.webp", "Printed page 277 eleven pictured industries: manufacturing, construction, agriculture, livestock, fishery, shipbuilding, forestry, mining, service, hotel and condo business, and food service."),
            vocabularyIds=vocabulary_ids(1, 11)),
        block("industry-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 277,
            source_note="The blue strip below the industry pictures contains two related words.",
            vocabularyIds=vocabulary_ids(12, 13)),
        block("industry-conversations-practice", "activity", PICTURE_AND_COMPLETE_CONVERSATIONS, 2, 277,
            illustration=illustration("practice/industry-conversations.webp", "Printed page 277 four conversations to complete from pictures of livestock, construction, manufacturing, and mining."),
            activities=[activity("industry-conversations", "open-response", PICTURE_AND_COMPLETE_CONVERSATIONS,
                questions=[
                    question("industry-conversation-1", text(f"가: 무슨 업종을 신청했어요?\n나: {BLANK}.", learnerEnglish=f"A: What industry did you apply for?\nB: {BLANK}.", learnerTamil=f"அ: எந்தத் தொழில் வகைக்கு விண்ணப்பித்தீர்கள்?\nஆ: {BLANK}.")),
                    question("industry-conversation-2", text(f"가: 무슨 업종을 신청하고 싶어요?\n나: {BLANK}.", learnerEnglish=f"A: What industry do you want to apply for?\nB: {BLANK}.", learnerTamil=f"அ: எந்தத் தொழில் வகைக்கு விண்ணப்பிக்க விரும்புகிறீர்கள்?\nஆ: {BLANK}.")),
                    question("industry-conversation-3", text(f"가: 무슨 업종을 신청하려고 해요?\n나: {BLANK}.", learnerEnglish=f"A: What industry are you going to apply for?\nB: {BLANK}.", learnerTamil=f"அ: எந்தத் தொழில் வகைக்கு விண்ணப்பிக்கப் போகிறீர்கள்?\nஆ: {BLANK}.")),
                    question("industry-conversation-4", text(f"가: 무슨 업종을 신청할 거예요?\n나: {BLANK}.", learnerEnglish=f"A: What industry will you apply for?\nB: {BLANK}.", learnerTamil=f"அ: எந்தத் தொழில் வகைக்கு விண்ணப்பிக்கப் போகிறீர்கள்?\nஆ: {BLANK}.")),
                ],
                note="All four printed answer lines remain empty. The pictures show livestock, construction, manufacturing, and mining.")]),
    ]))

pages.append(page(3, 278,
    text("문법 1 · -는/(으)ㄴ 줄 알았다, 몰랐다", "GRAMMAR 1 · -는/(으)ㄴ 줄 알았다, 몰랐다", learnerTamil="இலக்கணம் 1 · -는/(으)ㄴ 줄 알았다, 몰랐다"),
    [
        block("jul-alatda-grammar", "grammar", text(korean="-는/(으)ㄴ 줄 알았다, 몰랐다", learnerEnglish="Grammar: -는/(으)ㄴ 줄 알았다, 몰랐다", learnerTamil="நினைத்ததற்கு மாறாக உணர்ந்தது என்ற -는/(으)ㄴ 줄 알았다, 몰랐다"), 3, 278,
            illustration=illustration("grammar/jul-alatda-pattern.webp", "Printed page 278 explanation of -는/(으)ㄴ 줄 알았다, 몰랐다 with a tense and final-consonant table, three examples, and two unanswered exercises."),
            paragraphs=[
                text("‘-는/(으)ㄴ 줄 알았다’는 동사, 형용사에 붙여 어떤 상황을 실제와는 다르게 인식하였음을 깨달았을 때 사용한다.", "‘-는/(으)ㄴ 줄 알았다’ is used when you realize that you had perceived a situation differently from reality.", learnerTamil="‘-는/(으)ㄴ 줄 알았다’ வினைச்சொல், பண்புச்சொல்லுடன் சேர்ந்து, நிலைமையை உண்மையிலிருந்து வேறாக உணர்ந்ததைப் பிறகு உணர்ந்தபோது பயன்படுத்தப்படுகிறது."),
                text("‘-는/(으)ㄴ 줄 몰랐다’는 동사, 형용사에 붙여 실제의 어떤 상황을 인식하지 못했음을 깨달았을 때 사용한다.", "‘-는/(으)ㄴ 줄 몰랐다’ is used when you realize that you had not recognized a certain situation.", learnerTamil="‘-는/(으)ㄴ 줄 몰랐다’ வினைச்சொல், பண்புச்சொல்லுடன் சேர்ந்து, உண்மையான நிலைமையை உணராமல் இருந்ததைப் பிறகு உணர்ந்தபோது பயன்படுத்தப்படுகிறது."),
                text("동사 현재: -는 줄 알았다, 몰랐다 (오다 → 오는 줄 알았다, 몰랐다)", learnerEnglish="verbs, present: -는 줄 알았다, 몰랐다 (오다 → 오는 줄 알았다, 몰랐다)", learnerTamil="வினைச்சொல் நிகழ்காலம்: -는 줄 알았다, 몰랐다 (오다 → 오는 줄 알았다)"),
                text("동사 과거 받침 ○: -은 줄 알았다, 몰랐다 (먹다 → 먹은 줄 알았다, 몰랐다)", learnerEnglish="verbs, past with final consonant: -은 줄 알았다, 몰랐다 (먹다 → 먹은 줄 알았다, 몰랐다)", learnerTamil="வினைச்சொல் கடந்த காலம், 받침 ○: -은 줄 알았다, 몰랐다 (먹다 → 먹은 줄 알았다)"),
                text("동사 과거 받침 ×, 받침 ‘ㄹ’: -ㄴ 줄 알았다, 몰랐다 (보다 → 본 줄 알았다, 몰랐다 · 팔다 → 판 줄 알았다, 몰랐다)", learnerEnglish="verbs, past without final consonant or with ‘ㄹ’: -ㄴ 줄 알았다, 몰랐다 (보다 → 본 줄 알았다, 몰랐다 · 팔다 → 판 줄 알았다, 몰랐다)", learnerTamil="வினைச்சொல் கடந்த காலம், 받침 × அல்லது ‘ㄹ’: -ㄴ 줄 알았다, 몰랐다 (보다 → 본 줄 알았다 · 팔다 → 판 줄 알았다)"),
                text("형용사 받침 ○: -은 줄 알았다, 몰랐다 (작다 → 작은 줄 알았다, 몰랐다)", learnerEnglish="adjectives with final consonant: -은 줄 알았다, 몰랐다 (작다 → 작은 줄 알았다, 몰랐다)", learnerTamil="பண்புச்சொல் 받침 ○: -은 줄 알았다, 몰랐다 (작다 → 작은 줄 알았다)"),
                text("형용사 받침 ×, 받침 ‘ㄹ’: -ㄴ 줄 알았다, 몰랐다 (크다 → 큰 줄 알았다, 몰랐다 · 멀다 → 먼 줄 알았다, 몰랐다)", learnerEnglish="adjectives without final consonant or with ‘ㄹ’: -ㄴ 줄 알았다, 몰랐다 (크다 → 큰 줄 알았다, 몰랐다 · 멀다 → 먼 줄 알았다, 몰랐다)", learnerTamil="பண்புச்சொல் 받침 × அல்லது ‘ㄹ’: -ㄴ 줄 알았다, 몰랐다 (크다 → 큰 줄 알았다 · 멀다 → 먼 줄 알았다)"),
            ],
            examples=[
                text("택배 일이 서비스업에 포함되는 줄 몰랐어요.", learnerEnglish="I didn't know delivery work is included in service.", learnerTamil="டெலிவரி வேலை சேவைத் தொழிலில் அடங்கும் என்று தெரியாது."),
                text("칼로 씨가 조선업을 신청한 줄 알았어요.", learnerEnglish="I thought Carlo had applied for shipbuilding.", learnerTamil="கார்லோ அவர்கள் கப்பல் தொழிலுக்கு விண்ணப்பித்தார் என்று நினைத்தேன்."),
                text("한국의 여름이 이렇게 더운 줄 몰랐어요.", learnerEnglish="I didn't know Korean summers are this hot.", learnerTamil="கொரியக் கோடை இவ்வளவு வெப்பமாக இருக்கும் என்று தெரியாது."),
            ]),
        block("jul-alatda-sentences-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 278,
            illustration=illustration("practice/jul-alatda-sentences.webp", "Printed page 278 word bank of 퇴근하다, 되다, 신청하다, 부르다, a completed example sentence, and three unanswered sentence completions."),
            examples=[
                text("일하느라고 벌써 점심시간이 된 줄 몰랐어요.", learnerEnglish="I was working and didn't realize it was already lunchtime.", learnerTamil="வேலை செய்ததில் ஏற்கனவே மதிய உணவு நேரம் ஆனது தெரியாது."),
            ],
            activities=[activity("jul-alatda-sentence-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("퇴근하다 · 되다 · 신청하다 · 부르다", learnerEnglish="leave work · become · apply · call", learnerTamil="வேலை முடித்தல் · ஆகுதல் · விண்ணப்பித்தல் · அழைத்தல்"),
                ],
                questions=[
                    question("jul-alatda-sentence-1", text(f"(1) 아까는 너무 시끄러워서 반장님이 저를 {BLANK}.", learnerEnglish=f"(1) It was so noisy earlier that the supervisor {BLANK} me.", learnerTamil=f"(1) முன்னே மிகவும் சத்தமாக இருந்ததால் மேற்பார்வையாளர் என்னை {BLANK}.")),
                    question("jul-alatda-sentence-2", text(f"(2) 칼로 씨는 농업을 신청했대요. 나처럼 제조업을 {BLANK}.", learnerEnglish=f"(2) Carlo applied for agriculture. {BLANK} manufacturing like me.", learnerTamil=f"(2) கார்லோ அவர்கள் விவசாயத்திற்கு விண்ணப்பித்தாராம். என்னைப் போல உற்பத்தித் தொழிலுக்கு {BLANK}.")),
                    question("jul-alatda-sentence-3", text(f"(3) 아지자 씨가 안 보여서 오늘은 일찍 {BLANK}.", learnerEnglish=f"(3) I can't see Aziza, so {BLANK} early today.", learnerTamil=f"(3) அஜிஜா அவர்களைக் காணவில்லை, அதனால் இன்று சீக்கிரம் {BLANK}.")),
                ],
                note="The printed example sentence is complete; the other three answer lines remain empty.")]),
        block("jul-alatda-conversations-practice", "activity", COMPLETE_AS_EXAMPLE, 3, 278,
            illustration=illustration("practice/jul-alatda-conversations.webp", "Printed page 278 completed example conversation about a heavy box and three unanswered conversations to complete."),
            examples=[
                text("가: 이 상자는 정말 무겁네요.\n나: 그래요? 상자가 크지 않아서 이렇게 무거운 줄 몰랐어요.", learnerEnglish="A: This box is really heavy.\nB: Really? The box isn't big, so I didn't know it was this heavy.", learnerTamil="அ: இந்தப் பெட்டி உண்மையிலேயே கனமாக உள்ளது.\nஆ: அப்படியா? பெட்டி பெரிதாக இல்லை, அதனால் இவ்வளவு கனமாக இருக்கும் என்று தெரியாது."),
            ],
            activities=[activity("jul-alatda-conversation-completion", "open-response", COMPLETE_AS_EXAMPLE,
                questions=[
                    question("jul-alatda-conversation-1", text(f"가: 아지자 씨가 농사 경험이 있대요.\n나: 그래요? {BLANK}.", learnerEnglish=f"A: Aziza has farming experience.\nB: Really? {BLANK}.", learnerTamil=f"அ: அஜிஜா அவர்களுக்கு விவசாய அனுபவம் உள்ளதாம்.\nஆ: அப்படியா? {BLANK}.")),
                    question("jul-alatda-conversation-2", text(f"가: 자야 씨, 왜 전화를 안 받았어요?\n나: 미안해요. {BLANK}.", learnerEnglish=f"A: Jaya, why didn't you answer the phone?\nB: Sorry. {BLANK}.", learnerTamil=f"அ: ஜயா அவர்களே, ஏன் தொலைபேசியை எடுக்கவில்லை?\nஆ: மன்னியுங்கள். {BLANK}.")),
                    question("jul-alatda-conversation-3", text(f"가: 저는 건설업을 신청했어요.\n나: 그래요? {BLANK}.", learnerEnglish=f"A: I applied for construction.\nB: Really? {BLANK}.", learnerTamil=f"அ: நான் கட்டுமானத் தொழிலுக்கு விண்ணப்பித்தேன்.\nஆ: அப்படியா? {BLANK}.")),
                ],
                note="The printed example conversation is complete; the other three answer lines remain empty.")]),
    ]))

pages.append(page(4, 279,
    text("대화 1 · 발음", "CONVERSATION 1 · PRONUNCIATION", learnerTamil="உரையாடல் 1 · உச்சரிப்பு"),
    [
        block("want-to-work-in-korea", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 279,
            source_note="Printed audio track 308; no playable recording was supplied or found.",
            illustration=illustration("conversation/want-to-work-in-korea.webp", "Printed page 279 conversation between Yusuf and an official about working in Korea, with photos of construction and factory work."),
            audio=unavailable_audio(308),
            dialogue=[
                turn("유수프", "Yusuf", "안녕하세요? 저, 한국에서 일하고 싶어서 왔는데요.", "Hello, I'm here because I want to work in Korea.", "வணக்கம்? நான் கொரியாவில் வேலை செய்ய விரும்பி வந்தேன்."),
                turn("직원", "official", "그래요? 이쪽으로 앉으세요. 무슨 업종에서 일하고 싶으세요? 제조업, 농업, 어업, 건설업 여러 업종이 있어요.", "Really? Please take a seat. In which industry do you want to work? There are several industries like manufacturing, agriculture, fishery, and construction.", "அப்படியா? இந்தப் பக்கம் உட்காருங்கள். எந்தத் தொழில் வகையில் வேலை செய்ய விரும்புகிறீர்கள்? உற்பத்தி, விவசாயம், மீன்பிடித்தல், கட்டுமானம் போன்ற பல தொழில் வகைகள் உள்ளன."),
                turn("유수프", "Yusuf", "어, 건설업이 있는 줄 몰랐어요. 건설업을 신청해도 돼요?", "Oh, I didn't know the construction was included. Can I apply for that?", "ஓ, கட்டுமானத் தொழிலும் உள்ளது என்று தெரியாது. கட்டுமானத்திற்கு விண்ணப்பிக்கலாமா?"),
                turn("직원", "official", "그럼요. 혹시 비슷한 일을 해 본 적이 있어요?", "Of course. Do you by chance have similar work experience?", "நிச்சயமாக. ஒத்த வேலை அனுபவம் உண்டா?"),
                turn("유수프", "Yusuf", "네, 예전에 건물을 짓는 일을 해 본 적이 있어서 잘할 수 있을 것 같아요.", "Yes, I worked in constructing buildings before, so I think I'll do well.", "ஆம், முன்பு கட்டிடம் கட்டும் வேலை செய்த அனுபவம் உள்ளது, அதனால் நன்றாகச் செய்வேன் என்று நினைக்கிறேன்."),
                turn("직원", "official", "잘됐네요. 같은 업종에서 일해 본 경험이 있으면 가산점을 받을 수 있어요.", "That's great. You can get extra points if you have experience in the same industry.", "நல்லது. ஒரே தொழில் வகையில் வேலை செய்த அனுபவம் இருந்தால் கூடுதல் மதிப்பெண் பெறலாம்."),
            ]),
        block("want-to-work-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 279,
            illustration=illustration("practice/want-to-work-answer-me.webp", "Printed page 279 two unanswered comprehension questions about why Yusuf came and what work he has done before."),
            activities=[activity("want-to-work-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("want-to-work-question-1", text("유수프 씨는 왜 직원을 찾아왔어요?", "Why did Yusuf come to see the official?", learnerTamil="யூசுப் அவர்கள் ஏன் அதிகாரியைப் பார்க்க வந்தார்?")),
                    question("want-to-work-question-2", text("유수프 씨는 무슨 일을 해 본 적이 있어요?", "Where has Yusuf worked before?", learnerTamil="யூசுப் அவர்கள் என்ன வேலை செய்த அனுபவம் உள்ளது?")),
                ],
                note="Both printed comprehension questions remain unanswered. The printed English for question 2 is kept as printed.")]),
        block("shipbuilding-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 279,
            illustration=illustration("practice/shipbuilding-speaking.webp", "Printed page 279 drawing of a shipyard worker welding a ship hull, two speaking cue sets, and a completed sample dialogue about shipbuilding."),
            examples=[text("가: 한국에 가면 무슨 일을 하고 싶어요?\n나: 배 만드는 일을 하고 싶어서 조선업을 신청하려고 해요.\n가: 잘됐네요. 요즘 조선업에서 사람을 많이 뽑는대요.\n나: 그래요? 조선업에서 사람을 많이 뽑는 줄 몰랐어요.", learnerEnglish="A: What kind of work do you want to do if you go to Korea?\nB: I want to build ships, so I'm going to apply for shipbuilding.\nA: That's great. I hear shipbuilding is hiring a lot of people these days.\nB: Really? I didn't know shipbuilding hires so many people.", learnerTamil="அ: கொரியாவுக்குப் போனால் என்ன வேலை செய்ய விரும்புகிறீர்கள்?\nஆ: கப்பல் கட்டும் வேலை செய்ய விரும்பி கப்பல் கட்டும் தொழிலுக்கு விண்ணப்பிக்கப் போகிறேன்.\nஅ: நல்லது. சமீபத்தில் கப்பல் தொழிலில் நிறையப் பேரை எடுக்கிறார்களாம்.\nஆ: அப்படியா? கப்பல் தொழிலில் இவ்வளவு பேரை எடுப்பார்கள் என்று தெரியாது.")],
            activities=[activity("shipbuilding-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("배 만드는 일을 하고 싶다, 조선업, 요즘 조선업에서 사람을 많이 뽑다", learnerEnglish="want to build ships, shipbuilding, shipbuilding is hiring many people these days", learnerTamil="கப்பல் கட்டும் வேலை செய்ய விரும்புதல், கப்பல் தொழில், சமீபத்தில் கப்பல் தொழிலில் நிறையப் பேரை எடுத்தல்"),
                    text("농사일을 한 경험이 있다, 농업, 경험이 있는 업종을 선택하면 가산점을 받다", learnerEnglish="have farming experience, agriculture, get extra points when choosing an industry with experience", learnerTamil="விவசாய வேலை அனுபவம் உள்ளது, விவசாயம், அனுபவம் உள்ள தொழிலைத் தேர்ந்தெடுத்தால் கூடுதல் மதிப்பெண் பெறுதல்"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("n-insertion-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 279,
            source_note="Printed audio track 309; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/n-insertion-general.webp", "Printed page 279 pronunciation rule for inserting ㄴ when two words are spoken as one unit and the second starts with 이, 야, 여, 요, or 유, with four example phrases."),
            audio=unavailable_audio(309),
            paragraphs=[
                text("두 낱말을 이어 한 마디로 발음할 때, 뒤 낱말이 ‘이, 야, 여, 요, 유’인 경우에는, ‘ㄴ’ 소리를 첨가하여 [니, 냐, 녀, 뇨, 뉴]로 발음한다. 이때, 앞 음절의 끝 자음이 장애음인 경우 같은 위치에서 나는 비음으로 발음한다. 또한 ‘ㄹ’ 받침 뒤에 첨가되는 ‘ㄴ’ 소리는 [리]로 발음한다.", "When two words are pronounced in succession as one unit, if the second word starts with ‘이, 야, 여, 요, 유’ ‘ㄴ’ is inserted, and then pronounced as [니, 냐, 녀, 뇨, 뉴]. In this case, if the final consonant of the preceding syllable is an obstruent, it is pronounced as a nasal sound produced in the same place of articulation. Additionally, a ‘ㄴ’ inserted after a final consonant ‘ㄹ’ is pronounced as [리].", learnerTamil="இரு சொற்களைச் சேர்த்து ஒரே தொடராக உச்சரிக்கும்போது, இரண்டாவது சொல் ‘이, 야, 여, 요, 유’ என்று தொடங்கினால், ‘ㄴ’ ஒலி சேர்க்கப்பட்டு [니, 냐, 녀, 뇨, 뉴] என்று உச்சரிக்கப்படுகிறது. அப்போது முந்தைய எழுத்தின் இறுதி மெய் தடை ஒலியானால், அதே இடத்தில் உருவாகும் மூக்கு ஒலியாக உச்சரிக்கப்படுகிறது. மேலும், ‘ㄹ’ பின்னொட்டுக்குப் பின் சேரும் ‘ㄴ’ ஒலி [리] என்று உச்சரிக்கப்படுகிறது."),
            ],
            examples=[
                text("(1) 한 일[한닐] · 옷 입다[온닙다]", learnerEnglish="(1) something to do [hannil] · get dressed / wear clothes [onnipda]", learnerTamil="(1) செய்ய வேண்டிய வேலை [한닐] · ஆடை அணிதல் [온닙다]"),
                text("(2) 잘 입다[잘립다] · 할 일 없이[할리럽씨]", learnerEnglish="(2) wear well / dress nicely [jallipda] · without anything to do [hallireopssi]", learnerTamil="(2) நன்றாக அணிதல் [잘립다] · செய்ய வேலை இல்லாமல் [할리럽씨]"),
            ]),
    ]))

pages.append(page(5, 280,
    text("어휘 2 · 고용허가제 취업 절차", "VOCABULARY 2 · Procedures to Gain Employment through the Employment Permit System", learnerTamil="சொற்கள் 2 · EPS வேலை நடைமுறைகள்"),
    [
        block("employment-procedures", "vocabulary", text("고용허가제 취업 절차", "Procedures to Gain Employment through the Employment Permit System", learnerTamil="EPS வேலை நடைமுறைகள்"), 5, 280,
            source_note="The seven-step flow runs 1차 평가 한국어능력시험(EPS-TOPIK) → 2차 평가 기능 시험 → 구직자 명부 작성 및 송부 → 표준근로계약 체결 → 사전 취업 교육 → 입국 및 취업 교육 → 사업장 배치, each with a printed explanation on the right.",
            illustration=illustration("vocabulary/employment-procedures.webp", "Printed page 280 seven-step flow of employment procedures from the EPS-TOPIK test to job placement, each step with a Korean explanation and printed English."),
            paragraphs=[
                text("1차 평가 · 한국어능력시험(EPS-TOPIK): 한국어능력시험(EPS-TOPIK)을 봅니다.", "1st round test · Employment Permit System - Test of Proficiency in Korean (EPS-TOPIK): Job seekers take the Employment Permit System - Test of Proficiency in Korean (EPS-TOPIK)", learnerTamil="1-ஆம் தேர்வு · கொரிய மொழித் திறன் தேர்வு (EPS-TOPIK): வேலை தேடுபவர் கொரிய மொழித் திறன் தேர்வை எழுதுகிறார்."),
                text("2차 평가 · 기능 시험: 기초 기능과 체력 및 면접 평가를 받습니다.", "2nd round test · skills test: Evaluations are received for basic skills and physical ability, and an interview is conducted.", learnerTamil="2-ஆம் தேர்வு · திறன் தேர்வு: அடிப்படைத் திறன், உடல் திறன் மற்றும் நேர்காணல் மதிப்பீடு பெறுகிறார்கள்."),
                text("구직자 명부 작성 및 송부: 합격한 사람들의 구직자 명부를 작성해서 한국에 보냅니다.", "request and forwarding of job seekers roster: Roaster of job seekers who passed is requested and sent to Korea.", learnerTamil="வேலை தேடுவோர் பட்டியல் தயாரித்து அனுப்புதல்: தேறியவர்களின் பட்டியலைத் தயாரித்துக் கொரியாவுக்கு அனுப்புகிறார்கள்."),
                text("표준근로계약 체결: 한국에서 일할 회사와 근로 계약을 합니다.", "signing of a standard labor contract: A labor contract is signed with a company in Korea.", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தம்: கொரியாவில் வேலை செய்யும் நிறுவனத்துடன் ஒப்பந்தம் செய்கிறார்கள்."),
                text("사전 취업 교육: 한국에 가기 전 한국어와 한국문화, 법률, 산업안전 등에 대해 교육을 받습니다.", "pre-employment training: Before going to Korea, workers receive training on Korean language, Korean culture, law, and industry safety.", learnerTamil="வேலைக்கு முந்தைய பயிற்சி: கொரியாவுக்குப் போவதற்கு முன் கொரிய மொழி, கலாச்சாரம், சட்டம் மற்றும் தொழில் பாதுகாப்பு பற்றிப் பயிற்சி பெறுகிறார்கள்."),
                text("입국 및 취업 교육: 한국에 입국한 다음 직장 문화, 관계 법령 등에 관한 교육을 받습니다.", "arrival and employment training: After arriving in Korea, workers receive training on workplace culture, relevant laws, etc.", learnerTamil="நாட்டிற்குள் நுழைதல் மற்றும் வேலை பயிற்சி: கொரியாவுக்கு வந்த பிறகு பணியிடக் கலாச்சாரம், தொடர்புடைய சட்டங்கள் பற்றிப் பயிற்சி பெறுகிறார்கள்."),
                text("사업장 배치: 계약한 회사에 배치되어 일을 시작합니다.", "job placement: Workers are assigned to a company and start working.", learnerTamil="பணியிட நியமனம்: ஒப்பந்தம் செய்த நிறுவனத்தில் நியமிக்கப்பட்டு வேலையைத் தொடங்குகிறார்கள்."),
            ],
            vocabularyIds=vocabulary_ids(14, 20)),
        block("procedure-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 280,
            source_note="The blue strip below the procedure flow contains four related words.",
            vocabularyIds=vocabulary_ids(21, 24)),
        block("procedure-matching-practice", "activity", CONNECT_RELATED, 5, 280,
            illustration=illustration("practice/procedure-matching.webp", "Printed page 280 matching exercise connecting four procedure names on the left to four description sentences on the right, with no lines drawn."),
            activities=[activity("procedure-matching", "open-response", CONNECT_RELATED,
                prompt_items=[
                    text("(1) 구직자 명부 작성", learnerEnglish="(1) preparing the job seekers roster", learnerTamil="(1) வேலை தேடுவோர் பட்டியல் தயாரித்தல்"),
                    text("(2) 사업장 배치", learnerEnglish="(2) job placement", learnerTamil="(2) பணியிட நியமனம்"),
                    text("(3) 사전 취업 교육", learnerEnglish="(3) pre-employment training", learnerTamil="(3) வேலைக்கு முந்தைய பயிற்சி"),
                    text("(4) 표준근로계약 체결", learnerEnglish="(4) signing of a standard labor contract", learnerTamil="(4) நிலையான தொழிலாளர் ஒப்பந்தம் செய்தல்"),
                ],
                questions=[
                    question("procedure-matching-a", text("사업장에 가서 일을 시작해요.", learnerEnglish="Go to the workplace and start work.", learnerTamil="பணியிடத்திற்குச் சென்று வேலையைத் தொடங்குகிறேன்.")),
                    question("procedure-matching-b", text("일할 회사와 근로 계약을 해요.", learnerEnglish="Sign a labor contract with the company you will work for.", learnerTamil="வேலை செய்யும் நிறுவனத்துடன் ஒப்பந்தம் செய்கிறேன்.")),
                    question("procedure-matching-c", text("한국에 가기 전 교육을 받아요.", learnerEnglish="Receive training before going to Korea.", learnerTamil="கொரியாவுக்குப் போவதற்கு முன் பயிற்சி பெறுகிறேன்.")),
                    question("procedure-matching-d", text("시험에 합격한 사람들의 명단을 만들어요.", learnerEnglish="Make a list of the people who passed the test.", learnerTamil="தேர்வில் தேறியவர்களின் பட்டியலை உருவாக்குகிறேன்.")),
                ],
                note="Connect each procedure on the left with its related sentence. No connections are marked in the source.")]),
    ]))

pages.append(page(6, 281,
    text("문법 2 · -게 되다", "GRAMMAR 2 · -게 되다", learnerTamil="இலக்கணம் 2 · -게 되다"),
    [
        block("ge-doeda-grammar", "grammar", text(korean="-게 되다", learnerEnglish="Grammar: -게 되다", learnerTamil="வெளிக் காரணத்தால் மாறியது என்ற -게 되다"), 6, 281,
            illustration=illustration("grammar/ge-doeda-pattern.webp", "Printed page 281 explanation of -게 되다 in Korean and English with three examples and two unanswered exercises."),
            paragraphs=[
                text("‘-게 되다’는 주로 동사에 붙어 외부 요인에 의해 상황이나 상태가 변화하여 어떤 결과에 이르렀음을 나타낸다.", "‘-게 되다’ is usually attached to a verb and indicates that a situation or state changes due to external factors, resulting in a certain outcome.", learnerTamil="‘-게 되다’ பொதுவாக வினைச்சொல்லுடன் சேர்ந்து, வெளிக் காரணங்களால் நிலைமை அல்லது நிலை மாறி ஒரு முடிவுக்கு வந்ததைக் குறிக்கிறது."),
            ],
            examples=[
                text("디안 씨 옆 방에서 살게 되었어요.", learnerEnglish="I came to live in the room next to Dian.", learnerTamil="டியான் அவர்களின் அருகிலுள்ள அறையில் வாழும்படி ஆயிற்று."),
                text("프엉 씨하고 같은 회사에서 일하게 되었어요.", learnerEnglish="I came to work at the same company as Phuong.", learnerTamil="புவோங் அவர்களுடன் ஒரே நிறுவனத்தில் வேலை செய்யும்படி ஆயிற்று."),
                text("한국에 온 후 한국에 대해 더 많이 알게 되었습니다.", learnerEnglish="After coming to Korea, I came to know more about Korea.", learnerTamil="கொரியாவுக்கு வந்த பிறகு கொரியாவைப் பற்றி மேலும் நிறையத் தெரிந்துகொள்ளும்படி ஆனது."),
            ]),
        block("ge-doeda-sentences-practice", "activity", CHOOSE_AND_COMPLETE, 6, 281,
            illustration=illustration("practice/ge-doeda-sentences.webp", "Printed page 281 word bank of 혼자 방을 쓰다, 안전 수칙을 알다, 일을 시작하다, 한국에서 일할 기회를 얻다, and four unanswered sentence completions."),
            activities=[activity("ge-doeda-sentence-completion", "open-response", CHOOSE_AND_COMPLETE,
                prompt_items=[
                    text("혼자 방을 쓰다 · 안전 수칙을 알다 · 일을 시작하다 · 한국에서 일할 기회를 얻다", learnerEnglish="use a room alone · know the safety rules · start work · get a chance to work in Korea", learnerTamil="தனியாக அறையைப் பயன்படுத்துதல் · பாதுகாப்பு விதிகளைத் தெரிதல் · வேலையைத் தொடங்குதல் · கொரியாவில் வேலை செய்ய வாய்ப்புப் பெறுதல்"),
                ],
                questions=[
                    question("ge-doeda-sentence-1", text(f"(1) 사전 취업 교육이 모두 끝나서 {BLANK}.", learnerEnglish=f"(1) Pre-employment training is all finished, so {BLANK}.", learnerTamil=f"(1) வேலைக்கு முந்தைய பயிற்சி முழுவதும் முடிந்ததால் {BLANK}.")),
                    question("ge-doeda-sentence-2", text(f"(2) 회사에서 안전 교육을 받아서 {BLANK}.", learnerEnglish=f"(2) I received safety training at the company, so {BLANK}.", learnerTamil=f"(2) நிறுவனத்தில் பாதுகாப்புப் பயிற்சி பெற்றதால் {BLANK}.")),
                    question("ge-doeda-sentence-3", text(f"(3) 룸메이트가 고향으로 돌아가서 {BLANK}.", learnerEnglish=f"(3) My roommate went back to their hometown, so {BLANK}.", learnerTamil=f"(3) அறை நண்பர் சொந்த ஊருக்குத் திரும்பியதால் {BLANK}.")),
                    question("ge-doeda-sentence-4", text(f"(4) 한국어능력시험(EPS-TOPIK)과 기능 시험에 합격해서 {BLANK}.", learnerEnglish=f"(4) I passed the EPS-TOPIK and the skills test, so {BLANK}.", learnerTamil=f"(4) EPS-TOPIK மற்றும் திறன் தேர்வில் தேறியதால் {BLANK}.")),
                ],
                note="All four printed answer lines remain empty.")]),
        block("ge-doeda-conversations-practice", "activity", text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 281,
            illustration=illustration("practice/ge-doeda-conversations.webp", "Printed page 281 completed example conversation about applying for computer training after seeing a poster, and four picture conversations to complete."),
            examples=[
                text("가: 어떻게 알고 컴퓨터 교육을 신청했어요?\n나: 포스터를 보고 신청하게 되었어요.", learnerEnglish="A: How did you know about it and apply for the computer training?\nB: I saw the poster and came to apply.", learnerTamil="அ: எப்படித் தெரிந்துகொண்டு கணினிப் பயிற்சிக்கு விண்ணப்பித்தீர்கள்?\nஆ: போஸ்டரைப் பார்த்து விண்ணப்பிக்கும்படி ஆனது."),
            ],
            activities=[activity("ge-doeda-conversation-completion", "open-response",
                text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("ge-doeda-conversation-1", text(f"가: 왜 한국어 공부를 시작했어요?\n나: 한국에서 일하고 싶어서 {BLANK}.", learnerEnglish=f"A: Why did you start studying Korean?\nB: I want to work in Korea, so {BLANK}.", learnerTamil=f"அ: ஏன் கொரிய மொழிப் படிப்பைத் தொடங்கினீர்கள்?\nஆ: கொரியாவில் வேலை செய்ய விரும்பி {BLANK}.")),
                    question("ge-doeda-conversation-2", text(f"가: 우리 회사가 신입 사원을 뽑는 것을 어떻게 알았어요?\n나: 홈페이지 공지를 보고 {BLANK}.", learnerEnglish=f"A: How did you know our company is hiring new employees?\nB: I saw the notice on the homepage and {BLANK}.", learnerTamil=f"அ: எங்கள் நிறுவனம் புதிய ஊழியர்களை எடுப்பதை எப்படித் தெரிந்துகொண்டீர்கள்?\nஆ: இணையதள அறிவிப்பைப் பார்த்து {BLANK}.")),
                    question("ge-doeda-conversation-3", text(f"가: 고용허가제에 대해 어떻게 알았어요?\n나: 신문을 보고 {BLANK}.", learnerEnglish=f"A: How did you learn about the Employment Permit System?\nB: I saw a newspaper article and {BLANK}.", learnerTamil=f"அ: EPS பற்றி எப்படித் தெரிந்துகொண்டீர்கள்?\nஆ: செய்தித்தாளைப் பார்த்து {BLANK}.")),
                    question("ge-doeda-conversation-4", text(f"가: 어떻게 프엉 씨를 만났어요?\n나: 친구의 소개로 {BLANK}.", learnerEnglish=f"A: How did you meet Phuong?\nB: Through a friend's introduction, {BLANK}.", learnerTamil=f"அ: புவோங் அவர்களை எப்படிச் சந்தித்தீர்கள்?\nஆ: நண்பரின் அறிமுகத்தின் மூலம் {BLANK}.")),
                ],
                note="The printed example conversation is complete; the other four answer lines remain empty.")]),
    ]))

pages.append(page(7, 282,
    text("대화 2 · 유용한 표현", "CONVERSATION 2 · USEFUL EXPRESSION", learnerTamil="உரையாடல் 2 · பயனுள்ள சொற்றொடர்"),
    [
        block("going-to-work-in-korea", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 282,
            source_note="Printed audio track 310; no playable recording was supplied or found.",
            illustration=illustration("conversation/going-to-work-in-korea.webp", "Printed page 282 conversation between Carlo and his teacher about passing the test and signing a contract with a shipyard in Busan, with a photo of a shipyard worker."),
            audio=unavailable_audio(310),
            dialogue=[
                turn("칼로", "Carlo", "선생님, 저 시험에 합격해서 한국에 일하러 가게 되었어요.", "Teacher, I passed the test and I'm going to work in Korea.", "ஆசிரியரே, நான் தேர்வில் தேறி கொரியாவில் வேலை செய்யப் போகும்படி ஆனேன்."),
                turn("선생님", "Teacher", "정말 축하해요. 그런데 어디에서 일하게 되었어요?", "Congratulations. But where will you be working?", "உண்மையிலேயே வாழ்த்துக்கள். ஆனால் எங்கே வேலை செய்யும்படி ஆனீர்கள்?"),
                turn("칼로", "Carlo", "어제 부산에 있는 조선소하고 근로계약을 했어요.", "Yesterday I signed a contract with a shipyard in Busan.", "நேற்று புசானிலுள்ள கப்பல் தளத்துடன் தொழிலாளர் ஒப்பந்தம் செய்தேன்."),
                turn("선생님", "Teacher", "한국에 가기 전에 비자도 신청하고 교육도 받아야 해서 정말 바쁘겠네요.", "You must be really busy since you need to apply for a visa and receive training before going to Korea.", "கொரியாவுக்குப் போவதற்கு முன் விசாவிற்கும் விண்ணப்பிக்க வேண்டும், பயிற்சியும் பெற வேண்டும், உண்மையிலேயே பிஸியாக இருப்பீர்கள்."),
                turn("칼로", "Carlo", "네, 한국 생활이 너무 기대돼요. 한국에서 살면 한국어도 더 잘하게 되겠죠?", "Yes, I'm really excited for Korean life. While living in Korea I'm sure my Korean will get better, right?", "ஆம், கொரிய வாழ்க்கைக்காக மிகவும் ஆவலாக உள்ளேன். கொரியாவில் வாழ்ந்தால் கொரிய மொழியும் மேலும் நன்றாகச் செய்வேன், இல்லையா?"),
                turn("선생님", "Teacher", "그럼요. 지금보다 훨씬 잘하게 될 거예요.", "Of course. Your Korean will get much better than now.", "நிச்சயமாக. இப்போதைவிட மிகவும் நன்றாகச் செய்வீர்கள்."),
            ]),
        block("going-to-korea-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 282,
            illustration=illustration("practice/going-to-korea-answer-me.webp", "Printed page 282 two unanswered comprehension questions about where Carlo will work and how he feels about Korean life."),
            activities=[activity("going-to-korea-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("going-to-korea-question-1", text("칼로 씨는 어디에서 일하게 되었어요?", "Where will Carlo be working?", learnerTamil="கார்லோ அவர்கள் எங்கே வேலை செய்யும்படி ஆனார்?")),
                    question("going-to-korea-question-2", text("칼로 씨는 한국 생활에 대해 어떻게 생각해요?", "How does Carlo feel about Korean life?", learnerTamil="கார்லோ அவர்கள் கொரிய வாழ்க்கையைப் பற்றி எப்படி நினைக்கிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("livestock-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 282,
            illustration=illustration("practice/livestock-speaking.webp", "Printed page 282 drawing of a worker with cows, two speaking cue sets, and a completed sample dialogue about working at a livestock farm."),
            examples=[text("가: 어디에서 일하게 되었어요?\n나: 축사에서 일하게 되었어요. 그런데 저는 축사에서 한 번도 일을 해 본 적이 없어요.\n가: 열심히 노력하면 금방 잘할 거예요.", learnerEnglish="A: Where did you come to work?\nB: I came to work at a livestock farm. But I have never worked at a livestock farm before.\nA: If you try hard, you'll do well in no time.", learnerTamil="அ: எங்கே வேலை செய்யும்படி ஆனீர்கள்?\nஆ: கால்நடைப் பண்ணையில் வேலை செய்யும்படி ஆனேன். ஆனால் நான் கால்நடைப் பண்ணையில் ஒருமுறையும் வேலை செய்ததில்லை.\nஅ: கடினமாக முயன்றால் விரைவில் நன்றாகச் செய்வீர்கள்.")],
            activities=[activity("livestock-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("축사, 축사에서 한 번도 해 본 적이 없다, 열심히 노력하다", learnerEnglish="livestock farm, never have worked at a livestock farm, try hard", learnerTamil="கால்நடைப் பண்ணை, கால்நடைப் பண்ணையில் ஒருமுறையும் செய்ததில்லை, கடினமாக முயலுதல்"),
                    text("플라스틱 공장, 작업장에서 필요한 한국어를 잘 모르다, 부지런히 배우다", learnerEnglish="plastic factory, not know the Korean needed at the workplace well, learn diligently", learnerTamil="பிளாஸ்டிக் தொழிற்சாலை, பணியிடத்தில் தேவையான கொரிய மொழி நன்றாகத் தெரியாது, சுறுசுறுப்பாகக் கற்றல்"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-close-call", "useful-expression", text("큰일 날 뻔했네요.", "That was a close call.", learnerTamil="பெரிய விபத்தாகியிருக்கும்."), 7, 282,
            source_note="Printed audio track 311; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/close-call.webp", "Printed page 282 useful expression 큰일 날 뻔했네요., meaning ‘That was a close call.’, with a short exchange about falling down on a bus."),
            audio=unavailable_audio(311),
            examples=[
                text("가: 출근할 때 버스 안에서 넘어졌어요.", "I fell down on the bus on my way to work.", learnerTamil="அ: வேலைக்குப் போகும்போது பேருந்தில் விழுந்துவிட்டேன்."),
                text("나: 큰일 날 뻔했네요. 괜찮아요?", "That was a close call. Are you okay?", learnerTamil="ஆ: பெரிய விபத்தாகியிருக்கும். நலமாக இருக்கிறீர்களா?"),
            ]),
    ]))


pages.append(page(8, 283,
    text("문화와 정보 · 고용허가제", "CULTURE & INFORMATION · Employment Permit System (EPS)", learnerTamil="கலாச்சாரமும் தகவலும் · EPS"),
    [
        block("employment-permit-system-culture", "culture", text("고용허가제", "Employment Permit System (EPS)", learnerTamil="EPS (வேலை அனுமதி முறை)"), 8, 283,
            source_note="The culture page explains the EPS in three Korean paragraphs with printed English translations, printed in two columns.",
            illustration=illustration("culture/employment-permit-system-explained.webp", "Printed page 283 culture page explaining the Employment Permit System, its visa periods, labor contract and insurance, and workplace changes, in Korean with printed English."),
            paragraphs=[
                text("고용허가제란 인력을 구하지 못한 한국 기업이 일정한 요건을 갖춘 외국인 근로자를 합법적으로 고용할 수 있도록 허가해 주는 제도를 말합니다. 2004년 8월부터 시행하고 있으며 한국의 고용노동부와 한국산업인력공단이 담당하고 있습니다.", "The Employment Permit System refers to a system that allows Korean companies that are unable to find domestic labor to legally hire foreign workers who meet certain requirements. It has been in effect since August 2004 and is managed by the Ministry of Employment and Labor and the Human Resources Development Service of Korea.", learnerTamil="உள்நாட்டுத் தொழிலாளர்களைக் கண்டறிய முடியாத கொரிய நிறுவனங்கள், நிபந்தனைகளைப் பூர்த்தி செய்யும் வெளிநாட்டுத் தொழிலாளர்களைச் சட்டரீதியாக நியமிக்க EPS அனுமதிக்கிறது என்று பொருள். 2004 ஆகஸ்ட் முதல் அமலில் உள்ளது, கொரிய வேலைவாய்ப்பு மற்றும் தொழிலாளர் அமைச்சகம் மற்றும் கொரிய மனிதவள மேம்பாட்டுச் சேவை நிர்வகிக்கின்றன."),
                text("외국인 근로자는 최초 입국 후 3년간 일을 할 수 있는데, 취업 기간이 끝난 후에 고용주가 재고용을 원하면 1년 10개월 동안 더 일할 수 있습니다. 그 후에도 재입국 특례 고용 허가를 받게 되면 다시 4년 10개월까지 더 일할 수 있어 최장 9년 8개월 동안 한국에서 일하는 것이 가능합니다.", "Foreign workers can initially work for a period of three years. If the employer wishes to rehire them after the end of that employment period, they can do so for an additional 1 year and 10 months. After that, if they receive a special re-entry employment permit they can work for an additional 4 years and 10 months, allowing them to work in Korea for up to 9 years and 8 months.", learnerTamil="வெளிநாட்டுத் தொழிலாளர் முதலில் 3 ஆண்டுகள் வேலை செய்யலாம். வேலைக் காலம் முடிந்த பிறகு முதலாளி மீண்டும் நியமிக்க விரும்பினால், மேலும் 1 ஆண்டு 10 மாதங்கள் வேலை செய்யலாம். அதன் பிறகும் சிறப்பு மீண்டும் நுழைவு அனுமதி பெற்றால் மேலும் 4 ஆண்டு 10 மாதங்கள் வரை வேலை செய்யலாம்; மொத்தம் அதிகபட்சம் 9 ஆண்டு 8 மாதங்கள் கொரியாவில் வேலை செய்யலாம்."),
                text("외국인 근로자는 ‘표준근로계약서’에 따라 근로계약을 체결하며, 각종 보험에 가입하는 것이 의무화되어 있어 임금 체불이나 상해 등의 피해로부터 보호받을 수 있습니다. 또한 근로기준법 등 한국의 국내법에서 정한 기본적인 권리를 한국인과 동등하게 보장받습니다.", "Foreign workers sign an employment contract in accordance with the Standard Labor Contract and are required to join various insurance programs which protect them from issues such as delay in wage payments or injuries. Additionally, they are guaranteed the same basic rights as Korean workers stipulated in domestic laws like the Labor Standards Act.", learnerTamil="வெளிநாட்டுத் தொழிலாளர் நிலையான தொழிலாளர் ஒப்பந்தத்தின்படி ஒப்பந்தம் செய்து, பல்வேறு காப்பீட்டுத் திட்டங்களில் சேர வேண்டும்; இதனால் ஊதியம் தாமதம், காயங்கள் போன்றவற்றிலிருந்து பாதுகாக்கப்படலாம். மேலும், தொழிலாளர் தரநிலைச் சட்டம் போன்ற உள்நாட்டுச் சட்டங்கள் வகுக்கும் அடிப்படை உரிமைகளை கொரியத் தொழிலாளர்களுக்குச் சமமாகப் பெறுகிறார்கள்."),
                text("취업 기간 중 정당한 사유로 근로계약을 해지당하였거나 사업장의 휴업, 폐업 등 정상적인 근로관계를 지속하기 곤란한 경우에는 사업장 변경도 가능합니다. 다만, 같은 업종과 같은 지역 내에서만 변경할 수 있습니다. 최초 3년간은 3회, 재고용 기간 중에는 2회의 사업장 변경이 가능하나 반드시 근로계약 종료 후 1개월 이내에 관할 고용복지플러스센터에 사업장 변경 신청을 해야 합니다. 그리고 사업장 변경 신청을 하고 3개월 이내에 법무부 출입국·외국인 사무소로부터 「출입국관리법에 따른 근무처 변경 허가」를 받아야 한다는 점도 잊어서는 안 됩니다.", "If the labor contract is terminated for valid reasons during the employment period, or if it becomes difficult to maintain a normal working relationship due to closure or suspension of the workplace, foreign workers are able to change their workplace. However, the change is restricted to the same industry and region. Workers can change workplaces up to three times during the initial three-year period and twice during the reemployment period. The application for workplace change must be submitted to the local Employment Welfare Plus Center within one month of the contract termination. Additionally, it is important to note that workers must receive permission for a change in workplace from the Ministry of Justice's Immigration Office within three months of application in accordance with the Immigration Act.", learnerTamil="வேலைக் காலத்தில் சரியான காரணங்களுக்காக ஒப்பந்தம் முடிவடைந்தாலோ, நிறுவனம் மூடப்படுதல்/இடைநிறுத்தப்படுதல் போன்ற காரணங்களால் இயல்பான வேலை உறவைத் தொடர்வது கடினமானாலோ பணியிட மாற்றம் சாத்தியமாகும். எனினும், அதே தொழில் வகை மற்றும் அதே பகுதிக்குள் மட்டுமே மாறலாம். முதல் 3 ஆண்டுகளில் 3 முறை, மறுநியமனக் காலத்தில் 2 முறை மாறலாம்; ஒப்பந்தம் முடிந்து 1 மாதத்திற்குள் உள்ளூர் வேலைவாய்ப்பு நல மையத்தில் விண்ணப்பிக்க வேண்டும். மேலும், விண்ணப்பித்து 3 மாதத்திற்குள் நீதி அமைச்சகத்தின் குடிவரவு அலுவலகத்திடமிருந்து குடிவரவுச் சட்டத்தின்படி பணியிட மாற்ற அனுமதி பெற வேண்டும் என்பதையும் மறக்கக்கூடாது."),
            ]),
        block("eps-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 283,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 283 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["eps-industries", "eps-procedures", "situation-changes"],
            paragraphs=[
                text("고용허가제의 업종에 대해 말할 수 있다.", "I can talk about the industries under the employment permit system.", learnerTamil="EPS தொழில் வகைகள் பற்றி என்னால் சொல்ல முடியும்."),
                text("고용허가제 취업 절차에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the employment permit system job procedures.", learnerTamil="EPS வேலை நடைமுறைகள் பற்றிக் கேட்டுப் பதிலளிக்க என்னால் முடியும்."),
                text("상황이나 상태의 변화에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about changes in situations or conditions.", learnerTamil="நிலைமை அல்லது நிலையின் மாற்றங்கள் பற்றிக் கேட்டுப் பதிலளிக்க என்னால் முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence whose underlined part is correct.", "பின்வருவனவற்றில் அடிக்கோடிட்ட பகுதி சரியான வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable item for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the text and choose the statement that matches it.", "பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What is the following an explanation of?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        options=[
            option("reading-question-1-option-1", "① 작업장이 더럽은 줄 몰랐어요.", "① I didn't know the workplace was dirty.", "① பணியிடம் அழுக்காக இருக்கும் என்று தெரியாது."),
            option("reading-question-1-option-2", "② 지금 밖에 비가 오는 줄 몰랐어요.", "② I didn't know it was raining outside now.", "② இப்போது வெளியே மழை பெய்கிறது என்று தெரியாது."),
            option("reading-question-1-option-3", "③ 벌써 퇴근 시간이 되는 줄 몰랐어요.", "③ I didn't know it was already time to leave work.", "③ ஏற்கனவே வேலை முடியும் நேரம் என்று தெரியாது."),
            option("reading-question-1-option-4", "④ 왕민 씨가 키가 작은 줄 몰랐어요.", "④ I didn't know Wangmin is short.", "④ வாங்மின் அவர்கள் குள்ளமாக இருப்பார் என்று தெரியாது."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        stimulus=[text(f"저는 배를 만드는 회사에서 일해 본 적이 있어요. 그래서 {BLANK}을 신청했어요.", learnerEnglish=f"I have worked at a company that makes ships. So I applied for {BLANK}.", learnerTamil=f"நான் கப்பல் தயாரிக்கும் நிறுவனத்தில் வேலை செய்த அனுபவம் உள்ளது. ஆகவே, {BLANK}-க்கு விண்ணப்பித்தேன்.")],
        options=[
            option("reading-question-2-option-1", "① 제조업", "① manufacturing", "① உற்பத்தித் தொழில்"),
            option("reading-question-2-option-2", "② 조선업", "② shipbuilding", "② கப்பல் கட்டும் தொழில்"),
            option("reading-question-2-option-3", "③ 건설업", "③ construction", "③ கட்டுமானத் தொழில்"),
            option("reading-question-2-option-4", "④ 축산업", "④ livestock", "④ கால்நடை வளர்ப்பு"),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text("한국어능력시험(EPS-TOPIK)\n• 시험 국가: 중국\n• 접수 기간: 2024년 9월 13일 ~ 2024년 9월 15일\n• 시험 공고일: 2024년 9월 23일\n• 시험일: 2024년 9월 26일", learnerEnglish="Employment Permit System - Test of Proficiency in Korean (EPS-TOPIK)\n• Test country: China\n• Application period: September 13, 2024 ~ September 15, 2024\n• Announcement date: September 23, 2024\n• Test date: September 26, 2024", learnerTamil="EPS-TOPIK\n• தேர்வு நாடு: சீனா\n• விண்ணப்பக் காலம்: 2024 செப்டம்பர் 13 ~ செப்டம்பர் 15\n• அறிவிப்பு நாள்: 2024 செப்டம்பர் 23\n• தேர்வு நாள்: 2024 செப்டம்பர் 26")],
        options=[
            option("reading-question-3-option-1", "① 이 시험은 9월 23일에 칩니다.", "① This test is taken on September 23.", "① இந்தத் தேர்வு செப்டம்பர் 23-இல் எழுதப்படுகிறது."),
            option("reading-question-3-option-2", "② 이 시험은 한국에서 실시됩니다.", "② This test is held in Korea.", "② இந்தத் தேர்வு கொரியாவில் நடைபெறுகிறது."),
            option("reading-question-3-option-3", "③ 이 시험은 사흘 동안 접수가 가능합니다.", "③ Applications for this test are possible for three days.", "③ இந்தத் தேர்வுக்கு மூன்று நாட்கள் விண்ணப்பிக்கலாம்."),
            option("reading-question-3-option-4", "④ 이 시험의 결과는 9월 26일에 알 수 있습니다.", "④ The result of this test can be known on September 26.", "④ இந்தத் தேர்வின் முடிவு செப்டம்பர் 26-இல் தெரியும்."),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("고용허가제의 업종 중 하나로 곡식이나 채소, 과일을 재배하는 업종입니다.", learnerEnglish="It is an industry under the Employment Permit System that cultivates grains, vegetables, and fruits.", learnerTamil="EPS தொழில் வகைகளில் ஒன்று; தானியங்கள், காய்கறிகள், பழங்களைப் பயிரிடும் தொழில்.")],
        options=[
            option("reading-question-4-option-1", "① 임업", "① forestry", "① மரம் வளர்ப்புத் தொழில்"),
            option("reading-question-4-option-2", "② 농업", "② agriculture", "② விவசாயம்"),
            option("reading-question-4-option-3", "③ 광업", "③ mining", "③ சுரங்கத் தொழில்"),
            option("reading-question-4-option-4", "④ 어업", "④ fishery", "④ மீன்பிடித் தொழில்"),
        ]),
    question("reading-question-5", READING_HEADINGS[2],
        stimulus=[text("고용허가제는 고용노동부가 한국 내의 인력 부족 문제를 해결하고 외국인 노동자를 합법적으로 고용하기 위해 마련한 제도입니다. 자국에서 선발 시험을 통과한 지원자들은 사업주와 계약 후 한국 비자를 받을 수 있습니다. 한국에 온 후에는 한국인 노동자들과 동등하게 노동법이 정한 기본적인 권리를 보장 받으며 일할 수 있습니다.", learnerEnglish="The Employment Permit System is a system established by the Ministry of Employment and Labor to solve the labor shortage in Korea and legally hire foreign workers. Applicants who pass the selection test in their own country can receive a Korean visa after signing a contract with an employer. After coming to Korea, they can work with the same basic rights guaranteed by labor law as Korean workers.", learnerTamil="EPS என்பது கொரியாவின் தொழிலாளர் பற்றாக்குறையைத் தீர்க்கவும், வெளிநாட்டுத் தொழிலாளர்களைச் சட்டரீதியாக நியமிக்கவும் வேலைவாய்ப்பு அமைச்சகம் ஏற்படுத்திய முறையாகும். சொந்த நாட்டில் தேர்வுத் தேர்வில் தேறியவர்கள் முதலாளியுடன் ஒப்பந்தம் செய்த பிறகு கொரிய விசா பெறலாம். கொரியாவுக்கு வந்த பிறகு, கொரியத் தொழிலாளர்களுக்குச் சமமாகத் தொழிலாளர் சட்டம் வகுக்கும் அடிப்படை உரிமைகள் உறுதி செய்யப்பட்ட நிலையில் வேலை செய்யலாம்.")],
        options=[
            option("reading-question-5-option-1", "① 지원자들은 한국에 입국한 후 사업주와 고용 계약을 합니다.", "① Applicants sign an employment contract with the employer after entering Korea.", "① விண்ணப்பதாரர்கள் கொரியாவுக்கு வந்த பிறகு முதலாளியுடன் வேலை ஒப்பந்தம் செய்கிறார்கள்."),
            option("reading-question-5-option-2", "② 고용허가제는 한국에 살고 있는 외국인을 위한 취업 제도입니다.", "② The Employment Permit System is an employment system for foreigners living in Korea.", "② EPS என்பது கொரியாவில் வாழும் வெளிநாட்டவர்களுக்கான வேலை முறையாகும்."),
            option("reading-question-5-option-3", "③ 지원자들은 시험에 통과해야 한국에서 일할 기회를 얻을 수 있습니다.", "③ Applicants must pass the test to get a chance to work in Korea.", "③ கொரியாவில் வேலை செய்ய, விண்ணப்பதாரர்கள் தேர்வில் தேற வேண்டும்."),
            option("reading-question-5-option-4", "④ 고용허가제로 한국에 온 외국인은 한국인들과 다른 노동법의 보호를 받습니다.", "④ Foreigners who came to Korea through the Employment Permit System receive protection under different labor laws from Koreans.", "④ EPS மூலம் கொரியாவுக்கு வந்த வெளிநாட்டவர்கள் கொரியர்களிலிருந்து வேறுபட்ட தொழிலாளர் சட்டப் பாதுகாப்பைப் பெறுகிறார்கள்."),
        ]),
]
pages.append(page(9, 284,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 284,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 284 EPS-TOPIK reading section with five questions, including a test notice for China, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. In question 1 the underlined parts differ by option, as visible in the source scan. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("[1~2] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen to [1–2] and choose the answer that fits the question.", "[1~2] கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றில் கேட்டதுடன் பொருந்துவது எது?"),
    heading("남자가 이어서 할 행동은 무엇입니까?", "What will the man do next?", "ஆண் தொடர்ந்து என்ன செய்வார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 어제 비자를 받았어요.", "① Yes, I received the visa yesterday.", "① ஆம், நேற்று விசா கிடைத்தது."),
            option("listening-question-1-option-2", "② 네, 비자를 신청할 거예요.", "② Yes, I will apply for the visa.", "② ஆம், விசாவிற்கு விண்ணப்பிக்கப் போகிறேன்."),
            option("listening-question-1-option-3", "③ 아니요, 비자를 신청하세요.", "③ No, please apply for the visa.", "③ இல்லை, விசாவிற்கு விண்ணப்பியுங்கள்."),
            option("listening-question-1-option-4", "④ 아니요, 비자가 빨리 나왔어요.", "④ No, the visa came out quickly.", "④ இல்லை, விசா சீக்கிரம் வந்துவிட்டது."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 다음 주에 가게 되었어요.", "① I came to go next week.", "① அடுத்த வாரம் போகும்படி ஆனது."),
            option("listening-question-2-option-2", "② 한국에 가게 되었어요.", "② I came to go to Korea.", "② கொரியாவுக்குப் போகும்படி ஆனது."),
            option("listening-question-2-option-3", "③ 왕민 씨가 가게 되었어요.", "③ Wangmin came to go.", "③ வாங்மின் அவர்கள் போகும்படி ஆனது."),
            option("listening-question-2-option-4", "④ 고용허가제로 가게 되었어요.", "④ I came to go through the Employment Permit System.", "④ EPS மூலம் போகும்படி ஆனது."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 신청 기간", "① application period", "① விண்ணப்பக் காலம்"),
            option("listening-question-3-option-2", "② 신청 비용", "② application fee", "② விண்ணப்பக் கட்டணம்"),
            option("listening-question-3-option-3", "③ 신청 방법", "③ application method", "③ விண்ணப்ப முறை"),
            option("listening-question-3-option-4", "④ 신청 변경", "④ application change", "④ விண்ணப்ப மாற்றம்"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 여자는 남자에게 한국어를 가르쳐 줬습니다.", "① The woman taught the man Korean.", "① பெண் ஆணுக்குக் கொரிய மொழி கற்றுக் கொடுத்தார்."),
            option("listening-question-4-option-2", "② 여자는 남자와 함께 이번에 시험을 쳤습니다.", "② The woman took the test together with the man this time.", "② பெண் ஆணுடன் சேர்ந்து இம்முறை தேர்வு எழுதினார்."),
            option("listening-question-4-option-3", "③ 남자는 시험에 떨어져서 기분이 안 좋습니다.", "③ The man failed the test and is in a bad mood.", "③ ஆண் தேர்வில் தோல்வியடைந்ததால் மனநிலை சரியில்லை."),
            option("listening-question-4-option-4", "④ 남자는 한국어를 공부하러 한국에 가려고 합니다.", "④ The man is going to Korea to study Korean.", "④ ஆண் கொரிய மொழி படிக்க கொரியாவுக்குப் போகப் போகிறார்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 센터로 갑니다.", "① He goes to the center.", "① அவர் மையத்திற்குச் செல்கிறார்."),
            option("listening-question-5-option-2", "② 계약서에 서명을 합니다.", "② He signs the contract.", "② அவர் ஒப்பந்தத்தில் கையெழுத்திடுகிறார்."),
            option("listening-question-5-option-3", "③ 여자에게 전화를 겁니다.", "③ He calls the woman.", "③ அவர் பெண்ணுக்குத் தொலைபேசி செய்கிறார்."),
            option("listening-question-5-option-4", "④ 고용허가제를 신청합니다.", "④ He applies for the Employment Permit System.", "④ அவர் EPS-க்கு விண்ணப்பிக்கிறார்."),
        ]),
]

listening_script = [
    text("1. 남: 신청한 비자가 나왔어요?", learnerEnglish="1. Man: Did the visa you applied for come out?", learnerTamil="1. ஆண்: விண்ணப்பித்த விசா வந்துவிட்டதா?"),
    text("2. 남: 언제 한국에 가요?", learnerEnglish="2. Man: When are you going to Korea?", learnerTamil="2. ஆண்: எப்போது கொரியாவுக்குப் போகிறீர்கள்?"),
    text("3. 여: 고용허가제를 신청하고 싶은데 어떻게 하면 돼요?\n남: 이 신청서를 작성해 주시면 됩니다.", learnerEnglish="3. Woman: I want to apply for the Employment Permit System. What should I do?\nMan: Just fill out this application form.", learnerTamil="3. பெண்: EPS-க்கு விண்ணப்பிக்க விரும்புகிறேன், எப்படிச் செய்ய வேண்டும்?\nஆண்: இந்த விண்ணப்பப் படிவத்தை நிரப்பினால் போதும்."),
    text("4. 남: 선생님, 저 이번에 고용허가제 시험에 합격했어요.\n여: 그래요? 연락이 없어서 시험에 떨어진 줄 알았어요. 정말 축하해요.\n남: 감사합니다. 선생님께서 한국어를 잘 가르쳐 주신 덕분입니다.", learnerEnglish="4. Man: Teacher, I passed the Employment Permit System test this time.\nWoman: Really? I didn't hear from you, so I thought you had failed the test. Congratulations.\nMan: Thank you. It's thanks to you teaching me Korean well, Teacher.", learnerTamil="4. ஆண்: ஆசிரியரே, இம்முறை EPS தேர்வில் தேறிவிட்டேன்.\nபெண்: அப்படியா? தொடர்பு இல்லாததால் தேர்வில் தோல்வியடைந்தார் என்று நினைத்தேன். உண்மையிலேயே வாழ்த்துக்கள்.\nஆண்: நன்றி. ஆசிரியர் கொரிய மொழியை நன்றாகக் கற்றுக் கொடுத்ததால்தான்."),
    text("5. 여: 안녕하세요? 이번에 고용허가제 시험에 합격한 칼로 씨 되십니까?\n남: 안녕하세요? 무슨 일이시죠?\n여: 칼로 씨와 고용 계약을 하고 싶다는 회사가 있어서 연락드립니다.\n남: 정말요? 지금 바로 센터로 가겠습니다.", learnerEnglish="5. Woman: Hello? Are you Carlo, who passed the Employment Permit System test this time?\nMan: Hello? What is this about?\nWoman: I'm calling because there is a company that wants to sign an employment contract with you, Carlo.\nMan: Really? I'll go to the center right away.", learnerTamil="5. பெண்: வணக்கம்? இம்முறை EPS தேர்வில் தேறிய கார்லோ அவர்களா?\nஆண்: வணக்கம்? என்ன விஷயம்?\nபெண்: கார்லோ அவர்களுடன் வேலை ஒப்பந்தம் செய்ய விரும்பும் நிறுவனம் உள்ளது, அதனால் தொடர்புகொள்கிறேன்.\nஆண்: உண்மையிலா? இப்போதೇ மையத்திற்குப் போகிறேன்."),
]
pages.append(page(10, 285,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 285,
            source_note="Printed audio track 312; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 285 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(312),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 285,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 285 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 57,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 276–285. The sidecar preserves the opener and objectives, the eleven industry pictures and the two related words on page 277 with their unanswered picture-conversation exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the seven employment procedures with their printed explanations and the four related words on page 280 with their unanswered matching exercise, the useful expression, the Employment Permit System culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 308–312 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-57.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-57-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-57.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-57-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
