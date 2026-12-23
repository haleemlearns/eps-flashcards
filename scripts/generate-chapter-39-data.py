"""Regenerate Chapter 39 learner data and its verified source-book sidecar.

Run generate-chapter-39-assets.py against the supplied 39.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-39/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-39"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"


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
            "src": "/images/chapter-39/" + rel,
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
        "image": f"/images/chapter-39/source-pages/page-{printed}.webp",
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


# Printed Korean terms and English glosses are transcribed from pp. 97 and 100.
# Tamil meanings, romanization, and example sentences are learner support.
vocabulary_source = [
    # Page 97: Workplace Tools, eight pictured tools.
    ("망치", "mangchi", "சுத்தியல்.", "hammer", "Workplace Tools", 97,
     "망치로 못을 박아요.", "Mangchiro moseul bagayo.", "சுத்தியலால் ஆணியை அடிக்கிறோம்.", "Hammer a nail with a hammer.", "easy"),
    ("전기 드릴", "jeongi deuril", "மின்சாரத் துளையிடும் கருவி.", "electric drill", "Workplace Tools", 97,
     "전기 드릴로 나무에 구멍을 뚫어요.", "Jeongi deurillo namue gumeongeul ttureoyo.", "மின்சாரத் துளையிடும் கருவியால் மரத்தில் துளையிடுகிறோம்.", "Drill a hole in the wood with an electric drill.", "easy"),
    ("쇠톱", "soetom", "உலோகக் கைஅறுவாள்.", "hacksaw", "Workplace Tools", 97,
     "쇠톱으로 파이프를 잘라요.", "Soetomeuro paipeureul jallayo.", "உலோகக் கைஅறுவாளால் குழாயை வெட்டுகிறோம்.", "Cut the pipe with a hacksaw.", "easy"),
    ("줄", "jul", "உலோகத்தைத் தேய்க்கும் கோப்பு.", "file", "Workplace Tools", 97,
     "줄로 금속 표면을 다듬어요.", "Jullo geumsok pyomyeoneul dadeumeoyo.", "கோப்பால் உலோகத்தின் மேற்பரப்பைச் செம்மைப்படுத்துகிறோம்.", "Smooth the metal surface with a file.", "easy"),
    ("정", "jeong", "உளி.", "chisel", "Workplace Tools", 97,
     "정으로 돌을 쪼아요.", "Jeongeuro doreul jjwayo.", "உளியால் கல்லைச் செதுக்குகிறோம்.", "Chisel the stone with a chisel.", "medium"),
    ("리머", "rimeo", "துளையைச் செம்மைப்படுத்தும் ரீமர்.", "reamer", "Workplace Tools", 97,
     "리머로 구멍을 다듬어요.", "Rimeoro gumeongeul dadeumeoyo.", "ரீமரால் துளையைச் செம்மைப்படுத்துகிறோம்.", "Smooth the hole with a reamer.", "medium"),
    ("금 긋기 바늘", "geum geutgi baneul", "உலோகத்தில் கோடு குறிக்கும் ஊசி.", "scriber", "Workplace Tools", 97,
     "금 긋기 바늘로 금을 그어요.", "Geum geutgi baneullo geumeul geueoyo.", "கோடு குறிக்கும் ஊசியால் உலோகத்தில் கோடு வரைகிறோம்.", "Draw a line with a scriber.", "medium"),
    ("바이스", "baiseu", "பொருளைப் பிடித்து நிலைநிறுத்தும் வைஸ்.", "vise", "Workplace Tools", 97,
     "바이스로 파이프를 고정해요.", "Baiseuro paipeureul gojeonghaeyo.", "வைஸால் குழாயை உறுதியாகப் பிடிக்கிறோம்.", "Secure the pipe in a vise.", "medium"),
    # Page 97: Tool Usage, eight pictured actions.
    ("못을 박다", "moseul bakda", "ஆணியை அடித்தல்.", "to hammer a nail", "Tool Usage", 97,
     "망치로 못을 박아요.", "Mangchiro moseul bagayo.", "சுத்தியலால் ஆணியை அடிக்கிறோம்.", "Hammer a nail with a hammer.", "easy"),
    ("구멍을 뚫다", "gumeongeul ttulda", "துளையிடுதல்.", "to drill a hole", "Tool Usage", 97,
     "전기 드릴로 구멍을 뚫어요.", "Jeongi deurillo gumeongeul ttureoyo.", "மின்சாரத் துளையிடும் கருவியால் துளையிடுகிறோம்.", "Drill a hole with an electric drill.", "easy"),
    ("파이프를 자르다", "paipeureul jareuda", "குழாயை வெட்டுதல்.", "to cut a pipe", "Tool Usage", 97,
     "쇠톱으로 파이프를 잘라요.", "Soetomeuro paipeureul jallayo.", "உலோகக் கைஅறுவாளால் குழாயை வெட்டுகிறோம்.", "Cut a pipe with a hacksaw.", "easy"),
    ("금속을 깎다", "geumsogeul kkakda", "உலோகத்தைத் தேய்த்துச் செம்மைப்படுத்துதல்.", "to shave metal", "Tool Usage", 97,
     "줄로 금속을 깎아요.", "Jullo geumsogeul kkakkayo.", "கோப்பால் உலோகத்தைத் தேய்த்துச் செம்மைப்படுத்துகிறோம்.", "Shave the metal with a file.", "medium"),
    ("돌을 쪼다", "doreul jjoda", "கல்லைச் செதுக்குதல்.", "to chisel stone", "Tool Usage", 97,
     "정으로 돌을 쪼아요.", "Jeongeuro doreul jjwayo.", "உளியால் கல்லைச் செதுக்குகிறோம்.", "Chisel stone with a chisel.", "medium"),
    ("구멍을 다듬다", "gumeongeul dadeumda", "துளையைச் செம்மைப்படுத்துதல்.", "to smooth a hole", "Tool Usage", 97,
     "리머로 구멍을 다듬어요.", "Rimeoro gumeongeul dadeumeoyo.", "ரீமரால் துளையைச் செம்மைப்படுத்துகிறோம்.", "Smooth a hole with a reamer.", "medium"),
    ("금을 긋다", "geumeul geutda", "கோடு வரையுதல்.", "to draw a line", "Tool Usage", 97,
     "금 긋기 바늘로 금을 그어요.", "Geum geutgi baneullo geumeul geueoyo.", "கோடு குறிக்கும் ஊசியால் கோடு வரைகிறோம்.", "Draw a line with a scriber.", "easy"),
    ("물체를 고정하다", "mulchereul gojeonghada", "பொருளை உறுதியாகப் பிடித்தல்.", "to fix/fasten an object", "Tool Usage", 97,
     "작업하기 전에 물체를 바이스로 고정해요.", "Jageophagi jeone mulchereul baiseuro gojeonghaeyo.", "வேலைக்கு முன் பொருளை வைஸால் உறுதியாகப் பிடிக்கிறோம்.", "Fix the object in a vise before working.", "medium"),
    # Page 100: Cutting, eight pictured terms.
    ("절단하다", "jeoldanhada", "வெட்டுதல்; துண்டித்தல்.", "to cut", "Cutting", 100,
     "판금 가위로 얇은 철판을 절단해요.", "Pangeum gawiro yalbeun cheolpaneul jeoldanhaeyo.", "உலோகத் தகடு வெட்டும் கத்தரியால் மெல்லிய தகட்டை வெட்டுகிறோம்.", "Cut a thin metal plate with sheet metal shears.", "easy"),
    ("판금 가위", "pangeum gawi", "உலோகத் தகடு வெட்டும் கத்தரி.", "sheet metal shears", "Cutting", 100,
     "판금 가위로 얇은 철판을 잘라요.", "Pangeum gawiro yalbeun cheolpaneul jallayo.", "உலோகத் தகடு வெட்டும் கத்தரியால் மெல்லிய தகட்டை வெட்டுகிறோம்.", "Cut a thin metal plate with sheet metal shears.", "medium"),
    ("절단기", "jeoldangi", "வெட்டுக் கருவி.", "cutter", "Cutting", 100,
     "절단기로 금속을 잘라요.", "Jeoldangiro geumsogeul jallayo.", "வெட்டுக் கருவியால் உலோகத்தை வெட்டுகிறோம்.", "Cut the metal with a cutter.", "medium"),
    ("전기 절단기", "jeongi jeoldangi", "மின்சார வெட்டுக் கருவி.", "chop saw", "Cutting", 100,
     "두꺼운 철판은 전기 절단기로 잘라요.", "Dukkeoun cheolpaneun jeongi jeoldangiro jallayo.", "தடிமனான உலோகத் தகட்டை மின்சார வெட்டுக் கருவியால் வெட்டுகிறோம்.", "Cut thick metal with a chop saw.", "medium"),
    ("굵다", "gukda", "விட்டத்தில் தடிமனாக இருத்தல்.", "to be thick (in diameter)", "Cutting", 100,
     "이 파이프는 굵어요.", "I paipeuneun gulgeoyo.", "இந்தக் குழாய் விட்டத்தில் தடிமனாக உள்ளது.", "This pipe is thick in diameter.", "easy"),
    ("가늘다", "ganeulda", "விட்டத்தில் மெல்லியதாக இருத்தல்.", "to be thin (in diameter)", "Cutting", 100,
     "이 철사는 가늘어요.", "I cheolsaneun ganeureoyo.", "இந்தக் கம்பி விட்டத்தில் மெல்லியதாக உள்ளது.", "This wire is thin in diameter.", "easy"),
    ("두껍다", "dukkeopda", "தடிமனாக இருத்தல்.", "to be thick", "Cutting", 100,
     "두꺼운 철판은 자르기 어려워요.", "Dukkeoun cheolpaneun jareugi eoryeowoyo.", "தடிமனான உலோகத் தகட்டை வெட்டுவது கடினம்.", "Thick metal plates are difficult to cut.", "easy"),
    ("얇다", "yalda", "மெல்லியதாக இருத்தல்.", "to be thin", "Cutting", 100,
     "이 금속판은 얇아요.", "I geumsokpaneun yalbayo.", "இந்த உலோகத் தகடு மெல்லியதாக உள்ளது.", "This metal plate is thin.", "easy"),
    # Page 100: Welding, seven pictured terms.
    ("용접하다", "yongjeophada", "வெல்டிங் செய்தல்; பற்றவைப்புச் செய்தல்.", "to weld", "Welding", 100,
     "작업자는 철판을 용접해요.", "Jageopjaneun cheolpaneul yongjeophaeyo.", "தொழிலாளர் உலோகத் தகட்டை வெல்டிங் செய்கிறார்.", "The worker welds the metal plate.", "medium"),
    ("토치", "tochi", "வெல்டிங் டார்ச்.", "torch", "Welding", 100,
     "토치로 금속을 가열해요.", "Tochiro geumsogeul gayeolhaeyo.", "டார்ச்சால் உலோகத்தைச் சூடாக்குகிறோம்.", "Heat the metal with a torch.", "medium"),
    ("용접봉", "yongjeopbong", "வெல்டிங் கம்பி.", "welding rod", "Welding", 100,
     "용접봉을 준비해 주세요.", "Yongjeopbongeul junbihae juseyo.", "வெல்டிங் கம்பியைத் தயாராக வையுங்கள்.", "Please prepare the welding rod.", "medium"),
    ("가스 용접기", "gaseu yongjeopgi", "வாயு வெல்டிங் கருவி.", "gas welder", "Welding", 100,
     "얇은 철판은 가스 용접기로 작업해요.", "Yalbeun cheolpaneun gaseu yongjeopgiro jageophaeyo.", "மெல்லிய உலோகத் தகட்டில் வாயு வெல்டிங் கருவியால் வேலை செய்கிறோம்.", "Use a gas welder for thin metal plates.", "medium"),
    ("전기 용접기", "jeongi yongjeopgi", "மின்சார வெல்டிங் கருவி.", "electric welder", "Welding", 100,
     "전기 용접기로 철판을 용접해요.", "Jeongi yongjeopgiro cheolpaneul yongjeophaeyo.", "மின்சார வெல்டிங் கருவியால் உலோகத் தகட்டை வெல்டிங் செய்கிறோம்.", "Weld the metal plate with an electric welder.", "medium"),
    ("불꽃을 조절하다", "bulkkocheul jojeolhada", "சுடரைக் கட்டுப்படுத்துதல்.", "to adjust the flame", "Welding", 100,
     "용접하기 전에 불꽃을 조절해요.", "Yongjeophagi jeone bulkkocheul jojeolhaeyo.", "வெல்டிங் செய்வதற்கு முன் சுடரைக் கட்டுப்படுத்துகிறோம்.", "Adjust the flame before welding.", "medium"),
    ("불꽃이 튀다", "bulkkoti twida", "தீப்பொறிகள் பறத்தல்.", "to have sparks fly", "Welding", 100,
     "용접할 때 불꽃이 튈 수 있어요.", "Yongjeophal ttae bulkkoti twil su isseoyo.", "வெல்டிங் செய்யும்போது தீப்பொறிகள் பறக்கலாம்.", "Sparks may fly during welding.", "medium"),
    # Page 100: eight printed terms in the blue related-word strip.
    ("두께", "dukke", "தடிமன்.", "thickness", "Cutting and Welding Related Words", 100,
     "철판의 두께를 재요.", "Cheolpanui dukke-reul jaeyo.", "உலோகத் தகட்டின் தடிமனை அளக்கிறோம்.", "Measure the thickness of the metal plate.", "easy"),
    ("속도가 빠르다/느리다", "sokdoga ppareuda/neurida", "வேகம் அதிகமாக/குறைவாக இருத்தல்.", "to have fast/slow speed", "Cutting and Welding Related Words", 100,
     "기계의 속도가 너무 빨라요.", "Gigyeui sokdoga neomu ppallayo.", "இயந்திரத்தின் வேகம் மிகவும் அதிகமாக உள்ளது.", "The machine speed is too fast.", "medium"),
    ("소화기", "sohwagi", "தீயணைப்பான்.", "fire extinguisher", "Cutting and Welding Related Words", 100,
     "작업장에 소화기를 비치해요.", "Jageopjange sohwagireul bichihayo.", "வேலைப்பகுதியில் தீயணைப்பானை வைத்திருக்கிறோம்.", "Keep a fire extinguisher in the work area.", "easy"),
    ("불꽃이 세다/약하다", "bulkkoti seda/yakhada", "சுடர் வலுவாக/பலவீனமாக இருத்தல்.", "to have a strong/weak flame", "Cutting and Welding Related Words", 100,
     "용접할 때 불꽃이 너무 세지 않은지 확인해요.", "Yongjeophal ttae bulkkoti neomu seji aneunji hwaginhaeyo.", "வெல்டிங் செய்யும்போது சுடர் மிக வலுவாக இல்லையா எனச் சரிபார்க்கிறோம்.", "Check whether the flame is too strong when welding.", "medium"),
    ("준비하다", "junbihada", "தயாரித்தல்.", "to prepare", "Cutting and Welding Related Words", 100,
     "작업 전에 공구를 준비해요.", "Jageop jeone gonggureul junbihaeyo.", "வேலைக்கு முன் கருவிகளைத் தயாரிக்கிறோம்.", "Prepare the tools before working.", "easy"),
    ("조절기", "jojeolgi", "அழுத்தக் கட்டுப்படுத்தி; ரெகுலேட்டர்.", "regulator", "Cutting and Welding Related Words", 100,
     "가스 용접기의 조절기를 확인해요.", "Gaseu yongjeopgiui jojeolgireul hwaginhaeyo.", "வாயு வெல்டிங் கருவியின் ரெகுலேட்டரைச் சரிபார்க்கிறோம்.", "Check the gas welder's regulator.", "medium"),
    ("밀리미터", "millimiteo", "மில்லிமீட்டர்.", "millimeter (mm)", "Cutting and Welding Related Words", 100,
     "철판 두께는 5밀리미터예요.", "Cheolpan dukke-neun o millimiteo-yeyo.", "உலோகத் தகட்டின் தடிமன் 5 மில்லிமீட்டர்.", "The metal plate is 5 millimeters thick.", "easy"),
    ("가스가 새다", "gaseuga saeda", "வாயு கசிதல்.", "to leak gas", "Cutting and Welding Related Words", 100,
     "작업하기 전에 가스가 새는지 확인하세요.", "Jageophagi jeone gaseuga saeneunji hwaginhaseyo.", "வேலை தொடங்குவதற்கு முன் வாயு கசிகிறதா எனச் சரிபாருங்கள்.", "Check for gas leaks before working.", "medium"),
]

category_tags = {
    "Workplace Tools": "workplace-tools",
    "Tool Usage": "tool-usage",
    "Cutting": "cutting",
    "Welding": "welding",
    "Cutting and Welding Related Words": "cutting-welding-related",
}
vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    item_id = f"ch39-v{index:03d}"
    image_path = ASSETS / "vocabulary" / "items" / f"{item_id}.webp"
    if not image_path.is_file():
        raise FileNotFoundError(f"Missing source vocabulary crop: {image_path}")
    vocabulary.append({
        "id": item_id,
        "chapter": 39,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-39/vocabulary/items/{item_id}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-39", category_tags[category]],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 39,
    "slug": "chapter-39",
    "title": "금속 가공",
    "englishTitle": "Metal Processing",
    "description": "Name workplace tools and describe how they are used, discuss cutting and welding, report instructions with -(으)라고 하다, and talk about actions done before another action with -기 전에.",
    "heroImage": "/images/chapter-39/hero-metal-processing.webp",
    "categoryDescriptions": {
        "Workplace Tools": "Eight illustrated workplace tools printed on page 97.",
        "Tool Usage": "Eight illustrated tool-use phrases printed on page 97.",
        "Cutting": "Eight illustrated cutting terms printed on page 100.",
        "Welding": "Seven illustrated welding terms printed on page 100.",
        "Cutting and Welding Related Words": "Eight related terms printed in the page 100 blue word strip.",
    },
    "practicePattern": {
        "korean": "반장님이 용접 작업을 하라고 했어요.",
        "romanization": "Banjangnimi yongjeop jageobeul harago haesseoyo.",
        "tamilMeaning": "மேற்பார்வையாளர் வெல்டிங் வேலை செய்யச் சொன்னார்.",
        "englishMeaning": "The foreman told me to do welding work.",
        "note": "Printed in the chapter-opening speech bubble. Romanization, Tamil, and English are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "reported-command-(eu)rago-hada",
            "koreanPattern": "-(으)라고 하다",
            "tamilTitle": "பிறர் கூறிய கட்டளையைத் தெரிவிக்கும் -(으)라고 하다",
            "beginnerSummaryTamil": "ஒருவர் கொடுத்த கட்டளை அல்லது அறிவுறுத்தலை வேறொருவரிடம் தெரிவிக்க, வினைச்சொல்லுடன் -(으)라고 하다 சேர்க்கப்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "மெய்யெழுத்தில் முடியும் வினை வேர்கள்",
                    "formula": "받침 O → -으라고 하다 · 먹다 → 먹으라고 하다",
                    "explanationTamil": "வினை வேர் மெய்யெழுத்தில் முடிந்தால் -으라고 하다 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "உயிரெழுத்து அல்லது ㄹ-இல் முடியும் வினை வேர்கள்",
                    "formula": "받침 X, ㄹ → -라고 하다 · 배우다 → 배우라고 하다 · 만들다 → 만들라고 하다",
                    "explanationTamil": "வினை வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -라고 하다 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "செய்ய வேண்டாம் என்ற அறிவுறுத்தல்",
                    "formula": "-지 말라고 하다",
                    "explanationTamil": "செயலைத் தவிர்க்கும்படி கூறிய அறிவுறுத்தலைத் தெரிவிக்க -지 말라고 하다 பயன்படுத்தப்படுகிறது.",
                },
            ],
            "examples": [
                {
                    "korean": "닛차난 씨가 자재에 덮개를 덮으라고 했어요.",
                    "romanization": "Nitchanan ssiga jajae-e deopgaereul deopeurago haesseoyo.",
                    "tamilMeaning": "நாட்சனன், பொருட்களின் மீது மூடியைப் போடச் சொன்னார்.",
                    "source": "textbook",
                    "sourcePage": 98,
                },
                {
                    "korean": "마두 씨가 작업장을 청소하라고 했어요.",
                    "romanization": "Madu ssiga jageopjangeul cheongsoharago haesseoyo.",
                    "tamilMeaning": "மா டு வேலைப்பகுதியைச் சுத்தம் செய்யச் சொன்னார்.",
                    "source": "textbook",
                    "sourcePage": 98,
                },
                {
                    "korean": "반장님이 내일까지 제품을 다 만들라고 했어요.",
                    "romanization": "Banjangnimi naeilkkaji jepumeul da mandeulrago haesseoyo.",
                    "tamilMeaning": "மேற்பார்வையாளர் நாளைக்குள் எல்லாப் பொருட்களையும் தயாரிக்கச் சொன்னார்.",
                    "source": "textbook",
                    "sourcePage": 98,
                },
                {
                    "korean": "아궁 씨가 출근 시간에 늦지 말라고 했어요.",
                    "romanization": "Agung ssiga chulgeun sigane neutji mallago haesseoyo.",
                    "tamilMeaning": "அகுங் வேலைக்கு வரும் நேரத்தில் தாமதிக்க வேண்டாம் என்று சொன்னார்.",
                    "source": "textbook",
                    "sourcePage": 98,
                },
            ],
            "tipTamil": "பிறர் கொடுத்த உத்தரவைத் தெரிவிக்க -(으)라고 하다 பயன்படுத்தப்படுகிறது; தவிர்க்கச் சொல்லும் கட்டளைக்கு -지 말라고 하다 பயன்படும்.",
            "sourcePages": [98],
        },
        {
            "id": "before-action-gi-jeone",
            "koreanPattern": "-기 전에",
            "tamilTitle": "ஒரு செயலுக்கு முன் என்பதைச் சொல்லும் -기 전에",
            "beginnerSummaryTamil": "ஒரு செயலைச் செய்வதற்கு முன் மற்றொரு செயலைச் செய்வதைச் சொல்ல வினைச்சொல்லுடன் -기 전에 சேர்க்கப்படுகிறது. பெயர்ச்சொல்லுக்குப் பின் 전에 வரும்.",
            "rules": [
                {
                    "titleTamil": "வினைச்சொல்லுடன் -기 전에",
                    "formula": "동사 어간 + -기 전에 · 시작하다 → 시작하기 전에",
                    "explanationTamil": "முன்னதாக நடைபெறும் செயலைக் குறிப்பிட வினைச்சொல்லுடன் -기 전에 சேர்க்கவும்.",
                },
                {
                    "titleTamil": "பெயர்ச்சொல்லுடன் 전에",
                    "formula": "명사 + 전에 · 퇴근 전에",
                    "explanationTamil": "பெயர்ச்சொல்லுக்குப் பிறகு 전에 சேர்த்து நேரத்திற்கு முன்பான நிலையைச் சொல்லலாம்.",
                },
            ],
            "examples": [
                {
                    "korean": "작업을 시작하기 전에 먼저 작업복을 입어요.",
                    "romanization": "Jageobeul sijakhagi jeone meonjeo jageopbogeul ibeoyo.",
                    "tamilMeaning": "வேலையைத் தொடங்குவதற்கு முன் முதலில் வேலை உடையை அணிகிறோம்.",
                    "source": "textbook",
                    "sourcePage": 101,
                },
                {
                    "korean": "상자에 담기 전에 제품을 크기별로 분류하세요.",
                    "romanization": "Sangjae damgi jeone jepumeul keugibyeollo bunryuhaseyo.",
                    "tamilMeaning": "பெட்டியில் அடைப்பதற்கு முன் பொருட்களை அளவின்படி வகைப்படுத்துங்கள்.",
                    "source": "textbook",
                    "sourcePage": 101,
                },
                {
                    "korean": "라벨을 붙이기 전에 상자를 밀봉합니다.",
                    "romanization": "Rabeleul buchigi jeone sangjareul milbonghamnida.",
                    "tamilMeaning": "லேபிளை ஒட்டுவதற்கு முன் பெட்டியை மூடி அடைக்கிறோம்.",
                    "source": "textbook",
                    "sourcePage": 101,
                },
                {
                    "korean": "퇴근 전에 작업장을 정리합니다.",
                    "romanization": "Toegeun jeone jageopjangeul jeongrihamnida.",
                    "tamilMeaning": "வேலையிலிருந்து செல்லும் முன் வேலைப்பகுதியை ஒழுங்குபடுத்துகிறோம்.",
                    "source": "textbook",
                    "sourcePage": 101,
                },
                {
                    "korean": "10분 전에 출근했어요.",
                    "romanization": "Sip bun jeone chulgeunhaesseoyo.",
                    "tamilMeaning": "பத்து நிமிடங்களுக்கு முன்பு வேலைக்கு வந்தேன்.",
                    "source": "textbook",
                    "sourcePage": 101,
                },
            ],
            "tipTamil": "பெயர்ச்சொல்லுடன் -기 சேர்க்காமல், பெயர்ச்சொல் + 전에 என்ற அமைப்பைப் பயன்படுத்துங்கள்.",
            "sourcePages": [101],
        },
    ],
    "source": {
        "file": "39.pdf (user-provided source)",
        "pages": "Printed pages 96–105",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 96–105. The chapter opener and objectives, page 97 tool vocabulary and matching exercise, both grammar lessons and their unanswered exercises, both conversations and speaking prompts, pronunciation rule and examples, page 100 cutting/welding vocabulary and picture exercise, useful expression, grinder-safety article, unmarked self-assessment, five reading questions, five listening questions, and five printed listening-script items are represented in the source-book sidecar.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(96, 106)),
        "limitations": [
            "Tracks 218, 219, 220, 221, and 222 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. All workbook blanks, matching tasks, reading and listening questions, and the three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
            "Tamil meanings and translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Workplace Tools",
        "Tool Usage",
        "Cutting",
        "Welding",
        "Cutting and Welding Related Words",
    ],
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 96,
    text("금속 가공", "Metal Processing", learnerTamil="உலோகச் செயலாக்கம்"),
    [
        block("chapter-opening", "chapter-intro", text("금속 가공", "Metal Processing", learnerTamil="உலோகச் செயலாக்கம்"), 1, 96,
            illustration=illustration("hero-metal-processing.webp", "Printed page 96 chapter opener showing workers welding metal and the unit speech bubbles."),
            paragraphs=[
                text("문법: -(으)라고 하다 · -기 전에", learnerEnglish="Grammar: -(으)라고 하다 · -기 전에", learnerTamil="இலக்கணம்: -(으)라고 하다 · -기 전에"),
                text("어휘: 작업용 공구 · 절단 및 용접", learnerEnglish="Vocabulary: Workplace Tools · Cutting and Welding", learnerTamil="சொற்கள்: வேலைக்கான கருவிகள் · வெட்டுதல் மற்றும் வெல்டிங்"),
                text("문화와 정보: 그라인더 사용 시 주의 사항", learnerEnglish="Culture & Information: Safety Precautions When Using a Grinder", learnerTamil="கலாச்சாரத் தகவல்: கிரைண்டரைப் பயன்படுத்தும்போது கவனிக்க வேண்டியவை"),
            ],
            examples=[
                text("오늘은 무슨 일을 해요?", learnerEnglish="What work are you doing today?", learnerTamil="இன்று என்ன வேலை செய்கிறீர்கள்?"),
                text("반장님이 용접 작업을 하라고 했어요.", learnerEnglish="The foreman told me to do welding work.", learnerTamil="மேற்பார்வையாளர் வெல்டிங் வேலை செய்யச் சொன்னார்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 96,
            paragraphs=[
                text("공구의 이름과 사용 방법을 말할 수 있다.", "Can talk about the names and usages of tools.", learnerTamil="கருவிகளின் பெயர்களையும் பயன்பாட்டு முறைகளையும் கூற முடியும்."),
                text("절단과 용접 작업에 대해 이야기할 수 있다.", "Can talk about cutting and welding work.", learnerTamil="வெட்டுதல் மற்றும் வெல்டிங் வேலையைப் பற்றிப் பேச முடியும்."),
            ]),
    ]))

pages.append(page(2, 97,
    text("어휘 1 · 작업용 공구", "Vocabulary 1 · Workplace Tools", learnerTamil="சொற்கள் 1 · வேலைக்கான கருவிகள்"),
    [
        block("workplace-tools-vocabulary", "vocabulary", text("공구 종류", "types of tools", learnerTamil="கருவிகளின் வகைகள்"), 2, 97,
            illustration=illustration("vocabulary/workplace-tools.webp", "Printed page 97 types-of-tools panel with eight illustrated tools."),
            vocabularyIds=[f"ch39-v{index:03d}" for index in range(1, 9)]),
        block("workplace-tool-usage-vocabulary", "vocabulary", text("공구 사용법", "tool usage", learnerTamil="கருவிப் பயன்பாடு"), 2, 97,
            illustration=illustration("vocabulary/workplace-tool-usage.webp", "Printed page 97 tool-usage panel with eight illustrated actions and printed English glosses."),
            vocabularyIds=[f"ch39-v{index:03d}" for index in range(9, 17)]),
        block("workplace-tools-matching-practice", "activity", text("관계있는 것을 연결하고 [보기]와 같이 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்."), 2, 97,
            illustration=illustration("practice/workplace-tools-matching.webp", "Printed page 97 tool-to-action matching exercise; one example is connected and four answers remain blank."),
            examples=[text("[보기] 금 긋기 바늘 → 금을 긋다\n금 긋기 바늘로 금을 그어요.", learnerEnglish="[Example] Scriber → draw a line\nDraw a line with a scriber.", learnerTamil="[எடுத்துக்காட்டு] கோடு குறிக்கும் ஊசி → கோடு வரையுதல்\nகோடு குறிக்கும் ஊசியால் கோடு வரையுங்கள்.")],
            activities=[activity("workplace-tools-matching", "matching",
                text("관계있는 것을 연결하고 [보기]와 같이 문장을 쓰세요.", learnerEnglish="Connect the related items and write the sentences as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்."),
                prompt_items=[
                    text("(1) 쇠톱", learnerEnglish="(1) hacksaw", learnerTamil="(1) உலோகக் கைஅறுவாள்"),
                    text("(2) 줄", learnerEnglish="(2) file", learnerTamil="(2) உலோகக் கோப்பு"),
                    text("(3) 망치", learnerEnglish="(3) hammer", learnerTamil="(3) சுத்தியல்"),
                    text("(4) 전기 드릴", learnerEnglish="(4) electric drill", learnerTamil="(4) மின்சாரத் துளையிடும் கருவி"),
                    text("못을 박다", learnerEnglish="to hammer a nail", learnerTamil="ஆணியை அடித்தல்"),
                    text("구멍을 뚫다", learnerEnglish="to drill a hole", learnerTamil="துளையிடுதல்"),
                    text("금을 긋다", learnerEnglish="to draw a line (example)", learnerTamil="கோடு வரையுதல் (எடுத்துக்காட்டு)"),
                    text("금속을 깎다", learnerEnglish="to shave metal", learnerTamil="உலோகத்தைத் தேய்த்தல்"),
                    text("파이프를 자르다", learnerEnglish="to cut a pipe", learnerTamil="குழாயை வெட்டுதல்"),
                ],
                questions=[
                    question("workplace-tools-match-1", text("(1) ________________________________________________________________.", learnerEnglish="(1) ________________________________________________________________.", learnerTamil="(1) ________________________________________________________________.")),
                    question("workplace-tools-match-2", text("(2) ________________________________________________________________.", learnerEnglish="(2) ________________________________________________________________.", learnerTamil="(2) ________________________________________________________________.")),
                    question("workplace-tools-match-3", text("(3) ________________________________________________________________.", learnerEnglish="(3) ________________________________________________________________.", learnerTamil="(3) ________________________________________________________________.")),
                    question("workplace-tools-match-4", text("(4) ________________________________________________________________.", learnerEnglish="(4) ________________________________________________________________.", learnerTamil="(4) ________________________________________________________________.")),
                ],
                note="The printed scriber example is complete; the four remaining matches and sentences are unanswered.")]),
    ]))

pages.append(page(3, 98,
    text("문법 1 · -(으)라고 하다", "Grammar 1 · -(으)라고 하다", learnerTamil="இலக்கணம் 1 · -(으)라고 하다"),
    [
        block("reported-command-grammar", "grammar", text("-(으)라고 하다", learnerEnglish="-(으)라고 하다", learnerTamil="பிறர் கூறிய கட்டளையைத் தெரிவிக்கும் -(으)라고 하다"), 3, 98,
            illustration=illustration("grammar/reported-command-pattern.webp", "Printed page 98 reported-command rule, conjugation table, examples, and negative-command form."),
            paragraphs=[
                text("‘-(으)라고 하다’는 동사에 붙여 다른 사람이 명령한 내용을 전달할 때 사용한다.", "‘-(으)라고 하다’ is attached to a verb to relay a command from someone else.", learnerTamil="வேறொருவர் கொடுத்த கட்டளையைத் தெரிவிக்க வினைச்சொல்லுடன் ‘-(으)라고 하다’ சேர்க்கப்படுகிறது."),
                text("받침이 있으면 ‘-으라고 하다’를 쓰고, 받침이 없거나 받침이 ‘ㄹ’이면 ‘-라고 하다’를 쓴다.", learnerEnglish="Use ‘-으라고 하다’ after a verb stem with a final consonant; use ‘-라고 하다’ after a vowel or ㄹ.", learnerTamil="வினை வேர் மெய்யெழுத்தில் முடிந்தால் ‘-으라고 하다’; உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் ‘-라고 하다’ பயன்படுத்தப்படுகிறது."),
                text("하지 못하게 하는 내용을 전달할 때는 ‘-지 말라고 하다’를 사용한다.", "When relaying instructions to stop doing something, ‘-지 말라고 하다’ is used.", learnerTamil="ஏதாவது செய்ய வேண்டாம் என்ற அறிவுறுத்தலைத் தெரிவிக்க ‘-지 말라고 하다’ பயன்படுத்தப்படுகிறது."),
            ],
            examples=[
                text("먹다 → 먹으라고 하다", learnerEnglish="to eat → tell someone to eat", learnerTamil="சாப்பிடு → சாப்பிடச் சொல்"),
                text("배우다 → 배우라고 하다 · 만들다 → 만들라고 하다", learnerEnglish="to learn → tell someone to learn · to make → tell someone to make", learnerTamil="கற்றுக்கொள் → கற்றுக்கொள்ளச் சொல் · செய் → செய்யச் சொல்"),
                text("닛차난 씨가 자재에 덮개를 덮으라고 했어요.", learnerEnglish="Nitchanan told someone to cover the materials.", learnerTamil="நிட்சனன் பொருட்களின் மீது மூடியைப் போடச் சொன்னார்."),
                text("마두 씨가 작업장을 청소하라고 했어요.", learnerEnglish="Madhu said to clean the workplace.", learnerTamil="மா டு வேலைப்பகுதியைச் சுத்தம் செய்யச் சொன்னார்."),
                text("반장님이 내일까지 제품을 다 만들라고 했어요.", learnerEnglish="The foreman said to finish all the products by tomorrow.", learnerTamil="மேற்பார்வையாளர் நாளைக்குள் எல்லாப் பொருட்களையும் தயாரிக்கச் சொன்னார்."),
                text("아궁 씨가 출근 시간에 늦지 말라고 했어요.", learnerEnglish="Agung said not to be late for work.", learnerTamil="அகுங் வேலைக்கு வரும் நேரத்தில் தாமதிக்க வேண்டாம் என்று சொன்னார்."),
            ]),
        block("reported-command-picture-dialogues", "activity", text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 98,
            illustration=illustration("practice/reported-command-picture-dialogues.webp", "Printed page 98 reported-command conversation exercise with one completed example and four unanswered prompts."),
            examples=[text("[보기] 자를 곳에 금을 그으세요.\n자를 곳에 금을 그으라고 했어요.", learnerEnglish="[Example] Draw a line where it should be cut.\nThey said to draw a line where it should be cut.", learnerTamil="[எடுத்துக்காட்டு] வெட்ட வேண்டிய இடத்தில் கோடு வரையுங்கள்.\nவெட்ட வேண்டிய இடத்தில் கோடு வரையச் சொன்னார்.")],
            activities=[activity("reported-command-picture-dialogues", "open-response",
                text("그림을 보고 [보기]와 같이 대화를 완성하세요.", learnerEnglish="Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("못을 박으세요.", learnerEnglish="Hammer a nail.", learnerTamil="ஆணியை அடியுங்கள்."),
                    text("파이프를 자르세요.", learnerEnglish="Cut the pipe.", learnerTamil="குழாயை வெட்டுங்கள்."),
                    text("바이스로 물체를 고정하세요.", learnerEnglish="Secure the object in a vise.", learnerTamil="பொருளை வைஸால் உறுதியாகப் பிடியுங்கள்."),
                    text("전기 드릴로 구멍을 뚫으세요.", learnerEnglish="Drill a hole with an electric drill.", learnerTamil="மின்சாரத் துளையிடும் கருவியால் துளையிடுங்கள்."),
                ],
                questions=[
                    question("reported-command-dialogue-1", text("(1) 가: 진수 씨가 뭐라고 했어요?\n나: ________________________________________________________________.", learnerEnglish="(1) A: What did Jinsu say? B: ________________________________________________________________.", learnerTamil="(1) அ: ஜின்சு என்ன சொன்னார்? ஆ: ________________________________________________________________.")),
                    question("reported-command-dialogue-2", text("(2) 가: 진수 씨가 뭐라고 했어요?\n나: ________________________________________________________________.", learnerEnglish="(2) A: What did Jinsu say? B: ________________________________________________________________.", learnerTamil="(2) அ: ஜின்சு என்ன சொன்னார்? ஆ: ________________________________________________________________.")),
                    question("reported-command-dialogue-3", text("(3) 가: 진수 씨가 뭐라고 했어요?\n나: ________________________________________________________________.", learnerEnglish="(3) A: What did Jinsu say? B: ________________________________________________________________.", learnerTamil="(3) அ: ஜின்சு என்ன சொன்னார்? ஆ: ________________________________________________________________.")),
                    question("reported-command-dialogue-4", text("(4) 가: 진수 씨가 뭐라고 했어요?\n나: ________________________________________________________________.", learnerEnglish="(4) A: What did Jinsu say? B: ________________________________________________________________.", learnerTamil="(4) அ: ஜின்சு என்ன சொன்னார்? ஆ: ________________________________________________________________.")),
                ],
                note="The printed example is complete; all four pictured response blanks remain unanswered.")]),
        block("reported-command-picture-sentences", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the picture and complete the sentences as shown in the example.", learnerTamil="படத்தைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 98,
            illustration=illustration("practice/reported-command-picture-sentences.webp", "Printed page 98 reported-instruction exercise with a completed example and three unanswered sentences."),
            examples=[text("[보기] 반장님이 도면을 보고 부품을 가져오라고 했어요.", learnerEnglish="[Example] The foreman said to look at the blueprint and bring the parts.", learnerTamil="[எடுத்துக்காட்டு] வரைபடத்தைப் பார்த்து பாகங்களைக் கொண்டு வரும்படி மேற்பார்வையாளர் சொன்னார்.")],
            activities=[activity("reported-command-picture-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Look at the picture and complete the sentences as shown in the example.", learnerTamil="படத்தைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("공구가 미끄러우니까 잘 잡으세요.", learnerEnglish="The tool is slippery, so hold it tightly.", learnerTamil="கருவி வழுக்குவதால் நன்றாகப் பிடியுங்கள்."),
                    text("밀링 작업을 할 때 가죽 장갑을 끼세요.", learnerEnglish="Wear leather gloves when doing milling work.", learnerTamil="மில்லிங் வேலையின்போது தோல் கையுறைகளை அணியுங்கள்."),
                    text("사용한 공구는 공구함에 넣으세요.", learnerEnglish="Put the used tools in the toolbox.", learnerTamil="பயன்படுத்திய கருவிகளை கருவிப்பெட்டியில் வையுங்கள்."),
                ],
                questions=[
                    question("reported-command-sentence-1", text("(1) 반장님이 ________________________________________________________________.", learnerEnglish="(1) The foreman ________________________________________________________________.", learnerTamil="(1) மேற்பார்வையாளர் ________________________________________________________________.")),
                    question("reported-command-sentence-2", text("(2) 반장님이 ________________________________________________________________.", learnerEnglish="(2) The foreman ________________________________________________________________.", learnerTamil="(2) மேற்பார்வையாளர் ________________________________________________________________.")),
                    question("reported-command-sentence-3", text("(3) 반장님이 ________________________________________________________________.", learnerEnglish="(3) The foreman ________________________________________________________________.", learnerTamil="(3) மேற்பார்வையாளர் ________________________________________________________________.")),
                ],
                note="The printed example is complete; all three reported-command blanks remain unanswered.")]),
    ]))

pages.append(page(4, 99,
    text("대화 1 · 파이프 절단", "Conversation 1 · Cutting a Pipe", learnerTamil="உரையாடல் 1 · குழாயை வெட்டுதல்"),
    [
        block("pipe-cutting-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 99,
            illustration=illustration("conversation/pipe-cutting-dialogue.webp", "Printed page 99 dialogue about cutting a pipe with a hacksaw and securing it in a vise."),
            audio={"track": 218, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            dialogue=[
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("아궁 씨, 바쁘지 않으면 나 좀 도와줄래요?", "Agung, can you help me if you're not too busy?", learnerTamil="அகுங், நீங்கள் மிகவும் வேலையாக இல்லையென்றால் எனக்கு உதவ முடியுமா?")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("네, 무슨 일이에요?", "Sure, what's up?", learnerTamil="சரி, என்ன விஷயம்?")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("반장님이 여기 있는 파이프를 자르라고 했어요. 그런데 잘 못 자르겠어요.", "Banjangnim told me to cut the pipes here, but I can't seem to do it well.", learnerTamil="இங்கே உள்ள குழாயை வெட்டும்படி மேற்பார்வையாளர் சொன்னார். ஆனால் என்னால் சரியாக வெட்ட முடியவில்லை.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("먼저 파이프를 바이스로 고정하세요. 그러면 움직이지 않아서 자르기 쉬울 거예요.", "First, secure the pipe with a vise. That way, it won't move and cutting will be easier.", learnerTamil="முதலில் குழாயை வைஸால் உறுதியாகப் பிடியுங்கள். அப்படிச் செய்தால் அது நகராது; வெட்டுவது எளிதாகும்.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("아, 그러면 얼른 바이스를 가져올게요. 알려 줘서 고마워요.", "Ah, okay. I'll quickly get the vise. Thanks for telling me.", learnerTamil="ஆ, அப்படியானால் உடனே வைஸைக் கொண்டு வருகிறேன். சொல்லித் தந்ததற்கு நன்றி.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("아니에요. 그런데 쇠톱으로 작업할 때에는 장갑을 꼭 끼고 하세요.", "No problem. Also, make sure to wear gloves when working with the hacksaw.", learnerTamil="பரவாயில்லை. ஆனால் உலோகக் கைஅறுவாளால் வேலை செய்யும்போது கட்டாயம் கையுறைகளை அணியுங்கள்.")]},
            ]),
        block("pipe-cutting-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 99,
            illustration=illustration("practice/pipe-cutting-answer-me.webp", "Printed page 99 Answer Me box with two unanswered comprehension questions."),
            activities=[activity("pipe-cutting-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("pipe-cutting-question-1", text("반장님은 마두 씨에게 무슨 일을 시켰어요?", "What task did Banjangnim assign to Madhu?", learnerTamil="மா டுவிடம் மேற்பார்வையாளர் என்ன வேலை செய்யச் சொன்னார்?")),
                    question("pipe-cutting-question-2", text("파이프를 자를 때 바이스가 왜 필요해요?", "Why is a vise necessary when cutting the pipe?", learnerTamil="குழாயை வெட்டும்போது வைஸ் ஏன் தேவை?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("workplace-tools-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 99,
            illustration=illustration("practice/workplace-tools-speaking.webp", "Printed page 99 speaking example with two tool-and-action cue sets."),
            examples=[text("가: 뭘 찾고 있어요?\n나: 망치를 찾고 있어요.\n가: 망치는 왜요?\n나: 반장님이 못을 박으라고 했어요.", learnerEnglish="A: What are you looking for? B: I'm looking for a hammer. A: Why do you need a hammer? B: The foreman told me to hammer a nail.", learnerTamil="அ: எதைத் தேடுகிறீர்கள்? ஆ: சுத்தியலைத் தேடுகிறேன். அ: சுத்தியல் எதற்கு? ஆ: ஆணியை அடிக்கும்படி மேற்பார்வையாளர் சொன்னார்.")],
            activities=[activity("workplace-tools-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", learnerEnglish="Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("망치, 못을 박다", learnerEnglish="hammer; to hammer a nail", learnerTamil="சுத்தியல்; ஆணியை அடித்தல்"),
                    text("쇠톱, 파이프를 자르다", learnerEnglish="hacksaw; to cut a pipe", learnerTamil="உலோகக் கைஅறுவாள்; குழாயை வெட்டுதல்"),
                ],
                note="The source's first dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("n-m-tensing-pronunciation", "pronunciation", text("발음 · 된소리되기", "PRONUNCIATION", learnerTamil="உச்சரிப்பு · வலியொலியாக மாறுதல்"), 4, 99,
            illustration=illustration("pronunciation/n-m-tensing-pattern.webp", "Printed page 99 pronunciation rule for final ㄴ and ㅁ before ㄱ, ㄷ, ㅅ, and ㅈ, with five examples."),
            audio={"track": 219, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            paragraphs=[text("어간의 받침 ‘ㄴ, ㅁ’ 뒤에 결합되는 어미의 첫소리 ‘ㄱ, ㄷ, ㅅ, ㅈ’은 된소리로 발음한다.", "When the final consonants ‘ㄴ’ and ‘ㅁ’ in verb stems are followed by the initial consonants ‘ㄱ, ㄷ, ㅅ, ㅈ’ of endings, ‘ㄱ, ㄷ, ㅅ, ㅈ’ are pronounced as tense sounds.", learnerTamil="வினை வேர்களின் இறுதி மெய்களான ㄴ, ㅁ-ஐத் தொடர்ந்து வரும் முடிவுகளின் தொடக்க மெய்களான ㄱ, ㄷ, ㅅ, ㅈ வலியொலியாக உச்சரிக்கப்படும்.")],
            examples=[
                text("신고[신꼬] · 안고[안꼬] · 껴안다[껴안따]"),
                text("남고[남꼬] · 더듬지[더듬찌]"),
            ]),
    ]))

pages.append(page(5, 100,
    text("어휘 2 · 절단 및 용접", "Vocabulary 2 · Cutting and Welding", learnerTamil="சொற்கள் 2 · வெட்டுதல் மற்றும் வெல்டிங்"),
    [
        block("cutting-vocabulary", "vocabulary", text("절단", "cutting", learnerTamil="வெட்டுதல்"), 5, 100,
            illustration=illustration("vocabulary/cutting-terms.webp", "Printed page 100 cutting panel with eight illustrated terms."),
            vocabularyIds=[f"ch39-v{index:03d}" for index in range(17, 25)]),
        block("welding-vocabulary", "vocabulary", text("용접", "welding", learnerTamil="வெல்டிங்"), 5, 100,
            illustration=illustration("vocabulary/welding-terms.webp", "Printed page 100 welding panel with seven illustrated terms."),
            vocabularyIds=[f"ch39-v{index:03d}" for index in range(25, 32)]),
        block("cutting-welding-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 100,
            source_note="The eight Korean terms and printed English glosses appear in the blue related-word strip.",
            illustration=illustration("vocabulary/cutting-welding-related-words.webp", "Printed page 100 blue related-word strip with eight terms."),
            vocabularyIds=[f"ch39-v{index:03d}" for index in range(32, 40)]),
        block("cutting-welding-picture-sentences", "activity", text("그림을 보고 알맞은 것을 골라 문장을 완성하세요.", "Look at the pictures and complete the sentences with the correct options.", learnerTamil="படங்களைப் பார்த்து சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 5, 100,
            illustration=illustration("practice/cutting-welding-picture-sentences.webp", "Printed page 100 picture-and-word-bank exercise with five unanswered blanks."),
            activities=[activity("cutting-welding-picture-sentences", "open-response",
                text("그림을 보고 알맞은 것을 골라 문장을 완성하세요.", learnerEnglish="Look at the pictures and complete the sentences with the correct options.", learnerTamil="படங்களைப் பார்த்து சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("불꽃", learnerEnglish="flame", learnerTamil="சுடர்"),
                    text("토치", learnerEnglish="torch", learnerTamil="டார்ச்"),
                    text("용접봉", learnerEnglish="welding rod", learnerTamil="வெல்டிங் கம்பி"),
                    text("판금 가위", learnerEnglish="sheet metal shears", learnerTamil="உலோகத் தகடு வெட்டும் கத்தரி"),
                    text("전기 절단기", learnerEnglish="chop saw", learnerTamil="மின்சார வெட்டுக் கருவி"),
                ],
                questions=[
                    question("cutting-welding-sentence-1", text("용접 작업: 이을 부분에 (1) ____________________을/를 대고 (2) ____________________(으)로 용접을 합니다.", learnerEnglish="Welding: Place (1) ____________________ against the joint and weld with (2) ____________________.", learnerTamil="வெல்டிங்: இணைக்க வேண்டிய இடத்தில் (1) ____________________ வைத்து, (2) ____________________ கொண்டு வெல்டிங் செய்யுங்கள்.")),
                    question("cutting-welding-sentence-2", text("이때 (3) ____________________이/가 튀는 걸 조심해야 합니다.", learnerEnglish="At this time, be careful of (3) ____________________ flying.", learnerTamil="அப்போது (3) ____________________ பறப்பதை கவனமாகத் தவிர்க்க வேண்டும்.")),
                    question("cutting-welding-sentence-3", text("절단 작업: 두꺼운 금속이나 목재를 자를 때는 (4) ____________________을/를 사용하지만, 얇은 금속판을 자를 때는 (5) ____________________을/를 사용합니다.", learnerEnglish="Cutting: Use (4) ____________________ for thick metal or wood, but use (5) ____________________ to cut thin metal sheets.", learnerTamil="வெட்டுதல்: தடிமனான உலோகம் அல்லது மரத்தை வெட்ட (4) ____________________ பயன்படுத்துங்கள்; மெல்லிய உலோகத் தகட்டை வெட்ட (5) ____________________ பயன்படுத்துங்கள்.")),
                ],
                note="All five printed word-bank blanks remain unanswered.")]),
    ]))

pages.append(page(6, 101,
    text("문법 2 · -기 전에", "Grammar 2 · -기 전에", learnerTamil="இலக்கணம் 2 · -기 전에"),
    [
        block("before-action-grammar", "grammar", text("-기 전에", learnerEnglish="-기 전에", learnerTamil="ஒரு செயலுக்கு முன் என்பதைச் சொல்லும் -기 전에"), 6, 101,
            illustration=illustration("grammar/before-action-pattern.webp", "Printed page 101 -기 전에 rule with verb and noun examples."),
            paragraphs=[
                text("‘-기 전에’는 동사에 붙어 앞의 행위보다 뒤의 행위를 먼저 함을 나타낸다.", "‘-기 전에’ attaches to verbs and expresses that the action that follows happened prior to the preceding action.", learnerTamil="ஒரு செயலுக்கு முன் மற்றொரு செயலைச் செய்வதைக் குறிக்க ‘-기 전에’ வினைச்சொல்லுடன் சேர்க்கப்படுகிறது."),
                text("명사와 함께 사용할 때는 ‘명사 전에’의 구성으로 사용한다.", "When used with nouns it takes the form ‘noun 전에’.", learnerTamil="பெயர்ச்சொல்லுடன் ‘பெயர்ச்சொல் + 전에’ என்ற அமைப்பைப் பயன்படுத்தலாம்."),
            ],
            examples=[
                text("작업을 시작하기 전에 먼저 작업복을 입어요.", learnerEnglish="Put on your work clothes before starting work.", learnerTamil="வேலையைத் தொடங்குவதற்கு முன் வேலை உடையை அணியுங்கள்."),
                text("상자에 담기 전에 제품을 크기별로 분류하세요.", learnerEnglish="Sort the products by size before putting them in the box.", learnerTamil="பெட்டியில் அடைப்பதற்கு முன் பொருட்களை அளவின்படி வகைப்படுத்துங்கள்."),
                text("라벨을 붙이기 전에 상자를 밀봉합니다.", learnerEnglish="Seal the box before attaching the label.", learnerTamil="லேபிளை ஒட்டுவதற்கு முன் பெட்டியை மூடி அடைக்கிறோம்."),
                text("퇴근 전에 작업장을 정리합니다.", learnerEnglish="Organize the workplace before leaving work.", learnerTamil="வேலையிலிருந்து செல்லும் முன் வேலைப்பகுதியை ஒழுங்குபடுத்துகிறோம்."),
                text("10분 전에 출근했어요.", learnerEnglish="I arrived at work ten minutes ago.", learnerTamil="பத்து நிமிடங்களுக்கு முன்பு வேலைக்கு வந்தேன்."),
            ]),
        block("before-action-picture-sentences", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 6, 101,
            illustration=illustration("practice/before-action-picture-sentences.webp", "Printed page 101 -기 전에 picture exercise with one completed example and three unanswered prompts."),
            examples=[text("[보기] 용접하기 전에 불꽃을 조절합니다.", learnerEnglish="[Example] Adjust the flame before welding.", learnerTamil="[எடுத்துக்காட்டு] வெல்டிங் செய்வதற்கு முன் சுடரைக் கட்டுப்படுத்துங்கள்.")],
            activities=[activity("before-action-picture-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("두꺼운 철판을 절단하다", learnerEnglish="cut a thick metal plate", learnerTamil="தடிமனான உலோகத் தகட்டை வெட்டுதல்"),
                    text("파이프를 자르다", learnerEnglish="cut a pipe", learnerTamil="குழாயை வெட்டுதல்"),
                    text("제품을 주문하다", learnerEnglish="order products", learnerTamil="பொருட்களை ஆர்டர் செய்தல்"),
                ],
                questions=[
                    question("before-action-sentence-1", text("(1) ______________________________ 자를 곳에 금을 긋습니다. (두꺼운 철판을 절단하다)", learnerEnglish="(1) ______________________________ Draw a line where the thick metal plate will be cut.", learnerTamil="(1) ______________________________ தடிமனான உலோகத் தகட்டை வெட்ட வேண்டிய இடத்தில் கோடு வரையுங்கள்.")),
                    question("before-action-sentence-2", text("(2) ______________________________ 바이스로 고정합니다. (파이프를 자르다)", learnerEnglish="(2) ______________________________ Secure it in a vise. (cut a pipe)", learnerTamil="(2) ______________________________ வைஸால் உறுதியாகப் பிடியுங்கள். (குழாயை வெட்டுதல்)")),
                    question("before-action-sentence-3", text("(3) ______________________________ 재고를 파악합니다. (제품을 주문하다)", learnerEnglish="(3) ______________________________ Check the inventory. (order products)", learnerTamil="(3) ______________________________ சரக்கு இருப்பை அறியுங்கள். (பொருட்களை ஆர்டர் செய்தல்)")),
                ],
                note="The printed example is complete; all three picture-sentence blanks remain unanswered.")]),
        block("before-action-matching-practice", "activity", text("관계있는 것끼리 연결하고 [보기]와 같이 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்."), 6, 101,
            illustration=illustration("practice/before-action-matching-practice.webp", "Printed page 101 matching exercise with one completed example and three unanswered lines."),
            examples=[text("[보기] 조립 작업을 하기 전에 공구를 가져오세요.", learnerEnglish="[Example] Bring the tools before doing the assembly work.", learnerTamil="[எடுத்துக்காட்டு] பொருத்தும் வேலையைச் செய்வதற்கு முன் கருவிகளைக் கொண்டு வாருங்கள்.")],
            activities=[activity("before-action-matching-practice", "matching",
                text("관계있는 것끼리 연결하고 [보기]와 같이 문장을 쓰세요.", learnerEnglish="Connect the related items and write the sentences as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்."),
                prompt_items=[
                    text("철판을 자르다", learnerEnglish="cut a metal plate", learnerTamil="உலோகத் தகட்டை வெட்டுதல்"),
                    text("차에 상품을 싣다", learnerEnglish="load the goods into the car", learnerTamil="பொருட்களை வாகனத்தில் ஏற்றுதல்"),
                    text("작업장을 청소하다", learnerEnglish="clean the workplace", learnerTamil="வேலைப்பகுதியைச் சுத்தம் செய்தல்"),
                    text("치수를 재다", learnerEnglish="measure the dimensions", learnerTamil="அளவுகளை அளத்தல்"),
                    text("환기를 하다", learnerEnglish="ventilate", learnerTamil="காற்றோட்டம் செய்தல்"),
                    text("수량을 확인하다", learnerEnglish="check the quantity", learnerTamil="எண்ணிக்கையைச் சரிபார்த்தல்"),
                ],
                questions=[
                    question("before-action-match-1", text("(1) ________________________________________________________________.", learnerEnglish="(1) ________________________________________________________________.", learnerTamil="(1) ________________________________________________________________.")),
                    question("before-action-match-2", text("(2) ________________________________________________________________.", learnerEnglish="(2) ________________________________________________________________.", learnerTamil="(2) ________________________________________________________________.")),
                    question("before-action-match-3", text("(3) ________________________________________________________________.", learnerEnglish="(3) ________________________________________________________________.", learnerTamil="(3) ________________________________________________________________.")),
                ],
                note="The printed example match and sentence are complete; three remaining matches and sentences are unanswered.")]),
    ]))

pages.append(page(7, 102,
    text("대화 2 · 용접 작업", "Conversation 2 · Welding Work", learnerTamil="உரையாடல் 2 · வெல்டிங் வேலை"),
    [
        block("welding-process-conversation", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 102,
            illustration=illustration("conversation/welding-process-dialogue.webp", "Printed page 102 dialogue about choosing a gas or electric welder and checking for gas leaks."),
            audio={"track": 220, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            dialogue=[
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("반장님, 오늘 용접 작업을 해야 되는데요. 전기 용접기와 가스 용접기 중에서 어느 게 좋을까요?", "Banjangnim, I need to do welding today. Should I use the electric welder or the gas welder?", learnerTamil="மேற்பார்வையாளரே, இன்று வெல்டிங் வேலை செய்ய வேண்டும். மின்சார வெல்டிங் கருவி அல்லது வாயு வெல்டிங் கருவி—எது நல்லது?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("철판 두께가 어떻게 돼요?", "What's the thickness of the metal plate?", learnerTamil="உலோகத் தகட்டின் தடிமன் எவ்வளவு?")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("5밀리미터예요.", "It's 5 millimeters.", learnerTamil="அது 5 மில்லிமீட்டர்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("그러면 가스 용접기로 합시다. 얇은 철판은 가스 용접기로 작업하는 게 더 좋아요.", "Then, let's use the gas welder. It's better to use the gas welder for thin metal plates.", learnerTamil="அப்படியானால் வாயு வெல்டிங் கருவியைப் பயன்படுத்துவோம். மெல்லிய உலோகத் தகடுகளுக்கு வாயு வெல்டிங் கருவி சிறந்தது.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("알겠습니다. 용접 방향은 오른쪽에서 왼쪽으로 해야 되지요?", "Got it. The welding direction should be from right to left, correct?", learnerTamil="புரிந்தது. வெல்டிங் திசை வலமிருந்து இடமாக இருக்க வேண்டும்தானே?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("맞아요. 얇은 철판은 그렇게 하는 게 좋아요. 그리고 작업을 시작하기 전에 가스가 새는지 꼭 확인하세요.", "Yes, for thin metal plates, that's the best way. Also, make sure to check for gas leaks before you start working.", learnerTamil="சரி. மெல்லிய உலோகத் தகடுகளுக்கு அப்படிச் செய்வது நல்லது. மேலும், வேலையைத் தொடங்குவதற்கு முன் வாயு கசிகிறதா என்பதை நிச்சயமாகச் சரிபாருங்கள்.")]},
            ]),
        block("welding-process-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 102,
            illustration=illustration("practice/welding-process-answer-me.webp", "Printed page 102 Answer Me box with two unanswered comprehension questions."),
            activities=[activity("welding-process-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("welding-process-question-1", text("마두 씨는 오늘 무슨 일을 할 거예요?", "What work is Madhu going to do today?", learnerTamil="மா டு இன்று என்ன வேலை செய்யப் போகிறார்?")),
                    question("welding-process-question-2", text("마두 씨는 용접 작업을 하기 전에 뭘 먼저 해야 돼요?", "What should Madhu do first before starting the welding work?", learnerTamil="வெல்டிங் வேலையைத் தொடங்குவதற்கு முன் மா டு முதலில் என்ன செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("welding-process-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 102,
            illustration=illustration("practice/welding-process-speaking.webp", "Printed page 102 speaking practice with one completed example and two cue sets."),
            examples=[text("가: 용접 작업을 할 때는 뭘 주의해야 돼요?\n나: 용접기를 사용하기 전에 불꽃을 조절해야 돼요. 불꽃에 다치지 않게 조심하세요.\n가: 네, 명심하겠습니다.", learnerEnglish="A: What should I be careful about when welding? B: Adjust the flame before using the welder. Be careful not to get hurt by the flame. A: Yes, I'll keep that in mind.", learnerTamil="அ: வெல்டிங் செய்யும்போது எதில் கவனமாக இருக்க வேண்டும்? ஆ: வெல்டிங் கருவியைப் பயன்படுத்துவதற்கு முன் சுடரைக் கட்டுப்படுத்துங்கள். சுடரால் காயமடையாமல் கவனமாக இருங்கள். அ: சரி, நினைவில் வைத்துக்கொள்கிறேன்.")],
            activities=[activity("welding-process-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", learnerEnglish="Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("용접 작업, 용접기를 사용하다, 불꽃을 조절하다, 불꽃에 다치다", learnerEnglish="welding work; use a welder; adjust the flame; get hurt by a flame", learnerTamil="வெல்டிங் வேலை; வெல்டிங் கருவியைப் பயன்படுத்துதல்; சுடரைக் கட்டுப்படுத்துதல்; சுடரால் காயமடைதல்"),
                    text("절단 작업, 쇠톱으로 자르다, 바이스로 고정하다, 손을 다치다", learnerEnglish="cutting work; cut with a hacksaw; secure in a vise; hurt one's hand", learnerTamil="வெட்டும் வேலை; உலோகக் கைஅறுவாளால் வெட்டுதல்; வைஸால் பிடித்தல்; கையில் காயமடைதல்"),
                ],
                note="The printed example conversation is complete; both cue sets remain speaking prompts.")]),
        block("useful-expression-is-that-true", "useful-expression", text("그게 정말이에요?", "Is that true?", learnerTamil="அது உண்மையா?"), 7, 102,
            source_note="Audio track 221 accompanies the useful expression; the printed two-line dialogue is preserved here.",
            illustration=illustration("useful-expression/is-that-true.webp", "Printed page 102 useful expression 그게 정말이에요? and its short dialogue."),
            audio={"track": 221, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            examples=[
                text("가: 민수 씨가 어제 입원했대요.", "A: I heard that Minsu was hospitalized yesterday.", learnerTamil="அ: மின்சு நேற்று மருத்துவமனையில் அனுமதிக்கப்பட்டதாகக் கேள்விப்பட்டேன்."),
                text("나: 그게 정말이에요?", "B: Is that true?", learnerTamil="ஆ: அது உண்மையா?"),
            ]),
    ]))

pages.append(page(8, 103,
    text("그라인더 사용 시 주의 사항", "Safety Precautions When Using a Grinder", learnerTamil="கிரைண்டரைப் பயன்படுத்தும்போது கவனிக்க வேண்டியவை"),
    [
        block("grinder-safety-article", "culture", text("그라인더 사용 시 주의 사항", "Safety Precautions When Using a Grinder", learnerTamil="கிரைண்டரைப் பயன்படுத்தும்போது கவனிக்க வேண்டியவை"), 8, 103,
            illustration=illustration("culture/grinder-safety-article.webp", "Printed page 103 safety article with grinder photos and the self-assessment panel below."),
            paragraphs=[
                text("그라인더는 빠른 속도로 회전하는 원반 형태의 날을 가진 전동 공구로, 물체를 절단하거나 물체의 표면을 매끄럽게 갈 때 사용합니다. 그라인더를 이용하면 작업을 쉽게 할 수 있지만 작업 시 큰 상해를 입을 수 있으므로 특별히 조심해야 합니다.", "A grinder is a power tool with a disc-shaped blade that rotates at high speeds, used for cutting materials or smoothing surfaces. While a grinder can make tasks easier, it can also cause severe injuries if not used carefully, so it is essential to exercise caution while operating it.", learnerTamil="கிரைண்டர் என்பது வேகமாகச் சுழலும் வட்ட வடிவக் கத்தியைக் கொண்ட மின்சாரக் கருவி. பொருட்களை வெட்டவோ மேற்பரப்பை மென்மையாக்கித் தேய்க்கவோ இது பயன்படுகிறது. வேலையை எளிதாக்கினாலும், பயன்படுத்தும்போது கடுமையான காயங்கள் ஏற்படலாம்; எனவே மிகுந்த கவனம் அவசியம்."),
                text("먼저, 전원을 꽂을 때는 그라인더의 전원 스위치가 꺼진(OFF) 상태인지를 확인해야 합니다. 그라인더의 날을 교체할 때도 반드시 전원을 끈 상태에서 작업해야 합니다. 또한 작업 전에는 보안경이나 방진 마스크 등과 같은 보호구를 착용하고, 그라인더에 안전커버(방호덮개)를 장착해야 합니다. 화재가 발생할 가능성이 있기 때문에 주변을 정리하고 소화기를 비치해야 하는 것도 잊어서는 안 됩니다.", "First, make sure the grinder's power is switched off when plugging it in. When replacing the grinder's disk, also always ensure the power is turned off. Additionally, put on protective gear such as safety goggles or a dust mask, and install the protective shield on the grinder before starting work. Since there is a risk of fire, remember to keep the area tidy and have a fire extinguisher readily available.", learnerTamil="முதலில், மின்சார இணைப்பைச் சேர்க்கும்போது கிரைண்டரின் சுவிட்ச் அணைக்கப்பட்டுள்ளதா (OFF) என்பதை உறுதிசெய்யுங்கள். கத்தியைக் மாற்றும்போதும் மின்சாரத்தை அணைத்த பிறகே வேலை செய்ய வேண்டும். வேலையைத் தொடங்குவதற்கு முன் பாதுகாப்புக் கண்ணாடி அல்லது தூசி முகக்கவசம் போன்ற பாதுகாப்பு உபகரணங்களை அணிந்து, கிரைண்டரில் பாதுகாப்புக் கவசத்தைப் பொருத்துங்கள். தீ ஏற்படும் அபாயம் இருப்பதால் சுற்றுப்புறத்தைச் சுத்தமாக வைத்துக் கொண்டு தீயணைப்பானையும் அருகில் வைக்க வேண்டும்."),
                text("작업 중에 과부하가 걸리면 그라인더가 위로 솟구쳐 오르거나 절단하는 재료가 앞으로 튕겨져 나가는 킥백(Kickback) 현상이 나타날 수 있기 때문에 아주 조심해야 합니다. 바닥에 물체를 놓아두고 절단 작업을 할 때는 그라인더의 날이 안쪽(왼쪽)으로 향하게 잡아야 합니다. 그라인더의 올바른 사용법만 익혀도 위험으로부터 자신을 보호할 수 있습니다.", "While operating a grinder, be very cautious not to overload it. If this happens, kickback can occur, throwing cut materials into the air or at the operator. When cutting objects placed on the floor, hold the grinder with the wheel facing inward to the left. By mastering the correct use of the grinder, you can protect yourself from potential hazards.", learnerTamil="வேலை செய்யும்போது கிரைண்டருக்கு அதிக சுமை கொடுக்காமல் மிகவும் கவனமாக இருக்க வேண்டும். அதிக சுமை ஏற்பட்டால் கருவி மேலே துள்ளலாம் அல்லது வெட்டப்படும் பொருள் முன்னால் பாயும் ‘கிக்பேக்’ நிகழ்வு ஏற்படலாம். தரையில் உள்ள பொருட்களை வெட்டும்போது, கிரைண்டரின் சக்கரம் உள்புறமாக (இடப்புறமாக) நோக்கி இருக்குமாறு பிடியுங்கள். சரியான முறையில் பயன்படுத்தக் கற்றுக்கொண்டால் அபாயங்களிலிருந்து உங்களைப் பாதுகாத்துக்கொள்ளலாம்."),
            ]),
        block("metal-processing-self-assessment", "self-assessment", text("확인해요", "self assessment", learnerTamil="சுய மதிப்பீடு"), 8, 103,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 103 self-assessment panel with all three checkboxes unmarked."),
            selfAssessmentIds=["talk-about-tools-and-uses", "talk-about-cutting-and-welding", "relay-instructions-to-others"],
            paragraphs=[
                text("공구의 이름과 사용 방법을 말할 수 있다.", "I can talk about the names and usages of tools.", learnerTamil="கருவிகளின் பெயர்களையும் பயன்பாட்டு முறைகளையும் கூற முடியும்."),
                text("절단과 용접 작업에 대해 이야기할 수 있다.", "I can talk about cutting and welding work.", learnerTamil="வெட்டுதல் மற்றும் வெல்டிங் வேலையைப் பற்றிப் பேச முடியும்."),
                text("지시받은 내용을 다른 사람에게 전달할 수 있다.", "I can relay instructions that I have received to others.", learnerTamil="பெற்ற அறிவுறுத்தல்களை மற்றவர்களிடம் தெரிவிக்க முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("쇠톱입니다.", learnerEnglish="It is a hacksaw.", learnerTamil="இது ஓர் உலோகக் கைஅறுவாள்.")]),
    question("reading-question-2",
        text("다음 단어와 의미가 비슷한 말은 무엇입니까?", learnerEnglish="Which word has a similar meaning to the following word?", learnerTamil="பின்வரும் சொல்லுக்கு ஒத்த பொருளுடைய சொல் எது?"),
        stimulus=[text("자르다", learnerEnglish="to cut", learnerTamil="வெட்டுதல்")],
        options=[
            option("reading-question-2-option-1", "① 조립하다", "to assemble", "பொருத்துதல்"),
            option("reading-question-2-option-2", "② 혼합하다", "to mix", "கலத்தல்"),
            option("reading-question-2-option-3", "③ 절단하다", "to cut", "வெட்டுதல்"),
            option("reading-question-2-option-4", "④ 조절하다", "to control", "கட்டுப்படுத்துதல்"),
        ]),
    question("reading-question-3",
        text("[3~4] 빈칸에 들어갈 가장 알맞은 것을 고르십시오. (3)", learnerEnglish="[3–4] Choose the most appropriate word for the blank. (3)", learnerTamil="[3–4] வெற்றிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும். (3)"),
        stimulus=[text("__________가 얇은 철판은 판금 가위로 자르면 됩니다. 그러나 두꺼운 철판은 전기 절단기로 잘라야 합니다.", learnerEnglish="A metal plate with a small __________ can be cut with sheet metal shears, but a thick plate must be cut with a chop saw.", learnerTamil="__________ குறைவான உலோகத் தகட்டை உலோகத் தகடு வெட்டும் கத்தரியால் வெட்டலாம்; தடிமனான தகட்டை மின்சார வெட்டுக் கருவியால் வெட்ட வேண்டும்.")],
        options=[
            option("reading-question-3-option-1", "① 두께", "thickness", "தடிமன்"),
            option("reading-question-3-option-2", "② 깊이", "depth", "ஆழம்"),
            option("reading-question-3-option-3", "③ 길이", "length", "நீளம்"),
            option("reading-question-3-option-4", "④ 무게", "weight", "எடை"),
        ]),
    question("reading-question-4",
        text("[3~4] 빈칸에 들어갈 가장 알맞은 것을 고르십시오. (4)", learnerEnglish="[3–4] Choose the most appropriate words for the blank. (4)", learnerTamil="[3–4] வெற்றிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும். (4)"),
        stimulus=[text("파이프가 움직이면 자르기 힘듭니다. 움직이지 않게 파이프를 ____________________.", learnerEnglish="If the pipe moves, it is hard to cut. ____________________ the pipe so that it does not move.", learnerTamil="குழாய் நகர்ந்தால் வெட்டுவது கடினம். நகராமல் இருக்க குழாயை ____________________." )],
        options=[
            option("reading-question-4-option-1", "① 깎아야 합니다", "should shave", "தேய்க்க வேண்டும்"),
            option("reading-question-4-option-2", "② 고정해야 합니다", "should secure", "உறுதியாகப் பிடிக்க வேண்டும்"),
            option("reading-question-4-option-3", "③ 끊어야 합니다", "should break/cut off", "துண்டிக்க வேண்டும்"),
            option("reading-question-4-option-4", "④ 측정해야 합니다", "should measure", "அளக்க வேண்டும்"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பின்வரும் பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("그라인더로 작업할 때는 큰 상해를 입을 수 있으므로 조심해야 합니다. 그라인더의 날을 교체할 때에는 반드시 전원을 꺼야 합니다. 그리고 바닥에 물체를 놓아두고 절단 작업을 할 때는 그라인더의 날이 안쪽(왼쪽)으로 향하게 잡아야 합니다. 또한 작업 전에는 보안경이나 방진 마스크 등과 같은 보호구를 착용해야 합니다.", learnerEnglish="When working with a grinder, be careful because it can cause serious injury. Always switch off the power before replacing the grinder blade. When cutting an object placed on the floor, hold the grinder with the blade facing inward (to the left). Before work, wear protective equipment such as safety goggles or a dust mask.", learnerTamil="கிரைண்டரால் வேலை செய்யும்போது கடுமையான காயம் ஏற்படலாம் என்பதால் கவனமாக இருங்கள். அதன் கத்தியை மாற்றுவதற்கு முன் மின்சாரத்தை கட்டாயம் அணைக்க வேண்டும். தரையில் பொருளை வைத்து வெட்டும்போது கத்தி உள்புறமாக (இடப்புறமாக) நோக்குமாறு பிடிக்க வேண்டும். வேலைக்கு முன் பாதுகாப்புக் கண்ணாடி அல்லது தூசி முகக்கவசம் போன்ற பாதுகாப்பு உபகரணங்களை அணிய வேண்டும்.")],
        options=[
            option("reading-question-5-option-1", "① 그라인더의 날은 전원을 켠 상태에서 교체합니다.", "Replace the grinder blade while the power is on.", "மின்சாரம் இயக்கப்பட்டிருக்கும்போது கிரைண்டர் கத்தியை மாற்றுங்கள்."),
            option("reading-question-5-option-2", "② 그라인더로 작업할 때에는 보안경을 써야 합니다.", "Wear safety goggles when working with a grinder.", "கிரைண்டரால் வேலை செய்யும்போது பாதுகாப்புக் கண்ணாடி அணிய வேண்டும்."),
            option("reading-question-5-option-3", "③ 그라인더로 작업할 때에 마스크는 쓰지 않아도 됩니다.", "You do not need to wear a mask when working with a grinder.", "கிரைண்டரால் வேலை செய்யும்போது முகக்கவசம் அணியத் தேவையில்லை."),
            option("reading-question-5-option-4", "④ 물체를 바닥에 놓고 작업할 때에는 날이 밖으로 향해야 합니다.", "When working with an object on the floor, the blade should face outward.", "தரையில் உள்ள பொருளில் வேலை செய்யும்போது கத்தி வெளிப்புறமாக நோக்க வேண்டும்."),
        ]),
]
pages.append(page(9, 104,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 104,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 104 EPS-TOPIK reading exercise with five unanswered questions and their choices."),
            paragraphs=[text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1 picture choices are preserved in the source illustration; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 네, 잘할 수 있어요.", "Yes, I can do it well.", "ஆம், என்னால் நன்றாகச் செய்ய முடியும்."),
            option("listening-question-2-option-2", "② 네, 해 보고 싶어요.", "Yes, I want to try.", "ஆம், முயற்சி செய்து பார்க்க விரும்புகிறேன்."),
            option("listening-question-2-option-3", "③ 아니요, 힘들지 않아요.", "No, it is not difficult.", "இல்லை, கடினமாக இல்லை."),
            option("listening-question-2-option-4", "④ 아니요, 어려운 것 같아요.", "No, I think it is difficult.", "இல்லை, கடினமாக இருக்கும் என்று நினைக்கிறேன்."),
        ]),
    question("listening-question-3",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
        options=[
            option("listening-question-3-option-1", "① 작업 규칙", "work rules", "வேலை விதிகள்"),
            option("listening-question-3-option-2", "② 작업 도구", "work tools", "வேலைக் கருவிகள்"),
            option("listening-question-3-option-3", "③ 작업 순서", "work sequence", "வேலை வரிசை"),
            option("listening-question-3-option-4", "④ 작업 장소", "workplace", "வேலை இடம்"),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 네, 공구함에 잘 넣어 놓겠습니다.", "Yes, I will put them neatly in the toolbox.", "ஆம், கருவிப்பெட்டியில் நன்றாக வைத்துவிடுகிறேன்."),
            option("listening-question-4-option-2", "② 네, 물건이 있는지 확인하겠습니다.", "Yes, I will check whether the items are there.", "ஆம், பொருட்கள் உள்ளனவா எனச் சரிபார்க்கிறேன்."),
            option("listening-question-4-option-3", "③ 네, 다치지 않도록 주의하겠습니다.", "Yes, I will be careful not to get hurt.", "ஆம், காயமடையாமல் கவனமாக இருப்பேன்."),
            option("listening-question-4-option-4", "④ 네, 잘 보이는 곳에 보관하겠습니다.", "Yes, I will store them somewhere easy to see.", "ஆம், தெளிவாகத் தெரியும் இடத்தில் வைப்பேன்."),
        ]),
    question("listening-question-5",
        text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which statement matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்துவது எது?"),
        options=[
            option("listening-question-5-option-1", "① 남자는 방금 작업을 마쳤습니다.", "The man just finished working.", "ஆண் இப்போதுதான் வேலையை முடித்தார்."),
            option("listening-question-5-option-2", "② 남자는 용접봉을 찾고 있었습니다.", "The man was looking for a welding rod.", "ஆண் வெல்டிங் கம்பியைத் தேடிக்கொண்டிருந்தார்."),
            option("listening-question-5-option-3", "③ 여자는 자하라 씨를 찾고 있습니다.", "The woman is looking for Zahara.", "பெண் சஹாராவைத் தேடிக்கொண்டிருக்கிறார்."),
            option("listening-question-5-option-4", "④ 자하라 씨는 지금 절단 작업을 합니다.", "Zahara is doing cutting work now.", "சஹாரா இப்போது வெட்டும் வேலையைச் செய்கிறார்."),
        ]),
]

listening_script = [
    text("1. 여: 공구함에 망치가 있을 거예요. 몇 개 갖다줄까요?\n남: 두 개 갖다주세요. 고맙습니다.", learnerEnglish="1. Woman: There should be a hammer in the toolbox. How many should I bring?\nMan: Please bring two. Thank you.", learnerTamil="1. பெண்: கருவிப்பெட்டியில் சுத்தியல் இருக்கும். எத்தனை கொண்டு வரட்டும்?\nஆண்: இரண்டு கொண்டு வாருங்கள். நன்றி."),
    text("2. 여: 용접이 힘들어요?", learnerEnglish="2. Woman: Is welding difficult?", learnerTamil="2. பெண்: வெல்டிங் செய்வது கடினமா?"),
    text("3. 남: 반장님이 표면을 깎으라고 하셨는데, 뭘로 깎아야 돼요?\n여: 이건 금속이라서 줄로 깎아야 돼요. 공구함에 줄이 있을 거예요.", learnerEnglish="3. Man: The foreman told me to shave the surface. What should I use?\nWoman: This is metal, so you should use a file. There should be one in the toolbox.", learnerTamil="3. ஆண்: மேற்பரப்பைத் தேய்க்கும்படி மேற்பார்வையாளர் சொன்னார். எதனால் தேய்க்க வேண்டும்?\nபெண்: இது உலோகம் என்பதால் கோப்பால் தேய்க்க வேண்டும். கருவிப்பெட்டியில் ஒன்று இருக்கும்."),
    text("4. 남: 용접할 때 불꽃이 튈 수 있으니까 조심하세요.", learnerEnglish="4. Man: Be careful because sparks may fly while welding.", learnerTamil="4. ஆண்: வெல்டிங் செய்யும்போது தீப்பொறிகள் பறக்கலாம்; கவனமாக இருங்கள்."),
    text("5. 여: 마두 씨, 절단 작업은 다 끝났어요?\n남: 네, 방금 다 했어요.\n여: 그럼 자하라 씨한테 용접봉 좀 가져다주세요. 아까부터 찾고 있었어요.", learnerEnglish="5. Woman: Madhu, have you finished the cutting work?\nMan: Yes, I just finished it.\nWoman: Then please take a welding rod to Zahara. She has been looking for one for a while.", learnerTamil="5. பெண்: மா டு, வெட்டும் வேலை முழுவதும் முடிந்துவிட்டதா?\nஆண்: ஆம், இப்போதுதான் முடித்தேன்.\nபெண்: அப்படியானால் சஹாராவிடம் ஒரு வெல்டிங் கம்பியைக் கொண்டு செல்லுங்கள். அவர் சிறிது நேரமாகத் தேடிக்கொண்டிருக்கிறார்."),
]
pages.append(page(10, 105,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 105,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 105 EPS-TOPIK listening exercise with four picture choices and four multiple-choice groups; no answers are marked."),
            audio={"track": 222, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which statement matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்துவது எது?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are preserved in the source illustration; no response or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 105,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 105 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 39,
    "sourceFile": "39.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 96–105. The sidecar preserves the opener and objectives, the page 97 tool vocabulary and matching exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, pronunciation and its examples, the page 100 cutting/welding vocabulary and picture exercise, useful expression, grinder-safety article, three unmarked self-assessment statements, five reading questions, five listening questions, and all five printed listening-script items. Tracks 218–222 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": chapter_content["source"]["limitations"],
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-39.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-39-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-39.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-39-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
