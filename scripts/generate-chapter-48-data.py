"""Generate Chapter 48 learner data and its verified source-book sidecar.

Run generate-chapter-48-assets.py against the supplied 48.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-48/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-48"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "48.pdf (user-provided source)"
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
            "src": "/images/chapter-48/" + rel,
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
    image_path = f"/images/chapter-48/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 187 and 190.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
SHIP_PARTS = "Parts of a Ship"
HULL = "Hull Surface and Spraying"
EQUIPMENT = "Ship Painting Equipment"
PAINT_RELATED = "Ship Painting Related Words"
SCAFFOLD = "Steel Pipe Scaffold Parts"
DIRECTIONS = "Safety Rope and Directions"
SCAFFOLD_RELATED = "Scaffold Related Words"
vocabulary_source = [
    # Page 187: seven labels around the ship drawing.
    vocab("조타실", "jotasil", "சுக்கான் அறை; கப்பலை இயக்கும் அறை.", "wheelhouse", SHIP_PARTS, 187,
          "선장님은 조타실에 계세요.", "Seonjangnimeun jotasire gyeseyo.", "கேப்டன் சுக்கான் அறையில் இருக்கிறார்.", "The captain is in the wheelhouse.", "medium"),
    vocab("선원실", "seonwonsil", "மாலுமிகள் தங்கும் அறை.", "crew's quarters", SHIP_PARTS, 187,
          "선원실에서 잠깐 쉬었어요.", "Seonwonsireseo jamkkan swieosseoyo.", "மாலுமிகள் தங்கும் அறையில் சிறிது நேரம் ஓய்வெடுத்தேன்.", "I rested in the crew's quarters for a moment.", "medium"),
    vocab("갑판", "gappan", "கப்பல் தளம்.", "deck", SHIP_PARTS, 187,
          "선원들이 갑판을 닦고 있어요.", "Seonwondeuri gappaneul dakgo isseoyo.", "மாலுமிகள் கப்பல் தளத்தைத் துடைத்துக்கொண்டிருக்கிறார்கள்.", "The crew members are wiping the deck.", "medium"),
    vocab("프로펠러", "peuropelleo", "புரொப்பெல்லர்; கப்பலை நகர்த்தும் சுழல்விசிறி.", "propeller", SHIP_PARTS, 187,
          "프로펠러가 돌기 시작했어요.", "Peuropelleoga dolgi sijakhaesseoyo.", "புரொப்பெல்லர் சுழலத் தொடங்கியது.", "The propeller started to turn."),
    vocab("선수부", "seonsubu", "கப்பலின் முன்பகுதி.", "bow section", SHIP_PARTS, 187,
          "선수부부터 검사합시다.", "Seonsububuteo geomsahapsida.", "கப்பலின் முன்பகுதியிலிருந்து ஆய்வைத் தொடங்குவோம்.", "Let's start the inspection from the bow section.", "medium"),
    vocab("중앙부", "jungangbu", "கப்பலின் நடுப்பகுதி.", "midsection", SHIP_PARTS, 187,
          "이 배는 중앙부가 넓어요.", "I baeneun jungangbuga neolbeoyo.", "இந்தக் கப்பலின் நடுப்பகுதி அகலமானது.", "The midsection of this ship is wide.", "medium"),
    vocab("선미부", "seonmibu", "கப்பலின் பின்பகுதி.", "stern section", SHIP_PARTS, 187,
          "선미부에 깃발이 있어요.", "Seonmibue gitbari isseoyo.", "கப்பலின் பின்பகுதியில் கொடி உள்ளது.", "There is a flag on the stern section.", "medium"),
    # Page 187: the hull photo, its heading, and four pictured close-ups.
    vocab("선체", "seonche", "கப்பலின் உடற்பகுதி.", "hull", HULL, 187,
          "선체를 빨간색으로 칠했어요.", "Seonchereul ppalgansaegeuro chilhaesseoyo.", "கப்பலின் உடற்பகுதிக்குச் சிவப்பு வண்ணம் பூசினோம்.", "We painted the hull red.", "medium"),
    vocab("변색", "byeonsaek", "நிற மாற்றம்.", "discoloration", HULL, 187,
          "햇빛 때문에 변색이 생겼어요.", "Haetbit ttaemune byeonsaegi saenggyeosseoyo.", "சூரிய ஒளியால் நிற மாற்றம் ஏற்பட்டுள்ளது.", "Sunlight caused discoloration.", "medium"),
    vocab("분사하다", "bunsahada", "தெளித்தல்.", "to spray", HULL, 187,
          "벽에 물을 분사해요.", "Byeoge mureul bunsahaeyo.", "சுவரில் தண்ணீரைத் தெளிக்கிறேன்.", "I spray water on the wall.", "medium"),
    vocab("균열", "gyunyeol", "விரிசல்.", "crack", HULL, 187,
          "벽에 균열이 있어요.", "Byeoge gyunyeori isseoyo.", "சுவரில் விரிசல் உள்ளது.", "There is a crack in the wall.", "medium"),
    vocab("녹", "nok", "துரு.", "rust", HULL, 187,
          "파이프에 녹이 많아요.", "Paipeue nogi manayo.", "குழாயில் நிறைய துரு உள்ளது.", "There is a lot of rust on the pipe."),
    # Page 187: four pictured pieces of painting equipment.
    vocab("에어 스프레이 건", "eeo seupeurei geon", "காற்றழுத்த வண்ணத் தெளிப்புத் துப்பாக்கி.", "air spray gun", EQUIPMENT, 187,
          "에어 스프레이 건을 깨끗하게 씻으세요.", "Eeo seupeurei geoneul kkaekkeuthage ssiseuseyo.", "காற்றழுத்த வண்ணத் தெளிப்புத் துப்பாக்கியைச் சுத்தமாகக் கழுவுங்கள்.", "Wash the air spray gun clean."),
    vocab("에어리스 스프레이 건", "eeoriseu seupeurei geon", "காற்றில்லா வண்ணத் தெளிப்புத் துப்பாக்கி.", "airless spray gun", EQUIPMENT, 187,
          "에어리스 스프레이 건은 어디에 있어요?", "Eeoriseu seupeurei geoneun eodie isseoyo?", "காற்றில்லா வண்ணத் தெளிப்புத் துப்பாக்கி எங்கே இருக்கிறது?", "Where is the airless spray gun?"),
    vocab("페인트/도료 호스", "peinteu/doryo hoseu", "பெயிண்ட் செல்லும் ஹோஸ் குழாய்.", "paint hose", EQUIPMENT, 187,
          "페인트 호스가 너무 짧아요.", "Peinteu hoseuga neomu jjalbayo.", "பெயிண்ட் ஹோஸ் குழாய் மிகவும் குட்டையாக இருக்கிறது.", "The paint hose is too short."),
    vocab("에어리스 스프레이 펌프", "eeoriseu seupeurei peompeu", "காற்றில்லா வண்ணத் தெளிப்புப் பம்ப்.", "airless spray pump", EQUIPMENT, 187,
          "에어리스 스프레이 펌프를 꺼 주세요.", "Eeoriseu seupeurei peompeureul kkeo juseyo.", "காற்றில்லா வண்ணத் தெளிப்புப் பம்பை நிறுத்துங்கள்.", "Please turn off the airless spray pump."),
    # Page 187: seven related words in the blue strip.
    vocab("물기", "mulgi", "ஈரம்.", "moisture", PAINT_RELATED, 187,
          "수건으로 물기를 닦아요.", "Sugeoneuro mulgireul dakkayo.", "துண்டால் ஈரத்தைத் துடைக்கிறேன்.", "I wipe off the moisture with a towel."),
    vocab("부식", "busik", "உலோக அரிப்பு.", "corrosion", PAINT_RELATED, 187,
          "페인트는 부식을 막아 줘요.", "Peinteuneun busigeul maga jwoyo.", "பெயிண்ட் உலோக அரிப்பைத் தடுக்கிறது.", "Paint prevents corrosion.", "medium"),
    vocab("면적", "myeonjeok", "பரப்பளவு.", "area", PAINT_RELATED, 187,
          "이 방의 면적은 얼마예요?", "I bangui myeonjeogeun eolmayeyo?", "இந்த அறையின் பரப்பளவு எவ்வளவு?", "What is the area of this room?", "medium"),
    vocab("매끄럽다", "maekkeureopda", "வழவழப்பாக இருத்தல்.", "to be smooth", PAINT_RELATED, 187,
          "이 돌은 유리처럼 매끄럽습니다.", "I doreun yuricheoreom maekkeureopseumnida.", "இந்தக் கல் கண்ணாடி போல வழவழப்பாக இருக்கிறது.", "This stone is as smooth as glass.", "medium"),
    vocab("마무리하다", "mamurihada", "நிறைவு செய்தல்; முடித்தல்.", "to finish", PAINT_RELATED, 187,
          "다섯 시까지 일을 마무리하세요.", "Daseot sikkaji ireul mamurihaseyo.", "ஐந்து மணிக்குள் வேலையை முடியுங்கள்.", "Finish the work by five o'clock."),
    vocab("골고루", "golgoru", "எல்லா இடத்திலும் சீராக.", "evenly", PAINT_RELATED, 187,
          "소금을 골고루 뿌리세요.", "Sogeumeul golgoru ppuriseyo.", "உப்பை எல்லா இடத்திலும் சீராகத் தூவுங்கள்.", "Sprinkle the salt evenly.", "medium"),
    vocab("금이 가다", "geumi gada", "விரிசல் விடுதல்.", "to get cracked", PAINT_RELATED, 187,
          "유리컵에 금이 갔어요.", "Yurikeobe geumi gasseoyo.", "கண்ணாடிக் கோப்பையில் விரிசல் விட்டுள்ளது.", "The glass got cracked.", "medium"),
    # Page 190: nine labels around the steel pipe scaffold drawing.
    vocab("안전난간", "anjeonnangan", "பாதுகாப்புத் தடுப்புக் கம்பி.", "safety railing", SCAFFOLD, 190,
          "안전난간에 기대지 마세요.", "Anjeonnangane gidaeji maseyo.", "பாதுகாப்புத் தடுப்புக் கம்பியில் சாயாதீர்கள்.", "Do not lean on the safety railing.", "medium"),
    vocab("장선", "jangseon", "குறுக்குத் தாங்கு குழாய்.", "joist", SCAFFOLD, 190,
          "장선의 길이를 재요.", "Jangseonui girireul jaeyo.", "குறுக்குத் தாங்கு குழாயின் நீளத்தை அளக்கிறேன்.", "I measure the length of the joist.", "medium"),
    vocab("띳장", "ttitjang", "நீளவாட்டுக் கிடைக் குழாய்.", "wale", SCAFFOLD, 190,
          "띳장이 하나 부족해요.", "Ttitjangi hana bujokhaeyo.", "நீளவாட்டுக் கிடைக் குழாய் ஒன்று குறைவாக உள்ளது.", "We are one wale short.", "medium"),
    vocab("작업발판", "jageopbalpan", "வேலை மேடை.", "work platform", SCAFFOLD, 190,
          "작업발판 위에 공구를 두지 마세요.", "Jageopbalpan wie gonggureul duji maseyo.", "வேலை மேடையின் மேல் கருவிகளை வைக்காதீர்கள்.", "Do not leave tools on the work platform."),
    vocab("가새", "gasae", "குறுக்குச்சாய்வுத் தாங்கு குழாய்.", "brace", SCAFFOLD, 190,
          "가새를 두 개 더 가져오세요.", "Gasaereul du gae deo gajyeooseyo.", "இன்னும் இரண்டு குறுக்குச்சாய்வுத் தாங்கு குழாய்களைக் கொண்டு வாருங்கள்.", "Bring two more braces.", "medium"),
    vocab("밑받침 철물", "mitbatchim cheolmul", "அடிப்பகுதி உலோகத் தாங்கி.", "base metal fitting", SCAFFOLD, 190,
          "밑받침 철물은 모두 몇 개예요?", "Mitbatchim cheolmureun modu myeot gaeyeyo?", "அடிப்பகுதி உலோகத் தாங்கிகள் மொத்தம் எத்தனை?", "How many base metal fittings are there in all?", "medium"),
    vocab("밑동잡이", "mitdongjabi", "அடிப்பகுதி நிலைப்படுத்தும் குழாய்.", "base stabilizer", SCAFFOLD, 190,
          "밑동잡이가 단단히 고정됐어요.", "Mitdongjabiga dandanhi gojeongdwaesseoyo.", "அடிப்பகுதி நிலைப்படுத்தும் குழாய் உறுதியாகப் பொருத்தப்பட்டுள்ளது.", "The base stabilizer is firmly fixed.", "medium"),
    vocab("비계기둥", "bigyegidung", "சாரத் தூண்.", "scaffold pole", SCAFFOLD, 190,
          "비계기둥이 똑바로 서 있어요.", "Bigyegidungi ttokbaro seo isseoyo.", "சாரத் தூண் நேராக நிற்கிறது.", "The scaffold pole is standing straight.", "medium"),
    vocab("깔판", "kkalpan", "அடிப்பலகை.", "floorboard", SCAFFOLD, 190,
          "깔판을 바닥에 놓으세요.", "Kkalpaneul badage noeuseyo.", "அடிப்பலகையைத் தரையில் வையுங்கள்.", "Put the floorboard on the ground.", "medium"),
    # Page 190: a safety rope photo and three direction drawings.
    vocab("안전 로프", "anjeon ropeu", "பாதுகாப்புக் கயிறு.", "safety rope", DIRECTIONS, 190,
          "높은 곳에서는 안전 로프를 사용해요.", "Nopeun goseseoneun anjeon ropeureul sayonghaeyo.", "உயரமான இடங்களில் பாதுகாப்புக் கயிற்றைப் பயன்படுத்துகிறோம்.", "We use a safety rope in high places."),
    vocab("수평", "supyeong", "கிடைமட்டம்.", "horizontal", DIRECTIONS, 190,
          "책상이 수평이 아니에요.", "Chaeksangi supyeongi anieyo.", "மேசை கிடைமட்டமாக இல்லை.", "The desk is not level.", "medium"),
    vocab("수직", "sujik", "செங்குத்து.", "vertical", DIRECTIONS, 190,
          "선을 수직으로 그리세요.", "Seoneul sujigeuro geuriseyo.", "கோட்டைச் செங்குத்தாக வரையுங்கள்.", "Draw the line vertically.", "medium"),
    vocab("대각선", "daegakseon", "மூலைவிட்டம்; குறுக்குச்சாய்வுக் கோடு.", "diagonal", DIRECTIONS, 190,
          "종이를 대각선으로 접어요.", "Jongireul daegakseoneuro jeobeoyo.", "காகிதத்தை மூலைவிட்டமாக மடிக்கிறேன்.", "I fold the paper diagonally.", "medium"),
    # Page 190: ten related words in the blue strip.
    vocab("안정성", "anjeongseong", "நிலைத்தன்மை.", "stability", SCAFFOLD_RELATED, 190,
          "이 의자는 안정성이 좋아요.", "I uijaneun anjeongseongi joayo.", "இந்த நாற்காலிக்கு நல்ல நிலைத்தன்மை உள்ளது.", "This chair has good stability.", "medium"),
    vocab("지지대", "jijidae", "தாங்கி.", "support", SCAFFOLD_RELATED, 190,
          "나무 옆에 지지대가 있어요.", "Namu yeope jijidaega isseoyo.", "மரத்தின் பக்கத்தில் தாங்கி உள்ளது.", "There is a support beside the tree.", "medium"),
    vocab("세우다", "seuda", "நிறுத்தி வைத்தல்; எழுப்புதல்.", "to set up", SCAFFOLD_RELATED, 190,
          "우리 같이 텐트를 세워요.", "Uri gachi tenteureul sewoyo.", "நாம் சேர்ந்து கூடாரத்தை அமைப்போம்.", "Let's set up the tent together."),
    vocab("임시로", "imsiro", "தற்காலிகமாக.", "temporarily", SCAFFOLD_RELATED, 190,
          "이번 주에는 임시로 창고에서 일해요.", "Ibeon jueneun imsiro changgoeseo ilhaeyo.", "இந்த வாரம் தற்காலிகமாகக் கிடங்கில் வேலை செய்கிறேன்.", "This week I am working in the warehouse temporarily.", "medium"),
    vocab("구조물", "gujomul", "கட்டமைப்பு.", "temporary structure", SCAFFOLD_RELATED, 190,
          "이 구조물은 내일 철거해요.", "I gujomureun naeil cheolgeohaeyo.", "இந்தக் கட்டமைப்பை நாளை அகற்றுகிறோம்.", "We take down this structure tomorrow.", "medium"),
    vocab("능률", "neungnyul", "வேலைத் திறன்.", "efficiency", SCAFFOLD_RELATED, 190,
          "잠을 잘 자면 작업 능률이 좋아요.", "Jameul jal jamyeon jageop neungnyuri joayo.", "நன்றாகத் தூங்கினால் வேலைத் திறன் நன்றாக இருக்கும்.", "Work efficiency is good when you sleep well.", "medium"),
    vocab("고객", "gogaek", "வாடிக்கையாளர்.", "customer", SCAFFOLD_RELATED, 190,
          "고객이 사무실에서 기다려요.", "Gogaegi samusireseo gidaryeoyo.", "வாடிக்கையாளர் அலுவலகத்தில் காத்திருக்கிறார்.", "A customer is waiting in the office."),
    vocab("품질", "pumjil", "தரம்.", "quality", SCAFFOLD_RELATED, 190,
          "이 제품은 품질이 좋아요.", "I jepumeun pumjiri joayo.", "இந்தப் பொருளின் தரம் நன்றாக இருக்கிறது.", "The quality of this product is good."),
    vocab("정기적", "jeonggijeok", "குறித்த கால இடைவெளியில் நடப்பது.", "regular", SCAFFOLD_RELATED, 190,
          "정기적으로 건강 검진을 받아요.", "Jeonggijeogeuro geongang geomjineul badayo.", "குறித்த கால இடைவெளியில் உடல்நலப் பரிசோதனை செய்துகொள்கிறேன்.", "I get regular health checkups.", "medium"),
    vocab("고장", "gojang", "பழுது.", "malfunction", SCAFFOLD_RELATED, 190,
          "엘리베이터가 고장이에요.", "Ellibeiteoga gojangieyo.", "மின்தூக்கி பழுதாக உள்ளது.", "The elevator is out of order."),
]

category_descriptions = {
    SHIP_PARTS: "Seven rooms, parts, and sections labeled on the page 187 ship drawing.",
    HULL: "The hull, spraying, and three surface problems pictured on page 187.",
    EQUIPMENT: "Four pieces of equipment for painting a ship, pictured on page 187.",
    PAINT_RELATED: "Seven useful words printed in the page 187 related-word strip.",
    SCAFFOLD: "Nine parts labeled on the page 190 steel pipe scaffold drawing.",
    DIRECTIONS: "A safety rope and three words for direction, pictured on page 190.",
    SCAFFOLD_RELATED: "Ten useful words printed in the page 190 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    SHIP_PARTS: "parts-of-a-ship",
    HULL: "hull-surface-and-spraying",
    EQUIPMENT: "ship-painting-equipment",
    PAINT_RELATED: "ship-painting-related-words",
    SCAFFOLD: "steel-pipe-scaffold-parts",
    DIRECTIONS: "safety-rope-and-directions",
    SCAFFOLD_RELATED: "scaffold-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch48-v{item_index:03d}",
        "chapter": 48,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-48/vocabulary/items/ch48-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-48", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "gradual-change-ajida-eojida",
        "koreanPattern": "-아지다/어지다",
        "tamilTitle": "ஒரு நிலை படிப்படியாக மாறுவதைச் சொல்லுதல்: ‘…ஆகிறது; …ஆகிவிட்டது’",
        "beginnerSummaryTamil": "ஒரு நிலை கொஞ்சம் கொஞ்சமாக மாறுகிறது என்று சொல்ல பெயரடையுடன் -아지다/어지다 சேர்க்கப்படுகிறது. மாற்றம் ஏற்கெனவே நடந்துவிட்டிருந்தால் -아졌어요/어졌어요 என்று சொல்வார்கள்.",
        "rules": [
            {
                "titleTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ",
                "formula": "ㅏ, ㅗ → -아지다 · 많다 → 많아지다",
                "explanationTamil": "பெயரடையின் 다-வை நீக்கிய பின், வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ ஆக இருந்தால் -아지다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "வேரின் கடைசி உயிரெழுத்து ㅓ, ㅜ, ㅣ போன்றவை",
                "formula": "ㅓ, ㅜ, ㅣ… → -어지다 · 길다 → 길어지다",
                "explanationTamil": "ㅏ, ㅗ தவிர மற்ற உயிரெழுத்துகளுக்குப் பின் -어지다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "하다 இல் முடியும் பெயரடைகள்",
                "formula": "-하다 → -해지다 · 깨끗하다 → 깨끗해지다",
                "explanationTamil": "하다 இல் முடியும் பெயரடைகளில் 하다 என்பது 해지다 ஆக மாறும்.",
            },
            {
                "titleTamil": "வேர் மாறும் சொற்கள்",
                "formula": "크다 → 커지다 · 어렵다 → 어려워지다 · 다르다 → 달라지다",
                "explanationTamil": "-아요/어요 சேர்க்கும்போது வேர் எப்படி மாறுகிறதோ அப்படியே இங்கும் மாறும்: ㅡ நீங்கும், ㅂ என்பது 우 ஆகும், 르 என்பது ㄹ라/ㄹ러 ஆகும்.",
            },
            {
                "titleTamil": "வினைச்சொல்லுடன் சேரும்போது",
                "formula": "지우다 → 지워지다",
                "explanationTamil": "வினைச்சொல்லுடன் சேர்ந்தால், ஒரு செயல் தானாகவோ வெளிக் காரணத்தாலோ நடக்கிறது என்று பொருள்: 지우다 (அழித்தல்) → 지워지다 (அழிந்துபோதல்).",
            },
        ],
        "examples": [
            {
                "korean": "선반 주문이 늘어서 야간작업이 많아졌어요.",
                "romanization": "Seonban jumuni neureoseo yaganjageobi manajyeosseoyo.",
                "tamilMeaning": "அலமாரித் தட்டுகளுக்கான ஆர்டர்கள் கூடியதால் இரவு வேலை அதிகமாகிவிட்டது.",
                "source": "textbook",
                "sourcePage": 188,
            },
            {
                "korean": "제품 출고 시기가 되면 더 바빠질 거예요.",
                "romanization": "Jepum chulgo sigiga doemyeon deo bappajil geoyeyo.",
                "tamilMeaning": "பொருட்களை அனுப்பும் காலம் வந்தால் வேலை இன்னும் அதிகமாகும்.",
                "source": "textbook",
                "sourcePage": 188,
            },
            {
                "korean": "이제 한국 생활에 익숙해졌어요.",
                "romanization": "Ije hanguk saenghware iksukhaejyeosseoyo.",
                "tamilMeaning": "இப்போது கொரிய வாழ்க்கைக்குப் பழகிவிட்டேன்.",
                "source": "textbook",
                "sourcePage": 188,
            },
            {
                "korean": "기름 얼룩은 잘 지워지지 않습니다.",
                "romanization": "Gireum eollugeun jal jiwojiji anseumnida.",
                "tamilMeaning": "எண்ணெய்க் கறை எளிதில் போகாது.",
                "source": "textbook",
                "sourcePage": 188,
            },
        ],
        "tipTamil": "நிலையையும் மாற்றத்தையும் வேறுபடுத்திப் பாருங்கள்: 깨끗해요 என்றால் ‘சுத்தமாக இருக்கிறது’; 깨끗해졌어요 என்றால் ‘முன்பு அப்படி இல்லை, இப்போது சுத்தமாகிவிட்டது’.",
        "sourcePages": [188],
    },
    {
        "id": "thanks-to-neun-eun-deokbune",
        "koreanPattern": "-는/(으)ㄴ 덕분에",
        "tamilTitle": "நல்ல விளைவுக்கான காரணத்தைச் சொல்லுதல்: ‘…செய்ததால்; …இன் உதவியால்’",
        "beginnerSummaryTamil": "முன்னால் சொல்லும் விஷயத்தால் ஒரு நல்ல விளைவு கிடைத்தது என்று சொல்ல வினைச்சொல்லுடன் -는/(으)ㄴ 덕분에 சேர்க்கப்படுகிறது. நன்றி உணர்வுடன் காரணத்தைச் சொல்லும்போது இது அடிக்கடி பயன்படும்.",
        "rules": [
            {
                "titleTamil": "நிகழ்காலம்: வினைச்சொல் + -는 덕분에",
                "formula": "잘하다 → 잘하는 덕분에",
                "explanationTamil": "இப்போதும் தொடரும் செயலாக இருந்தால் 다-வை நீக்கி -는 덕분에 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறந்தகாலம், இறுதி மெய் இருந்தால்",
                "formula": "받침 ○ + -은 덕분에 · 잡다 → 잡은 덕분에",
                "explanationTamil": "முடிந்த செயலாக இருந்து, வேரில் இறுதி மெய் (받침) இருந்தால் -은 덕분에 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறந்தகாலம், இறுதி மெய் இல்லாவிட்டால் அல்லது ㄹ இருந்தால்",
                "formula": "받침 ×, 받침 ‘ㄹ’ → -ㄴ 덕분에 · 배우다 → 배운 덕분에 · 만들다 → 만든 덕분에",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -ㄴ 덕분에 சேர்க்கவும். வேர் ㄹ இல் முடிந்தால் அந்த ㄹ நீங்கி -ㄴ 덕분에 வரும்.",
            },
            {
                "titleTamil": "பெயர்ச்சொல் + 덕분에",
                "formula": "작업자들 + 덕분에 → 작업자들 덕분에",
                "explanationTamil": "பெயர்ச்சொல்லுடன் எந்த ஈறும் இல்லாமல் நேரடியாக 덕분에 சேர்க்கவும்.",
            },
        ],
        "examples": [
            {
                "korean": "한국어를 잘하는 덕분에 한국 생활이 편해요.",
                "romanization": "Hangugeoreul jalhaneun deokbune hanguk saenghwari pyeonhaeyo.",
                "tamilMeaning": "கொரிய மொழி நன்றாகத் தெரிவதால் கொரிய வாழ்க்கை வசதியாக இருக்கிறது.",
                "source": "textbook",
                "sourcePage": 191,
            },
            {
                "korean": "비계를 튼튼하게 설치한 덕분에 안전하게 작업할 수 있습니다.",
                "romanization": "Bigyereul teunteunhage seolchihan deokbune anjeonhage jageophal su itseumnida.",
                "tamilMeaning": "சாரத்தை உறுதியாக அமைத்ததால் பாதுகாப்பாக வேலை செய்ய முடிகிறது.",
                "source": "textbook",
                "sourcePage": 191,
            },
            {
                "korean": "수평을 잘 맞춘 덕분에 발판이 튼튼하게 설치되었습니다.",
                "romanization": "Supyeongeul jal matchun deokbune balpani teunteunhage seolchidoeeotseumnida.",
                "tamilMeaning": "கிடைமட்டத்தைச் சரியாக அமைத்ததால் மேடை உறுதியாகப் பொருத்தப்பட்டது.",
                "source": "textbook",
                "sourcePage": 191,
            },
            {
                "korean": "경험이 많은 작업자들 덕분에 일이 빨리 끝났습니다.",
                "romanization": "Gyeongheomi maneun jageopjadeul deokbune iri ppalli kkeunnatseumnida.",
                "tamilMeaning": "அனுபவம் மிக்க தொழிலாளர்களின் உதவியால் வேலை சீக்கிரம் முடிந்தது.",
                "source": "textbook",
                "sourcePage": 191,
            },
        ],
        "tipTamil": "நல்ல விளைவுக்கு மட்டுமே 덕분에 பயன்படுத்தவும்; கெட்ட விளைவுக்கு 때문에 என்று சொல்லவும். வாக்கியத்தை முடிக்க 덕분이에요 என்று சொல்லலாம்: 잘 가르쳐 주신 덕분이에요.",
        "sourcePages": [191],
    },
]

source_limitations = [
    "Tracks 263, 264, 265, 266, and 267 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Word-bank exercises, vocabulary matching, grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The seven related words on page 187 and the ten related words on page 190 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "On flashcards cropped from the shared ship and scaffold drawings, the labels of neighboring parts are blanked out so that only the card's own label shows. The Book tab keeps both drawings complete.",
    "The first grammar example on page 188 prints 선반 (shelf). It is kept and translated as printed, although 선박 (ship) would also fit this chapter.",
    "Page 190 labels 비계기둥 as one word meaning scaffold pole and 밑동잡이 as base stabilizer. The page 190 matching exercise and the page 192 conversation print 비계 기둥 as two words, and the conversation translates the parts as scaffold columns and base supports. All printed forms are kept.",
    "Page 190 glosses 구조물 as temporary structure. The Korean word itself means any structure, so the Tamil meaning uses the general word.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 48,
    "slug": "chapter-48",
    "title": "선체 건조",
    "englishTitle": "Ship Hull Construction",
    "description": "Learn vocabulary for ship parts, hull painting, and steel pipe scaffolding, describe gradual changes with -아지다/어지다, give the reason for a good result with -는/(으)ㄴ 덕분에, and read about Korea's shipbuilding industry.",
    "heroImage": "/images/chapter-48/hero-ship-hull-construction.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "모두 열심히 해 준 덕분에 예상보다 빨리 마쳤네요.",
        "romanization": "Modu yeolsimhi hae jun deokbune yesangboda ppalli macheonneyo.",
        "tamilMeaning": "எல்லோரும் கடினமாக உழைத்ததால் எதிர்பார்த்ததைவிடச் சீக்கிரம் முடித்துவிட்டோம்.",
        "englishMeaning": "Thanks to everyone working hard, we finished earlier than expected.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 186–195",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 186–195. The source-book sidecar preserves the opener and objectives, the page 187 ship painting vocabulary and unanswered word-bank exercise, the page 190 scaffold vocabulary and unanswered matching exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the shipbuilding industry article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(186, 196)),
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


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch48-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 186,
    text("선체 건조", "Ship Hull Construction", learnerTamil="கப்பல் உடற்பகுதிக் கட்டுமானம்"),
    [
        block("chapter-opening", "chapter-intro", text("선체 건조", "Ship Hull Construction", learnerTamil="கப்பல் உடற்பகுதிக் கட்டுமானம்"), 1, 186,
            illustration=illustration("hero-ship-hull-construction.webp", "Printed page 186 Chapter 48 opener showing a worker on a lift platform painting the bow of a large red ship, plus two speech bubbles about finishing painting work."),
            paragraphs=[
                text("문법: -아지다/어지다 · -는/(으)ㄴ 덕분에", learnerEnglish="Grammar: -아지다/어지다 · -는/(으)ㄴ 덕분에"),
                text("선박 도장 관련 어휘", "Vocabulary Related to Ship Painting", learnerTamil="கப்பல் பூச்சு வேலை தொடர்பான சொற்கள்"),
                text("강관 비계 설치 관련 어휘", "Vocabulary Related to Steel Pipe Scaffold Installation", learnerTamil="எஃகுக் குழாய்ச் சாரம் அமைத்தல் தொடர்பான சொற்கள்"),
                text("문화와 정보: 한국의 조선업", "Culture & Information: Korea’s Shipbuilding Industry", learnerTamil="கலாச்சாரமும் தகவலும்: கொரியாவின் கப்பல் கட்டும் தொழில்"),
            ],
            examples=[
                text("반장님, 도장 작업을 다 끝냈습니다.", learnerEnglish="Foreman, we have finished all the painting work.", learnerTamil="மேற்பார்வையாளரே, பூச்சு வேலை முழுவதையும் முடித்துவிட்டோம்."),
                text("모두 열심히 해 준 덕분에 예상보다 빨리 마쳤네요.", learnerEnglish="Thanks to everyone working hard, we finished earlier than expected.", learnerTamil="எல்லோரும் கடினமாக உழைத்ததால் எதிர்பார்த்ததைவிடச் சீக்கிரம் முடித்துவிட்டோம்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 186,
            paragraphs=[
                text("선박 도장 작업에 대해 말할 수 있다.", "Can talk about ship painting tasks.", learnerTamil="கப்பல் பூச்சு வேலைகளைப் பற்றிப் பேச முடியும்."),
                text("강관 비계 구조에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the structure of steel pipe scaffolding.", learnerTamil="எஃகுக் குழாய்ச் சாரத்தின் அமைப்பைப் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

CORRECT_OPTIONS = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(2, 187,
    text("어휘 1 · 선박 도장 관련 어휘", "VOCABULARY 1 · Ship Painting", learnerTamil="சொற்கள் 1 · கப்பல் பூச்சு வேலை"),
    [
        block("ship-parts-vocabulary", "vocabulary", text("선박 도장 관련 어휘", "Ship Painting", learnerEnglish="Parts of a ship", learnerTamil="கப்பலின் பாகங்கள்"), 2, 187,
            source_note="The ship drawing is printed directly under the section title; ‘Parts of a ship’ is a learner-support label.",
            illustration=illustration("vocabulary/ship-parts.webp", "Printed page 187 side view of a red and blue ship with seven labels: wheelhouse, crew's quarters, deck, propeller, bow section, midsection, and stern section."),
            vocabularyIds=vocabulary_ids(1, 7)),
        block("hull-vocabulary", "vocabulary", text("선체", "hull", learnerTamil="கப்பலின் உடற்பகுதி"), 2, 187,
            illustration=illustration("vocabulary/hull-surface.webp", "Printed page 187 photo of a red ship under repair, joined by lines to four round close-ups: discoloration, a worker spraying, cracks, and rust."),
            vocabularyIds=vocabulary_ids(8, 12)),
        block("painting-equipment-vocabulary", "vocabulary", text(learnerEnglish="Painting equipment", learnerTamil="பூச்சு வேலைக் கருவிகள்"), 2, 187,
            source_note="The four equipment photos are printed without their own heading; this block title is learner support.",
            illustration=illustration("vocabulary/painting-equipment.webp", "Printed page 187 four photos: a metal air spray gun, a red and white airless spray gun, a coiled blue paint hose, and an airless spray pump on a wheeled frame."),
            vocabularyIds=vocabulary_ids(13, 16)),
        block("ship-painting-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 187,
            source_note="The blue strip below the page 187 vocabulary contains seven related words.",
            vocabularyIds=vocabulary_ids(17, 23)),
        block("ship-painting-word-bank-practice", "activity", CORRECT_OPTIONS, 2, 187,
            illustration=illustration("practice/ship-painting-word-banks.webp", "Printed page 187 two three-item word banks, each above three sentences with unanswered blanks."),
            activities=[
                activity("ship-painting-noun-completion", "open-response", CORRECT_OPTIONS,
                    prompt_items=[
                        text("갑판", learnerEnglish="deck", learnerTamil="கப்பல் தளம்"),
                        text("선미부", learnerEnglish="stern section", learnerTamil="கப்பலின் பின்பகுதி"),
                        text("에어 스프레이 건", learnerEnglish="air spray gun", learnerTamil="காற்றழுத்த வண்ணத் தெளிப்புத் துப்பாக்கி"),
                    ],
                    questions=[
                        question("ship-painting-blank-1", text(f"(1) {BLANK}에서 도장 작업을 할 때는 바닥에 미끄러지지 않게 조심해야 돼요.", learnerEnglish=f"(1) When you do painting work on/at {BLANK}, you have to be careful not to slip on the floor.", learnerTamil=f"(1) {BLANK} இல் பூச்சு வேலை செய்யும்போது தரையில் வழுக்கி விழாமல் கவனமாக இருக்க வேண்டும்.")),
                        question("ship-painting-blank-2", text(f"(2) 선수부 도장은 끝났으니까 오후에는 프로펠러가 있는 {BLANK}을/를 도장합시다.", learnerEnglish=f"(2) The painting of the bow section is done, so in the afternoon let’s paint {BLANK}, where the propeller is.", learnerTamil=f"(2) கப்பலின் முன்பகுதிப் பூச்சு முடிந்துவிட்டதால், பிற்பகலில் புரொப்பெல்லர் இருக்கும் {BLANK} ஐப் பூசுவோம்.")),
                        question("ship-painting-blank-3", text(f"(3) {BLANK}(으)로 도장 작업을 하면 붓으로 하는 것보다 더 빨리 할 수 있어요.", learnerEnglish=f"(3) If you do painting work with {BLANK}, you can do it faster than with a brush.", learnerTamil=f"(3) {BLANK} ஆல் பூச்சு வேலை செய்தால் தூரிகையால் செய்வதைவிட வேகமாகச் செய்ய முடியும்.")),
                    ],
                    note="The first word bank and its three blanks remain unanswered."),
                activity("ship-painting-verb-completion", "open-response", CORRECT_OPTIONS,
                    prompt_items=[
                        text("분사하다", learnerEnglish="to spray", learnerTamil="தெளித்தல்"),
                        text("부식이 일어나다", learnerEnglish="corrosion occurs", learnerTamil="உலோக அரிப்பு ஏற்படுதல்"),
                        text("균열이 생기다", learnerEnglish="to have cracks", learnerTamil="விரிசல் ஏற்படுதல்"),
                    ],
                    questions=[
                        question("ship-painting-blank-4", text(f"(4) 녹이 슬면 선체에 {BLANK}기 쉬우니까 도장할 때 페인트를 골고루 칠해야 돼요.", learnerEnglish=f"(4) When rust forms, {BLANK} easily on the hull, so you have to apply the paint evenly when painting.", learnerTamil=f"(4) துருப்பிடித்தால் கப்பலின் உடற்பகுதியில் எளிதில் {BLANK}; அதனால் பூச்சு வேலை செய்யும்போது பெயிண்டைச் சீராகப் பூச வேண்டும்.")),
                        question("ship-painting-blank-5", text(f"(5) 도장을 마친 선체 표면에 {BLANK}(으)면 금이 간 부분을 다시 도장해야 합니다.", learnerEnglish=f"(5) If {BLANK} on the surface of a painted hull, the cracked part must be painted again.", learnerTamil=f"(5) பூச்சு முடிந்த உடற்பகுதியின் மேற்பரப்பில் {BLANK} என்றால், விரிசல் விட்ட பகுதியை மீண்டும் பூச வேண்டும்.")),
                        question("ship-painting-blank-6", text(f"(6) 선체 도장 작업을 할 때는 도료 호스가 연결된 스프레이 건으로 페인트를 {BLANK}아요/어요.", learnerEnglish=f"(6) When painting a hull, you {BLANK} the paint with a spray gun connected to a paint hose.", learnerTamil=f"(6) கப்பலின் உடற்பகுதிக்குப் பூச்சு வேலை செய்யும்போது, பெயிண்ட் ஹோஸ் குழாயுடன் இணைக்கப்பட்ட தெளிப்புத் துப்பாக்கியால் பெயிண்டை {BLANK}.")),
                    ],
                    note="The second word bank and its three blanks remain unanswered."),
            ]),
    ]))

EXAMPLE_SENTENCES = text("[보기]와 같이 문장을 쓰세요.", "Write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்.")
pages.append(page(3, 188,
    text("문법 1 · -아지다/어지다", "GRAMMAR 1 · -아지다/어지다", learnerTamil="இலக்கணம் 1 · -아지다/어지다"),
    [
        block("ajida-eojida-grammar", "grammar", text(korean="-아지다/어지다", learnerEnglish="Grammar: -아지다/어지다", learnerTamil="ஒரு நிலை மாறுவதைச் சொல்லும் -아지다/어지다"), 3, 188,
            source_note="The first example prints 선반 (shelf); it is kept as printed, although 선박 (ship) would also fit this chapter.",
            illustration=illustration("grammar/ajida-eojida-pattern.webp", "Printed page 188 explanation of -아지다/어지다 with a three-row table, three examples, and a tip with one example about using it with verbs."),
            paragraphs=[
                text("‘-아지다/어지다’는 형용사에 붙어 어떤 상태가 조금씩 변화되어 감을 나타낸다.", "‘-아지다/어지다’ attaches to adjectives to indicate that a state gradually changes.", learnerTamil="‘-아지다/어지다’ பெயரடையுடன் சேர்ந்து, ஒரு நிலை கொஞ்சம் கொஞ்சமாக மாறுவதைக் காட்டுகிறது."),
                text("ㅏ, ㅗ: -아지다 (많다 → 많아지다)\nㅓ, ㅜ, ㅣ…: -어지다 (길다 → 길어지다)\n-하다: -해지다 (깨끗하다 → 깨끗해지다)", learnerEnglish="Use -아지다 after ㅏ or ㅗ, -어지다 after ㅓ, ㅜ, ㅣ and other vowels, and -해지다 for words ending in -하다.", learnerTamil="ㅏ, ㅗ-க்குப் பின் -아지다; ㅓ, ㅜ, ㅣ போன்றவற்றுக்குப் பின் -어지다; -하다 இல் முடியும் சொற்களுக்கு -해지다."),
                text("Tip: ‘-아지다/어지다’가 동사에 붙을 경우 어떤 행위가 저절로 또는 외부 요인에 의해 일어나게 됨을 나타낸다.", "When ‘-아지다/어지다’ is attached to a verb, it shows that an action happens either automatically or due to an external factor.", learnerTamil="குறிப்பு: ‘-아지다/어지다’ வினைச்சொல்லுடன் சேர்ந்தால், ஒரு செயல் தானாகவோ வெளிக் காரணத்தாலோ நடப்பதைக் காட்டுகிறது."),
            ],
            examples=[
                text("선반 주문이 늘어서 야간작업이 많아졌어요.", learnerEnglish="Shelf orders have increased, so there is more night work.", learnerTamil="அலமாரித் தட்டுகளுக்கான ஆர்டர்கள் கூடியதால் இரவு வேலை அதிகமாகிவிட்டது."),
                text("제품 출고 시기가 되면 더 바빠질 거예요.", learnerEnglish="It will get busier when it is time to ship out the products.", learnerTamil="பொருட்களை அனுப்பும் காலம் வந்தால் வேலை இன்னும் அதிகமாகும்."),
                text("이제 한국 생활에 익숙해졌어요.", learnerEnglish="I have now gotten used to life in Korea.", learnerTamil="இப்போது கொரிய வாழ்க்கைக்குப் பழகிவிட்டேன்."),
                text("기름 얼룩은 잘 지워지지 않습니다.", learnerEnglish="Tip example: Oil stains do not come off easily.", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: எண்ணெய்க் கறை எளிதில் போகாது."),
            ]),
        block("ajida-eojida-sentence-practice", "activity", EXAMPLE_SENTENCES, 3, 188,
            illustration=illustration("practice/ajida-eojida-sentences.webp", "Printed page 188 one completed example and four pairs of phrases beside blank answer lines."),
            examples=[text("도장 작업을 하다 / 선체가 깨끗하다 ➡ 도장 작업을 해서 선체가 깨끗해졌습니다.", learnerEnglish="do painting work / the hull is clean ➡ We did painting work, so the hull became clean.", learnerTamil="பூச்சு வேலை செய்தல் / கப்பலின் உடற்பகுதி சுத்தமாக இருத்தல் ➡ பூச்சு வேலை செய்ததால் கப்பலின் உடற்பகுதி சுத்தமாகிவிட்டது.")],
            activities=[activity("ajida-eojida-sentence-writing", "open-response", EXAMPLE_SENTENCES,
                questions=[
                    question("ajida-eojida-sentence-1", text(f"(1) 새 기계가 들어오다 / 작업 속도가 빠르다\n➡ {BLANK}.", learnerEnglish=f"(1) a new machine comes in / the work speed is fast\n➡ {BLANK}.", learnerTamil=f"(1) புதிய இயந்திரம் வருதல் / வேலை வேகமாக இருத்தல்\n➡ {BLANK}.")),
                    question("ajida-eojida-sentence-2", text(f"(2) 균열이 많이 생기다 / 선체가 약하다\n➡ {BLANK}.", learnerEnglish=f"(2) many cracks form / the hull is weak\n➡ {BLANK}.", learnerTamil=f"(2) நிறைய விரிசல்கள் ஏற்படுதல் / கப்பலின் உடற்பகுதி பலவீனமாக இருத்தல்\n➡ {BLANK}.")),
                    question("ajida-eojida-sentence-3", text(f"(3) 선체의 녹을 제거하다 / 표면이 매끄럽다\n➡ {BLANK}.", learnerEnglish=f"(3) remove the rust from the hull / the surface is smooth\n➡ {BLANK}.", learnerTamil=f"(3) கப்பலின் உடற்பகுதியில் உள்ள துருவை அகற்றுதல் / மேற்பரப்பு வழவழப்பாக இருத்தல்\n➡ {BLANK}.")),
                    question("ajida-eojida-sentence-4", text(f"(4) 도장 작업을 오래 하다 / 작업장 공기가 나쁘다\n➡ {BLANK}.", learnerEnglish=f"(4) do painting work for a long time / the air in the workplace is bad\n➡ {BLANK}.", learnerTamil=f"(4) நீண்ட நேரம் பூச்சு வேலை செய்தல் / பணியிடத்தின் காற்று மோசமாக இருத்தல்\n➡ {BLANK}.")),
                ],
                note="Only the printed example is complete; all four answer lines remain blank.")]),
        block("ajida-eojida-word-bank-practice", "activity", CORRECT_OPTIONS, 3, 188,
            illustration=illustration("practice/ajida-eojida-word-bank.webp", "Printed page 188 four-item word bank above four sentences with unanswered blanks."),
            activities=[activity("ajida-eojida-word-bank-completion", "open-response", CORRECT_OPTIONS,
                prompt_items=[
                    text("옮기다", learnerEnglish="to move", learnerTamil="இடம் மாற்றுதல்"),
                    text("만들다", learnerEnglish="to make", learnerTamil="உருவாக்குதல்; செய்தல்"),
                    text("기다리다", learnerEnglish="to wait", learnerTamil="காத்திருத்தல்"),
                    text("칠하다", learnerEnglish="to paint", learnerTamil="வண்ணம் பூசுதல்"),
                ],
                questions=[
                    question("ajida-eojida-word-bank-1", text(f"(1) 벌써부터 고향에 갈 날이 {BLANK}아요/어요.", learnerEnglish=f"(1) The day I go home {BLANK} already.", learnerTamil=f"(1) ஊருக்குப் போகும் நாள் இப்போதே {BLANK}.")),
                    question("ajida-eojida-word-bank-2", text(f"(2) 제품이 완성되면 바로 창고로 {BLANK}아요/어요.", learnerEnglish=f"(2) When a product is finished, it {BLANK} to the warehouse right away.", learnerTamil=f"(2) பொருள் தயாரானதும் உடனே கிடங்கிற்கு {BLANK}.")),
                    question("ajida-eojida-word-bank-3", text(f"(3) 표면이 깨끗해서 페인트가 잘 {BLANK}아요/어요.", learnerEnglish=f"(3) The surface is clean, so the paint {BLANK} well.", learnerTamil=f"(3) மேற்பரப்பு சுத்தமாக இருப்பதால் பெயிண்ட் நன்றாக {BLANK}.")),
                    question("ajida-eojida-word-bank-4", text(f"(4) 선체는 부식에 강한 철판으로 {BLANK}아요/어요.", learnerEnglish=f"(4) The hull {BLANK} from steel plates that resist corrosion.", learnerTamil=f"(4) கப்பலின் உடற்பகுதி அரிப்பைத் தாங்கும் உலோகத் தகடுகளால் {BLANK}.")),
                ],
                note="No example is completed in this exercise; the word bank and all four blanks remain unanswered.")]),
    ]))

pages.append(page(4, 189,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Painting a hull", learnerTamil="உரையாடல் 1 · கப்பலின் உடற்பகுதிக்குப் பூச்சு வேலை"),
    [
        block("hull-painting-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 189,
            source_note="Printed audio track 263; no playable recording was supplied or found.",
            illustration=illustration("conversation/hull-painting-dialogue.webp", "Printed page 189 conversation between Carlo and the foreman about preparing and painting a hull, with a photo of two workers spraying the bow of a red ship from a lift."),
            audio=unavailable_audio(263),
            dialogue=[
                turn("칼로", "Carlo", "반장님, 도장 준비를 마쳤습니다.", "Banjangnim, I am done with the preparations for painting.", "மேற்பார்வையாளரே, பூச்சு வேலைக்கான தயாரிப்பை முடித்துவிட்டேன்."),
                turn("반장님", "Foreman", "선체 표면은 물로 깨끗하게 청소했지요?", "Did you clean the hull surface with water?", "கப்பலின் உடற்பகுதி மேற்பரப்பைத் தண்ணீரால் சுத்தமாகக் கழுவிவிட்டீர்கள் அல்லவா?"),
                turn("칼로", "Carlo", "네, 물 분사기로 청소한 후에 물기를 완전히 제거해 놓았습니다.", "Yes, I cleaned it with a water sprayer then dried it completely.", "ஆம், நீர்த் தெளிப்பானால் சுத்தம் செய்த பிறகு ஈரத்தை முழுவதுமாக அகற்றி வைத்திருக்கிறேன்."),
                turn("반장님", "Foreman", "어디 봅시다. 표면이 깨끗해졌네요. 바로 도장 작업을 하면 되겠어요.", "Let’s see. The surface is clean now. You can start painting the surface right away.", "பார்ப்போம். மேற்பரப்பு சுத்தமாகிவிட்டதே. உடனே பூச்சு வேலையைத் தொடங்கலாம்."),
                turn("칼로", "Carlo", "에어 스프레이 건으로 작업하면 되지요?", "I can use the air spray gun, right?", "காற்றழுத்த வண்ணத் தெளிப்புத் துப்பாக்கியால் வேலை செய்யலாம் அல்லவா?"),
                turn("반장님", "Foreman", "에어 스프레이 건 말고 에어리스 스프레이 건으로 작업하세요. 그래야 짧은 시간에 넓은 면적을 도장할 수 있어요. 분사 작업 끝나면 붓으로 마무리하는 것도 잊지 마시고요.", "Use the airless spray gun instead of the air spray gun. That way, you can paint a large area in a short time. Don't forget to finish with a brush after the spraying is done.", "காற்றழுத்தத் துப்பாக்கி வேண்டாம்; காற்றில்லா வண்ணத் தெளிப்புத் துப்பாக்கியால் வேலை செய்யுங்கள். அப்போதுதான் குறைந்த நேரத்தில் பெரிய பரப்பளவைப் பூச முடியும். தெளிக்கும் வேலை முடிந்ததும் தூரிகையால் நிறைவு செய்வதையும் மறக்காதீர்கள்."),
            ]),
        block("hull-painting-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 189,
            illustration=illustration("practice/hull-painting-answer-me.webp", "Printed page 189 two unanswered comprehension questions about preparing to paint and the airless spray gun."),
            activities=[activity("hull-painting-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("hull-painting-question-1", text("도장 작업을 위해 무엇을 준비했어요?", "What did they do to prepare for painting?", learnerTamil="பூச்சு வேலைக்காக என்ன தயாரிப்புகளைச் செய்தார்கள்?")),
                    question("hull-painting-question-2", text("왜 에어리스 스프레이 건으로 작업해야 돼요?", "Why should they use the airless spray gun?", learnerTamil="ஏன் காற்றில்லா வண்ணத் தெளிப்புத் துப்பாக்கியால் வேலை செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("hull-painting-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 189,
            illustration=illustration("practice/hull-painting-speaking.webp", "Printed page 189 completed sample dialogue and two speaking cue sets about today's work, beside a photo of a masked worker spraying a blue surface from a basket."),
            examples=[text("가: 오늘 할 작업은 뭐예요?\n나: 오늘은 녹을 제거한 후에 도장 작업을 할 거예요. 도장 작업을 해야 선체가 부식에 강해져요.", learnerEnglish="A: What work are we doing today?\nB: Today we will do painting work after removing the rust. The hull becomes resistant to corrosion only if we do painting work.", learnerTamil="அ: இன்று செய்ய வேண்டிய வேலை என்ன?\nஆ: இன்று துருவை அகற்றிய பிறகு பூச்சு வேலை செய்வோம். பூச்சு வேலை செய்தால்தான் கப்பலின் உடற்பகுதி அரிப்பைத் தாங்கும் வலிமை பெறும்.")],
            activities=[activity("hull-painting-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("녹을 제거하다, 도장 작업, 선체가 부식에 강하다", learnerEnglish="remove the rust, painting work, the hull is resistant to corrosion", learnerTamil="துருவை அகற்றுதல், பூச்சு வேலை, கப்பலின் உடற்பகுதி அரிப்பைத் தாங்குதல்"),
                    text("선체의 페인트 균열을 스크래퍼로 없애다, 물청소, 선체 표면이 깨끗하다", learnerEnglish="remove the cracked paint on the hull with a scraper, washing with water, the hull surface is clean", learnerTamil="கப்பலின் உடற்பகுதியில் விரிசல் விட்ட பெயிண்டைச் சுரண்டும் கருவியால் நீக்குதல், தண்ணீரால் கழுவுதல், உடற்பகுதியின் மேற்பரப்பு சுத்தமாக இருத்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("hieut-aspiration-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 189,
            source_note="Printed audio track 264; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/hieut-aspiration.webp", "Printed page 189 pronunciation rule for ㅎ, ㄶ, and ㅀ followed by ㄱ, ㄷ, or ㅈ, with two groups of three example words and their pronunciation in brackets."),
            audio=unavailable_audio(264),
            paragraphs=[text("‘ㅎ, ㄶ, ㅀ’ 뒤에 ‘ㄱ, ㄷ, ㅈ’가 연결되는 경우, ‘ㅎ’와 ‘ㄱ, ㄷ, ㅈ’가 결합되어 각각 [ㅋ, ㅌ, ㅊ]로 발음된다.", "In cases where ‘ㅎ, ㄶ, ㅀ’ are followed by ‘ㄱ, ㄷ, ㅈ’, ‘ㅎ’ and the following consonant are combined and pronounced as [ㅋ], [ㅌ], and [ㅊ] respectively.", learnerTamil="‘ㅎ, ㄶ, ㅀ’-க்குப் பின் ‘ㄱ, ㄷ, ㅈ’ வரும்போது, ‘ㅎ’-உம் அடுத்து வரும் மெய்யும் இணைந்து முறையே [ㅋ], [ㅌ], [ㅊ] என்று உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("(1) 놓고[노코], 좋던[조:턴], 쌓지[싸치]", learnerEnglish="put down and, that was good, stack (forms with the endings -고, -던, -지)", learnerTamil="வைத்து, நன்றாக இருந்த, அடுக்கு (-고, -던, -지 ஈறுகளுடன்)"),
                text("(2) 많고[만:코], 않던[안턴], 닳지[달치]", learnerEnglish="are many and, that did not, wear out (forms with the endings -고, -던, -지)", learnerTamil="நிறைய இருந்து, செய்யாத, தேய் (-고, -던, -지 ஈறுகளுடன்)"),
            ]),
    ]))

RELATED_ITEMS = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்.")
pages.append(page(5, 190,
    text("어휘 2 · 강관 비계 설치 관련 어휘", "VOCABULARY 2 · Steel Pipe Scaffold Installation", learnerTamil="சொற்கள் 2 · எஃகுக் குழாய்ச் சாரம் அமைத்தல்"),
    [
        block("scaffold-parts-vocabulary", "vocabulary", text("강관 비계 설치 관련 어휘", "Steel Pipe Scaffold Installation", learnerTamil="எஃகுக் குழாய்ச் சாரம் அமைத்தல் தொடர்பான சொற்கள்"), 5, 190,
            source_note="비계기둥 is printed as one word on this drawing, but as two words (비계 기둥) in the matching exercise below and in the page 192 conversation.",
            illustration=illustration("vocabulary/scaffold-parts.webp", "Printed page 190 photo of scaffolding around a red ship, enlarged into a color drawing of a steel pipe scaffold with nine labeled parts."),
            vocabularyIds=vocabulary_ids(24, 32)),
        block("safety-rope-and-directions-vocabulary", "vocabulary", text(learnerEnglish="Safety rope and directions", learnerTamil="பாதுகாப்புக் கயிறும் திசைகளும்"), 5, 190,
            source_note="These four pictures are printed below the scaffold drawing without their own heading; this block title is learner support.",
            illustration=illustration("vocabulary/safety-rope-and-directions.webp", "Printed page 190 photo of a worker clipped to a railing with a safety rope, beside three line drawings for horizontal, vertical, and diagonal."),
            vocabularyIds=vocabulary_ids(33, 36)),
        block("scaffold-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 190,
            source_note="The blue strip below the page 190 vocabulary contains ten related words. 구조물 is glossed there as temporary structure.",
            vocabularyIds=vocabulary_ids(37, 46)),
        block("scaffold-parts-matching-practice", "activity", RELATED_ITEMS, 5, 190,
            illustration=illustration("practice/scaffold-parts-matching.webp", "Printed page 190 five scaffold words to match with five descriptions; none is connected."),
            activities=[activity("scaffold-parts-matching", "matching", RELATED_ITEMS,
                prompt_items=[
                    text("(1) 띳장", learnerEnglish="(1) wale", learnerTamil="(1) நீளவாட்டுக் கிடைக் குழாய்"),
                    text("(2) 작업발판", learnerEnglish="(2) work platform", learnerTamil="(2) வேலை மேடை"),
                    text("(3) 가새", learnerEnglish="(3) brace", learnerTamil="(3) குறுக்குச்சாய்வுத் தாங்கு குழாய்"),
                    text("(4) 비계", learnerEnglish="(4) scaffold", learnerTamil="(4) சாரம்"),
                    text("(5) 밑동잡이", learnerEnglish="(5) base stabilizer", learnerTamil="(5) அடிப்பகுதி நிலைப்படுத்தும் குழாய்"),
                    text("작업자가 서서 일할 수 있는 곳", learnerEnglish="a place where a worker can stand and work", learnerTamil="தொழிலாளர் நின்று வேலை செய்யக்கூடிய இடம்"),
                    text("높은 곳에서 안전하게 작업할 수 있게 임시로 설치하는 구조물", learnerEnglish="a structure set up temporarily so that people can work safely in high places", learnerTamil="உயரமான இடங்களில் பாதுகாப்பாக வேலை செய்யத் தற்காலிகமாக அமைக்கப்படும் கட்டமைப்பு"),
                    text("작업발판의 지지대로 비계 기둥에 수평으로 설치하는 파이프", learnerEnglish="a pipe attached horizontally to the scaffold poles as a support for the work platform", learnerTamil="வேலை மேடைக்குத் தாங்கியாகச் சாரத் தூண்களில் கிடைமட்டமாகப் பொருத்தப்படும் குழாய்"),
                    text("비계의 안정성을 높이기 위해 대각선으로 설치하는 파이프", learnerEnglish="a pipe installed diagonally to make the scaffold more stable", learnerTamil="சாரத்தின் நிலைத்தன்மையை அதிகரிக்கக் குறுக்குச்சாய்வாகப் பொருத்தப்படும் குழாய்"),
                    text("비계 기둥이 흔들리지 않도록 비계의 아랫부분에 설치하는 파이프", learnerEnglish="a pipe installed at the lower part of the scaffold so that the scaffold poles do not shake", learnerTamil="சாரத் தூண்கள் ஆடாமல் இருக்கச் சாரத்தின் கீழ்ப்பகுதியில் பொருத்தப்படும் குழாய்"),
                ],
                note="The five terms and five descriptions are printed in source order; no matching lines are drawn and no matches are assigned.")]),
    ]))

DEOKBUNE_PHRASES = text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து, எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
DEOKBUNE_CHANGES = text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்.")
pages.append(page(6, 191,
    text("문법 2 · -는/(으)ㄴ 덕분에", "GRAMMAR 2 · -는/(으)ㄴ 덕분에", learnerTamil="இலக்கணம் 2 · -는/(으)ㄴ 덕분에"),
    [
        block("deokbune-grammar", "grammar", text(korean="-는/(으)ㄴ 덕분에", learnerEnglish="Grammar: -는/(으)ㄴ 덕분에", learnerTamil="நல்ல விளைவுக்கான காரணத்தைச் சொல்லும் -는/(으)ㄴ 덕분에"), 6, 191,
            illustration=illustration("grammar/deokbune-pattern.webp", "Printed page 191 explanation of -는/(으)ㄴ 덕분에 with a table of present and past forms, three examples, and a note with one example about using 덕분에 after nouns."),
            paragraphs=[
                text("‘-는/(으)ㄴ 덕분에’는 동사에 붙어 앞의 내용이 긍정적인 결과에 대한 이유나 원인임을 나타낸다.", "‘-는/(으)ㄴ 덕분에’ attaches to verbs to indicate that the preceding content is the reason or cause for a positive outcome.", learnerTamil="‘-는/(으)ㄴ 덕분에’ வினைச்சொல்லுடன் சேர்ந்து, முன்னால் சொன்னது ஒரு நல்ல விளைவுக்கான காரணம் என்பதைக் காட்டுகிறது."),
                text("현재: -는 덕분에 (잘하다 → 잘하는 덕분에)\n과거, 받침 ○: -은 덕분에 (잡다 → 잡은 덕분에)\n과거, 받침 ×, 받침 ‘ㄹ’: -ㄴ 덕분에 (배우다 → 배운 덕분에 · 만들다 → 만든 덕분에)", learnerEnglish="Present: -는 덕분에. Past: -은 덕분에 after a final consonant; -ㄴ 덕분에 after a vowel or a final ㄹ.", learnerTamil="நிகழ்காலம்: -는 덕분에. இறந்தகாலம்: இறுதி மெய் இருந்தால் -은 덕분에; இறுதி மெய் இல்லாவிட்டால் அல்லது ㄹ இருந்தால் -ㄴ 덕분에."),
                text("※ 명사와 함께 사용할 때는 ‘명사 덕분에’의 구성으로 사용한다.", "When used with a noun, it takes the form ‘noun 덕분에’.", learnerTamil="பெயர்ச்சொல்லுடன் பயன்படுத்தும்போது ‘பெயர்ச்சொல் + 덕분에’ என்ற வடிவத்தில் வரும்."),
            ],
            examples=[
                text("한국어를 잘하는 덕분에 한국 생활이 편해요.", learnerEnglish="Life in Korea is comfortable because I speak Korean well.", learnerTamil="கொரிய மொழி நன்றாகத் தெரிவதால் கொரிய வாழ்க்கை வசதியாக இருக்கிறது."),
                text("비계를 튼튼하게 설치한 덕분에 안전하게 작업할 수 있습니다.", learnerEnglish="We can work safely because the scaffold was set up firmly.", learnerTamil="சாரத்தை உறுதியாக அமைத்ததால் பாதுகாப்பாக வேலை செய்ய முடிகிறது."),
                text("수평을 잘 맞춘 덕분에 발판이 튼튼하게 설치되었습니다.", learnerEnglish="The platform was installed firmly because it was leveled well.", learnerTamil="கிடைமட்டத்தைச் சரியாக அமைத்ததால் மேடை உறுதியாகப் பொருத்தப்பட்டது."),
                text("경험이 많은 작업자들 덕분에 일이 빨리 끝났습니다.", learnerEnglish="Thanks to the experienced workers, the work finished early.", learnerTamil="அனுபவம் மிக்க தொழிலாளர்களின் உதவியால் வேலை சீக்கிரம் முடிந்தது."),
            ]),
        block("deokbune-phrase-practice", "activity", DEOKBUNE_PHRASES, 6, 191,
            illustration=illustration("practice/deokbune-phrases.webp", "Printed page 191 four-phrase word bank, one completed example, and three sentences whose first halves are blank."),
            examples=[text("클램프를 잘 설치한 덕분에 비계가 흔들리지 않아요.", learnerEnglish="The scaffold does not shake because the clamps were installed well.", learnerTamil="கிளாம்புகளைச் சரியாகப் பொருத்தியதால் சாரம் ஆடவில்லை.")],
            activities=[activity("deokbune-phrase-completion", "open-response", DEOKBUNE_PHRASES,
                prompt_items=[
                    text("안전 로프를 설치하다", learnerEnglish="install a safety rope", learnerTamil="பாதுகாப்புக் கயிற்றைப் பொருத்துதல்"),
                    text("품질 관리를 잘하다", learnerEnglish="do quality control well", learnerTamil="தரக் கட்டுப்பாட்டை நன்றாகச் செய்தல்"),
                    text("최신 장비를 사용하다", learnerEnglish="use the latest equipment", learnerTamil="புதிய நவீன உபகரணங்களைப் பயன்படுத்துதல்"),
                    text("클램프를 잘 설치하다", learnerEnglish="install the clamps well (example)", learnerTamil="கிளாம்புகளைச் சரியாகப் பொருத்துதல் (எடுத்துக்காட்டு)"),
                ],
                questions=[
                    question("deokbune-phrase-1", text(f"(1) {BLANK} 작업 속도가 빨라졌어요.", learnerEnglish=f"(1) {BLANK}, the work has become faster.", learnerTamil=f"(1) {BLANK} வேலை வேகம் கூடியுள்ளது.")),
                    question("deokbune-phrase-2", text(f"(2) {BLANK} 고객 만족도가 높아졌습니다.", learnerEnglish=f"(2) {BLANK}, customer satisfaction has gone up.", learnerTamil=f"(2) {BLANK} வாடிக்கையாளர்களின் திருப்தி அதிகரித்துள்ளது.")),
                    question("deokbune-phrase-3", text(f"(3) {BLANK} 사고를 예방할 수 있었습니다.", learnerEnglish=f"(3) {BLANK}, we were able to prevent an accident.", learnerTamil=f"(3) {BLANK} விபத்தைத் தடுக்க முடிந்தது.")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
        block("deokbune-sentence-practice", "activity", DEOKBUNE_CHANGES, 6, 191,
            illustration=illustration("practice/deokbune-sentences.webp", "Printed page 191 one completed example and four sentences above blank answer lines."),
            examples=[text("선체에 비계를 설치해서 작업자들이 안전하게 일할 수 있습니다.\n➡ 선체에 비계를 설치한 덕분에 작업자들이 안전하게 일할 수 있습니다.", learnerEnglish="A scaffold was set up on the hull, so the workers can work safely.\n➡ Thanks to the scaffold being set up on the hull, the workers can work safely.", learnerTamil="கப்பலின் உடற்பகுதியில் சாரம் அமைத்ததால் தொழிலாளர்கள் பாதுகாப்பாக வேலை செய்ய முடிகிறது.\n➡ கப்பலின் உடற்பகுதியில் சாரம் அமைத்ததன் பயனாகத் தொழிலாளர்கள் பாதுகாப்பாக வேலை செய்ய முடிகிறது.")],
            activities=[activity("deokbune-sentence-change", "open-response", DEOKBUNE_CHANGES,
                questions=[
                    question("deokbune-sentence-1", text(f"(1) 작업장 환경이 좋아져서 작업 능률이 올랐습니다.\n➡ {BLANK}.", learnerEnglish=f"(1) The workplace environment improved, so work efficiency went up.\n➡ {BLANK}.", learnerTamil=f"(1) பணியிடச் சூழல் மேம்பட்டதால் வேலைத் திறன் கூடியது.\n➡ {BLANK}.")),
                    question("deokbune-sentence-2", text(f"(2) 정기적으로 기계를 점검해서 고장이 줄었습니다.\n➡ {BLANK}.", learnerEnglish=f"(2) We inspected the machines regularly, so malfunctions decreased.\n➡ {BLANK}.", learnerTamil=f"(2) இயந்திரங்களைக் குறித்த கால இடைவெளியில் ஆய்வு செய்ததால் பழுதுகள் குறைந்தன.\n➡ {BLANK}.")),
                    question("deokbune-sentence-3", text(f"(3) 반장님이 비계 설치 방법을 잘 가르쳐 주셔서 실수를 하지 않았습니다.\n➡ {BLANK}.", learnerEnglish=f"(3) The foreman taught me well how to set up a scaffold, so I did not make a mistake.\n➡ {BLANK}.", learnerTamil=f"(3) சாரம் அமைக்கும் முறையை மேற்பார்வையாளர் நன்றாகக் கற்றுக் கொடுத்ததால் நான் தவறு செய்யவில்லை.\n➡ {BLANK}.")),
                    question("deokbune-sentence-4", text(f"(4) 소장님이 현장을 잘 관리해서 사고 없이 공사를 마쳤습니다.\n➡ {BLANK}.", learnerEnglish=f"(4) The site manager managed the site well, so we finished the construction without an accident.\n➡ {BLANK}.", learnerTamil=f"(4) தள மேலாளர் பணித்தளத்தை நன்றாக நிர்வகித்ததால் விபத்தின்றிக் கட்டுமானப் பணியை முடித்தோம்.\n➡ {BLANK}.")),
                ],
                note="Only the printed example is rewritten; all four answer lines remain blank.")]),
    ]))

pages.append(page(7, 192,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Installing a scaffold", learnerTamil="உரையாடல் 2 · சாரம் அமைத்தல்"),
    [
        block("scaffold-installation-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 192,
            source_note="Printed audio track 265; no playable recording was supplied or found. This page translates 비계 기둥 as scaffold columns and 밑동잡이 as base supports, unlike the page 190 labels.",
            illustration=illustration("conversation/scaffold-installation-dialogue.webp", "Printed page 192 conversation between the foreman and Carlo about setting up a scaffold, with a photo of scaffolding around a dark red ship beside a yellow crane."),
            audio=unavailable_audio(265),
            dialogue=[
                turn("반장님", "Foreman", "칼로 씨, 오늘 작업해야 하는 구역이 어디예요?", "Carlo, where is the area we need to work on today?", "கார்லோ, இன்று வேலை செய்ய வேண்டிய பகுதி எது?"),
                turn("칼로", "Carlo", "조타실 쪽입니다.", "It’s near the wheelhouse.", "சுக்கான் அறைப் பக்கம்."),
                turn("반장님", "Foreman", "비계 기둥은 다 세웠어요?", "Have all the scaffold columns been set up?", "சாரத் தூண்கள் அனைத்தையும் நிறுத்திவிட்டீர்களா?"),
                turn("칼로", "Carlo", "네, 비계 기둥은 모두 세웠고, 띳장도 거의 다 붙였습니다.", "Yes, all the scaffold columns have been set up, and we are almost finished attaching the wale.", "ஆம், சாரத் தூண்கள் அனைத்தையும் நிறுத்திவிட்டோம்; நீளவாட்டுக் கிடைக் குழாய்களையும் கிட்டத்தட்ட முழுவதும் பொருத்திவிட்டோம்."),
                turn("반장님", "Foreman", "생각보다 많이 진행했네요.", "You have made so much more progress than I thought.", "நான் நினைத்ததைவிட நிறைய வேலை முடிந்திருக்கிறதே."),
                turn("칼로", "Carlo", "잘 가르쳐 주신 덕분이에요. 띳장 작업이 끝나면 밑동잡이를 설치하는 거 맞지요?", "Thanks to you for teaching me well. Once the waling is finished, we will install the base supports, right?", "நீங்கள் நன்றாகக் கற்றுக் கொடுத்ததால்தான். கிடைக் குழாய் வேலை முடிந்ததும் அடிப்பகுதி நிலைப்படுத்தும் குழாய்களைப் பொருத்த வேண்டும், சரிதானே?"),
                turn("반장님", "Foreman", "네, 맞아요. 내가 수평을 확인하는 동안 칼로 씨는 띳장 작업을 마무리해 주세요. 밑동잡이는 함께 설치합시다. 안전 로프하고 가새도 설치해야 되니까 작업을 서두르죠.", "Yes, that's right. Please finish the waling work while I check the level, Carlo. Let’s install the base supports together. We need to install the safety ropes and braces too, so let's hurry up.", "ஆம், சரி. நான் கிடைமட்டத்தைச் சரிபார்க்கும் நேரத்தில், கார்லோ, நீங்கள் கிடைக் குழாய் வேலையை முடியுங்கள். அடிப்பகுதி நிலைப்படுத்தும் குழாய்களைச் சேர்ந்து பொருத்துவோம். பாதுகாப்புக் கயிற்றையும் குறுக்குச்சாய்வுத் தாங்கு குழாய்களையும் பொருத்த வேண்டும்; அதனால் வேலையை விரைவுபடுத்துவோம்."),
            ]),
        block("scaffold-installation-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 192,
            illustration=illustration("practice/scaffold-installation-answer-me.webp", "Printed page 192 two unanswered comprehension questions about today's work area and the work after waling."),
            activities=[activity("scaffold-installation-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("scaffold-installation-question-1", text("오늘 작업할 구역은 어디예요?", "Where are they working today?", learnerTamil="இன்று வேலை செய்யும் பகுதி எது?")),
                    question("scaffold-installation-question-2", text("띳장 작업을 한 후에 무슨 작업을 해요?", "What are they going to do after waling?", learnerTamil="கிடைக் குழாய் வேலைக்குப் பிறகு என்ன வேலை செய்வார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("scaffold-work-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 192,
            illustration=illustration("practice/scaffold-work-speaking.webp", "Printed page 192 completed sample dialogue and two speaking cue sets about finished work, beside a photo of a worker in a white helmet guiding a hoisted bundle of metal parts on a scaffold."),
            examples=[text("가: 반장님, 비계 설치 작업을 다 마쳤습니다.\n나: 수고했어요. 비계를 설치한 덕분에 높은 곳에서도 안전하게 작업할 수 있겠네요.\n가: 네, 반장님. 그럼 이제 용접 작업을 시작하면 될까요?", learnerEnglish="A: Foreman, we have finished setting up the scaffold.\nB: Good work. Thanks to the scaffold, we will be able to work safely even in high places.\nA: Yes, Foreman. Then shall we start the welding work now?", learnerTamil="அ: மேற்பார்வையாளரே, சாரம் அமைக்கும் வேலையை முழுவதும் முடித்துவிட்டோம்.\nஆ: நல்ல வேலை செய்தீர்கள். சாரம் அமைத்ததால் உயரமான இடங்களிலும் பாதுகாப்பாக வேலை செய்யலாம்.\nஅ: சரி, மேற்பார்வையாளரே. அப்படியானால் இப்போது வெல்டிங் வேலையைத் தொடங்கலாமா?")],
            activities=[activity("scaffold-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("비계 설치 작업, 비계를 설치하다, 용접 작업", learnerEnglish="scaffold installation work, set up a scaffold, welding work", learnerTamil="சாரம் அமைக்கும் வேலை, சாரம் அமைத்தல், வெல்டிங் வேலை"),
                    text("안전 로프 설치 작업, 안전 로프를 설치하다, 배관 작업", learnerEnglish="safety rope installation work, install a safety rope, piping work", learnerTamil="பாதுகாப்புக் கயிறு பொருத்தும் வேலை, பாதுகாப்புக் கயிற்றைப் பொருத்துதல், குழாய் அமைக்கும் வேலை"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-please-treat-us", "useful-expression", text("한턱내세요.", "Please treat us.", learnerTamil="எங்களுக்கு விருந்து வையுங்கள்."), 7, 192,
            source_note="Printed audio track 266; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/please-treat-us.webp", "Printed page 192 useful expression 한턱내세요., meaning ‘Please treat us.’, with a short exchange about a promotion."),
            audio=unavailable_audio(266),
            examples=[
                text("가: 반장님, 승진 축하해요. 한턱내세요.", "Banjangnim, congratulations for the promotion. Please treat us.", learnerTamil="அ: மேற்பார்வையாளரே, பதவி உயர்வுக்கு வாழ்த்துகள். எங்களுக்கு விருந்து வையுங்கள்."),
                text("나: 고마워요. 그럴게요.", "Thanks. I will.", learnerTamil="ஆ: நன்றி. அப்படியே செய்கிறேன்."),
            ]),
    ]))

pages.append(page(8, 193,
    text("문화와 정보 · 한국의 조선업", "CULTURE & INFORMATION · Korea’s Shipbuilding Industry", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் கப்பல் கட்டும் தொழில்"),
    [
        block("shipbuilding-industry-culture", "culture", text("한국의 조선업", "Korea’s Shipbuilding Industry", learnerTamil="கொரியாவின் கப்பல் கட்டும் தொழில்"), 8, 193,
            source_note="Company names and the 2020 ranking are kept as printed in the textbook.",
            illustration=illustration("culture/shipbuilding-industry.webp", "Printed page 193 article on shipbuilding in Korea, with photos of a blue container ship under construction in a dock and of ships beneath yellow cranes."),
            paragraphs=[
                text(
                    "한국은 세계적으로 유명한 조선업 국가 중 하나로, 대형 선박 및 특수 선박을 건조하는 데 있어 높은 기술력을 갖추고 있습니다. 한국의 조선업은 1970년대에 정부 주도의 핵심 산업으로 시작되어, 세계적인 경쟁력을 갖추고 있습니다. 한국에는 현대중공업, 삼성중공업, 대우조선해양 등과 같은 세계적인 조선업체들이 있는데, 이들 업체는 전 세계 대형 선박 건조 분야에서 높은 시장 점유율을 차지하고 있습니다.",
                    "South Korea is one of the world’s leading shipbuilding nations and known for its advanced technology in constructing large and specialized vessels. The country's shipbuilding industry began in the 1970s as a key sector pushed by the government, and has since developed significant global competitiveness. Major South Korean shipbuilders such as Hyundai Heavy Industries, Samsung Heavy Industries, and Daewoo Shipbuilding & Marine Engineering hold substantial market shares in the global large vessel construction sector.",
                    learnerTamil="கொரியா உலகப் புகழ்பெற்ற கப்பல் கட்டும் நாடுகளில் ஒன்று; பெரிய கப்பல்களையும் சிறப்புக் கப்பல்களையும் கட்டுவதில் உயர்ந்த தொழில்நுட்பத் திறனைக் கொண்டுள்ளது. கொரியாவின் கப்பல் கட்டும் தொழில் 1970-களில் அரசு முன்னெடுத்த முக்கியத் தொழிலாகத் தொடங்கி, உலக அளவிலான போட்டித்திறனைப் பெற்றுள்ளது. ஹூண்டாய் ஹெவி இண்டஸ்ட்ரீஸ், சாம்சங் ஹெவி இண்டஸ்ட்ரீஸ், டேவூ ஷிப்பில்டிங் & மரைன் இன்ஜினியரிங் போன்ற உலகத் தரம் வாய்ந்த கப்பல் கட்டும் நிறுவனங்கள் கொரியாவில் உள்ளன; உலகளவில் பெரிய கப்பல்கள் கட்டும் துறையில் இந்நிறுவனங்கள் பெரும் சந்தைப் பங்கை வகிக்கின்றன.",
                ),
                text(
                    "한국의 조선업은 기술력, 생산성, 가격 경쟁력 등에서 높은 평가를 받고 있습니다. 2020년을 기준으로 한국의 조선업은 R&D 및 설계, 생산 부문의 기술력을 포함한 종합경쟁력에서 세계 1위를 차지하였습니다. 선종별 경쟁력에 있어서도 가스운반선, 유조선, 컨테이너선 등에서 높은 경쟁력을 확보하고 있습니다.",
                    "South Korea's shipbuilding industry is highly regarded for its technology, productivity, and cost competitiveness. As of 2020, South Korea ranked first in overall competitiveness, including research and development (R&D), design, and production capabilities. The country also maintains high competitiveness in various vessel types, including gas carriers, oil tankers, and container ships.",
                    learnerTamil="கொரியாவின் கப்பல் கட்டும் தொழில் தொழில்நுட்பத் திறன், உற்பத்தித்திறன், விலைப் போட்டித்திறன் போன்றவற்றில் உயர்வாக மதிக்கப்படுகிறது. 2020-ஆம் ஆண்டு நிலவரப்படி, ஆராய்ச்சி மற்றும் மேம்பாடு (R&D), வடிவமைப்பு, உற்பத்தி ஆகியவற்றின் தொழில்நுட்பத் திறனை உள்ளடக்கிய ஒட்டுமொத்தப் போட்டித்திறனில் கொரியா உலகின் முதலிடத்தைப் பெற்றது. கப்பல் வகைகளைப் பார்த்தாலும், எரிவாயுக் கப்பல், எண்ணெய்க் கப்பல், கண்டெய்னர் கப்பல் போன்றவற்றில் அதிகப் போட்டித்திறனைக் கொண்டுள்ளது.",
                ),
                text(
                    "그러나 최근 몇 년간 한국의 조선업은 세계적인 경기 침체와 경쟁의 심화로 인해 다소 어려움을 겪고 있습니다. 이를 극복하고자 한국 조선업은 기술 혁신과 구조 개선을 통해 경쟁력을 강화하는 등 조선업 선도국의 입지를 유지하기 위한 노력을 끊임없이 하고 있습니다.",
                    "However, in recent years, South Korea’s shipbuilding industry has faced some challenges due to the global economic downturn and intensified competition. To overcome these difficulties, South Korea’s shipbuilding sector is continuously working to strengthen its competitive edge through technological innovation and structural improvements, striving to maintain its position as a leading shipbuilding nation.",
                    learnerTamil="ஆனால் கடந்த சில ஆண்டுகளாக உலகப் பொருளாதார மந்தநிலையாலும் கடுமையாகி வரும் போட்டியாலும் கொரியாவின் கப்பல் கட்டும் தொழில் ஓரளவு சிரமங்களைச் சந்தித்து வருகிறது. இதைச் சமாளிக்க, தொழில்நுட்பப் புதுமை, கட்டமைப்பு மேம்பாடு ஆகியவற்றின் மூலம் போட்டித்திறனை வலுப்படுத்துவது போன்ற முயற்சிகளைத் தொடர்ந்து செய்து, கப்பல் கட்டும் தொழிலில் முன்னணி நாடு என்ற இடத்தைத் தக்கவைக்கப் பாடுபடுகிறது.",
                ),
            ]),
        block("ship-hull-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 193,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 193 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["ship-painting-tasks", "steel-pipe-scaffold-structure", "express-changes-in-state"],
            paragraphs=[
                text("선박 도장 작업에 대해 말할 수 있다.", "I can talk about ship painting tasks.", learnerTamil="கப்பல் பூச்சு வேலைகளைப் பற்றி என்னால் பேச முடியும்."),
                text("강관 비계 구조에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the structure of steel pipe scaffolding.", learnerTamil="எஃகுக் குழாய்ச் சாரத்தின் அமைப்பைப் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("상태의 변화에 대해 표현할 수 있다.", "I can express changes in the state of something.", learnerTamil="ஒன்றின் நிலையில் ஏற்படும் மாற்றத்தை என்னால் சொல்ல முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 단어와 관계있는 것은 무엇입니까?", "What is related to the following word?", "பின்வரும் சொல்லுடன் தொடர்புடையது எது?"),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the passage and choose the statement that matches it.", "பின்வரும் பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("도료 호스", learnerEnglish="paint hose", learnerTamil="பெயிண்ட் ஹோஸ் குழாய்")],
        options=[
            option("reading-question-1-option-1", "① 재료", "① material", "① பொருள் (செய்வதற்கான பொருள்)"),
            option("reading-question-1-option-2", "② 원료", "② raw material", "② மூலப்பொருள்"),
            option("reading-question-1-option-3", "③ 기계", "③ machine", "③ இயந்திரம்"),
            option("reading-question-1-option-4", "④ 도구", "④ tool", "④ கருவி"),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        options=[
            option("reading-question-2-option-1", "① 표면의 물기를 주웠어요.", "① I picked up the moisture on the surface.", "① மேற்பரப்பின் ஈரத்தைப் பொறுக்கினேன்."),
            option("reading-question-2-option-2", "② 선체 표면의 녹을 제거했어요.", "② I removed the rust from the hull surface.", "② கப்பல் உடற்பகுதி மேற்பரப்பின் துருவை அகற்றினேன்."),
            option("reading-question-2-option-3", "③ 선체 내부의 온도를 처리했어요.", "③ I processed the temperature inside the hull.", "③ கப்பல் உடற்பகுதியின் உள்வெப்பநிலையைக் கையாண்டு முடித்தேன்."),
            option("reading-question-2-option-4", "④ 오늘 사용할 도료를 조립했어요.", "④ I assembled the paint to use today.", "④ இன்று பயன்படுத்தும் பெயிண்டைப் பாகங்களாக இணைத்தேன்."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"도장 작업을 할 때는 작업장을 환기시켜야 합니다. 그래서 도장 작업을 하기 전에 {BLANK}을/를 열어야 합니다.", learnerEnglish=f"The workplace must be ventilated during painting work. So before starting painting work, you have to open {BLANK}.", learnerTamil=f"பூச்சு வேலை செய்யும்போது பணியிடத்தில் காற்றோட்டம் ஏற்படுத்த வேண்டும். அதனால் பூச்சு வேலையைத் தொடங்கும் முன் {BLANK} ஐத் திறக்க வேண்டும்.")],
        options=[
            option("reading-question-3-option-1", "① 창문", "① window", "① ஜன்னல்"),
            option("reading-question-3-option-2", "② 줄자", "② tape measure", "② அளவு நாடா"),
            option("reading-question-3-option-3", "③ 송풍기", "③ blower", "③ காற்று ஊதி"),
            option("reading-question-3-option-4", "④ 사다리", "④ ladder", "④ ஏணி"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("에어리스 스프레이 건으로 페인트를 분사한 후 붓으로 페인트칠을 마무리합니다.", learnerEnglish="You spray the paint with an airless spray gun and then finish the painting with a brush.", learnerTamil="காற்றில்லா வண்ணத் தெளிப்புத் துப்பாக்கியால் பெயிண்டைத் தெளித்த பிறகு, தூரிகையால் வண்ணம் பூசுவதை நிறைவு செய்கிறோம்.")],
        options=[
            option("reading-question-4-option-1", "① 포장 작업", "① packaging work", "① பொதியிடும் வேலை"),
            option("reading-question-4-option-2", "② 도장 작업", "② painting/coating work", "② பூச்சு வேலை"),
            option("reading-question-4-option-3", "③ 연마 작업", "③ sanding work", "③ தேய்த்தல் வேலை"),
            option("reading-question-4-option-4", "④ 재단 작업", "④ cutting work", "④ வெட்டும் வேலை"),
        ]),
    question("reading-question-5", READING_HEADINGS[4],
        stimulus=[text("한국은 세계적으로 경쟁력 있는 조선업 국가로, 대형 선박 및 특수 선박 건조에서 높은 기술력을 갖추고 있습니다. 특히 가스운반선, 유조선, 컨테이너선 분야에서 강점을 보입니다. 최근 경기 침체로 어려움을 겪고 있지만, 기술 혁신과 구조 개선을 통해 경쟁력을 강화하고 있습니다.",
            learnerEnglish="Korea is a shipbuilding country that is competitive worldwide and has advanced technology in building large and special ships. It is especially strong in gas carriers, oil tankers, and container ships. It has recently been going through difficulties because of the economic downturn, but it is strengthening its competitiveness through technological innovation and structural improvement.",
            learnerTamil="கொரியா உலக அளவில் போட்டித்திறன் கொண்ட கப்பல் கட்டும் நாடு; பெரிய கப்பல்களையும் சிறப்புக் கப்பல்களையும் கட்டுவதில் உயர்ந்த தொழில்நுட்பத் திறனைக் கொண்டுள்ளது. குறிப்பாக எரிவாயுக் கப்பல், எண்ணெய்க் கப்பல், கண்டெய்னர் கப்பல் ஆகிய துறைகளில் வலுவாக உள்ளது. சமீபத்தில் பொருளாதார மந்தநிலையால் சிரமங்களைச் சந்தித்து வந்தாலும், தொழில்நுட்பப் புதுமை, கட்டமைப்பு மேம்பாடு ஆகியவற்றின் மூலம் போட்டித்திறனை வலுப்படுத்தி வருகிறது.")],
        options=[
            option("reading-question-5-option-1", "① 한국의 조선업체들은 주로 소형 선박을 만듭니다.", "① Korean shipbuilders mainly make small ships.", "① கொரியக் கப்பல் கட்டும் நிறுவனங்கள் முக்கியமாகச் சிறிய கப்பல்களைக் கட்டுகின்றன."),
            option("reading-question-5-option-2", "② 한국의 조선업은 유조선 분야에서는 기술력이 약합니다.", "② Korea’s shipbuilding industry is weak in oil tanker technology.", "② கொரியாவின் கப்பல் கட்டும் தொழில் எண்ணெய்க் கப்பல் துறையில் தொழில்நுட்பத் திறன் குறைந்தது."),
            option("reading-question-5-option-3", "③ 한국의 조선업은 경기 침체에도 불구하고 큰 어려움 없이 성장하고 있습니다.", "③ Korea’s shipbuilding industry is growing without much difficulty despite the economic downturn.", "③ பொருளாதார மந்தநிலை இருந்தும் கொரியாவின் கப்பல் கட்டும் தொழில் பெரிய சிரமமின்றி வளர்ந்து வருகிறது."),
            option("reading-question-5-option-4", "④ 한국은 세계적으로 특수 선박 건조 분야에서 높은 기술력을 보유하고 있습니다.", "④ Korea has advanced technology by world standards in building special ships.", "④ சிறப்புக் கப்பல்கள் கட்டும் துறையில் கொரியா உலக அளவில் உயர்ந்த தொழில்நுட்பத் திறனைக் கொண்டுள்ளது."),
        ]),
]
pages.append(page(9, 194,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 194,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 194 EPS-TOPIK reading section with five questions about ship painting and shipbuilding, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. In question 2 the page underlines the verb at the end of each choice: 주웠어요, 제거했어요, 처리했어요, and 조립했어요. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("오늘 작업할 장소가 바뀐 이유는 무엇입니까?", "Why has today’s work place changed?", "இன்று வேலை செய்யும் இடம் மாறியதற்கான காரணம் என்ன?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① A gray folding ladder with a coiled brown rope on top of it.", tamil="① சாம்பல் நிற மடிப்பு ஏணி; அதன் உச்சியில் சுருட்டிய பழுப்பு நிறக் கயிறு."),
            option("listening-question-1-option-2", english="② A gray folding ladder with a coiled brown rope on the floor next to it.", tamil="② சாம்பல் நிற மடிப்பு ஏணி; அதன் பக்கத்தில் தரையில் சுருட்டிய பழுப்பு நிறக் கயிறு."),
            option("listening-question-1-option-3", english="③ A blue platform cart with a coiled brown rope on top of it.", tamil="③ நீல நிறத் தள்ளுவண்டி; அதன் மேல் சுருட்டிய பழுப்பு நிறக் கயிறு."),
            option("listening-question-1-option-4", english="④ A blue platform cart with a coiled brown rope on the floor next to it.", tamil="④ நீல நிறத் தள்ளுவண்டி; அதன் பக்கத்தில் தரையில் சுருட்டிய பழுப்பு நிறக் கயிறு."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 칼로 씨하고 할 거예요.", "① I will do it with Carlo.", "① கார்லோவுடன் செய்வேன்."),
            option("listening-question-2-option-2", "② 내일 오전부터 할 거예요.", "② We will do it from tomorrow morning.", "② நாளை முற்பகலிலிருந்து செய்வோம்."),
            option("listening-question-2-option-3", "③ 안전난간도 설치할 거예요.", "③ We will install the safety railing, too.", "③ பாதுகாப்புத் தடுப்புக் கம்பியையும் பொருத்துவோம்."),
            option("listening-question-2-option-4", "④ 오늘 네 시간 정도 할 거예요.", "④ We will do it for about four hours today.", "④ இன்று சுமார் நான்கு மணி நேரம் செய்வோம்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-3-option-1", "① 작업 태도", "① work attitude", "① வேலை மனப்பான்மை"),
            option("listening-question-3-option-2", "② 작업 장소", "② work place", "② வேலை இடம்"),
            option("listening-question-3-option-3", "③ 작업 수칙", "③ work rules", "③ வேலை விதிமுறைகள்"),
            option("listening-question-3-option-4", "④ 작업 순서", "④ work order (sequence)", "④ வேலை வரிசை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-4-option-1", "① 마스크를 주문했습니다.", "① I ordered a mask.", "① முகக்கவசத்தை ஆர்டர் செய்தேன்."),
            option("listening-question-4-option-2", "② 마스크는 작업대 옆에 있습니다.", "② The mask is next to the workbench.", "② முகக்கவசம் வேலை மேசையின் பக்கத்தில் உள்ளது."),
            option("listening-question-4-option-3", "③ 지금 바로 마스크를 쓰겠습니다.", "③ I will put on a mask right now.", "③ இப்போதே முகக்கவசத்தை அணிகிறேன்."),
            option("listening-question-4-option-4", "④ 저기 마스크를 쓴 사람이 칼로 씨입니다.", "④ The person over there wearing a mask is Carlo.", "④ அங்கே முகக்கவசம் அணிந்திருப்பவர்தான் கார்லோ."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[4],
        options=[
            option("listening-question-5-option-1", "① 바람이 너무 강해서", "① because the wind is too strong", "① காற்று மிகவும் பலமாக இருப்பதால்"),
            option("listening-question-5-option-2", "② 작업할 사람이 없어서", "② because there is no one to do the work", "② வேலை செய்ய ஆள் இல்லாததால்"),
            option("listening-question-5-option-3", "③ 작업 계획이 잘못돼서", "③ because the work plan is wrong", "③ வேலைத் திட்டம் தவறாக இருப்பதால்"),
            option("listening-question-5-option-4", "④ 도장 작업을 빨리 마쳐서", "④ because the painting work was finished early", "④ பூச்சு வேலை சீக்கிரம் முடிந்ததால்"),
        ]),
]

listening_script = [
    text("1. 여: 로프가 어디에 있어요?\n남: 사다리 옆에 있어요.", learnerEnglish="1. Woman: Where is the rope?\nMan: It is next to the ladder.", learnerTamil="1. பெண்: கயிறு எங்கே இருக்கிறது?\nஆண்: ஏணியின் பக்கத்தில் இருக்கிறது."),
    text("2. 남: 비계 설치 작업은 언제 시작해요?", learnerEnglish="2. Man: When does the scaffold installation work start?", learnerTamil="2. ஆண்: சாரம் அமைக்கும் வேலை எப்போது தொடங்கும்?"),
    text("3. 남: 깔판 작업을 모두 끝냈는데 밑받침 철물을 설치할까요?\n여: 네, 그럽시다. 밑받침 철물 작업 후에 비계기둥을 세워 주세요.", learnerEnglish="3. Man: We have finished all the floorboard work. Shall we install the base metal fittings?\nWoman: Yes, let’s do that. After the base metal fitting work, please set up the scaffold poles.", learnerTamil="3. ஆண்: அடிப்பலகை வேலை முழுவதும் முடிந்துவிட்டது; அடிப்பகுதி உலோகத் தாங்கிகளைப் பொருத்தலாமா?\nபெண்: சரி, அப்படியே செய்வோம். அடிப்பகுதி உலோகத் தாங்கி வேலைக்குப் பிறகு சாரத் தூண்களை நிறுத்துங்கள்."),
    text("4. 여: 칼로 씨, 도장 작업 중에는 마스크를 꼭 착용하세요.", learnerEnglish="4. Woman: Carlo, be sure to wear a mask during painting work.", learnerTamil="4. பெண்: கார்லோ, பூச்சு வேலையின்போது கட்டாயம் முகக்கவசம் அணியுங்கள்."),
    text("5. 남: 오늘 작업할 곳은 갑판이지요? 빨리 가서 도장 작업을 마치겠습니다.\n여: 아, 오늘은 실내 작업부터 먼저 합시다.\n남: 작업 계획서를 보면 오늘은 갑판 도장 작업을 해야 되는데요.\n여: 오늘 바람이 너무 많이 불어서 야외 작업은 어려울 것 같아요.", learnerEnglish="5. Man: The place to work today is the deck, right? I’ll go quickly and finish the painting work.\nWoman: Ah, let’s do the indoor work first today.\nMan: According to the work plan, we have to paint the deck today.\nWoman: The wind is blowing too hard today, so outdoor work seems difficult.", learnerTamil="5. ஆண்: இன்று வேலை செய்ய வேண்டிய இடம் கப்பல் தளம்தானே? சீக்கிரம் போய்ப் பூச்சு வேலையை முடிக்கிறேன்.\nபெண்: ஓ, இன்று முதலில் உட்புற வேலையைச் செய்வோம்.\nஆண்: வேலைத் திட்ட அறிக்கையைப் பார்த்தால் இன்று கப்பல் தளத்தில் பூச்சு வேலை செய்ய வேண்டும் என்று இருக்கிறதே.\nபெண்: இன்று காற்று மிகவும் பலமாக வீசுவதால் வெளிப்புற வேலை கடினமாக இருக்கும் என்று நினைக்கிறேன்."),
]
pages.append(page(10, 195,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 195,
            source_note="Printed audio track 267; no playable recording was supplied or found. Question 1 is printed without a final period.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 195 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(267),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 195,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 195 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 48,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 186–195. The sidecar preserves the opener and objectives, all 46 vocabulary entries from pages 187 and 190, the unanswered word-bank and matching exercises, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the shipbuilding industry article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 263–267 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-48.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-48-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-48.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-48-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
