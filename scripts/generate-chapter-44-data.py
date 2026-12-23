"""Generate Chapter 44 learner data and its verified source-book sidecar.

Run generate-chapter-44-assets.py against the supplied 44.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-44/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-44"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "44.pdf (user-provided source)"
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
            "src": "/images/chapter-44/" + rel,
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
    image_path = f"/images/chapter-44/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 147 and 150.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
DREDGING = "Dredging"
DREDGING_RELATED = "Dredging Related Words"
WATER = "Water Supply and Sewage Systems"
WATER_RELATED = "Water Supply and Sewage Related Words"
vocabulary_source = [
    # Page 147: eleven pictured dredging terms.
    vocab("흙/토사", "heuk/tosa", "மண்; வண்டல் மண்.", "soil/sediment", DREDGING, 147,
          "하천 바닥에 토사가 많아요.", "Hacheon badage tosaga manayo.", "ஓடையின் அடியில் வண்டல் மண் அதிகமாக உள்ளது.", "There is a lot of sediment on the streambed."),
    vocab("침전물", "chimjeonmul", "அடிப்படிவு; சேறு.", "silt", DREDGING, 147,
          "물속에 침전물이 있어요.", "Mulsoge chimjeonmuri isseoyo.", "தண்ணீருக்குள் அடிப்படிவு உள்ளது.", "There is silt in the water.", "medium"),
    vocab("수로", "suro", "கால்வாய்; நீர்வழி.", "waterway", DREDGING, 147,
          "수로를 깨끗하게 청소해요.", "Suroreul kkaekkeuthage cheongsohaeyo.", "கால்வாயைச் சுத்தமாகத் துப்புரவு செய்கிறேன்.", "I clean the waterway thoroughly."),
    vocab("준설하다", "junseolhada", "தூர்வாருதல்.", "to dredge", DREDGING, 147,
          "다음 주에 하천을 준설해요.", "Daeum jue hacheoneul junseolhaeyo.", "அடுத்த வாரம் ஓடையைத் தூர்வாருகிறோம்.", "We dredge the stream next week.", "medium"),
    vocab("쌓이다", "ssaida", "குவிதல்; படிதல்.", "to pile up", DREDGING, 147,
          "수로에 흙이 쌓였어요.", "Suroe heulgi ssayeosseoyo.", "கால்வாயில் மண் குவிந்துள்ளது.", "Soil has piled up in the waterway."),
    vocab("퍼내다", "peonaeda", "அள்ளி வெளியேற்றுதல்.", "to excavate", DREDGING, 147,
          "굴착기로 흙을 퍼내요.", "Gulchakgiro heulgeul peonaeyo.", "அகழ்வு இயந்திரத்தால் மண்ணை அள்ளி வெளியேற்றுகிறேன்.", "I scoop out the soil with an excavator.", "medium"),
    vocab("제거하다/긁어내다", "jegeohada/geulgeonaeda", "அகற்றுதல்; சுரண்டுதல்.", "to remove/scrape off", DREDGING, 147,
          "작업 전에 돌을 제거해요.", "Jageop jeone doreul jegeohaeyo.", "வேலைக்கு முன் கற்களை அகற்றுகிறேன்.", "I remove the stones before work.", "medium"),
    vocab("토사를 처리하다", "tosareul cheorihada", "மண்ணைக் கையாளுதல்.", "to handle sediment", DREDGING, 147,
          "트럭으로 토사를 처리해요.", "Teureogeuro tosareul cheorihaeyo.", "லாரி மூலம் வண்டல் மண்ணைக் கையாளுகிறோம்.", "We handle the sediment with a truck.", "medium"),
    vocab("빨아들이다/흡입하다", "pparadeurida/heubiphada", "உறிஞ்சுதல்.", "to suck up", DREDGING, 147,
          "호스로 물을 빨아들여요.", "Hoseuro mureul pparadeuryeoyo.", "ஹோஸ் குழாயால் தண்ணீரை உறிஞ்சுகிறேன்.", "I suck up the water with a hose.", "medium"),
    vocab("물을 뿌리다", "mureul ppurida", "தண்ணீர் தெளித்தல்.", "to spray water", DREDGING, 147,
          "먼지가 많아서 물을 뿌려요.", "Meonjiga manaseo mureul ppuryeoyo.", "தூசி அதிகமாக இருப்பதால் தண்ணீர் தெளிக்கிறேன்.", "It is dusty, so I spray water."),
    vocab("물을 빼다", "mureul ppaeda", "நீரை வெளியேற்றுதல்.", "to drain water", DREDGING, 147,
          "먼저 수로의 물을 빼요.", "Meonjeo suroui mureul ppaeyo.", "முதலில் கால்வாயின் தண்ணீரை வெளியேற்றுகிறோம்.", "First, we drain the water from the waterway."),
    # Page 147: fourteen related words in the blue strip.
    vocab("하천", "hacheon", "ஓடை; சிற்றாறு.", "stream", DREDGING_RELATED, 147,
          "비가 와서 하천에 물이 많아요.", "Biga waseo hacheone muri manayo.", "மழை பெய்ததால் ஓடையில் தண்ணீர் அதிகமாக உள்ளது.", "It rained, so there is a lot of water in the stream."),
    vocab("고압", "goap", "உயர் அழுத்தம்.", "high pressure", DREDGING_RELATED, 147,
          "고압 호스를 조심하세요.", "Goap hoseureul josimhaseyo.", "உயர் அழுத்த ஹோஸ் குழாயில் கவனமாக இருங்கள்.", "Be careful with the high-pressure hose.", "medium"),
    vocab("호스", "hoseu", "ஹோஸ்; நெகிழ் குழாய்.", "hose", DREDGING_RELATED, 147,
          "호스를 펌프에 연결해요.", "Hoseureul peompeue yeongyeolhaeyo.", "ஹோஸ் குழாயைப் பம்புடன் இணைக்கிறேன்.", "I connect the hose to the pump."),
    vocab("딱딱하다", "ttakttakhada", "கடினமாக இருத்தல்.", "to be hard", DREDGING_RELATED, 147,
          "땅이 딱딱해서 파기 힘들어요.", "Ttangi ttakttakhaeseo pagi himdeureoyo.", "நிலம் கடினமாக இருப்பதால் தோண்டுவது சிரமம்.", "The ground is hard, so it is difficult to dig."),
    vocab("미루다", "miruda", "ஒத்திவைத்தல்.", "to postpone", DREDGING_RELATED, 147,
          "비 때문에 작업을 미뤘어요.", "Bi ttaemune jageobeul mirwosseoyo.", "மழை காரணமாக வேலையை ஒத்திவைத்தோம்.", "We postponed the work because of the rain."),
    vocab("구역", "guyeok", "பகுதி; மண்டலம்.", "district", DREDGING_RELATED, 147,
          "이 구역은 위험해요.", "I guyeogeun wiheomhaeyo.", "இந்தப் பகுதி ஆபத்தானது.", "This area is dangerous."),
    vocab("나누다", "nanuda", "பிரித்தல்; பகுத்தல்.", "to divide", DREDGING_RELATED, 147,
          "작업자를 두 팀으로 나눠요.", "Jageopjareul du timeuro nanwoyo.", "பணியாளர்களை இரண்டு குழுக்களாகப் பிரிக்கிறேன்.", "I divide the workers into two teams."),
    vocab("주문량", "jumunnyang", "ஆர்டர் அளவு.", "order quantity", DREDGING_RELATED, 147,
          "이번 달은 주문량이 많아요.", "Ibeon dareun jumunnyangi manayo.", "இந்த மாதம் ஆர்டர் அளவு அதிகமாக உள்ளது.", "The order quantity is high this month."),
    vocab("흐르다", "heureuda", "பாய்தல்; ஓடுதல்.", "to flow", DREDGING_RELATED, 147,
          "물이 천천히 흘러요.", "Muri cheoncheonhi heulleoyo.", "தண்ணீர் மெதுவாக ஓடுகிறது.", "The water flows slowly."),
    vocab("어서", "eoseo", "விரைவாக; சீக்கிரம்.", "quickly", DREDGING_RELATED, 147,
          "시간이 없으니까 어서 시작합시다.", "Sigani eopseunikka eoseo sijakhapsida.", "நேரம் இல்லாததால் விரைவாகத் தொடங்குவோம்.", "We have no time, so let's start quickly."),
    vocab("그동안", "geudongan", "இதற்கிடையில்; இதுவரை.", "in the meantime", DREDGING_RELATED, 147,
          "그동안 비가 안 왔어요.", "Geudongan biga an wasseoyo.", "இதுவரை மழை பெய்யவில்லை.", "It has not rained in the meantime."),
    vocab("부드럽다", "budeureopda", "மென்மையாக இருத்தல்.", "to be soft", DREDGING_RELATED, 147,
          "물을 뿌리면 흙이 부드러워져요.", "Mureul ppurimyeon heulgi budeureowojyeoyo.", "தண்ணீர் தெளித்தால் மண் மென்மையாகும்.", "The soil becomes soft if you spray water."),
    vocab("펌프", "peompeu", "பம்ப்; நீரேற்றி.", "pump", DREDGING_RELATED, 147,
          "펌프로 물을 빼요.", "Peompeuro mureul ppaeyo.", "பம்ப் மூலம் தண்ணீரை வெளியேற்றுகிறேன்.", "I drain the water with a pump."),
    vocab("굳다", "gutda", "இறுகுதல்; கெட்டியாதல்.", "to harden", DREDGING_RELATED, 147,
          "콘크리트가 단단하게 굳었어요.", "Konkeuriteuga dandanhage gudeosseoyo.", "கான்கிரீட் உறுதியாக இறுகிவிட்டது.", "The concrete has hardened firmly."),
    # Page 150: ten pictured water-supply and sewage construction terms.
    vocab("땅을 파다(터파기)", "ttangeul pada (teopagi)", "நிலத்தைத் தோண்டுதல்.", "to excavate the ground", WATER, 150,
          "관을 설치하려고 땅을 파요.", "Gwaneul seolchiharyeogo ttangeul payo.", "குழாயைப் பொருத்துவதற்காக நிலத்தைத் தோண்டுகிறோம்.", "We dig the ground to install the pipes."),
    vocab("관을 배치하다", "gwaneul baechihada", "குழாய்களை அமைத்தல்.", "to place the pipes", WATER, 150,
          "땅속에 관을 배치해요.", "Ttangsoge gwaneul baechihaeyo.", "நிலத்தடியில் குழாய்களை அமைக்கிறோம்.", "We place the pipes underground.", "medium"),
    vocab("관을 연결하다", "gwaneul yeongyeolhada", "குழாய்களை இணைத்தல்.", "to connect the pipes", WATER, 150,
          "두 사람이 관을 연결해요.", "Du sarami gwaneul yeongyeolhaeyo.", "இருவர் சேர்ந்து குழாய்களை இணைக்கிறார்கள்.", "Two people connect the pipes."),
    vocab("채우다", "chaeuda", "நிரப்புதல்.", "to fill up", WATER, 150,
          "통에 물을 가득 채워요.", "Tonge mureul gadeuk chaewoyo.", "கொள்கலனில் தண்ணீரை முழுமையாக நிரப்புகிறேன்.", "I fill the container up with water."),
    vocab("메우다", "meuda", "குழியை மூடி நிரப்புதல்.", "to fill in", WATER, 150,
          "흙으로 구덩이를 메워요.", "Heulgeuro gudeongireul mewoyo.", "மண்ணால் குழியை மூடி நிரப்புகிறேன்.", "I fill in the pit with soil.", "medium"),
    vocab("다지다", "dajida", "அழுத்தி இறுக்குதல்.", "to compact", WATER, 150,
          "롤러로 길을 다져요.", "Rolleoro gireul dajyeoyo.", "ரோலரால் பாதையை அழுத்தி இறுக்குகிறோம்.", "We compact the road with a roller.", "medium"),
    vocab("흙을 깎다(절토)", "heulgeul kkakda (jeolto)", "மண்ணை வெட்டி எடுத்தல்.", "to cut the soil", WATER, 150,
          "굴착기로 언덕의 흙을 깎아요.", "Gulchakgiro eondeogui heulgeul kkakkayo.", "அகழ்வு இயந்திரத்தால் மேட்டின் மண்ணை வெட்டி எடுக்கிறோம்.", "We cut the soil of the hill with an excavator.", "medium"),
    vocab("흙을 쌓다(성토)", "heulgeul ssata (seongto)", "மண்ணைக் குவித்தல்.", "to pile the soil", WATER, 150,
          "낮은 곳에 흙을 쌓아요.", "Najeun gose heulgeul ssaayo.", "தாழ்வான இடத்தில் மண்ணைக் குவிக்கிறோம்.", "We pile soil in the low area.", "medium"),
    vocab("균열이 생기다", "gyunyeori saenggida", "விரிசல் ஏற்படுதல்.", "to have cracks", WATER, 150,
          "오래된 관에 균열이 생겼어요.", "Oraedoen gwane gyunyeori saenggyeosseoyo.", "பழைய குழாயில் விரிசல் ஏற்பட்டுள்ளது.", "The old pipe has cracks.", "medium"),
    vocab("누수가 발생하다", "nusuga balsaenghada", "நீர்க்கசிவு ஏற்படுதல்.", "to have leaks", WATER, 150,
          "관이 깨져서 누수가 발생했어요.", "Gwani kkaejyeoseo nusuga balsaenghaesseoyo.", "குழாய் உடைந்ததால் நீர்க்கசிவு ஏற்பட்டது.", "The pipe broke, so there was a leak.", "medium"),
    # Page 150: seven related words in the blue strip.
    vocab("주위", "juwi", "சுற்றுப்புறம்.", "surroundings", WATER_RELATED, 150,
          "작업장 주위를 정리하세요.", "Jageopjang juwireul jeongnihaseyo.", "வேலை இடத்தின் சுற்றுப்புறத்தை ஒழுங்குபடுத்துங்கள்.", "Tidy up the surroundings of the workplace."),
    vocab("가까이", "gakkai", "அருகில்.", "nearby", WATER_RELATED, 150,
          "위험하니까 가까이 오지 마세요.", "Wiheomhanikka gakkai oji maseyo.", "ஆபத்தானது; அருகில் வராதீர்கள்.", "It is dangerous, so do not come near."),
    vocab("제자리", "jejari", "உரிய இடம்.", "in place", WATER_RELATED, 150,
          "공구를 제자리에 놓으세요.", "Gonggureul jejarie noeuseyo.", "கருவிகளை உரிய இடத்தில் வையுங்கள்.", "Put the tools back in place."),
    vocab("너비", "neobi", "அகலம்.", "width", WATER_RELATED, 150,
          "관의 너비를 재 보세요.", "Gwanui neobireul jae boseyo.", "குழாயின் அகலத்தை அளந்து பாருங்கள்.", "Measure the width of the pipe."),
    vocab("되메우기", "doemeugi", "குழியை மீண்டும் நிரப்புதல்.", "backfilling", WATER_RELATED, 150,
          "되메우기 전에 관을 확인해요.", "Doemeugi jeone gwaneul hwaginhaeyo.", "குழியை மீண்டும் நிரப்புவதற்கு முன் குழாயைச் சரிபார்க்கிறேன்.", "I check the pipe before backfilling.", "medium"),
    vocab("진행되다", "jinhaengdoeda", "முன்னேறுதல்; நடத்தல்.", "to have progressed", WATER_RELATED, 150,
          "공사가 잘 진행되고 있어요.", "Gongsaga jal jinhaengdoego isseoyo.", "கட்டுமானப் பணி நன்றாக நடைபெறுகிறது.", "The construction is progressing well.", "medium"),
    vocab("핸드 램머", "haendeu raemmeo", "மண் இறுக்கும் கைக்கருவி.", "hand rammer", WATER_RELATED, 150,
          "좁은 곳은 핸드 램머로 다져요.", "Jobeun goseun haendeu raemmeoro dajyeoyo.", "குறுகிய இடத்தை மண் இறுக்கும் கைக்கருவியால் அழுத்தி இறுக்குகிறேன்.", "I compact narrow places with a hand rammer.", "medium"),
]

category_descriptions = {
    DREDGING: "Eleven pictured materials and actions for dredging streams and waterways on page 147.",
    DREDGING_RELATED: "Fourteen useful words printed in the page 147 related-word strip.",
    WATER: "Ten pictured steps and problems in water-supply and sewage construction on page 150.",
    WATER_RELATED: "Seven useful words printed in the page 150 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    DREDGING: "dredging",
    DREDGING_RELATED: "dredging-related-words",
    WATER: "water-supply-sewage",
    WATER_RELATED: "water-supply-sewage-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch44-v{item_index:03d}",
        "chapter": 44,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-44/vocabulary/items/ch44-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-44", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "should-and-will-ayagess",
        "koreanPattern": "-아야겠/어야겠-",
        "tamilTitle": "‘செய்ய வேண்டும்’ என்ற முடிவைச் சொல்லும் -아야겠/어야겠-",
        "beginnerSummaryTamil": "பேசுபவர் தன் எண்ணத்தை அடிப்படையாகக் கொண்டு, ஒரு சூழல் ‘இப்படி இருக்க வேண்டும்’ அல்லது ‘இதைச் செய்ய வேண்டும் போலிருக்கிறது’ என்று ஊகிக்கும்போது வினைச்சொல் அல்லது பெயரடையுடன் -아야겠/어야겠- சேர்க்கப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "ㅏ, ㅗ உள்ள வேர்கள்",
                "formula": "ㅏ, ㅗ → -아야겠- · 파다 → 파야겠어요",
                "explanationTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ என்றால் -아야겠- சேர்க்கவும். 파다 போன்ற சொற்களில் இரண்டு ㅏ ஒன்றாகச் சுருங்கும்.",
            },
            {
                "titleTamil": "ㅓ, ㅜ, ㅣ போன்ற வேர்கள்",
                "formula": "ㅓ, ㅜ, ㅣ… → -어야겠- · 섞다 → 섞어야겠어요",
                "explanationTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ, ㅗ அல்லாமல் வேறு எழுத்து என்றால் -어야겠- சேர்க்கவும்.",
            },
            {
                "titleTamil": "하다 வினைச்சொற்கள்",
                "formula": "하다 → -해야겠- · 처리하다 → 처리해야겠어요",
                "explanationTamil": "하다 என்று முடியும் சொற்களில் 하다 என்பது 해야겠- என மாறும்.",
            },
            {
                "titleTamil": "பேசுபவரின் உறுதியான முடிவு",
                "formula": "가 보다 → 가 봐야겠어요",
                "explanationTamil": "வினைச்சொல்லுடன் சேரும்போது ‘நான் இதைச் செய்தே ஆக வேண்டும்’ என்ற பேசுபவரின் வலுவான மன உறுதியையும் குறிக்கும்.",
            },
        ],
        "examples": [
            {
                "korean": "작업장에 냄새가 좀 심해서 창문을 열어야겠어요.",
                "romanization": "Jageopjange naemsaega jom simhaeseo changmuneul yeoreoyagesseoyo.",
                "tamilMeaning": "வேலை இடத்தில் வாசனை சற்று கடுமையாக இருப்பதால் ஜன்னலைத் திறக்க வேண்டும்.",
                "source": "textbook",
                "sourcePage": 148,
            },
            {
                "korean": "유수프 씨, 콘크리트 타설 전에 철근을 결속해야겠어요.",
                "romanization": "Yusupeu ssi, konkeuriteu taseol jeone cheolgeuneul gyeolsokhaeyagesseoyo.",
                "tamilMeaning": "யூசுஃப், கான்கிரீட் ஊற்றுவதற்கு முன் இரும்புக் கம்பிகளைக் கட்ட வேண்டும்.",
                "source": "textbook",
                "sourcePage": 148,
            },
            {
                "korean": "가: 내일 새벽에 출근해야 돼요. · 나: 그래요? 오늘 일찍 자야겠네요.",
                "romanization": "Ga: Naeil saebyeoge chulgeunhaeya dwaeyo. · Na: Geuraeyo? Oneul iljjik jayagenneyo.",
                "tamilMeaning": "அ: நாளை விடியற்காலையில் வேலைக்குச் செல்ல வேண்டும். · ஆ: அப்படியா? இன்று சீக்கிரம் தூங்க வேண்டும் போலிருக்கிறதே.",
                "source": "textbook",
                "sourcePage": 148,
            },
            {
                "korean": "재고 정리할 사람이 부족하니까 제가 가 봐야겠어요.",
                "romanization": "Jaego jeongnihal sarami bujokhanikka jega ga bwayagesseoyo.",
                "tamilMeaning": "சரக்கு இருப்பை ஒழுங்குபடுத்த ஆட்கள் போதவில்லை; அதனால் நான் போய்ப் பார்க்கத்தான் வேண்டும்.",
                "source": "textbook",
                "sourcePage": 148,
            },
        ],
        "tipTamil": "-아야/어야 되다 பொதுவான கட்டாயத்தைச் சொல்லும்; -아야겠어요/어야겠어요 சூழலைப் பார்த்து பேசுபவர் எடுத்த முடிவு என்ற உணர்வைத் தரும்.",
        "sourcePages": [148],
    },
    {
        "id": "purpose-extent-dorok",
        "koreanPattern": "-도록",
        "tamilTitle": "நோக்கம் அல்லது அளவைக் காட்டும் -도록",
        "beginnerSummaryTamil": "பின்வரும் செயலை ‘எதற்காக’ அல்லது ‘எந்த அளவுக்கு’ செய்கிறோம் என்பதைக் காட்ட -도록 பயன்படுகிறது. இது பெரும்பாலும் வினைச்சொல்லுடன் சேரும்; தமிழில் ‘…படி’, ‘…வதற்காக’, ‘…வண்ணம்’ என்று சொல்லலாம்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -도록",
                "formula": "보이다 → 보이도록 · 다니다 → 다니도록",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -도록 சேர்க்கவும். வேரில் இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் வடிவம் மாறாது.",
            },
            {
                "titleTamil": "ஒன்று நடக்காதபடி",
                "formula": "생기지 않다 → 생기지 않도록",
                "explanationTamil": "ஒன்று நடக்காமல் தடுப்பது நோக்கமாக இருந்தால் -지 않도록 பயன்படுத்தவும்.",
            },
        ],
        "examples": [
            {
                "korean": "누수가 생기지 않도록 관을 잘 연결해야 돼요.",
                "romanization": "Nusuga saenggiji antorok gwaneul jal yeongyeolhaeya dwaeyo.",
                "tamilMeaning": "நீர்க்கசிவு ஏற்படாதபடி குழாய்களை நன்றாக இணைக்க வேண்டும்.",
                "source": "textbook",
                "sourcePage": 151,
            },
            {
                "korean": "앞이 잘 보이도록 지게차에 물건을 높이 쌓지 마세요.",
                "romanization": "Api jal boidorok jigechae mulgeoneul nopi ssachi maseyo.",
                "tamilMeaning": "முன்பக்கம் நன்றாகத் தெரியும்படி ஃபோர்க்லிஃப்டில் பொருட்களை உயரமாக அடுக்காதீர்கள்.",
                "source": "textbook",
                "sourcePage": 151,
            },
            {
                "korean": "사람들이 안전하게 다니도록 작업장 주위를 정리하겠습니다.",
                "romanization": "Saramdeuri anjeonhage danidorok jageopjang juwireul jeongnihagesseumnida.",
                "tamilMeaning": "மக்கள் பாதுகாப்பாக நடமாடும்படி வேலை இடத்தின் சுற்றுப்புறத்தை ஒழுங்குபடுத்துகிறேன்.",
                "source": "textbook",
                "sourcePage": 151,
            },
        ],
        "tipTamil": "않도록 எழுத்தில் ㅎ + ㄷ; பேச்சில் [안토록] என்று ㅌ ஒலியாகக் கேட்கும்.",
        "sourcePages": [151],
    },
]

source_limitations = [
    "Tracks 243, 244, 245, 246, and 247 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Conversation completion, picture conversations, grammar exercises, matching, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The page 149 English translation prints “difficut” for “difficult”; the printed spelling is kept in the textbook English and noted beside the dialogue.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 44,
    "slug": "chapter-44",
    "title": "토목 시공",
    "englishTitle": "Civil Engineering",
    "description": "Learn vocabulary for dredging and for building water-supply and sewage systems, say what should be done with -아야겠/어야겠- and why with -도록, and read about Korea's large-scale civil engineering.",
    "heroImage": "/images/chapter-44/hero-civil-engineering.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "누수가 발생하지 않도록 관을 잘 연결해야 돼요.",
        "romanization": "Nusuga balsaenghaji antorok gwaneul jal yeongyeolhaeya dwaeyo.",
        "tamilMeaning": "நீர்க்கசிவு ஏற்படாதபடி குழாய்களை நன்றாக இணைக்க வேண்டும்.",
        "englishMeaning": "You have to connect the pipes well so that no leaks occur.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 146–155",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 146–155. The source-book sidecar preserves the opener and objectives, the page 147 dredging vocabulary and unanswered conversation task, the page 150 water-supply and sewage vocabulary and unanswered picture conversations, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the large-scale civil engineering article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(146, 156)),
        "limitations": source_limitations,
    },
    "categories": categories,
    "vocabulary": vocabulary,
}


SPEAK_TAMIL = "கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."
ANSWER_INSTRUCTIONS = text(
    learnerEnglish="Answer the questions using the conversation.",
    learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்.",
)

pages = []
pages.append(page(1, 146,
    text("토목 시공", "Civil Engineering", learnerTamil="சிவில் பொறியியல் கட்டுமானம்"),
    [
        block("chapter-opening", "chapter-intro", text("토목 시공", "Civil Engineering", learnerTamil="சிவில் பொறியியல் கட்டுமானம்"), 1, 146,
            illustration=illustration("hero-civil-engineering.webp", "Printed page 146 Chapter 44 opener showing two excavators beside a long trench with buried pipes on a city street, plus two speech bubbles about installing a water pipe."),
            paragraphs=[
                text("문법: -아야겠/어야겠- · -도록", learnerEnglish="Grammar: -아야겠/어야겠- · -도록"),
                text("준설 관련 어휘", "Vocabulary Related to Dredging", learnerTamil="தூர்வாருதல் தொடர்பான சொற்கள்"),
                text("상하수도 시공 관련 어휘", "Vocabulary Related to Water Supply and Sewage Systems Construction", learnerTamil="குடிநீர், கழிவுநீர் அமைப்புக் கட்டுமானம் தொடர்பான சொற்கள்"),
                text("문화와 정보: 한국의 대규모 토목 공사", "Culture & Information: Korea's Large-scale Civil Engineering Construction", learnerTamil="கலாச்சாரமும் தகவலும்: கொரியாவின் பெரிய அளவிலான சிவில் பொறியியல் பணிகள்"),
            ],
            examples=[
                text("상수도관을 설치할 때 뭘 주의해야 돼요?", learnerEnglish="What should we be careful about when installing a water pipe?", learnerTamil="குடிநீர்க் குழாயைப் பொருத்தும்போது எதில் கவனமாக இருக்க வேண்டும்?"),
                text("누수가 발생하지 않도록 관을 잘 연결해야 돼요.", learnerEnglish="You have to connect the pipes well so that no leaks occur.", learnerTamil="நீர்க்கசிவு ஏற்படாதபடி குழாய்களை நன்றாக இணைக்க வேண்டும்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 146,
            paragraphs=[
                text("준설 작업에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about dredging work.", learnerTamil="தூர்வாரும் வேலையைப் பற்றி கேட்டு பதிலளிக்க முடியும்."),
                text("상하수도 시공 과정에 대해 말할 수 있다.", "Can talk about the process of constructing water supply and sewage systems.", learnerTamil="குடிநீர், கழிவுநீர் அமைப்புகளைக் கட்டும் செயல்முறையைப் பற்றி பேச முடியும்."),
            ]),
    ]))

pages.append(page(2, 147,
    text("어휘 1 · 준설", "VOCABULARY 1 · Dredging", learnerTamil="சொற்கள் 1 · தூர்வாருதல்"),
    [
        block("dredging-vocabulary", "vocabulary", text("준설 관련 어휘", "Dredging", learnerTamil="தூர்வாருதல் தொடர்பான சொற்கள்"), 2, 147,
            illustration=illustration("vocabulary/dredging.webp", "Printed page 147 eleven pictured terms for sediment, waterways, dredging, scooping, removing, suction, spraying, and draining."),
            vocabularyIds=[f"ch44-v{i:03d}" for i in range(1, 12)]),
        block("dredging-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 147,
            source_note="The blue strip below the page 147 vocabulary contains fourteen related words.",
            vocabularyIds=[f"ch44-v{i:03d}" for i in range(12, 26)]),
        block("dredging-conversation-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 2, 147,
            illustration=illustration("practice/dredging-conversations.webp", "Printed page 147 four-item word bank, one completed example, and three unanswered conversations about a stream."),
            examples=[text("가: 침전물이 많은데 어떻게 할까요?\n나: 흡입 호스로 빨아들입시다.", learnerEnglish="A: There is a lot of silt. What shall we do?\nB: Let’s suck it up with a suction hose.", learnerTamil="அ: அடிப்படிவு அதிகமாக உள்ளது; என்ன செய்யலாம்?\nஆ: உறிஞ்சும் ஹோஸ் குழாயால் உறிஞ்சி எடுப்போம்.")],
            activities=[activity("dredging-conversation-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("퍼내다", learnerEnglish="to excavate; to scoop out", learnerTamil="அள்ளி வெளியேற்றுதல்"),
                    text("제거하다", learnerEnglish="to remove", learnerTamil="அகற்றுதல்"),
                    text("빨아들이다", learnerEnglish="to suck up", learnerTamil="உறிஞ்சுதல்"),
                    text("뿌리다", learnerEnglish="to spray", learnerTamil="தெளித்தல்"),
                ],
                questions=[
                    question("dredging-conversation-1", text("(1) 가: 하천에 수풀이 많은데 어떻게 할까요?\n나: 수풀을 ____________________.", learnerEnglish="(1) A: There are a lot of bushes in the stream. What shall we do?\nB: ____________________ the bushes.", learnerTamil="(1) அ: ஓடையில் புதர்கள் அதிகமாக உள்ளன; என்ன செய்யலாம்?\nஆ: புதர்களை ____________________.")),
                    question("dredging-conversation-2", text("(2) 가: 하천 바닥이 딱딱한데 어떻게 할까요?\n나: 고압 호스로 물을 ____________________.", learnerEnglish="(2) A: The streambed is hard. What shall we do?\nB: ____________________ water with a high-pressure hose.", learnerTamil="(2) அ: ஓடையின் அடிப்பகுதி கடினமாக உள்ளது; என்ன செய்யலாம்?\nஆ: உயர் அழுத்த ஹோஸ் குழாயால் தண்ணீரை ____________________.")),
                    question("dredging-conversation-3", text("(3) 가: 하천 바닥에 토사가 많이 쌓였는데 어떻게 할까요?\n나: 토사를 ____________________.", learnerEnglish="(3) A: A lot of sediment has piled up on the streambed. What shall we do?\nB: ____________________ the sediment.", learnerTamil="(3) அ: ஓடையின் அடியில் வண்டல் மண் அதிகமாகப் படிந்துள்ளது; என்ன செய்யலாம்?\nஆ: வண்டல் மண்ணை ____________________.")),
                ],
                note="Only the printed example is complete; the word bank and three conversation blanks remain unanswered.")]),
    ]))

MATCH_BLANK = "________________________________________________________________."
pages.append(page(3, 148,
    text("문법 1 · -아야겠/어야겠-", "GRAMMAR 1 · -아야겠/어야겠-", learnerTamil="இலக்கணம் 1 · -아야겠/어야겠-"),
    [
        block("ayagess-grammar", "grammar", text(korean="-아야겠/어야겠-", learnerEnglish="Grammar: -아야겠/어야겠-", learnerTamil="‘செய்ய வேண்டும்’ என்ற முடிவைச் சொல்லும் -아야겠/어야겠-"), 3, 148,
            illustration=illustration("grammar/ayagess-pattern.webp", "Printed page 148 explanation, conjugation table, and examples for -아야겠/어야겠-, with a tip on expressing the speaker's strong will."),
            paragraphs=[
                text("‘-아야겠/어야겠-’은 동사, 형용사에 붙어 말하는 사람의 생각을 근거로 상황이 어떻게 되어야 할 것이라고 추측함을 나타낸다.", "‘-아야겠/어야겠-’ is attached to verbs and adjectives to indicate a supposition based on the speaker's thoughts about how a situation should be.", learnerTamil="‘-아야겠/어야겠-’ வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, பேசுபவரின் எண்ணத்தை அடிப்படையாகக் கொண்டு ஒரு சூழல் எப்படி இருக்க வேண்டும் என்று ஊகிப்பதைக் காட்டுகிறது."),
                text("ㅏ, ㅗ 뒤에는 -아야겠-, ㅓ, ㅜ, ㅣ… 뒤에는 -어야겠-, -하다는 -해야겠-을 사용한다. 파다 → 파야겠어요 · 섞다 → 섞어야겠어요 · 처리하다 → 처리해야겠어요", learnerEnglish="Use -아야겠- after ㅏ or ㅗ, -어야겠- after ㅓ, ㅜ, ㅣ and other vowels, and -해야겠- for -하다 verbs.", learnerTamil="ㅏ, ㅗ-க்குப் பின் -아야겠-; ㅓ, ㅜ, ㅣ போன்றவற்றுக்குப் பின் -어야겠-; -하다 சொற்களுக்கு -해야겠- பயன்படுத்தவும்."),
                text("‘-아야겠/어야겠-’은 동사에 붙어 말하는 사람의 강한 의지를 나타낸다.", "‘-아야겠/어야겠-’ is attached to verbs to express the speaker's strong will.", learnerTamil="‘-아야겠/어야겠-’ வினைச்சொல்லுடன் சேர்ந்து பேசுபவரின் வலுவான மன உறுதியையும் காட்டுகிறது."),
            ],
            examples=[
                text("작업장에 냄새가 좀 심해서 창문을 열어야겠어요.", learnerEnglish="The smell in the workplace is rather strong, so we should open the window.", learnerTamil="வேலை இடத்தில் வாசனை சற்று கடுமையாக இருப்பதால் ஜன்னலைத் திறக்க வேண்டும்."),
                text("유수프 씨, 콘크리트 타설 전에 철근을 결속해야겠어요.", learnerEnglish="Yusuf, we should tie the rebar before pouring the concrete.", learnerTamil="யூசுஃப், கான்கிரீட் ஊற்றுவதற்கு முன் இரும்புக் கம்பிகளைக் கட்ட வேண்டும்."),
                text("가: 내일 새벽에 출근해야 돼요.\n나: 그래요? 오늘 일찍 자야겠네요.", learnerEnglish="A: I have to go to work at dawn tomorrow.\nB: Really? You should go to bed early tonight.", learnerTamil="அ: நாளை விடியற்காலையில் வேலைக்குச் செல்ல வேண்டும்.\nஆ: அப்படியா? இன்று சீக்கிரம் தூங்க வேண்டும் போலிருக்கிறதே."),
                text("재고 정리할 사람이 부족하니까 제가 가 봐야겠어요.", learnerEnglish="There aren’t enough people to organize the inventory, so I’d better go.", learnerTamil="சரக்கு இருப்பை ஒழுங்குபடுத்த ஆட்கள் போதவில்லை; அதனால் நான் போய்ப் பார்க்கத்தான் வேண்டும்."),
            ]),
        block("ayagess-conversation-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 148,
            illustration=illustration("practice/ayagess-conversations.webp", "Printed page 148 four-item word bank, one completed example, and three unanswered conversations using -아야겠/어야겠-."),
            examples=[text("가: 준설해야 될 곳이 좀 넓어요.\n나: 그럼 구역을 나눠서 작업해야겠어요.", learnerEnglish="A: The place we have to dredge is rather large.\nB: Then we should divide it into sections and work.", learnerTamil="அ: தூர்வார வேண்டிய இடம் சற்று பரந்ததாக உள்ளது.\nஆ: அப்படியானால் பகுதிகளாகப் பிரித்து வேலை செய்ய வேண்டும்.")],
            activities=[activity("ayagess-conversation-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("퍼내다", learnerEnglish="to excavate; to scoop out", learnerTamil="அள்ளி வெளியேற்றுதல்"),
                    text("미루다", learnerEnglish="to postpone", learnerTamil="ஒத்திவைத்தல்"),
                    text("뿌리다", learnerEnglish="to spray", learnerTamil="தெளித்தல்"),
                    text("작업하다", learnerEnglish="to work", learnerTamil="வேலை செய்தல்"),
                ],
                questions=[
                    question("ayagess-conversation-1", text("(1) 가: 호수 바닥에 침전물이 많이 쌓였네요.\n나: 굴착기로 침전물을 ____________________.", learnerEnglish="(1) A: A lot of silt has piled up on the lake bed.\nB: ____________________ the silt with an excavator.", learnerTamil="(1) அ: ஏரியின் அடியில் அடிப்படிவு அதிகமாகப் படிந்துள்ளதே.\nஆ: அகழ்வு இயந்திரத்தால் அடிப்படிவை ____________________.")),
                    question("ayagess-conversation-2", text("(2) 가: 하천 바닥이 너무 딱딱한데요.\n나: 그럼 고압 호스로 물을 ____________________.", learnerEnglish="(2) A: The streambed is too hard.\nB: Then ____________________ water with a high-pressure hose.", learnerTamil="(2) அ: ஓடையின் அடிப்பகுதி மிகவும் கடினமாக உள்ளது.\nஆ: அப்படியானால் உயர் அழுத்த ஹோஸ் குழாயால் தண்ணீரை ____________________.")),
                    question("ayagess-conversation-3", text("(3) 가: 오늘 하루 종일 비가 온다고 해요.\n나: 그럼 콘크리트 타설을 내일로 ____________________.", learnerEnglish="(3) A: They say it will rain all day today.\nB: Then ____________________ the concrete pouring to tomorrow.", learnerTamil="(3) அ: இன்று நாள் முழுவதும் மழை பெய்யும் என்கிறார்கள்.\nஆ: அப்படியானால் கான்கிரீட் ஊற்றுவதை நாளைக்கு ____________________.")),
                ],
                note="Only the printed example is complete; the word bank and three conversation blanks remain unanswered.")]),
        block("ayagess-matching-practice", "activity", text("[보기]와 같이 알맞은 것을 연결하고 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல தொடர்புடையவற்றை இணைத்து வாக்கியங்களை எழுதுங்கள்."), 3, 148,
            illustration=illustration("practice/ayagess-matching.webp", "Printed page 148 matching-and-sentence exercise; the source example is connected and the four remaining items are unanswered."),
            examples=[text("[보기] 주문량이 많다 → 작업을 서두르다\n주문량이 많으니까 작업을 서둘러야겠어요.", learnerEnglish="[Example] the order quantity is high → hurry the work\nThe order quantity is high, so we should hurry with the work.", learnerTamil="[எடுத்துக்காட்டு] ஆர்டர் அளவு அதிகமாக இருத்தல் → வேலையை விரைவுபடுத்துதல்\nஆர்டர் அளவு அதிகமாக இருப்பதால் வேலையை விரைவுபடுத்த வேண்டும்.")],
            activities=[activity("ayagess-matching-sentences", "matching",
                text("[보기]와 같이 알맞은 것을 연결하고 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல தொடர்புடையவற்றை இணைத்து வாக்கியங்களை எழுதுங்கள்."),
                prompt_items=[
                    text("(1) 자재가 부족하다", learnerEnglish="(1) materials are insufficient", learnerTamil="(1) மூலப்பொருட்கள் போதாமல் இருத்தல்"),
                    text("(2) 물이 잘 흐르지 않다", learnerEnglish="(2) the water does not flow well", learnerTamil="(2) தண்ணீர் நன்றாக ஓடாமல் இருத்தல்"),
                    text("(3) 제품이 손상될 수 있다", learnerEnglish="(3) the product can be damaged", learnerTamil="(3) பொருள் சேதமடையக்கூடும்"),
                    text("(4) 물 때문에 작업하기 힘들다", learnerEnglish="(4) it is hard to work because of the water", learnerTamil="(4) தண்ணீரால் வேலை செய்வது கடினமாக இருத்தல்"),
                    text("물부터 빼다", learnerEnglish="drain the water first", learnerTamil="முதலில் தண்ணீரை வெளியேற்றுதல்"),
                    text("하천을 준설하다", learnerEnglish="dredge the stream", learnerTamil="ஓடையைத் தூர்வாருதல்"),
                    text("작업을 서두르다", learnerEnglish="hurry the work (example)", learnerTamil="வேலையை விரைவுபடுத்துதல் (எடுத்துக்காட்டு)"),
                    text("창고에서 가져오다", learnerEnglish="bring from the storage room", learnerTamil="கிடங்கிலிருந்து கொண்டு வருதல்"),
                    text("완충재로 포장하다", learnerEnglish="pack with cushioning material", learnerTamil="அதிர்ச்சி தணிக்கும் பொருளால் பொதிதல்"),
                ],
                questions=[
                    question(f"ayagess-matching-sentence-{n}", text(f"({n}) {MATCH_BLANK}", learnerEnglish=f"({n}) {MATCH_BLANK}", learnerTamil=f"({n}) {MATCH_BLANK}"))
                    for n in range(1, 5)
                ],
                note="The two columns are listed in printed order. The printed example is complete; the remaining four matches and sentences are unanswered.")]),
    ]))

pages.append(page(4, 149,
    text("대화 1 · 준설", "CONVERSATION 1 · Dredging", learnerTamil="உரையாடல் 1 · தூர்வாருதல்"),
    [
        block("dredging-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 149,
            source_note="Printed audio track 243; no playable recording was supplied or found. The page prints “difficut” for “difficult” in the third line; the printed spelling is kept.",
            illustration=illustration("conversation/dredging-dialogue.webp", "Printed page 149 conversation between Yusuf and a foreman about bushes, sediment, and hard soil at a stream they are about to dredge."),
            audio={"track": 243, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("여기가 오늘 준설 작업을 할 곳이에요?", "Is this the place where we will do the dredging work today?", learnerTamil="இன்று தூர்வாரும் வேலை செய்யப் போகும் இடம் இதுதானா?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("네. 하천에 토사가 많이 쌓여서 물이 잘 흐르지 못하네요. 시간이 많이 걸리겠어요. 어서 물부터 뺍시다.", "Yes. There’s a lot of sediment piled up in the stream, so the water isn’t flowing well. This will take a long time. Let’s drain the water first.", learnerTamil="ஆம். ஓடையில் வண்டல் மண் அதிகமாகப் படிந்ததால் தண்ணீர் நன்றாக ஓட முடியவில்லை. நிறைய நேரம் எடுக்கும் போலிருக்கிறது. சீக்கிரம் முதலில் தண்ணீரை வெளியேற்றுவோம்.")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("반장님, 수풀 때문에 작업하기 힘들 것 같아요. 물을 빼기 전에 굴착기로 수풀을 먼저 제거해야겠어요.", "Banjangnim, it seems like it will be difficut to work because of the bushes. We should remove the bushes with an excavator before draining the water.", learnerTamil="மேற்பார்வையாளரே, புதர்களால் வேலை செய்வது கடினமாக இருக்கும் போலிருக்கிறது. தண்ணீரை வெளியேற்றுவதற்கு முன் அகழ்வு இயந்திரத்தால் முதலில் புதர்களை அகற்ற வேண்டும்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("그렇게 하죠. 그다음에 흡입 호스로 토사를 빨아들이는 게 좋겠어요.", "Let’s do that. Then it’s better to suck the sediment with a suction hose.", learnerTamil="அப்படியே செய்வோம். அதன் பிறகு உறிஞ்சும் ஹோஸ் குழாயால் வண்டல் மண்ணை உறிஞ்சி எடுப்பது நல்லது.")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("그리고 반장님, 그동안 비가 많이 안 와서 저쪽은 흙이 딱딱하게 굳어 있어요.", "And Banjangnim, it hasn’t rained much lately, so the soil over there is hard.", learnerTamil="மேலும் மேற்பார்வையாளரே, இதுவரை அதிகம் மழை பெய்யாததால் அந்தப் பக்கம் மண் கடினமாக இறுகியுள்ளது.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("그럼 그곳은 고압 호스로 물을 뿌려서 흙을 부드럽게 만듭시다.", "Then, let’s spray water with a high-pressure hose to soften the soil.", learnerTamil="அப்படியானால் அந்த இடத்தில் உயர் அழுத்த ஹோஸ் குழாயால் தண்ணீர் தெளித்து மண்ணை மென்மையாக்குவோம்.")]},
            ]),
        block("dredging-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 149,
            illustration=illustration("practice/dredging-answer-me.webp", "Printed page 149 two unanswered comprehension questions about why the water is not flowing and which task comes first."),
            activities=[activity("dredging-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("dredging-question-1", text("왜 하천의 물이 잘 흐르지 못해요?", "Why isn’t the water in the stream flowing well?", learnerTamil="ஓடையின் தண்ணீர் ஏன் நன்றாக ஓடவில்லை?")),
                    question("dredging-question-2", text("무슨 작업을 가장 먼저 해야 돼요?", "What task should they do first?", learnerTamil="எந்த வேலையை முதலில் செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("dredging-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL), 4, 149,
            illustration=illustration("practice/dredging-speaking.webp", "Printed page 149 completed sample dialogue and two speaking cue sets about a suction hose and a pump, beside a photo of gloved hands connecting a hose."),
            examples=[text("가: 토사가 많이 있네요.\n나: 흡입 호스로 토사를 빨아들여야겠어요.\n가: 그럼 제가 가서 호스를 연결할게요.", learnerEnglish="A: There is a lot of sediment.\nB: We should suck up the sediment with a suction hose.\nA: Then I’ll go and connect the hose.", learnerTamil="அ: வண்டல் மண் அதிகமாக உள்ளதே.\nஆ: உறிஞ்சும் ஹோஸ் குழாயால் வண்டல் மண்ணை உறிஞ்சி எடுக்க வேண்டும்.\nஅ: அப்படியானால் நான் போய் ஹோஸ் குழாயை இணைக்கிறேன்.")],
            activities=[activity("dredging-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL),
                prompt_items=[
                    text("토사가 많이 있다 · 흡입 호스 · 토사를 빨아들이다 · 호스를 연결하다", learnerEnglish="there is a lot of sediment · suction hose · suck up the sediment · connect the hose", learnerTamil="வண்டல் மண் அதிகமாக இருத்தல் · உறிஞ்சும் ஹோஸ் குழாய் · வண்டல் மண்ணை உறிஞ்சுதல் · ஹோஸ் குழாயை இணைத்தல்"),
                    text("침전물이 많이 쌓여 있다 · 펌프 · 침전물을 제거하다 · 펌프를 작동시키다", learnerEnglish="a lot of silt has piled up · pump · remove the silt · operate the pump", learnerTamil="அடிப்படிவு அதிகமாகப் படிந்திருத்தல் · பம்ப் · அடிப்படிவை அகற்றுதல் · பம்பை இயக்குதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("hieut-dropping-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 149,
            source_note="Printed audio track 244; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/hieut-dropping.webp", "Printed page 149 pronunciation rule for silent ㅎ before an ending or suffix that starts with a vowel, with five examples."),
            audio={"track": 244, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[text("‘ㅎ’ 뒤에 모음으로 시작된 어미나 접미사가 결합되는 경우에는 ‘ㅎ’을 발음하지 않는다.", "When an ending or a suffix starting with a vowel is attached after ‘ㅎ’, the ‘ㅎ’ is not pronounced.", learnerTamil="‘ㅎ’-க்குப் பின் உயிரெழுத்தில் தொடங்கும் விகுதி அல்லது பின்னொட்டு சேரும்போது ‘ㅎ’ உச்சரிக்கப்படுவதில்லை.")],
            examples=[
                text("(1) 좋아요[조아요] · 낳아[나아] · 놓은[노은]", learnerEnglish="is good · give birth · put (modifier form)", learnerTamil="நன்றாக உள்ளது · பிள்ளை பெற்று · வைத்த"),
                text("(2) 쌓이다[싸이다] · 놓이다[노이다]", learnerEnglish="to be piled up · to be placed", learnerTamil="குவிதல் · வைக்கப்படுதல்"),
            ]),
    ]))

pages.append(page(5, 150,
    text("어휘 2 · 상하수도 시공", "VOCABULARY 2 · Water Supply and Sewage Systems Construction", learnerTamil="சொற்கள் 2 · குடிநீர், கழிவுநீர் அமைப்புக் கட்டுமானம்"),
    [
        block("water-supply-sewage-vocabulary", "vocabulary", text("상하수도 시공 관련 어휘", "Water Supply and Sewage Systems Construction", learnerTamil="குடிநீர், கழிவுநீர் அமைப்புக் கட்டுமானம் தொடர்பான சொற்கள்"), 5, 150,
            source_note="Six construction steps are printed inside an orange frame; four more terms are printed below it.",
            illustration=illustration("vocabulary/water-supply-sewage.webp", "Printed page 150 ten illustrated terms for digging, placing and connecting pipes, filling, compacting, cutting and piling soil, cracks, and leaks."),
            vocabularyIds=[f"ch44-v{i:03d}" for i in range(26, 36)]),
        block("water-supply-sewage-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 150,
            source_note="The blue strip below the page 150 vocabulary contains seven related words.",
            vocabularyIds=[f"ch44-v{i:03d}" for i in range(36, 43)]),
        block("water-supply-picture-conversation-practice", "activity", text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 5, 150,
            illustration=illustration("practice/water-supply-picture-conversations.webp", "Printed page 150 completed example and three pictures beside unanswered conversations about the pipe-laying process."),
            examples=[text("가: 작업 준비가 끝났어요.\n나: 그럼 먼저 땅을 파세요.", learnerEnglish="A: The work preparations are finished.\nB: Then dig the ground first.", learnerTamil="அ: வேலைக்கான தயாரிப்பு முடிந்தது.\nஆ: அப்படியானால் முதலில் நிலத்தைத் தோண்டுங்கள்.")],
            activities=[activity("water-supply-picture-conversation-completion", "open-response",
                text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("water-supply-picture-conversation-1", text("(1) 가: 관을 연결했어요.\n나: 그럼 관 주위를 모래와 자갈로 ____________________.", learnerEnglish="(1) A: I connected the pipes.\nB: Then ____________________ the area around the pipes with sand and gravel.", learnerTamil="(1) அ: குழாய்களை இணைத்துவிட்டேன்.\nஆ: அப்படியானால் குழாயைச் சுற்றி மணலாலும் ஜல்லியாலும் ____________________.")),
                    question("water-supply-picture-conversation-2", text("(2) 가: 채우는 작업이 끝났어요.\n나: 그럼 땅을 다시 ____________________.", learnerEnglish="(2) A: The filling work is finished.\nB: Then ____________________ the ground again.", learnerTamil="(2) அ: நிரப்பும் வேலை முடிந்தது.\nஆ: அப்படியானால் நிலத்தை மீண்டும் ____________________.")),
                    question("water-supply-picture-conversation-3", text("(3) 가: 땅을 다 메웠어요.\n나: 그럼 땅을 ____________________.", learnerEnglish="(3) A: I have filled in all the ground.\nB: Then ____________________ the ground.", learnerTamil="(3) அ: குழியை முழுவதும் மூடி நிரப்பிவிட்டேன்.\nஆ: அப்படியானால் நிலத்தை ____________________.")),
                ],
                note="Only the printed example is complete; the three picture-based blanks remain unanswered.")]),
    ]))

pages.append(page(6, 151,
    text("문법 2 · -도록", "GRAMMAR 2 · -도록", learnerTamil="இலக்கணம் 2 · -도록"),
    [
        block("dorok-grammar", "grammar", text(korean="-도록", learnerEnglish="Grammar: -도록", learnerTamil="நோக்கம் அல்லது அளவைக் காட்டும் -도록"), 6, 151,
            illustration=illustration("grammar/dorok-pattern.webp", "Printed page 151 explanation of -도록 for purpose, extent, or limit, with three examples about leaks, visibility, and safety."),
            paragraphs=[
                text("‘-도록’은 주로 동사에 붙어 뒤 절의 행위에 대한 목적 또는 정도나 한계를 나타낸다.", "‘-도록’ is mainly attached to verbs to indicate the purpose, extent, or limit of the action in the following clause.", learnerTamil="‘-도록’ பெரும்பாலும் வினைச்சொல்லுடன் சேர்ந்து, பின்வரும் பகுதியில் உள்ள செயலின் நோக்கம், அளவு அல்லது எல்லையைக் காட்டுகிறது."),
            ],
            examples=[
                text("누수가 생기지 않도록 관을 잘 연결해야 돼요.", learnerEnglish="You have to connect the pipes well so that no leaks occur.", learnerTamil="நீர்க்கசிவு ஏற்படாதபடி குழாய்களை நன்றாக இணைக்க வேண்டும்."),
                text("앞이 잘 보이도록 지게차에 물건을 높이 쌓지 마세요.", learnerEnglish="Don’t stack things high on the forklift, so that you can see well ahead.", learnerTamil="முன்பக்கம் நன்றாகத் தெரியும்படி ஃபோர்க்லிஃப்டில் பொருட்களை உயரமாக அடுக்காதீர்கள்."),
                text("사람들이 안전하게 다니도록 작업장 주위를 정리하겠습니다.", learnerEnglish="I will tidy up around the workplace so that people can move about safely.", learnerTamil="மக்கள் பாதுகாப்பாக நடமாடும்படி வேலை இடத்தின் சுற்றுப்புறத்தை ஒழுங்குபடுத்துகிறேன்."),
            ]),
        block("dorok-sentence-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 6, 151,
            illustration=illustration("practice/dorok-sentences.webp", "Printed page 151 five-item phrase bank, one completed example, and four unanswered sentence-completion prompts using -도록."),
            examples=[text("원단이 오염되지 않도록 조심해서 옮겨 주세요.", learnerEnglish="Please move the fabric carefully so that it does not get stained.", learnerTamil="துணி அழுக்காகாதபடி கவனமாக நகர்த்துங்கள்.")],
            activities=[activity("dorok-sentence-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("물이 잘 흐르다", learnerEnglish="the water flows well", learnerTamil="தண்ணீர் நன்றாக ஓடுதல்"),
                    text("원사가 변색되지 않다", learnerEnglish="the yarn does not discolor", learnerTamil="நூல் நிறம் மாறாமல் இருத்தல்"),
                    text("원단이 오염되지 않다", learnerEnglish="the fabric does not get stained", learnerTamil="துணி அழுக்காகாமல் இருத்தல்"),
                    text("땅을 메울 때 사용할 수 있다", learnerEnglish="can be used when filling in the ground", learnerTamil="குழியை மூடும்போது பயன்படுத்த முடிதல்"),
                    text("제시간에 작업을 시작할 수 있다", learnerEnglish="can start the work on time", learnerTamil="சரியான நேரத்தில் வேலையைத் தொடங்க முடிதல்"),
                ],
                questions=[
                    question("dorok-sentence-1", text("(1) ____________________ 하천을 준설해야겠어요.", learnerEnglish="(1) We should dredge the stream ____________________.", learnerTamil="(1) ____________________ ஓடையைத் தூர்வார வேண்டும்.")),
                    question("dorok-sentence-2", text("(2) ____________________ 온도 관리에 신경 쓰세요.", learnerEnglish="(2) Pay attention to temperature control ____________________.", learnerTamil="(2) ____________________ வெப்பநிலைக் கட்டுப்பாட்டில் கவனம் செலுத்துங்கள்.")),
                    question("dorok-sentence-3", text("(3) ____________________ 자재를 미리 갖다 놓을게요.", learnerEnglish="(3) I’ll bring the materials in advance ____________________.", learnerTamil="(3) ____________________ மூலப்பொருட்களை முன்கூட்டியே கொண்டு வந்து வைக்கிறேன்.")),
                    question("dorok-sentence-4", text("(4) ____________________ 흙을 수로 가까이에 쌓아 두세요.", learnerEnglish="(4) Pile the soil near the waterway ____________________.", learnerTamil="(4) ____________________ மண்ணைக் கால்வாய்க்கு அருகில் குவித்து வையுங்கள்.")),
                ],
                note="Only the printed example is complete; the phrase bank and four sentence blanks remain unanswered.")]),
        block("dorok-sentence-change-practice", "activity", text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."), 6, 151,
            illustration=illustration("practice/dorok-sentence-changes.webp", "Printed page 151 completed example and four unanswered prompts for rewriting quoted sentences with -도록."),
            examples=[text("“관을 매설할 때 관 너비보다 땅을 넓게 파야 작업자들이 일하기 쉬워요.”\n→ 작업자들이 일하기 쉽도록 땅을 관 너비보다 넓게 파야 돼요.", learnerEnglish="“When burying pipes, the ground must be dug wider than the pipe for the workers to work easily.”\n→ The ground must be dug wider than the pipe so that the workers can work easily.", learnerTamil="“குழாய்களைப் புதைக்கும்போது குழாயின் அகலத்தை விட நிலத்தை அகலமாகத் தோண்டினால்தான் பணியாளர்கள் எளிதாக வேலை செய்ய முடியும்.”\n→ பணியாளர்கள் எளிதாக வேலை செய்யும்படி நிலத்தைக் குழாயின் அகலத்தை விட அகலமாகத் தோண்ட வேண்டும்.")],
            activities=[activity("dorok-sentence-changes", "writing",
                text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."),
                questions=[
                    question("dorok-sentence-change-1", text("(1) “완충재로 꼼꼼하게 포장해야 제품이 손상되지 않아요.”\n→ ____________________.", learnerEnglish="(1) “The product must be packed carefully with cushioning material for it not to be damaged.”\n→ ____________________.", learnerTamil="(1) “அதிர்ச்சி தணிக்கும் பொருளால் கவனமாகப் பொதிந்தால்தான் பொருள் சேதமடையாது.”\n→ ____________________.")),
                    question("dorok-sentence-change-2", text("(2) “다 쓴 공구를 제자리에 둬야 필요할 때 바로 사용할 수 있어요.”\n→ ____________________.", learnerEnglish="(2) “You must put used tools back in place to be able to use them right away when needed.”\n→ ____________________.", learnerTamil="(2) “பயன்படுத்தி முடித்த கருவிகளை உரிய இடத்தில் வைத்தால்தான் தேவைப்படும்போது உடனே பயன்படுத்த முடியும்.”\n→ ____________________.")),
                    question("dorok-sentence-change-3", text("(3) “창고에 있는 재고를 기록해 둬야 재고를 쉽게 파악할 수 있어요.”\n→ ____________________.", learnerEnglish="(3) “You must record the inventory in the storage room to be able to check the stock easily.”\n→ ____________________.", learnerTamil="(3) “கிடங்கில் உள்ள இருப்பைப் பதிவு செய்து வைத்தால்தான் இருப்பை எளிதாக அறிய முடியும்.”\n→ ____________________.")),
                    question("dorok-sentence-change-4", text("(4) “직사광선을 피해서 원사를 보관해야 원사가 상하지 않아요.”\n→ ____________________.", learnerEnglish="(4) “Yarn must be stored away from direct sunlight for it not to be damaged.”\n→ ____________________.", learnerTamil="(4) “நேரடி சூரிய ஒளியைத் தவிர்த்து நூலைச் சேமித்தால்தான் நூல் கெடாது.”\n→ ____________________.")),
                ],
                note="Only the printed example is rewritten; the four remaining sentences are unanswered.")]),
    ]))

pages.append(page(7, 152,
    text("대화 2 · 상하수도 시공", "CONVERSATION 2 · Water Supply and Sewage Systems Construction", learnerTamil="உரையாடல் 2 · குடிநீர், கழிவுநீர் அமைப்புக் கட்டுமானம்"),
    [
        block("water-supply-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 152,
            source_note="Printed audio track 245; no playable recording was supplied or found.",
            illustration=illustration("conversation/water-supply-dialogue.webp", "Printed page 152 conversation between Yusuf and a foreman about backfilling after connecting pipes and compacting with a hand rammer."),
            audio={"track": 245, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("배관 연결 작업이 끝났어요. 이제 되메우기를 하면 될 것 같아요.", "The pipe connection work is done. Now it seems we can start backfilling.", learnerTamil="குழாய் இணைக்கும் வேலை முடிந்தது. இனி குழியை மீண்டும் நிரப்பலாம் என்று நினைக்கிறேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("누수가 발생하지 않도록 잘 연결했지요?", "Did you connect them well to prevent leaks?", learnerTamil="நீர்க்கசிவு ஏற்படாதபடி நன்றாக இணைத்தீர்கள் அல்லவா?")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("네, 다시 확인했어요.", "Yes. I checked again.", learnerTamil="ஆம், மீண்டும் சரிபார்த்தேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("좋아요. 그럼 굴착기로 되메우기가 어느 정도 진행되면 다지기 작업을 시작해 주세요.", "Good. Then once the backfilling with the excavator has progressed to some extent please start compacting.", learnerTamil="நல்லது. அப்படியானால் அகழ்வு இயந்திரத்தால் குழியை நிரப்பும் வேலை ஓரளவு முன்னேறியதும் மண்ணை அழுத்தி இறுக்கும் வேலையைத் தொடங்குங்கள்.")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("반장님, 수로가 좁아서 핸드 램머로 다져야겠는데요?", "Banjangnim, since the waterway is narrow we need to compact it with a hand rammer, right?", learnerTamil="மேற்பார்வையாளரே, கால்வாய் குறுகலாக இருப்பதால் மண் இறுக்கும் கைக்கருவியால்தான் இறுக்க வேண்டும் போலிருக்கிறது, இல்லையா?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("네, 그렇게 하지요. 다지기 작업 전에 돌부터 먼저 제거하고요. 안 그러면 다칠 수 있어요.", "Yes. Let’s do that. Before compacting, we should remove the stones first; otherwise, someone could get hurt.", learnerTamil="ஆம், அப்படியே செய்வோம். மண்ணை இறுக்குவதற்கு முன் முதலில் கற்களை அகற்றுங்கள். இல்லாவிட்டால் காயம் ஏற்படலாம்.")]},
            ]),
        block("water-supply-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 152,
            illustration=illustration("practice/water-supply-answer-me.webp", "Printed page 152 two unanswered comprehension questions about the step after backfilling and what to do before compacting."),
            activities=[activity("water-supply-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("water-supply-question-1", text("되메우기 작업이 끝나면 무엇을 하면 돼요?", "What should they do after the backfilling work is done?", learnerTamil="குழியை மீண்டும் நிரப்பும் வேலை முடிந்ததும் என்ன செய்ய வேண்டும்?")),
                    question("water-supply-question-2", text("땅을 다지기 전에 무엇부터 해야 돼요?", "What should they do first before compacting the ground?", learnerTamil="நிலத்தை அழுத்தி இறுக்குவதற்கு முன் முதலில் என்ன செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("water-supply-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL), 7, 152,
            illustration=illustration("practice/water-supply-speaking.webp", "Printed page 152 completed sample dialogue and two speaking cue sets about pipe installation, beside a photo of an excavator and a pipe in a trench."),
            examples=[text("가: 터파기가 끝났어요. 관을 설치하면 될까요?\n나: 작업하기 쉽도록 땅을 조금 더 파야 돼요.\n가: 네, 알겠습니다.", learnerEnglish="A: The digging is finished. Can we install the pipes?\nB: We have to dig the ground a little more so that it is easy to work.\nA: Yes, understood.", learnerTamil="அ: நிலத்தைத் தோண்டும் வேலை முடிந்தது. குழாய்களைப் பொருத்தலாமா?\nஆ: வேலை செய்ய எளிதாக இருக்கும்படி நிலத்தை இன்னும் கொஞ்சம் தோண்ட வேண்டும்.\nஅ: சரி, புரிந்தது.")],
            activities=[activity("water-supply-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL),
                prompt_items=[
                    text("터파기가 끝나다 · 관을 설치하다 · 작업하기 쉽다 · 땅을 조금 더 파다", learnerEnglish="the digging is finished · install the pipes · easy to work · dig the ground a little more", learnerTamil="தோண்டும் வேலை முடிதல் · குழாய்களைப் பொருத்துதல் · வேலை செய்ய எளிதாக இருத்தல் · நிலத்தை இன்னும் கொஞ்சம் தோண்டுதல்"),
                    text("관을 연결하다 · 되메우기를 하다 · 균열이 생기지 않다 · 관 주위에 자갈을 채우다", learnerEnglish="connect the pipes · do the backfilling · no cracks occur · fill gravel around the pipe", learnerTamil="குழாய்களை இணைத்தல் · குழியை மீண்டும் நிரப்புதல் · விரிசல் ஏற்படாமல் இருத்தல் · குழாயைச் சுற்றி ஜல்லியை நிரப்புதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-feel-so-sorry", "useful-expression", text("미안해서 어떡하죠?", "I feel so sorry.", learnerTamil="மிகவும் வருத்தமாக இருக்கிறது; என்ன செய்வது?"), 7, 152,
            source_note="Printed audio track 246; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/feel-so-sorry.webp", "Printed page 152 useful expression 미안해서 어떡하죠?, meaning ‘I feel so sorry,’ with a short exchange about swapping working hours."),
            audio={"track": 246, "status": "unavailable", "note": AUDIO_NOTE},
            examples=[
                text("가: 내일 나하고 근무시간 좀 바꿔 줄 수 있어요?", "Can you swap working hours with me?", learnerTamil="அ: நாளை என்னுடன் வேலை நேரத்தை மாற்றிக்கொள்ள முடியுமா?"),
                text("나: 내일은 저도 밤에 일이 좀 있는데요. 미안해서 어떡하죠?", "I have some work to do tomorrow night too. I feel so sorry.", learnerTamil="ஆ: நாளை இரவு எனக்கும் கொஞ்சம் வேலை இருக்கிறது. மிகவும் வருத்தமாக இருக்கிறது; என்ன செய்வது?"),
            ]),
    ]))

pages.append(page(8, 153,
    text("문화와 정보 · 한국의 대규모 토목 공사", "CULTURE & INFORMATION · Korea's Large-scale Civil Engineering Construction", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் பெரிய அளவிலான சிவில் பொறியியல் பணிகள்"),
    [
        block("large-scale-civil-engineering-culture", "culture", text("한국의 대규모 토목 공사", "Korea's Large-scale Civil Engineering Construction", learnerTamil="கொரியாவின் பெரிய அளவிலான சிவில் பொறியியல் பணிகள்"), 8, 153,
            illustration=illustration("culture/large-scale-civil-engineering.webp", "Printed page 153 article on Korean civil engineering projects, with a photo of an airplane above a modern terminal building and a photo of a cable-stayed bridge over the sea."),
            paragraphs=[
                text(
                    "토목은 도로, 철도, 공항, 교량, 댐 등 사회 기반 시설을 건설하는 공사를 말하는데 한국은 우수한 기술력을 바탕으로 국내외의 다양한 대규모 토목 공사를 수행해 오고 있습니다. 사막을 녹지로 만들기 위한 20세기 최대 규모의 토목 공사로 ‘사막의 녹색혁명’이라 불리는 리비아의 대수로 공사도 한국의 기술력으로 진행되었습니다.",
                    "Civil engineering refers to the construction of infrastructure such as roads, railways, airports, bridges, and dams. Korea has undertaken various large-scale civil engineering projects both domestically and internationally with its excellent technical capabilities. One notable example is the “Green Revolution in the Desert”, a massive civil engineering project in Libya, which aimed to transform desert areas into green spaces. This project, the largest of its kind in the 20th century, was carried out using Korean technology.",
                    learnerTamil="சிவில் பொறியியல் என்பது சாலை, இரயில்பாதை, விமான நிலையம், பாலம், அணை போன்ற சமூக உள்கட்டமைப்புகளைக் கட்டும் பணியைக் குறிக்கிறது. கொரியா தன் சிறந்த தொழில்நுட்பத் திறனை அடிப்படையாகக் கொண்டு உள்நாட்டிலும் வெளிநாட்டிலும் பல பெரிய சிவில் பொறியியல் பணிகளைச் செய்து வருகிறது. பாலைவனத்தைப் பசுமை நிலமாக மாற்றுவதற்கான 20ஆம் நூற்றாண்டின் மிகப் பெரிய சிவில் பொறியியல் பணியாகிய, ‘பாலைவனத்தின் பசுமைப் புரட்சி’ என்று அழைக்கப்படும் லிபியாவின் பெரிய நீர்வழிக் கட்டுமானமும் கொரியத் தொழில்நுட்பத்தால் நடைபெற்றது.",
                ),
                text(
                    "한국에서도 한국의 지도를 바꿀 정도의 대규모 토목 공사가 여러 차례 이루어졌습니다. 먼저 세계로 통하는 한국의 관문인 ‘인천국제공항’은 대규모 토목 공사로 이루어진 결과물입니다. 인천국제공항은 인천 앞바다에 있던 몇 개의 섬을 간척하여 건설한 동북아시아의 허브 공항입니다. 인천국제공항을 송도국제도시와 연결하는 ‘인천대교’는 수상 교량의 길이가 21.38km나 되는 한국에서 가장 긴 다리입니다. 2009년에 개통된 인천대교는 왕복 6차로로 주탑의 높이가 무려 238.5m에 이르는 한국에서 가장 거대한 사장교입니다.",
                    "In South Korea, several large-scale civil engineering projects have significantly transformed the country’s landscape. One notable example is Incheon International Airport, an airport hub in Northeast Asia, constructed through extensive land reclamation from several islands off the coast of Incheon. The Incheon Bridge (Incheondaegyo), connecting Incheon International Airport to Songdo International City, is the longest bridge in Korea at 21.38 km. Opened in 2009, the Incheon Bridge is the largest cable-stayed bridge in Korea, with a main tower height of 238.5 meters and a total of six lanes going both directions.",
                    learnerTamil="கொரியாவிலும் நாட்டின் வரைபடத்தையே மாற்றும் அளவுக்குப் பெரிய சிவில் பொறியியல் பணிகள் பலமுறை நடந்துள்ளன. முதலாவதாக, உலகத்துடன் இணைக்கும் கொரியாவின் நுழைவாயிலான ‘இஞ்சியோன் சர்வதேச விமான நிலையம்’ பெரிய சிவில் பொறியியல் பணியால் உருவானது. இது இஞ்சியோன் கடற்கரைக்கு அருகிலிருந்த சில தீவுகளைச் சுற்றியுள்ள கடலை நிலமாக மீட்டுக் கட்டப்பட்ட வடகிழக்கு ஆசியாவின் மைய விமான நிலையம். இந்த விமான நிலையத்தை சோங்டோ சர்வதேச நகரத்துடன் இணைக்கும் ‘இஞ்சியோன் பாலம்’ 21.38 கி.மீ. நீளமுள்ள, கொரியாவின் மிக நீளமான பாலம். 2009-இல் திறக்கப்பட்ட இந்தப் பாலம் இரு திசைகளிலும் சேர்த்து 6 வழித்தடங்களும், 238.5 மீட்டர் உயரமான முதன்மைக் கோபுரமும் கொண்ட கொரியாவின் மிகப் பெரிய கம்பித் தாங்கு பாலம்.",
                ),
                text(
                    "2010년에 개통된 거가대교는 부산과 거제를 연결하는 다리입니다. 사장교와 육상터널, 해저침매터널(Submarine immersed tunnel)로 이루어진 총 길이 8.2km의 세계에서 가장 긴 해상 다리 중 하나입니다. 거가대교는 부산과 거제를 연결하는 중요한 교통로로 사용되고 있을 뿐만 아니라 인근 지역 간의 교류를 촉진하는 데도 크게 기여하고 있습니다.",
                    "The Geoga Bridge (Geogadaegyo) opened in 2010, is a bridge connecting Busan and Geoje. It is one of the longest sea bridges in the world, with a total length of 8.2 km, comprising a cable-stayed bridge, an onshore tunnel, and an immersed tunnel below the water. The Geoga Bridge serves as a crucial transportation route between Busan and Geoje, and it also significantly contributes to promoting exchange between the surrounding regions.",
                    learnerTamil="2010-இல் திறக்கப்பட்ட கோகா பாலம் புசானையும் கோஜேயையும் இணைக்கிறது. கம்பித் தாங்கு பாலம், நிலச் சுரங்கப்பாதை, கடலுக்கடியில் அமிழ்த்தி அமைக்கப்பட்ட சுரங்கப்பாதை ஆகியவற்றைக் கொண்ட இது, மொத்தம் 8.2 கி.மீ. நீளமுள்ள, உலகின் மிக நீளமான கடல் பாலங்களில் ஒன்று. இது புசானுக்கும் கோஜேக்கும் இடையிலான முக்கியப் போக்குவரத்துப் பாதையாகப் பயன்படுவதுடன், அருகிலுள்ள பகுதிகளுக்கிடையிலான பரிமாற்றத்தை ஊக்குவிக்கவும் பெரிதும் உதவுகிறது.",
                ),
            ]),
        block("civil-engineering-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 153,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 153 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["dredging-work-conversations", "water-supply-sewage-process", "task-purpose-or-result"],
            paragraphs=[
                text("준설 작업에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about dredging work.", learnerTamil="தூர்வாரும் வேலையைப் பற்றி என்னால் கேட்டு பதிலளிக்க முடியும்."),
                text("상하수도 시공 과정에 대해 말할 수 있다.", "I can talk about the process of constructing water supply and sewage systems.", learnerTamil="குடிநீர், கழிவுநீர் அமைப்புகளைக் கட்டும் செயல்முறையைப் பற்றி என்னால் பேச முடியும்."),
                text("해야 하는 작업의 목적이나 결과를 표현할 수 있다.", "I can express the purpose or result of a task that needs to be done.", learnerTamil="செய்ய வேண்டிய வேலையின் நோக்கத்தையோ விளைவையோ என்னால் வெளிப்படுத்த முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("굴착기입니다.", learnerEnglish="It is an excavator.", learnerTamil="இது ஒரு அகழ்வு இயந்திரம்.")],
        options=[
            option("reading-question-1-option-1", english="① A yellow vehicle with two long forks at the front.", tamil="① முன்பக்கத்தில் இரண்டு நீளமான முட்கரங்கள் உள்ள மஞ்சள் வாகனம்."),
            option("reading-question-1-option-2", english="② A small wheeled machine with a low, wide bucket.", tamil="② தாழ்வான அகலமான வாளி உள்ள சிறிய சக்கர இயந்திரம்."),
            option("reading-question-1-option-3", english="③ A machine on tracks with a long jointed arm.", tamil="③ நீளமான மடிப்புக் கை உள்ள சங்கிலிச் சக்கர இயந்திரம்."),
            option("reading-question-1-option-4", english="④ A truck with its cargo bed raised.", tamil="④ சரக்குத் தொட்டி உயர்த்தப்பட்ட லாரி."),
        ]),
    question("reading-question-2",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-2-option-1", "① 쌓여 있는 토사를 껐어요.", "① I turned off the piled-up sediment.", "① குவிந்திருந்த வண்டல் மண்ணை அணைத்தேன்."),
            option("reading-question-2-option-2", "② 고압 호스로 물을 뿌렸어요.", "② I sprayed water with a high-pressure hose.", "② உயர் அழுத்த ஹோஸ் குழாயால் தண்ணீர் தெளித்தேன்."),
            option("reading-question-2-option-3", "③ 원사 창고의 온도를 준비했어요.", "③ I prepared the temperature of the yarn storage room.", "③ நூல் கிடங்கின் வெப்பநிலையைத் தயார் செய்தேன்."),
            option("reading-question-2-option-4", "④ 비가 와서 덮개로 자재를 뚫었어요.", "④ It rained, so I drilled the materials with a cover.", "④ மழை பெய்ததால் மூடியால் மூலப்பொருட்களைத் துளைத்தேன்."),
        ]),
    question("reading-question-3",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("상수도관에 ____________________이/가 발생했다고 합니다. 상수도관에 균열이 생겨서 물이 새는 것 같습니다.", learnerEnglish="They say ____________________ has occurred in the water pipe. It seems that water is escaping because the water pipe has cracked.", learnerTamil="குடிநீர்க் குழாயில் ____________________ ஏற்பட்டுள்ளதாகச் சொல்கிறார்கள். குழாயில் விரிசல் ஏற்பட்டதால் தண்ணீர் வெளியேறுவது போலிருக்கிறது.")],
        options=[
            option("reading-question-3-option-1", "① 소음", "① noise", "① இரைச்சல்"),
            option("reading-question-3-option-2", "② 먼지", "② dust", "② தூசி"),
            option("reading-question-3-option-3", "③ 누수", "③ leak", "③ நீர்க்கசிவு"),
            option("reading-question-3-option-4", "④ 연기", "④ smoke", "④ புகை"),
        ]),
    question("reading-question-4",
        text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What does the following describe?", learnerTamil="பின்வருவது எதைப் பற்றிய விளக்கம்?"),
        stimulus=[text("물속에 쌓인 모래나 진흙을 파내서 수로를 깨끗하고 깊게 만드는 작업입니다.", learnerEnglish="It is work that digs out sand or mud piled up under water to make a waterway clean and deep.", learnerTamil="தண்ணீருக்குள் படிந்த மணலையோ சேற்றையோ தோண்டி எடுத்து கால்வாயைச் சுத்தமாகவும் ஆழமாகவும் ஆக்கும் வேலை.")],
        options=[
            option("reading-question-4-option-1", "① 준설 작업", "① dredging work", "① தூர்வாரும் வேலை"),
            option("reading-question-4-option-2", "② 도색 작업", "② painting work", "② வண்ணம் பூசும் வேலை"),
            option("reading-question-4-option-3", "③ 선반 작업", "③ lathe work", "③ லேத் இயந்திர வேலை"),
            option("reading-question-4-option-4", "④ 발파 작업", "④ blasting work", "④ வெடி வைத்துத் தகர்க்கும் வேலை"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the text and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("한국은 우수한 기술력을 바탕으로 국내외의 다양한 대규모 토목 공사를 수행해 오고 있습니다. 대표적인 예로 인천 앞바다에 있던 몇 개의 섬을 간척하여 건설한 ‘인천국제공항’을 들 수 있습니다. 그리고 한국에서 가장 거대한 사장교인 왕복 6차로의 ‘인천대교’와 총 길이 8.2km의 세계에서 가장 긴 해상 다리 중 하나인 ‘거가대교’가 있습니다. ‘사막의 녹색혁명’이라 불리는 리비아의 대수로 공사도 한국의 기술력을 잘 보여 주는 예입니다.", learnerEnglish="Korea has carried out various large-scale civil engineering projects at home and abroad on the basis of its excellent technology. A representative example is Incheon International Airport, built by reclaiming land around several islands off the coast of Incheon. There are also the six-lane Incheon Bridge, the largest cable-stayed bridge in Korea, and the Geoga Bridge, one of the longest sea bridges in the world with a total length of 8.2 km. The great waterway construction in Libya, called the ‘Green Revolution in the Desert,’ is another example that shows Korea’s technology well.", learnerTamil="கொரியா தன் சிறந்த தொழில்நுட்பத் திறனை அடிப்படையாகக் கொண்டு உள்நாட்டிலும் வெளிநாட்டிலும் பல பெரிய சிவில் பொறியியல் பணிகளைச் செய்து வருகிறது. இதற்கு முக்கிய உதாரணம், இஞ்சியோன் கடற்கரைக்கு அருகிலிருந்த சில தீவுகளைச் சுற்றியுள்ள கடலை நிலமாக மீட்டுக் கட்டப்பட்ட ‘இஞ்சியோன் சர்வதேச விமான நிலையம்’. மேலும், கொரியாவின் மிகப் பெரிய கம்பித் தாங்கு பாலமான, இரு திசைகளிலும் சேர்த்து 6 வழித்தடங்கள் கொண்ட ‘இஞ்சியோன் பாலம்’, மொத்தம் 8.2 கி.மீ. நீளத்துடன் உலகின் மிக நீளமான கடல் பாலங்களில் ஒன்றான ‘கோகா பாலம்’ ஆகியவை உள்ளன. ‘பாலைவனத்தின் பசுமைப் புரட்சி’ என்று அழைக்கப்படும் லிபியாவின் பெரிய நீர்வழிக் கட்டுமானமும் கொரியாவின் தொழில்நுட்பத் திறனை நன்றாகக் காட்டும் உதாரணம்.")],
        options=[
            option("reading-question-5-option-1", "① 거가대교는 왕복 6차로의 사장교입니다.", "① The Geoga Bridge is a six-lane cable-stayed bridge.", "① கோகா பாலம் இரு திசைகளிலும் சேர்த்து 6 வழித்தடங்கள் கொண்ட கம்பித் தாங்கு பாலம்."),
            option("reading-question-5-option-2", "② 인천국제공항은 사막 위에 세워졌습니다.", "② Incheon International Airport was built on a desert.", "② இஞ்சியோன் சர்வதேச விமான நிலையம் பாலைவனத்தின் மேல் கட்டப்பட்டது."),
            option("reading-question-5-option-3", "③ 인천대교는 세계에서 가장 긴 해상 다리입니다.", "③ The Incheon Bridge is the longest sea bridge in the world.", "③ இஞ்சியோன் பாலம் உலகின் மிக நீளமான கடல் பாலம்."),
            option("reading-question-5-option-4", "④ 리비아의 대수로 건설은 한국의 기술로 이루어졌습니다.", "④ The construction of Libya’s great waterway was achieved with Korean technology.", "④ லிபியாவின் பெரிய நீர்வழிக் கட்டுமானம் கொரியத் தொழில்நுட்பத்தால் நடைபெற்றது."),
        ]),
]
pages.append(page(9, 154,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 154,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 154 EPS-TOPIK reading section with five unanswered questions, four yellow vehicle pictures, and a passage on Korean civil engineering."),
            activities=[activity("eps-topik-reading-questions", "select-one",
                text(learnerEnglish="Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The question 1 picture choices and the underlining in question 2 are preserved in the page illustration; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① A bulldozer pushing a pile of soil over an edge.", tamil="① புல்டோசர் மண் குவியலை விளிம்பில் தள்ளுதல்."),
            option("listening-question-1-option-2", english="② An excavator lowering black pipes beside a trench.", tamil="② அகழ்வு இயந்திரம் பள்ளத்தின் அருகே கருப்புக் குழாய்களை இறக்குதல்."),
            option("listening-question-1-option-3", english="③ An excavator digging a trench while two workers watch.", tamil="③ இரண்டு பணியாளர்கள் பார்த்திருக்க அகழ்வு இயந்திரம் பள்ளம் தோண்டுதல்."),
            option("listening-question-1-option-4", english="④ An excavator cutting into a slope.", tamil="④ அகழ்வு இயந்திரம் சரிவான மேட்டை வெட்டுதல்."),
        ]),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 여기부터 다지세요.", "① Compact from here.", "① இங்கிருந்து அழுத்தி இறுக்குங்கள்."),
            option("listening-question-2-option-2", "② 꼼꼼하게 다지세요.", "② Compact it thoroughly.", "② கவனமாக அழுத்தி இறுக்குங்கள்."),
            option("listening-question-2-option-3", "③ 핸드 램머로 다지세요.", "③ Compact it with a hand rammer.", "③ மண் இறுக்கும் கைக்கருவியால் இறுக்குங்கள்."),
            option("listening-question-2-option-4", "④ 돌을 제거한 후에 다지세요.", "④ Compact it after removing the stones.", "④ கற்களை அகற்றிய பிறகு இறுக்குங்கள்."),
        ]),
    question("listening-question-3",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றி பேசுகிறார்கள்?"),
        options=[
            option("listening-question-3-option-1", "① 작업 도구", "① work tools", "① வேலைக் கருவிகள்"),
            option("listening-question-3-option-2", "② 작업 기간", "② work period", "② வேலைக் காலம்"),
            option("listening-question-3-option-3", "③ 작업 절차", "③ work procedure", "③ வேலை நடைமுறை"),
            option("listening-question-3-option-4", "④ 작업 현장", "④ work site", "④ வேலைத் தளம்"),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 정신 바짝 차려야 돼요.", "① You must stay fully alert.", "① முழுக் கவனத்துடன் இருக்க வேண்டும்."),
            option("listening-question-4-option-2", "② 아직 일이 어렵다고 해요.", "② They say the work is still difficult.", "② வேலை இன்னும் கடினமாக இருப்பதாகச் சொல்கிறார்கள்."),
            option("listening-question-4-option-3", "③ 나머지는 내일 하려고 해요.", "③ I intend to do the rest tomorrow.", "③ மீதியை நாளை செய்ய நினைக்கிறேன்."),
            option("listening-question-4-option-4", "④ 하던 일을 얼른 끝내고 갈게요.", "④ I’ll quickly finish what I was doing and come.", "④ செய்துகொண்டிருந்த வேலையை விரைவாக முடித்துவிட்டு வருகிறேன்."),
        ]),
    question("listening-question-5",
        text("여자가 이어서 할 행동은 무엇입니까?", learnerEnglish="What will the woman do next?", learnerTamil="பெண் அடுத்து என்ன செய்வார்?"),
        options=[
            option("listening-question-5-option-1", "① 토사를 쌓아 놓습니다.", "① She piles up the sediment.", "① வண்டல் மண்ணைக் குவித்து வைப்பார்."),
            option("listening-question-5-option-2", "② 굴착기로 흙을 퍼냅니다.", "② She scoops out the soil with an excavator.", "② அகழ்வு இயந்திரத்தால் மண்ணை அள்ளி வெளியேற்றுவார்."),
            option("listening-question-5-option-3", "③ 수풀을 제거하러 갑니다.", "③ She goes to remove the bushes.", "③ புதர்களை அகற்றச் செல்வார்."),
            option("listening-question-5-option-4", "④ 기사에게 말을 전하러 갑니다.", "④ She goes to pass on the message to the operator.", "④ இயந்திர ஓட்டுநரிடம் செய்தியைச் சொல்லச் செல்வார்."),
        ]),
]

listening_script = [
    text("1. 여: 반장님, 뭐부터 해야 돼요?\n남: 굴착기로 흙부터 깎읍시다.", learnerEnglish="1. Woman: Banjangnim, what should we do first?\nMan: Let’s cut the soil first with an excavator.", learnerTamil="1. பெண்: மேற்பார்வையாளரே, முதலில் என்ன செய்ய வேண்டும்?\nஆண்: முதலில் அகழ்வு இயந்திரத்தால் மண்ணை வெட்டி எடுப்போம்."),
    text("2. 남: 무엇으로 땅을 다질까요?", learnerEnglish="2. Man: What shall we compact the ground with?", learnerTamil="2. ஆண்: எதனால் நிலத்தை அழுத்தி இறுக்கலாம்?"),
    text("3. 여: 관을 모두 설치했는데 이제 땅을 메우면 되지요?\n남: 아니요, 먼저 모래와 자갈로 관 주변을 채우세요.", learnerEnglish="3. Woman: I have installed all the pipes; now we can fill in the ground, right?\nMan: No, first fill the area around the pipes with sand and gravel.", learnerTamil="3. பெண்: குழாய்கள் அனைத்தையும் பொருத்திவிட்டேன்; இனி குழியை மூடலாம் அல்லவா?\nஆண்: இல்லை, முதலில் மணலாலும் ஜல்லியாலும் குழாயைச் சுற்றி நிரப்புங்கள்."),
    text("4. 여: 이따가 저하고 관 연결 작업을 좀 같이 해요.", learnerEnglish="4. Woman: Let’s do the pipe connection work together a little later.", learnerTamil="4. பெண்: சற்று நேரம் கழித்து என்னுடன் சேர்ந்து குழாய் இணைக்கும் வேலையைச் செய்யுங்கள்."),
    text("5. 남: 하천에 토사가 많이 쌓였네요. 얼른 작업을 시작합시다.\n여: 수풀이 많은데 흙을 퍼내기 전에 수풀부터 제거하는 게 어떨까요?\n남: 좋아요. 굴착기 기사님한테 작업을 시작하시라고 전해 주세요.\n여: 네, 바로 갔다 오겠습니다.", learnerEnglish="5. Man: A lot of sediment has piled up in the stream. Let’s start the work quickly.\nWoman: There are many bushes; how about removing the bushes first, before scooping out the soil?\nMan: Good. Please tell the excavator operator to start the work.\nWoman: Yes, I’ll go right away and come back.", learnerTamil="5. ஆண்: ஓடையில் வண்டல் மண் அதிகமாகப் படிந்துள்ளதே. விரைவாக வேலையைத் தொடங்குவோம்.\nபெண்: புதர்கள் அதிகமாக உள்ளன; மண்ணை அள்ளுவதற்கு முன் முதலில் புதர்களை அகற்றினால் எப்படி?\nஆண்: நல்லது. வேலையைத் தொடங்கும்படி அகழ்வு இயந்திர ஓட்டுநரிடம் சொல்லுங்கள்.\nபெண்: சரி, உடனே போய்விட்டு வருகிறேன்."),
]
pages.append(page(10, 155,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 155,
            source_note="Printed audio track 247; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 155 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio={"track": 247, "status": "unavailable", "note": AUDIO_NOTE},
            activities=[activity("eps-topik-listening-questions", "select-one",
                text(learnerEnglish="Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are preserved in the page illustration; no response or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 155,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 155 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 44,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 146–155. The sidecar preserves the opener and objectives, all 42 vocabulary entries from pages 147 and 150, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the large-scale civil engineering article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 243–247 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-44.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-44-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-44.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-44-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
