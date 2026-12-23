"""Generate Chapter 47 learner data and its verified source-book sidecar.

Run generate-chapter-47-assets.py against the supplied 47.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-47/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-47"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "47.pdf (user-provided source)"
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
            "src": "/images/chapter-47/" + rel,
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
    image_path = f"/images/chapter-47/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 177 and 180.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
TOOLS = "Fishery Tools"
ACTIVITIES = "Fishery Activities"
FISHERY_RELATED = "Fishery Related Words"
FARM = "Aquaculture Farm and Equipment"
TASKS = "Aquaculture Tasks"
AQUA_RELATED = "Aquaculture Related Words"
vocabulary_source = [
    # Page 177: twelve pictured tools under 어업 도구.
    vocab("그물", "geumul", "மீன்பிடி வலை.", "fishing net", TOOLS, 177,
          "그물에 물고기가 많아요.", "Geumure mulgogiga manayo.", "வலையில் நிறைய மீன்கள் உள்ளன.", "There are many fish in the net."),
    vocab("통발", "tongbal", "மீன் பொறி.", "fish trap", TOOLS, 177,
          "통발로 문어를 잡아요.", "Tongballo muneoreul jabayo.", "மீன் பொறியால் ஆக்டோபஸைப் பிடிக்கிறேன்.", "I catch octopus with a fish trap.", "medium"),
    vocab("양망기", "yangmanggi", "வலை இழுக்கும் இயந்திரம்.", "net hauler", TOOLS, 177,
          "양망기가 고장 났어요.", "Yangmanggiga gojang nasseoyo.", "வலை இழுக்கும் இயந்திரம் பழுதாகிவிட்டது.", "The net hauler broke down.", "medium"),
    vocab("밧줄", "batjul", "கயிறு.", "rope", TOOLS, 177,
          "밧줄을 단단히 묶으세요.", "Batjureul dandanhi mukkeuseyo.", "கயிற்றை இறுக்கமாகக் கட்டுங்கள்.", "Tie the rope tightly."),
    vocab("차광막", "chagwangmak", "நிழல் துணி.", "shade cloth", TOOLS, 177,
          "더워서 차광막을 쳤어요.", "Deowoseo chagwangmageul chyeosseoyo.", "வெப்பமாக இருந்ததால் நிழல் துணியைக் கட்டினோம்.", "It was hot, so we put up a shade cloth.", "medium"),
    vocab("닻", "dat", "நங்கூரம்.", "anchor", TOOLS, 177,
          "배가 닻을 내렸어요.", "Baega dacheul naeryeosseoyo.", "கப்பல் நங்கூரமிட்டது.", "The ship dropped anchor.", "medium"),
    vocab("부표", "bupyo", "மிதவை.", "buoy", TOOLS, 177,
          "바다에 빨간 부표가 떠 있어요.", "Badae ppalgan bupyoga tteo isseoyo.", "கடலில் சிவப்பு மிதவை மிதந்துகொண்டிருக்கிறது.", "A red buoy is floating on the sea.", "medium"),
    vocab("바늘대", "baneuldae", "வலை பின்னும் ஊசி.", "netting needle", TOOLS, 177,
          "바늘대로 그물을 고쳐요.", "Baneuldaero geumureul gochyeoyo.", "வலை பின்னும் ஊசியால் வலையைச் சரிசெய்கிறேன்.", "I fix the net with a netting needle.", "medium"),
    vocab("뜰채", "tteulchae", "கைவலை.", "hand net", TOOLS, 177,
          "뜰채로 물고기를 건져요.", "Tteulchaero mulgogireul geonjyeoyo.", "கைவலையால் மீனை வெளியே எடுக்கிறேன்.", "I scoop out fish with a hand net.", "medium"),
    vocab("바구니", "baguni", "கூடை.", "basket", TOOLS, 177,
          "바구니에 생선을 담아요.", "Bagunie saengseoneul damayo.", "கூடையில் மீன்களைப் போடுகிறேன்.", "I put the fish in a basket."),
    vocab("낚시 바늘", "naksi baneul", "தூண்டில் முள்.", "fishing hook", TOOLS, 177,
          "낚시 바늘에 손을 다쳤어요.", "Naksi baneure soneul dachyeosseoyo.", "தூண்டில் முள்ளால் கையில் காயம் ஏற்பட்டது.", "I hurt my hand on a fishing hook."),
    vocab("고압 분사기", "goap bunsagi", "உயர் அழுத்த நீர்த் தெளிப்பான்.", "pressure washer", TOOLS, 177,
          "고압 분사기로 바닥을 씻어요.", "Goap bunsagiro badageul ssiseoyo.", "உயர் அழுத்த நீர்த் தெளிப்பானால் தரையைக் கழுவுகிறேன்.", "I wash the floor with a pressure washer.", "medium"),
    # Page 177: four pictured actions under 어업 활동.
    vocab("끌어올리다", "kkeureoollida", "மேலே இழுத்தல்.", "to pull up", ACTIVITIES, 177,
          "둘이서 그물을 끌어올렸어요.", "Duriseo geumureul kkeureoollyeosseoyo.", "இரண்டு பேர் சேர்ந்து வலையை மேலே இழுத்தோம்.", "The two of us pulled up the net.", "medium"),
    vocab("세척하다", "secheokhada", "கழுவுதல்.", "to clean", ACTIVITIES, 177,
          "작업이 끝나면 장비를 세척해요.", "Jageobi kkeunnamyeon jangbireul secheokhaeyo.", "வேலை முடிந்ததும் உபகரணங்களைக் கழுவுகிறோம்.", "We clean the equipment when the work is done."),
    vocab("건조하다/말리다", "geonjohada/mallida", "உலர்த்துதல்.", "to dry", ACTIVITIES, 177,
          "작업복을 밖에서 말려요.", "Jageopbogeul bakkeseo mallyeoyo.", "வேலை உடையை வெளியே உலர்த்துகிறேன்.", "I dry my work clothes outside."),
    vocab("(그물을) 수선하다", "(geumureul) suseonhada", "(வலையைப்) பழுதுபார்த்தல்.", "to mend (a net)", ACTIVITIES, 177,
          "어부가 그물을 수선하고 있어요.", "Eobuga geumureul suseonhago isseoyo.", "மீனவர் வலையைப் பழுதுபார்த்துக்கொண்டிருக்கிறார்.", "A fisherman is mending a net.", "medium"),
    # Page 177: four related words in the blue strip.
    vocab("갑판", "gappan", "கப்பல் தளம்.", "deck", FISHERY_RELATED, 177,
          "갑판이 미끄러우니까 조심하세요.", "Gappani mikkeureounikka josimhaseyo.", "கப்பல் தளம் வழுக்கும்; கவனமாக இருங்கள்.", "The deck is slippery, so be careful.", "medium"),
    vocab("흔들리다", "heundeullida", "ஆடுதல்; அசைதல்.", "to be shaken", FISHERY_RELATED, 177,
          "바람이 불어서 배가 흔들려요.", "Barami bureoseo baega heundeullyeoyo.", "காற்று வீசுவதால் படகு ஆடுகிறது.", "The wind is blowing, so the boat is shaking."),
    vocab("찢어지다", "jjijeojida", "கிழிதல்.", "to be torn", FISHERY_RELATED, 177,
          "장갑이 찢어졌어요.", "Janggabi jjijeojyeosseoyo.", "கையுறை கிழிந்துவிட்டது.", "The glove got torn."),
    vocab("물고기", "mulgogi", "மீன்.", "fish", FISHERY_RELATED, 177,
          "바다에 물고기가 많이 살아요.", "Badae mulgogiga mani sarayo.", "கடலில் நிறைய மீன்கள் வாழ்கின்றன.", "Many fish live in the sea."),
    # Page 180: six pictured places, animals, and equipment, then four pictured tasks.
    vocab("양식장", "yangsikjang", "மீன் வளர்ப்புப் பண்ணை.", "aquaculture farm", FARM, 180,
          "저는 새우 양식장에서 일해요.", "Jeoneun saeu yangsikjangeseo ilhaeyo.", "நான் இறால் வளர்ப்புப் பண்ணையில் வேலை செய்கிறேன்.", "I work at a shrimp farm."),
    vocab("수조", "sujo", "நீர்த் தொட்டி.", "tank", FARM, 180,
          "수조에 물을 채워요.", "Sujoe mureul chaewoyo.", "தொட்டியில் தண்ணீர் நிரப்புகிறேன்.", "I fill the tank with water."),
    vocab("펌프", "peompeu", "பம்ப்; நீரேற்றி.", "pump", FARM, 180,
          "펌프를 켜 주세요.", "Peompeureul kyeo juseyo.", "பம்பை இயக்குங்கள்.", "Please turn on the pump."),
    vocab("물고기/어류", "mulgogi/eoryu", "மீன் / மீனினம்.", "fish", FARM, 180,
          "이 호수에는 다양한 어류가 있어요.", "I hosueneun dayanghan eoryuga isseoyo.", "இந்த ஏரியில் பலவகை மீன்கள் உள்ளன.", "There are various kinds of fish in this lake."),
    vocab("산소 공급기", "sanso gonggeupgi", "ஆக்ஸிஜன் வழங்கும் கருவி.", "oxygen supply system", FARM, 180,
          "산소 공급기가 멈추면 물고기가 위험해요.", "Sanso gonggeupgiga meomchumyeon mulgogiga wiheomhaeyo.", "ஆக்ஸிஜன் வழங்கும் கருவி நின்றுவிட்டால் மீன்களுக்கு ஆபத்து.", "If the oxygen supply system stops, the fish are in danger.", "medium"),
    vocab("온도계", "ondogye", "வெப்பமானி.", "thermometer", FARM, 180,
          "온도계가 25도를 가리켜요.", "Ondogyega isibodoreul garikyeoyo.", "வெப்பமானி 25 டிகிரியைக் காட்டுகிறது.", "The thermometer shows 25 degrees."),
    vocab("어류 상태를 확인하다", "eoryu sangtaereul hwaginhada", "மீன்களின் நிலையைச் சரிபார்த்தல்.", "to check the condition of the fish", TASKS, 180,
          "아침마다 어류 상태를 확인해요.", "Achimmada eoryu sangtaereul hwaginhaeyo.", "தினமும் காலையில் மீன்களின் நிலையைச் சரிபார்க்கிறேன்.", "I check the condition of the fish every morning.", "medium"),
    vocab("사료를 주다", "saryoreul juda", "தீவனம் கொடுத்தல்.", "to feed the fish", TASKS, 180,
          "하루에 두 번 사료를 줘요.", "Harue du beon saryoreul jwoyo.", "ஒரு நாளைக்கு இரண்டு முறை தீவனம் கொடுக்கிறேன்.", "I feed the fish twice a day."),
    vocab("수질을 측정하다", "sujireul cheukjeonghada", "நீரின் தரத்தை அளவிடுதல்.", "to check the water quality", TASKS, 180,
          "일주일에 한 번 수질을 측정해요.", "Iljuire han beon sujireul cheukjeonghaeyo.", "வாரத்திற்கு ஒருமுறை நீரின் தரத்தை அளவிடுகிறேன்.", "I check the water quality once a week.", "medium"),
    vocab("어류를 선별하다", "eoryureul seonbyeolhada", "மீன்களைத் தரம் பிரித்தல்.", "to sort fish", TASKS, 180,
          "오늘은 어류를 선별하는 날이에요.", "Oneureun eoryureul seonbyeolhaneun narieyo.", "இன்று மீன்களைத் தரம் பிரிக்கும் நாள்.", "Today is the day we sort the fish.", "medium"),
    # Page 180: eight related words in the blue strip.
    vocab("추가하다", "chugahada", "கூடுதலாகச் சேர்த்தல்.", "to add", AQUA_RELATED, 180,
          "물을 조금 더 추가하세요.", "Mureul jogeum deo chugahaseyo.", "இன்னும் கொஞ்சம் தண்ணீர் சேருங்கள்.", "Add a little more water."),
    vocab("꼬이다", "kkoida", "சிக்கிக்கொள்ளுதல்.", "to get tangled", AQUA_RELATED, 180,
          "줄이 꼬여서 풀고 있어요.", "Juri kkoyeoseo pulgo isseoyo.", "கயிறு சிக்கிக்கொண்டதால் அவிழ்த்துக்கொண்டிருக்கிறேன்.", "The line got tangled, so I am untangling it.", "medium"),
    vocab("접히다", "jeopida", "மடங்குதல்.", "to be folded", AQUA_RELATED, 180,
          "종이가 반으로 접혀 있어요.", "Jongiga baneuro jeopyeo isseoyo.", "காகிதம் பாதியாக மடிந்துள்ளது.", "The paper is folded in half.", "medium"),
    vocab("대비하다", "daebihada", "முன்னேற்பாடு செய்தல்.", "to prepare", AQUA_RELATED, 180,
          "태풍에 대비해서 배를 묶었어요.", "Taepunge daebihaeseo baereul mukkeosseoyo.", "சூறாவளிக்கு முன்னேற்பாடாகப் படகைக் கட்டி வைத்தோம்.", "We tied up the boat to prepare for the typhoon.", "medium"),
    vocab("유통기한", "yutonggihan", "காலாவதித் தேதி.", "expiration date", AQUA_RELATED, 180,
          "유통기한을 꼭 확인하세요.", "Yutonggihaneul kkok hwaginhaseyo.", "காலாவதித் தேதியைக் கட்டாயம் சரிபாருங்கள்.", "Be sure to check the expiration date.", "medium"),
    vocab("예비용", "yebiyong", "உதிரியாக வைத்தது.", "spare", AQUA_RELATED, 180,
          "예비용 밧줄도 챙기세요.", "Yebiyong batjuldo chaenggiseyo.", "உதிரிக் கயிற்றையும் எடுத்துக்கொள்ளுங்கள்.", "Take a spare rope, too.", "medium"),
    vocab("산소 농도", "sanso nongdo", "ஆக்ஸிஜன் செறிவு.", "oxygen concentration", AQUA_RELATED, 180,
          "산소 농도가 낮으면 알려 주세요.", "Sanso nongdoga najeumyeon allyeo juseyo.", "ஆக்ஸிஜன் செறிவு குறைவாக இருந்தால் சொல்லுங்கள்.", "Let me know if the oxygen concentration is low.", "medium"),
    vocab("보고하다", "bogohada", "அறிக்கை அளித்தல்.", "to report", AQUA_RELATED, 180,
          "문제가 생기면 바로 보고하세요.", "Munjega saenggimyeon baro bogohaseyo.", "பிரச்சினை ஏற்பட்டால் உடனே தெரிவியுங்கள்.", "Report it right away if a problem comes up."),
]

category_descriptions = {
    TOOLS: "Twelve tools and pieces of equipment for fishing pictured on page 177.",
    ACTIVITIES: "Four things people do with a fishing net, pictured on page 177.",
    FISHERY_RELATED: "Four useful words printed in the page 177 related-word strip.",
    FARM: "An aquaculture farm, its tanks, fish, and equipment pictured on page 180.",
    TASKS: "Four jobs done at an aquaculture farm, pictured on page 180.",
    AQUA_RELATED: "Eight useful words printed in the page 180 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    TOOLS: "fishery-tools",
    ACTIVITIES: "fishery-activities",
    FISHERY_RELATED: "fishery-related-words",
    FARM: "aquaculture-farm-and-equipment",
    TASKS: "aquaculture-tasks",
    AQUA_RELATED: "aquaculture-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch47-v{item_index:03d}",
        "chapter": 47,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-47/vocabulary/items/ch47-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-47", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "while-doing-neun-dongane",
        "koreanPattern": "-는 동안에",
        "tamilTitle": "ஒரு செயல் நடக்கும் நேரத்தில்: ‘…செய்துகொண்டிருக்கும்போது’",
        "beginnerSummaryTamil": "ஒரு செயல் தொடர்ந்து நடக்கும் நேரத்தைச் சொல்ல வினைச்சொல்லுடன் -는 동안에 சேர்க்கப்படுகிறது. அந்த நேரத்தில் வேறொரு செயல் நடக்கிறது அல்லது நடக்க வேண்டும் என்று அடுத்த பகுதியில் சொல்லலாம்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -는 동안에",
                "formula": "작동하다 → 작동하는 동안에 · 끌어올리다 → 끌어올리는 동안에",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -는 동안에 சேர்க்கவும். இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் -는 தான் வரும்.",
            },
            {
                "titleTamil": "வேர் ㄹ இல் முடிந்தால்",
                "formula": "만들다 → 만드는 동안에",
                "explanationTamil": "வேர் ㄹ இல் முடிந்தால் -는 க்கு முன் அந்த ㄹ நீங்கும்.",
            },
            {
                "titleTamil": "‘에’ இல்லாமலும் சொல்லலாம்",
                "formula": "세척하는 동안에 = 세척하는 동안",
                "explanationTamil": "பேச்சில் 에-வை விட்டுவிட்டு -는 동안 என்று மட்டும் சொல்லலாம்; பொருள் மாறாது.",
            },
            {
                "titleTamil": "கால அளவைக் குறிக்கும் பெயர்ச்சொல் + 동안에",
                "formula": "일주일 + 동안(에) → 일주일 동안(에)",
                "explanationTamil": "வாரம், மணி நேரம் போன்ற கால அளவைக் குறிக்கும் பெயர்ச்சொல்லுடன் -는 இல்லாமல் நேரடியாக 동안에 சேர்க்கவும்.",
            },
        ],
        "examples": [
            {
                "korean": "기계가 작동하는 동안(에) 소음이 발생할 수 있어요.",
                "romanization": "Gigyega jakdonghaneun dongan(e) soeumi balsaenghal su isseoyo.",
                "tamilMeaning": "இயந்திரம் இயங்கும்போது சத்தம் ஏற்படலாம்.",
                "source": "textbook",
                "sourcePage": 178,
            },
            {
                "korean": "내가 밧줄을 끌어올리는 동안(에) 다른 어구들을 정리해 주세요.",
                "romanization": "Naega batjureul kkeureoollineun dongan(e) dareun eogudeureul jeongnihae juseyo.",
                "tamilMeaning": "நான் கயிற்றை மேலே இழுக்கும்போது மற்ற மீன்பிடிக் கருவிகளை ஒழுங்குபடுத்துங்கள்.",
                "source": "textbook",
                "sourcePage": 178,
            },
            {
                "korean": "그물을 세척하는 동안(에) 푸캄 씨는 창고에 가서 밧줄 좀 가져오세요.",
                "romanization": "Geumureul secheokhaneun dongan(e) Pukam ssineun changgoe gaseo batjul jom gajyeooseyo.",
                "tamilMeaning": "வலையைக் கழுவும் நேரத்தில், புகாம், நீங்கள் கிடங்கிற்குச் சென்று கயிற்றைக் கொண்டு வாருங்கள்.",
                "source": "textbook",
                "sourcePage": 178,
            },
            {
                "korean": "일주일 동안 작업 교육을 받았어요.",
                "romanization": "Iljuil dongan jageop gyoyugeul badasseoyo.",
                "tamilMeaning": "ஒரு வாரம் வேலைப் பயிற்சி பெற்றேன்.",
                "source": "textbook",
                "sourcePage": 178,
            },
        ],
        "tipTamil": "-(으)면서 உடன் குழப்பிக்கொள்ளாதீர்கள்: -(으)면서 இல் ஒரே நபர் இரண்டு செயல்களையும் ஒன்றாகச் செய்கிறார்; -는 동안에 இல் ஒருவர் ஒன்றைச் செய்யும்போது வேறொருவர் வேறொன்றைச் செய்யலாம்.",
        "sourcePages": [178],
    },
    {
        "id": "decide-or-promise-giro-hada",
        "koreanPattern": "-기로 하다",
        "tamilTitle": "‘…செய்ய முடிவு செய்தேன்’ என்று முடிவு, திட்டம், வாக்குறுதியைச் சொல்லுதல்",
        "beginnerSummaryTamil": "எடுத்த முடிவு, மன உறுதி, திட்டம் அல்லது வாக்குறுதியைச் சொல்ல வினைச்சொல்லுடன் -기로 하다 சேர்க்கப்படுகிறது. முடிவு ஏற்கெனவே எடுக்கப்பட்டிருந்தால் -기로 했어요 அல்லது -기로 했습니다 என்று சொல்வார்கள்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -기로 하다",
                "formula": "청소하다 → 청소하기로 하다 · 설치하다 → 설치하기로 하다",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -기로 하다 சேர்க்கவும். இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் வடிவம் மாறாது.",
            },
            {
                "titleTamil": "எடுத்த முடிவு: -기로 했어요",
                "formula": "점검하다 → 점검하기로 했어요 / 점검하기로 했습니다",
                "explanationTamil": "செய்ய முடிவு செய்துவிட்டோம் என்று சொல்ல 하다-வை இறந்த காலத்தில் பயன்படுத்தவும். செயல் இனிமேல்தான் நடக்கும் என்றாலும் முடிவு ஏற்கெனவே எடுக்கப்பட்டது.",
            },
            {
                "titleTamil": "சேர்ந்து செய்ய ஒப்புக்கொள்ளுதல்: -기로 해요",
                "formula": "확인하다 → 같이 확인하기로 해요",
                "explanationTamil": "‘இதைச் சேர்ந்து செய்வோம்’ என்று மற்றவரிடம் முன்மொழிய -기로 해요 என்று சொல்லலாம்.",
            },
        ],
        "examples": [
            {
                "korean": "제가 수조를 청소하기로 했어요.",
                "romanization": "Jega sujoreul cheongsohagiro haesseoyo.",
                "tamilMeaning": "நான் நீர்த் தொட்டியைச் சுத்தம் செய்வதாக முடிவாகியுள்ளது.",
                "source": "textbook",
                "sourcePage": 181,
            },
            {
                "korean": "다음 주에 펌프를 설치하기로 했습니다.",
                "romanization": "Daeum jue peompeureul seolchihagiro haetseumnida.",
                "tamilMeaning": "அடுத்த வாரம் பம்பைப் பொருத்த முடிவு செய்துள்ளோம்.",
                "source": "textbook",
                "sourcePage": 181,
            },
            {
                "korean": "오늘 산소 공급기를 점검하기로 했습니다.",
                "romanization": "Oneul sanso gonggeupgireul jeomgeomhagiro haetseumnida.",
                "tamilMeaning": "இன்று ஆக்ஸிஜன் வழங்கும் கருவியை ஆய்வு செய்ய முடிவு செய்துள்ளோம்.",
                "source": "textbook",
                "sourcePage": 181,
            },
        ],
        "tipTamil": "-기로 했지요? என்று கேட்டால் ‘…செய்வதாக முடிவு செய்தோம் அல்லவா?’ என்று முன்பே பேசி முடிவு செய்ததை உறுதிப்படுத்துவதாகும்: 오늘 펌프를 설치하기로 했지요?",
        "sourcePages": [181],
    },
]

source_limitations = [
    "Tracks 258, 259, 260, 261, and 262 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Vocabulary matching, picture conversations, grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The four related words on page 177 and the eight related words on page 180 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "The expiration date word is printed as one word (유통기한) in the page 180 vocabulary and as two (유통 기한) in the page 181 exercise. Both printed spellings are kept.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 47,
    "slug": "chapter-47",
    "title": "연안 어업과 양식",
    "englishTitle": "Coastal Fishery and Aquaculture",
    "description": "Learn vocabulary for fishing tools, net care, and aquaculture farms, say what happens while something else is going on with -는 동안에, talk about decisions and plans with -기로 하다, and read about Korea's aquaculture industry.",
    "heroImage": "/images/chapter-47/hero-coastal-fishery-and-aquaculture.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "오늘 그물을 수선하기로 했지요?",
        "romanization": "Oneul geumureul suseonhagiro haetjiyo?",
        "tamilMeaning": "இன்று வலையைப் பழுதுபார்க்க முடிவு செய்தோம் அல்லவா?",
        "englishMeaning": "We decided to mend the net today, right?",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 176–185",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 176–185. The source-book sidecar preserves the opener and objectives, the page 177 fishery vocabulary and unanswered matching exercise, the page 180 aquaculture vocabulary and unanswered picture conversations, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the aquaculture industry article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(176, 186)),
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
    return [f"ch47-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 176,
    text("연안 어업과 양식", "Coastal Fishery and Aquaculture", learnerTamil="கரையோர மீன்பிடியும் மீன் வளர்ப்பும்"),
    [
        block("chapter-opening", "chapter-intro", text("연안 어업과 양식", "Coastal Fishery and Aquaculture", learnerTamil="கரையோர மீன்பிடியும் மீன் வளர்ப்பும்"), 1, 176,
            illustration=illustration("hero-coastal-fishery-and-aquaculture.webp", "Printed page 176 Chapter 47 opener showing a fishing boat pulling a long net with yellow floats out of the sea at sunset, plus two speech bubbles about mending a net."),
            paragraphs=[
                text("문법: -는 동안에 · -기로 하다", learnerEnglish="Grammar: -는 동안에 · -기로 하다"),
                text("어업 도구와 어업 활동 관련 어휘", "Vocabulary Related to Fishery Tools and Activities", learnerTamil="மீன்பிடிக் கருவிகள், மீன்பிடி வேலைகள் தொடர்பான சொற்கள்"),
                text("양식업 관련 어휘", "Vocabulary Related to Aquaculture", learnerTamil="மீன் வளர்ப்பு தொடர்பான சொற்கள்"),
                text("문화와 정보: 한국의 양식업", "Culture & Information: Korea's Aquaculture Industry", learnerTamil="கலாச்சாரமும் தகவலும்: கொரியாவின் மீன் வளர்ப்புத் தொழில்"),
            ],
            examples=[
                text("오늘 그물을 수선하기로 했지요?", learnerEnglish="We decided to mend the net today, right?", learnerTamil="இன்று வலையைப் பழுதுபார்க்க முடிவு செய்தோம் அல்லவா?"),
                text("맞아요. 그물이 찢어져서 빨리 고쳐야 돼요.", learnerEnglish="That’s right. The net is torn, so we have to fix it quickly.", learnerTamil="ஆம். வலை கிழிந்துவிட்டதால் சீக்கிரம் சரிசெய்ய வேண்டும்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 176,
            paragraphs=[
                text("어업 도구와 어업 활동에 대해 말할 수 있다.", "Can talk about fishery tools and activities.", learnerTamil="மீன்பிடிக் கருவிகளையும் மீன்பிடி வேலைகளையும் பற்றிப் பேச முடியும்."),
                text("양식업에서 사용하는 장비에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about equipment used in aquaculture.", learnerTamil="மீன் வளர்ப்பில் பயன்படுத்தும் உபகரணங்களைப் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

RELATED_ITEMS = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்.")
pages.append(page(2, 177,
    text("어휘 1 · 어업 도구와 어업 활동 관련 어휘", "VOCABULARY 1 · Fishery Tools and Activities", learnerTamil="சொற்கள் 1 · மீன்பிடிக் கருவிகளும் வேலைகளும்"),
    [
        block("fishery-tools-vocabulary", "vocabulary", text("어업 도구", "fishery tools", learnerTamil="மீன்பிடிக் கருவிகள்"), 2, 177,
            illustration=illustration("vocabulary/fishery-tools-and-activities.webp", "Printed page 177 photos of twelve fishery tools, from a fishing net to a pressure washer, above four drawings of people pulling up, cleaning, drying, and mending a net."),
            vocabularyIds=vocabulary_ids(1, 12)),
        block("fishery-activities-vocabulary", "vocabulary", text("어업 활동", "fishery activities", learnerTamil="மீன்பிடி வேலைகள்"), 2, 177,
            illustration=illustration("vocabulary/fishery-activities.webp", "Printed page 177 four drawings: pulling a net up beside a boat, hosing a net, a net hanging on poles, and a person mending a net."),
            vocabularyIds=vocabulary_ids(13, 16)),
        block("fishery-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 177,
            source_note="The blue strip below the page 177 vocabulary contains four related words.",
            vocabularyIds=vocabulary_ids(17, 20)),
        block("fishery-tools-matching-practice", "activity", RELATED_ITEMS, 2, 177,
            illustration=illustration("practice/fishery-tools-matching.webp", "Printed page 177 four fishery tool names to match with four descriptions; none is connected."),
            activities=[activity("fishery-tools-matching", "matching", RELATED_ITEMS,
                prompt_items=[
                    text("(1) 통발", learnerEnglish="(1) fish trap", learnerTamil="(1) மீன் பொறி"),
                    text("(2) 양망기", learnerEnglish="(2) net hauler", learnerTamil="(2) வலை இழுக்கும் இயந்திரம்"),
                    text("(3) 부표", learnerEnglish="(3) buoy", learnerTamil="(3) மிதவை"),
                    text("(4) 차광막", learnerEnglish="(4) shade cloth", learnerTamil="(4) நிழல் துணி"),
                    text("햇빛을 막아 주는 큰 천", learnerEnglish="a large cloth that blocks the sunlight", learnerTamil="சூரிய ஒளியைத் தடுக்கும் பெரிய துணி"),
                    text("물속에 넣어 물고기를 잡을 때 사용하는 도구", learnerEnglish="a tool put in the water to catch fish", learnerTamil="தண்ணீருக்குள் வைத்து மீன் பிடிக்கப் பயன்படுத்தும் கருவி"),
                    text("그물의 위치를 알려 주는 표지", learnerEnglish="a marker that shows where the net is", learnerTamil="வலை இருக்கும் இடத்தைக் காட்டும் அடையாளம்"),
                    text("그물을 끌어올릴 때 사용하는 기계", learnerEnglish="a machine used to pull up the net", learnerTamil="வலையை மேலே இழுக்கப் பயன்படுத்தும் இயந்திரம்"),
                ],
                note="The four terms and four descriptions are printed in source order; no matching lines are drawn and no matches are assigned.")]),
    ]))

DONGANE_SENTENCES = text("[보기]와 같이 문장을 쓰세요.", "Write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்.")
CORRECT_OPTIONS = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(3, 178,
    text("문법 1 · -는 동안에", "GRAMMAR 1 · -는 동안에", learnerTamil="இலக்கணம் 1 · -는 동안에"),
    [
        block("neun-dongane-grammar", "grammar", text(korean="-는 동안에", learnerEnglish="Grammar: -는 동안에", learnerTamil="ஒரு செயல் நடக்கும் நேரத்தைச் சொல்லும் -는 동안에"), 3, 178,
            illustration=illustration("grammar/neun-dongane-pattern.webp", "Printed page 178 explanation of -는 동안에 with three examples and a note with one example about using 동안에 after nouns for a period of time."),
            paragraphs=[
                text("‘-는 동안에’는 동사에 붙어 어떤 행위가 계속되는 시간을 나타낸다. ‘에’를 생략하여 사용할 수 있다.", "‘-는 동안에’ is attached to a verb to indicate the time during which another action continues. It can also be used with the omission of ‘에’.", learnerTamil="‘-는 동안에’ வினைச்சொல்லுடன் சேர்ந்து ஒரு செயல் தொடர்ந்து நடக்கும் நேரத்தைக் காட்டுகிறது. ‘에’-வை விட்டுவிட்டும் பயன்படுத்தலாம்."),
                text("※ 기간을 나타내는 명사와 함께 사용할 때는 ‘명사 동안에’의 구성으로 사용한다.", "When used with a noun indicating a period of time, it takes the form ‘noun 동안에’.", learnerTamil="கால அளவைக் குறிக்கும் பெயர்ச்சொல்லுடன் பயன்படுத்தும்போது ‘பெயர்ச்சொல் + 동안에’ என்ற வடிவத்தில் வரும்."),
            ],
            examples=[
                text("기계가 작동하는 동안(에) 소음이 발생할 수 있어요.", learnerEnglish="There may be noise while the machine is running.", learnerTamil="இயந்திரம் இயங்கும்போது சத்தம் ஏற்படலாம்."),
                text("내가 밧줄을 끌어올리는 동안(에) 다른 어구들을 정리해 주세요.", learnerEnglish="While I pull up the rope, please put the other fishing gear in order.", learnerTamil="நான் கயிற்றை மேலே இழுக்கும்போது மற்ற மீன்பிடிக் கருவிகளை ஒழுங்குபடுத்துங்கள்."),
                text("그물을 세척하는 동안(에) 푸캄 씨는 창고에 가서 밧줄 좀 가져오세요.", learnerEnglish="While the net is being cleaned, Phukham, please go to the warehouse and bring some rope.", learnerTamil="வலையைக் கழுவும் நேரத்தில், புகாம், நீங்கள் கிடங்கிற்குச் சென்று கயிற்றைக் கொண்டு வாருங்கள்."),
                text("일주일 동안 작업 교육을 받았어요.", learnerEnglish="I received work training for a week.", learnerTamil="ஒரு வாரம் வேலைப் பயிற்சி பெற்றேன்."),
            ]),
        block("neun-dongane-sentence-practice", "activity", DONGANE_SENTENCES, 3, 178,
            illustration=illustration("practice/dongane-sentences.webp", "Printed page 178 one completed example and four pairs of phrases above blank answer lines."),
            examples=[text("통발을 설치하다 / 그물을 가져오다 ➡ 통발을 설치하는 동안에 푸캄 씨는 그물을 가져오세요.", learnerEnglish="set up a fish trap / bring the net ➡ While I set up the fish trap, Phukham, please bring the net.", learnerTamil="மீன் பொறி வைத்தல் / வலையைக் கொண்டு வருதல் ➡ நான் மீன் பொறி வைக்கும்போது, புகாம், நீங்கள் வலையைக் கொண்டு வாருங்கள்.")],
            activities=[activity("neun-dongane-sentence-writing", "open-response", DONGANE_SENTENCES,
                questions=[
                    question("neun-dongane-sentence-1", text(f"(1) 부표를 설치하다 / 갑판을 청소하다\n➡ {BLANK}.", learnerEnglish=f"(1) set up a buoy / clean the deck\n➡ {BLANK}.", learnerTamil=f"(1) மிதவை அமைத்தல் / கப்பல் தளத்தைச் சுத்தம் செய்தல்\n➡ {BLANK}.")),
                    question("neun-dongane-sentence-2", text(f"(2) 통발을 끌어올리다 / 밧줄을 정리하다\n➡ {BLANK}.", learnerEnglish=f"(2) pull up a fish trap / put the ropes in order\n➡ {BLANK}.", learnerTamil=f"(2) மீன் பொறியை மேலே இழுத்தல் / கயிறுகளை ஒழுங்குபடுத்துதல்\n➡ {BLANK}.")),
                    question("neun-dongane-sentence-3", text(f"(3) 어구를 배에 싣다 / 안전 장비를 점검하다\n➡ {BLANK}.", learnerEnglish=f"(3) load the fishing gear onto the boat / inspect the safety equipment\n➡ {BLANK}.", learnerTamil=f"(3) மீன்பிடிக் கருவிகளைப் படகில் ஏற்றுதல் / பாதுகாப்பு உபகரணங்களை ஆய்வு செய்தல்\n➡ {BLANK}.")),
                    question("neun-dongane-sentence-4", text(f"(4) 바구니를 가져오다 / 그물을 세척하다\n➡ {BLANK}.", learnerEnglish=f"(4) bring a basket / clean the net\n➡ {BLANK}.", learnerTamil=f"(4) கூடையைக் கொண்டு வருதல் / வலையைக் கழுவுதல்\n➡ {BLANK}.")),
                ],
                note="Only the printed example is complete; all four answer lines remain blank.")]),
        block("neun-dongane-word-bank-practice", "activity", CORRECT_OPTIONS, 3, 178,
            illustration=illustration("practice/dongane-word-bank.webp", "Printed page 178 four-item word bank above four sentences with unanswered blanks."),
            activities=[activity("neun-dongane-word-bank-completion", "open-response", CORRECT_OPTIONS,
                prompt_items=[
                    text("청소하다", learnerEnglish="to clean", learnerTamil="சுத்தம் செய்தல்"),
                    text("칠하다", learnerEnglish="to paint", learnerTamil="வண்ணம் பூசுதல்"),
                    text("수선하다", learnerEnglish="to mend", learnerTamil="பழுதுபார்த்தல்"),
                    text("설치하다", learnerEnglish="to set up", learnerTamil="அமைத்தல்; பொருத்துதல்"),
                ],
                questions=[
                    question("neun-dongane-word-bank-1", text(f"(1) 페인트를 {BLANK} 냄새가 많이 날 거예요.", learnerEnglish=f"(1) {BLANK} the paint, there will be a strong smell.", learnerTamil=f"(1) வண்ணப்பூச்சை {BLANK} வாசனை அதிகமாக வரும்.")),
                    question("neun-dongane-word-bank-2", text(f"(2) 통발을 {BLANK} 배가 흔들리지 않도록 해 주세요.", learnerEnglish=f"(2) {BLANK} the fish trap, please keep the boat from shaking.", learnerTamil=f"(2) மீன் பொறியை {BLANK} படகு ஆடாதபடி பார்த்துக்கொள்ளுங்கள்.")),
                    question("neun-dongane-word-bank-3", text(f"(3) 갑판을 {BLANK} 푸캄 씨는 밧줄을 정리해 주세요.", learnerEnglish=f"(3) {BLANK} the deck, Phukham, please put the ropes in order.", learnerTamil=f"(3) கப்பல் தளத்தை {BLANK}, புகாம், நீங்கள் கயிறுகளை ஒழுங்குபடுத்துங்கள்.")),
                    question("neun-dongane-word-bank-4", text(f"(4) 이 그물을 {BLANK} 사용할 다른 그물을 준비해 주세요.", learnerEnglish=f"(4) {BLANK} this net, please prepare another net to use.", learnerTamil=f"(4) இந்த வலையை {BLANK} பயன்படுத்துவதற்கு வேறொரு வலையைத் தயார் செய்யுங்கள்.")),
                ],
                note="No example is completed in this exercise; the word bank and all four blanks remain unanswered.")]),
    ]))

pages.append(page(4, 179,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Cleaning a fishing net", learnerTamil="உரையாடல் 1 · வலையைக் கழுவுதல்"),
    [
        block("net-cleaning-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 179,
            source_note="Printed audio track 258; no playable recording was supplied or found.",
            illustration=illustration("conversation/net-cleaning-dialogue.webp", "Printed page 179 conversation between the foreman and Phukham about cleaning and mending a net, with a photo of a large net hanging over the sea."),
            audio=unavailable_audio(258),
            dialogue=[
                turn("반장님", "Foreman", "자, 그물을 끌어올렸으니까 이제 세척을 시작합시다.", "Okay, now that we've pulled up the net, let’s start cleaning it.", "சரி, வலையை மேலே இழுத்துவிட்டோம்; இப்போது அதைக் கழுவத் தொடங்குவோம்."),
                turn("푸캄", "Phukham", "반장님, 세척은 고압 분사기로 하면 되지요?", "Banjangnim, we can use the pressure washer for cleaning, right?", "மேற்பார்வையாளரே, உயர் அழுத்த நீர்த் தெளிப்பானால் கழுவலாம் அல்லவா?"),
                turn("반장님", "Foreman", "네, 맞아요. 세척하는 동안 찢어진 곳이 있는지 그물을 잘 살펴보세요. 그리고 찢어진 곳이 있으면 그 부분을 묶어 주세요.", "Yes, that’s right. Please check the net carefully for any tears while cleaning. If there are any tears, please tie that part up.", "ஆம், சரி. கழுவும்போது கிழிந்த இடம் இருக்கிறதா என்று வலையை நன்றாகப் பாருங்கள். கிழிந்த இடம் இருந்தால் அந்தப் பகுதியைக் கட்டி வையுங்கள்."),
                turn("푸캄", "Phukham", "네, 알겠습니다. 그런데 묶은 부분은 언제 수선해요?", "Okay, I understand. But when do we mend the tied parts?", "சரி, புரிந்தது. ஆனால் கட்டிய பகுதிகளை எப்போது பழுதுபார்ப்போம்?"),
                turn("반장님", "Foreman", "그물을 말린 후에 수선해야 돼요. 그물을 다 세척한 후에는 넓게 펼쳐서 말려야 돼요. 알고 있지요?", "We need to mend them after drying the net. After cleaning the net, we should spread it out to dry. You know that, right?", "வலையை உலர்த்திய பிறகுதான் பழுதுபார்க்க வேண்டும். வலையை முழுவதும் கழுவிய பிறகு அகலமாக விரித்து உலர்த்த வேண்டும். உங்களுக்குத் தெரியும் அல்லவா?"),
            ]),
        block("net-cleaning-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 179,
            illustration=illustration("practice/net-cleaning-answer-me.webp", "Printed page 179 two unanswered comprehension questions about how the net is cleaned and what happens after cleaning."),
            activities=[activity("net-cleaning-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("net-cleaning-question-1", text("그물은 무엇으로 세척해요?", "What do they use to clean the net?", learnerTamil="வலையை எதைக்கொண்டு கழுவுகிறார்கள்?")),
                    question("net-cleaning-question-2", text("그물을 세척한 후에 무엇을 해요?", "What do they do after cleaning the net?", learnerTamil="வலையைக் கழுவிய பிறகு என்ன செய்கிறார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("fishery-work-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 179,
            illustration=illustration("practice/fishery-work-speaking.webp", "Printed page 179 completed sample dialogue and two speaking cue sets about fishery work, beside a drawing of a person kneeling over a net with a ship behind."),
            examples=[text("가: 지금 무슨 작업을 하고 있어요?\n나: 그물을 정리하고 있어요.\n가: 푸캄 씨가 그물을 정리하는 동안 저는 다른 어구들을 점검할게요.", learnerEnglish="A: What work are you doing now?\nB: I am putting the net in order.\nA: While you put the net in order, Phukham, I’ll inspect the other fishing gear.", learnerTamil="அ: இப்போது என்ன வேலை செய்துகொண்டிருக்கிறீர்கள்?\nஆ: வலையை ஒழுங்குபடுத்திக்கொண்டிருக்கிறேன்.\nஅ: புகாம், நீங்கள் வலையை ஒழுங்குபடுத்தும்போது நான் மற்ற மீன்பிடிக் கருவிகளை ஆய்வு செய்கிறேன்.")],
            activities=[activity("fishery-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("그물을 정리하다, 다른 어구들을 점검하다", learnerEnglish="put the net in order, inspect the other fishing gear", learnerTamil="வலையை ஒழுங்குபடுத்துதல், மற்ற மீன்பிடிக் கருவிகளை ஆய்வு செய்தல்"),
                    text("통발을 설치하다, 부표를 설치하다", learnerEnglish="set up a fish trap, set up a buoy", learnerTamil="மீன் பொறி வைத்தல், மிதவை அமைத்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("hieut-before-nieun-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 179,
            source_note="Printed audio track 259; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/hieut-before-nieun.webp", "Printed page 179 pronunciation rule for ㅎ followed by ㄴ, with two groups of three example words and their pronunciation in brackets."),
            audio=unavailable_audio(259),
            paragraphs=[text("‘ㅎ’ 뒤에 ‘ㄴ’가 결합되는 경우에는 ‘ㅎ’을 [ㄴ]으로 발음한다.", "When ‘ㅎ’ is followed by ‘ㄴ’, the ‘ㅎ’ is pronounced as [ㄴ].", learnerTamil="‘ㅎ’-க்குப் பின் ‘ㄴ’ வரும்போது ‘ㅎ’-ஐ [ㄴ] என்று உச்சரிக்க வேண்டும்.")],
            examples=[
                text("(1) 놓는[논는], 낳는[난는], 쌓는[싼는]", learnerEnglish="putting down, giving birth to, stacking (forms before a noun)", learnerTamil="வைக்கும், பெற்றெடுக்கும், அடுக்கும் (பெயர்ச்சொல்லுக்கு முன் வரும் வடிவம்)"),
                text("(2) 놓네[논네], 낳네[난네], 쌓네[싼네]", learnerEnglish="puts down, gives birth to, stacks (with the ending -네)", learnerTamil="வைக்கிறாரே, பெற்றெடுக்கிறாரே, அடுக்குகிறாரே (-네 ஈற்றுடன்)"),
            ]),
    ]))

PICTURE_CONVERSATIONS = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(5, 180,
    text("어휘 2 · 양식업 관련 어휘", "VOCABULARY 2 · Aquaculture", learnerTamil="சொற்கள் 2 · மீன் வளர்ப்பு"),
    [
        block("aquaculture-vocabulary", "vocabulary", text("양식업 관련 어휘", "Aquaculture", learnerTamil="மீன் வளர்ப்பு தொடர்பான சொற்கள்"), 5, 180,
            illustration=illustration("vocabulary/aquaculture.webp", "Printed page 180 photos of an aquaculture farm, tank, pump, fish, oxygen supply system, and thermometer, above four drawings of fish-farm tasks and a strip of related words."),
            vocabularyIds=vocabulary_ids(21, 30)),
        block("aquaculture-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 180,
            source_note="The blue strip below the page 180 vocabulary contains eight related words.",
            vocabularyIds=vocabulary_ids(31, 38)),
        block("aquaculture-conversation-practice", "activity", PICTURE_CONVERSATIONS, 5, 180,
            illustration=illustration("practice/aquaculture-conversations.webp", "Printed page 180 four pictures repeated from the vocabulary section beside unanswered conversations about fish-farm work."),
            activities=[activity("aquaculture-conversation-completion", "open-response", PICTURE_CONVERSATIONS,
                questions=[
                    question("aquaculture-conversation-1", text(f"(1) 가: 뭐 하고 있어요?\n나: 수온이 높은 것 같아서 {BLANK}을/를 보고 있었어요.", learnerEnglish=f"(1) A: What are you doing?\nB: The water temperature seemed high, so I was looking at the {BLANK}.", learnerTamil=f"(1) அ: என்ன செய்துகொண்டிருக்கிறீர்கள்?\nஆ: நீரின் வெப்பநிலை அதிகமாக இருப்பது போலிருந்ததால் {BLANK} பார்த்துக்கொண்டிருந்தேன்.")),
                    question("aquaculture-conversation-2", text(f"(2) 가: 뭐 하고 있어요?\n나: 물이 잘 공급되지 않아서 {BLANK}을/를 고치고 있었어요.", learnerEnglish=f"(2) A: What are you doing?\nB: The water was not being supplied well, so I was fixing the {BLANK}.", learnerTamil=f"(2) அ: என்ன செய்துகொண்டிருக்கிறீர்கள்?\nஆ: தண்ணீர் சரியாக வராததால் {BLANK} சரிசெய்துகொண்டிருந்தேன்.")),
                    question("aquaculture-conversation-3", text(f"(3) 가: 무슨 작업을 해야 돼요?\n나: 수조의 물이 더러운 것 같으니까 {BLANK}을/를 측정해 주세요.", learnerEnglish=f"(3) A: What work do I have to do?\nB: The water in the tank seems dirty, so please measure the {BLANK}.", learnerTamil=f"(3) அ: என்ன வேலை செய்ய வேண்டும்?\nஆ: தொட்டியின் தண்ணீர் அழுக்காக இருப்பது போலிருக்கிறது; அதனால் {BLANK} அளவிடுங்கள்.")),
                    question("aquaculture-conversation-4", text(f"(4) 가: 무슨 작업을 해야 돼요?\n나: 물고기한테 줄 {BLANK}을/를 창고에서 좀 가지고 오세요.", learnerEnglish=f"(4) A: What work do I have to do?\nB: Please bring the {BLANK} to give to the fish from the warehouse.", learnerTamil=f"(4) அ: என்ன வேலை செய்ய வேண்டும்?\nஆ: மீன்களுக்குக் கொடுக்க வேண்டிய {BLANK} கிடங்கிலிருந்து கொண்டு வாருங்கள்.")),
                ],
                note="No example is completed on the page; all four conversation blanks remain unanswered.")]),
    ]))

GIRO_HADA_SENTENCES = text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
GIRO_HADA_MATCHING = text("[보기]와 같이 알맞은 것을 연결하고 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலத் தொடர்புடையவற்றை இணைத்து வாக்கியங்களை எழுதுங்கள்.")
pages.append(page(6, 181,
    text("문법 2 · -기로 하다", "GRAMMAR 2 · -기로 하다", learnerTamil="இலக்கணம் 2 · -기로 하다"),
    [
        block("giro-hada-grammar", "grammar", text(korean="-기로 하다", learnerEnglish="Grammar: -기로 하다", learnerTamil="முடிவு, திட்டம், வாக்குறுதியைச் சொல்லும் -기로 하다"), 6, 181,
            illustration=illustration("grammar/giro-hada-pattern.webp", "Printed page 181 explanation of -기로 하다 with three examples about a tank, a pump, and an oxygen supply system."),
            paragraphs=[
                text("‘-기로 하다’는 동사에 붙어 결정이나 결심, 계획이나 약속을 나타낸다.", "‘-기로 하다’ is attached to a verb to indicate a decision, resolution, plan, or promise.", learnerTamil="‘-기로 하다’ வினைச்சொல்லுடன் சேர்ந்து முடிவு, மன உறுதி, திட்டம் அல்லது வாக்குறுதியைக் காட்டுகிறது."),
            ],
            examples=[
                text("제가 수조를 청소하기로 했어요.", learnerEnglish="It has been decided that I will clean the tank.", learnerTamil="நான் நீர்த் தொட்டியைச் சுத்தம் செய்வதாக முடிவாகியுள்ளது."),
                text("다음 주에 펌프를 설치하기로 했습니다.", learnerEnglish="We have decided to install the pump next week.", learnerTamil="அடுத்த வாரம் பம்பைப் பொருத்த முடிவு செய்துள்ளோம்."),
                text("오늘 산소 공급기를 점검하기로 했습니다.", learnerEnglish="We have decided to inspect the oxygen supply system today.", learnerTamil="இன்று ஆக்ஸிஜன் வழங்கும் கருவியை ஆய்வு செய்ய முடிவு செய்துள்ளோம்."),
            ]),
        block("giro-hada-sentence-practice", "activity", GIRO_HADA_SENTENCES, 6, 181,
            illustration=illustration("practice/giro-hada-sentences.webp", "Printed page 181 one completed example and three short conversations above sentences with unanswered blanks."),
            examples=[text("가: 펌프에서 소음이 나요.\n나: 그래요? 그럼 오늘 펌프를 점검합시다.\n➡ 펌프에서 소음이 나서 오늘 펌프를 점검하기로 했어요.", learnerEnglish="A: There is noise coming from the pump.\nB: Really? Then let’s inspect the pump today.\n➡ There was noise coming from the pump, so we decided to inspect the pump today.", learnerTamil="அ: பம்பிலிருந்து சத்தம் வருகிறது.\nஆ: அப்படியா? அப்படியானால் இன்று பம்பை ஆய்வு செய்வோம்.\n➡ பம்பிலிருந்து சத்தம் வந்ததால் இன்று பம்பை ஆய்வு செய்ய முடிவு செய்தோம்.")],
            activities=[activity("giro-hada-sentence-completion", "open-response", GIRO_HADA_SENTENCES,
                questions=[
                    question("giro-hada-sentence-1", text(f"(1) 가: 수조에 이물질이 많아요.\n나: 그래요? 그러면 이따가 같이 수조 청소를 합시다.\n➡ 수조에 이물질이 많아서 {BLANK}.", learnerEnglish=f"(1) A: There are a lot of foreign substances in the tank.\nB: Really? Then let’s clean the tank together later.\n➡ There were a lot of foreign substances in the tank, so {BLANK}.", learnerTamil=f"(1) அ: தொட்டியில் வெளிப்பொருட்கள் அதிகமாக உள்ளன.\nஆ: அப்படியா? அப்படியானால் பிறகு சேர்ந்து தொட்டியைச் சுத்தம் செய்வோம்.\n➡ தொட்டியில் வெளிப்பொருட்கள் அதிகமாக இருந்ததால் {BLANK}.")),
                    question("giro-hada-sentence-2", text(f"(2) 가: 양식장의 물고기들이 많이 자란 것 같아요.\n나: 오후에 같이 선별 작업을 합시다.\n➡ 물고기들이 많이 자란 것 같아서 {BLANK}.", learnerEnglish=f"(2) A: The fish at the farm seem to have grown a lot.\nB: Let’s do the sorting work together in the afternoon.\n➡ The fish seemed to have grown a lot, so {BLANK}.", learnerTamil=f"(2) அ: பண்ணையில் உள்ள மீன்கள் நன்றாக வளர்ந்துவிட்டது போலிருக்கிறது.\nஆ: பிற்பகலில் சேர்ந்து தரம் பிரிக்கும் வேலையைச் செய்வோம்.\n➡ மீன்கள் நன்றாக வளர்ந்துவிட்டது போலிருந்ததால் {BLANK}.")),
                    question("giro-hada-sentence-3", text(f"(3) 가: 물고기 사료가 얼마 남지 않았어요.\n나: 그럼 오늘 주문합시다.\n➡ 물고기 사료가 얼마 남지 않아서 {BLANK}.", learnerEnglish=f"(3) A: There isn’t much fish feed left.\nB: Then let’s order some today.\n➡ There wasn’t much fish feed left, so {BLANK}.", learnerTamil=f"(3) அ: மீன் தீவனம் கொஞ்சம்தான் மீதம் உள்ளது.\nஆ: அப்படியானால் இன்று ஆர்டர் செய்வோம்.\n➡ மீன் தீவனம் கொஞ்சம்தான் மீதம் இருந்ததால் {BLANK}.")),
                ],
                note="Only the printed example is complete; the three sentence endings remain blank.")]),
        block("giro-hada-matching-practice", "activity", GIRO_HADA_MATCHING, 6, 181,
            source_note="유통 기한 is printed with a space in this exercise, unlike 유통기한 in the page 180 vocabulary.",
            illustration=illustration("practice/giro-hada-matching.webp", "Printed page 181 matching-and-sentence exercise; the printed example is connected and the three remaining items and answer lines are blank."),
            examples=[text("[보기] 사료의 유통 기한이 지나다 → 새로 사 온 사료로 바꾸다\n사료의 유통 기한이 지나서 새로 사 온 사료로 바꾸기로 했어요.", learnerEnglish="[Example] the feed passes its expiration date → change to newly bought feed\nThe feed was past its expiration date, so we decided to change to newly bought feed.", learnerTamil="[எடுத்துக்காட்டு] தீவனத்தின் காலாவதித் தேதி கடந்துவிடுதல் → புதிதாக வாங்கிய தீவனத்திற்கு மாறுதல்\nதீவனத்தின் காலாவதித் தேதி கடந்துவிட்டதால் புதிதாக வாங்கிய தீவனத்திற்கு மாற முடிவு செய்தோம்.")],
            activities=[activity("giro-hada-matching-sentences", "matching", GIRO_HADA_MATCHING,
                prompt_items=[
                    text("[보기] 사료의 유통 기한이 지나다", learnerEnglish="[Example] the feed passes its expiration date", learnerTamil="[எடுத்துக்காட்டு] தீவனத்தின் காலாவதித் தேதி கடந்துவிடுதல்"),
                    text("(1) 산소 농도가 낮다", learnerEnglish="(1) the oxygen concentration is low", learnerTamil="(1) ஆக்ஸிஜன் செறிவு குறைவாக இருத்தல்"),
                    text("(2) 수조의 수온이 높다", learnerEnglish="(2) the water temperature in the tank is high", learnerTamil="(2) தொட்டி நீரின் வெப்பநிலை அதிகமாக இருத்தல்"),
                    text("(3) 펌프에 문제가 발견되다", learnerEnglish="(3) a problem is found in the pump", learnerTamil="(3) பம்பில் பிரச்சினை கண்டறியப்படுதல்"),
                    text("수리를 맡기다", learnerEnglish="to leave it for repair", learnerTamil="பழுதுபார்க்கக் கொடுத்தல்"),
                    text("온도를 조절하다", learnerEnglish="to adjust the temperature", learnerTamil="வெப்பநிலையைச் சரிசெய்தல்"),
                    text("새로 사 온 사료로 바꾸다", learnerEnglish="to change to newly bought feed", learnerTamil="புதிதாக வாங்கிய தீவனத்திற்கு மாறுதல்"),
                    text("산소 공급기를 한 대 더 설치하다", learnerEnglish="to install one more oxygen supply system", learnerTamil="ஆக்ஸிஜன் வழங்கும் கருவி இன்னும் ஒன்றைப் பொருத்துதல்"),
                ],
                questions=[
                    question(f"giro-hada-matching-sentence-{number}", text(f"({number}) {BLANK}.", learnerEnglish=f"({number}) {BLANK}.", learnerTamil=f"({number}) {BLANK}."))
                    for number in range(1, 4)
                ],
                note="Only the printed example is connected and written out. The other three items stay unmatched and their answer lines remain blank.")]),
    ]))

pages.append(page(7, 182,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Installing a pump", learnerTamil="உரையாடல் 2 · பம்ப் பொருத்துதல்"),
    [
        block("pump-installation-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 182,
            source_note="Printed audio track 260; no playable recording was supplied or found.",
            illustration=illustration("conversation/pump-installation-dialogue.webp", "Printed page 182 conversation between the owner and Phukham about installing a pump, with photos of a blue water pump and round fish tanks."),
            audio=unavailable_audio(260),
            dialogue=[
                turn("사장님", "Sajangnim", "오늘 새 양식장에 펌프를 설치하기로 했지요?", "We agreed we'd install the pump at the new aquaculture farm today, right?", "இன்று புதிய மீன் பண்ணையில் பம்பைப் பொருத்துவதாக முடிவு செய்தோம் அல்லவா?"),
                turn("푸캄", "Phukham", "네, 사장님. 어떻게 설치하면 되는지 알려 주시면 제가 하겠습니다.", "Yes, Sajangnim. I'll install it if you tell me how.", "ஆம் முதலாளி. எப்படிப் பொருத்துவது என்று சொன்னால் நான் செய்கிறேன்."),
                turn("사장님", "Sajangnim", "먼저 펌프의 위치를 정하고 바닥에 고정해야 돼요. 그다음 펌프와 수조를 호스로 연결해야 돼요.", "First, you need to determine the position of the pump and secure it to the floor. Then, you need to connect the pump to the tank with a hose.", "முதலில் பம்ப் இருக்க வேண்டிய இடத்தை முடிவு செய்து, அதைத் தரையில் உறுதியாகப் பொருத்த வேண்டும். பிறகு பம்பையும் தொட்டியையும் ஹோஸ் குழாயால் இணைக்க வேண்டும்."),
                turn("푸캄", "Phukham", "알겠습니다. 호스를 연결할 때 주의할 점이 있어요?", "Understood. Is there anything I should be careful of when connecting the hose?", "புரிந்தது. ஹோஸ் குழாயை இணைக்கும்போது கவனிக்க வேண்டியது ஏதாவது இருக்கிறதா?"),
                turn("사장님", "Sajangnim", "네, 호스가 꼬이거나 접히지 않도록 특별히 주의해야 돼요. 물이 잘 흐르게 해야 하니까요.", "Yes. You need to be especially careful to not tangle or fold the hose. We need to ensure the water flows well.", "ஆம், ஹோஸ் குழாய் முறுக்கிக்கொள்ளாமலும் மடங்காமலும் இருக்குமாறு மிகவும் கவனமாக இருக்க வேண்டும். தண்ணீர் நன்றாக ஓட வேண்டும் அல்லவா."),
                turn("푸캄", "Phukham", "알겠습니다. 조심해서 연결하겠습니다.", "Understood. I will connect it carefully.", "புரிந்தது. கவனமாக இணைக்கிறேன்."),
                turn("사장님", "Sajangnim", "설치 작업이 끝나면 나한테 알려 주세요. 펌프가 잘 작동하는지 같이 확인하기로 해요.", "Please let me know once the installation is finished. Let’s check together if the pump is working well.", "பொருத்தும் வேலை முடிந்ததும் என்னிடம் சொல்லுங்கள். பம்ப் நன்றாக வேலை செய்கிறதா என்று சேர்ந்து சரிபார்ப்போம்."),
            ]),
        block("pump-installation-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 182,
            illustration=illustration("practice/pump-installation-answer-me.webp", "Printed page 182 two unanswered comprehension questions about today's work and connecting the hose."),
            activities=[activity("pump-installation-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("pump-installation-question-1", text("오늘 할 일은 뭐예요?", "What are they going to do today?", learnerTamil="இன்று செய்ய வேண்டிய வேலை என்ன?")),
                    question("pump-installation-question-2", text("호스를 연결할 때 주의할 점이 뭐예요?", "What should they be careful of when connecting the hose?", learnerTamil="ஹோஸ் குழாயை இணைக்கும்போது எதில் கவனமாக இருக்க வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("aquaculture-work-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 182,
            illustration=illustration("practice/aquaculture-work-speaking.webp", "Printed page 182 completed sample dialogue and two speaking cue sets about fish-farm work, beside a drawing of a worker hosing down an empty tank."),
            examples=[text("가: 양식장 청소는 언제 하기로 했어요?\n나: 오후에 하기로 했어요.\n가: 양식장 청소가 끝나면 수조 온도도 점검해 주세요.", learnerEnglish="A: When did you decide to clean the fish farm?\nB: We decided to do it in the afternoon.\nA: When the cleaning is finished, please check the tank temperature too.", learnerTamil="அ: மீன் பண்ணையை எப்போது சுத்தம் செய்ய முடிவு செய்தீர்கள்?\nஆ: பிற்பகலில் செய்ய முடிவு செய்தோம்.\nஅ: பண்ணையைச் சுத்தம் செய்து முடித்ததும் தொட்டியின் வெப்பநிலையையும் ஆய்வு செய்யுங்கள்.")],
            activities=[activity("aquaculture-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("양식장 청소, 오후에 하다, 수조 온도도 점검하다", learnerEnglish="cleaning the fish farm, do it in the afternoon, check the tank temperature too", learnerTamil="மீன் பண்ணைச் சுத்தம், பிற்பகலில் செய்தல், தொட்டியின் வெப்பநிலையையும் ஆய்வு செய்தல்"),
                    text("수질 점검, 점심시간 후에 점검하다, 결과를 사장님께 보고하다", learnerEnglish="water quality check, check it after lunchtime, report the result to the owner", learnerTamil="நீரின் தர ஆய்வு, மதிய உணவு நேரத்திற்குப் பிறகு ஆய்வு செய்தல், முடிவை முதலாளியிடம் தெரிவித்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-shall-we-have-a-drink", "useful-expression", text("한잔할까요?", "Shall we have a drink?", learnerTamil="ஒரு பானம் அருந்தலாமா?"), 7, 182,
            source_note="Printed audio track 261; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/shall-we-have-a-drink.webp", "Printed page 182 useful expression 한잔할까요?, meaning ‘Shall we have a drink?’, with a short exchange about meeting in the evening."),
            audio=unavailable_audio(261),
            examples=[
                text("가: 오늘 저녁에 한잔할까요?", "Shall we have a drink this evening?", learnerTamil="அ: இன்று மாலை ஒரு பானம் அருந்தலாமா?"),
                text("나: 좋아요. 어디에서 만날까요?", "Sure! Where shall we meet?", learnerTamil="ஆ: சரி. எங்கே சந்திக்கலாம்?"),
            ]),
    ]))

pages.append(page(8, 183,
    text("문화와 정보 · 한국의 양식업", "CULTURE & INFORMATION · Korea’s Aquaculture Industry", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் மீன் வளர்ப்புத் தொழில்"),
    [
        block("aquaculture-industry-culture", "culture", text("한국의 양식업", "Korea’s Aquaculture Industry", learnerTamil="கொரியாவின் மீன் வளர்ப்புத் தொழில்"), 8, 183,
            illustration=illustration("culture/aquaculture-industry.webp", "Printed page 183 article on aquaculture in Korea, with photos of square net pens and of round floating pens beside a boat."),
            paragraphs=[
                text(
                    "양식업은 연근해 혹은 인근 연안에서 조개류, 해조류, 어류 등을 양식하는 산업으로, 해양 자원 관리 및 수산물 공급에서 중요한 역할을 담당하고 있습니다. 한국은 삼면이 바다로 둘러싸여 있어 양식업에 적합한 환경을 갖추고 있습니다.",
                    "Aquaculture is the industry of farming shellfish, seaweed, fish, and other aquatic organisms in coastal waters or nearby coastal areas. It plays a crucial role in marine resource management and seafood supply. As Korea is surrounded by the sea on three sides, it has a suitable environment for aquaculture.",
                    learnerTamil="மீன் வளர்ப்புத் தொழில் என்பது கரையோரக் கடலிலோ அருகிலுள்ள கரைப் பகுதிகளிலோ சிப்பி வகைகள், கடற்பாசி, மீன்கள் போன்றவற்றை வளர்க்கும் தொழில்; கடல் வள மேலாண்மையிலும் கடல் உணவு வழங்கலிலும் இது முக்கியப் பங்கு வகிக்கிறது. கொரியா மூன்று பக்கங்களிலும் கடலால் சூழப்பட்டிருப்பதால் இத்தொழிலுக்கு ஏற்ற சூழலைக் கொண்டுள்ளது.",
                ),
                text(
                    "2022년 수산물 생산량을 기준으로 볼 때, 양식업은 어업을 추월하여 그 비중을 높여가고 있으며, 한국은 양식 생산량에 있어 전 세계 상위 10개국에 포함됩니다. 한국에서는 연근해 양식업을 통하여 굴, 새우, 조개 등 다양한 수산물이 생산되고 있는데 영양소가 풍부한 해조류나 고품질의 어류 등 고부가가치의 수산물로 범위가 확대되고 있습니다.",
                    "Aquaculture production has steadily increased to the point it has surpassed fishery, and South Korea ranks among the top 10 countries worldwide in aquaculture production according to statistics on 2022 seafood production. In Korea, various seafood such as oysters, shrimp, and shellfish are produced through coastal aquaculture, and the scope has expanded to include high-value seafood like nutrient-rich seaweeds and high-quality fish.",
                    learnerTamil="2022-ஆம் ஆண்டின் கடல் உணவு உற்பத்தி அளவின்படி, மீன் வளர்ப்புத் தொழில் மீன்பிடித் தொழிலை முந்தித் தன் பங்கை அதிகரித்து வருகிறது; வளர்ப்பு உற்பத்தியில் கொரியா உலகின் முதல் 10 நாடுகளில் ஒன்றாக உள்ளது. கொரியாவில் கரையோர வளர்ப்பின் மூலம் சிப்பி (ஆய்ஸ்டர்), இறால், மட்டி போன்ற பலவகைக் கடல் உணவுகள் உற்பத்தி செய்யப்படுகின்றன; ஊட்டச்சத்து நிறைந்த கடற்பாசி, உயர்தர மீன்கள் போன்ற அதிக மதிப்புள்ள கடல் உணவுகளுக்கும் இது விரிவடைந்து வருகிறது.",
                ),
                text(
                    "또한 수조의 수질을 자동으로 조절하거나 센서를 통해 양식장의 환경 변화를 실시간으로 감지하는 등 다양한 기술이 도입되어 양식의 효율성을 높이고 있습니다. 이뿐만 아니라 친환경 양식 방법을 개발하고, 양식장 주변의 환경 모니터링을 강화하는 등 미래 세대에 건강한 먹거리를 제공하기 위해 환경 보호와 자원 관리에도 힘을 쓰고 있습니다.",
                    "Additionally, various technologies are being introduced to improve the efficiency of aquaculture, such as automatic water quality control systems and sensors that monitor the environment in real time. Furthermore, efforts are being made to develop eco-friendly aquaculture methods and enhance environmental monitoring around aquaculture sites to ensure healthy food sources for future generations, with a strong focus on environmental protection and resource management.",
                    learnerTamil="மேலும், தொட்டி நீரின் தரத்தைத் தானாகக் கட்டுப்படுத்துதல், பண்ணையின் சூழல் மாற்றங்களை உணரிகள் (சென்சார்) மூலம் உடனுக்குடன் கண்டறிதல் போன்ற பல தொழில்நுட்பங்கள் அறிமுகப்படுத்தப்பட்டு வளர்ப்பின் செயல்திறன் அதிகரித்து வருகிறது. அது மட்டுமல்லாமல், சுற்றுச்சூழலுக்கு உகந்த வளர்ப்பு முறைகளை உருவாக்குதல், பண்ணைகளைச் சுற்றியுள்ள சூழலைக் கண்காணிப்பதை வலுப்படுத்துதல் போன்றவற்றின் மூலம், எதிர்காலத் தலைமுறைக்கு ஆரோக்கியமான உணவை வழங்குவதற்காகச் சுற்றுச்சூழல் பாதுகாப்பிலும் வள மேலாண்மையிலும் கவனம் செலுத்தப்படுகிறது.",
                ),
            ]),
        block("fishery-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 183,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 183 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["fishery-tools-and-activities", "aquaculture-equipment", "express-decisions"],
            paragraphs=[
                text("어업 도구와 어업 활동에 대해 말할 수 있다.", "I can talk about fishery tools and activities.", learnerTamil="மீன்பிடிக் கருவிகளையும் மீன்பிடி வேலைகளையும் பற்றி என்னால் பேச முடியும்."),
                text("양식업에서 사용하는 장비의 이름을 말할 수 있다.", "I can name the equipment used in aquaculture.", learnerTamil="மீன் வளர்ப்பில் பயன்படுத்தும் உபகரணங்களின் பெயர்களை என்னால் சொல்ல முடியும்."),
                text("결심한 것이나 결정한 것을 표현할 수 있다.", "I can express what I have resolved or decided to do.", learnerTamil="நான் மன உறுதி கொண்டதையோ முடிவு செய்ததையோ என்னால் சொல்ல முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following statement.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 알맞은 표현을 골라 문장을 완성하십시오.", "Choose the expression that fits the blank and complete the sentence.", "வெற்றிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுத்து வாக்கியத்தை நிறைவு செய்யவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the passage and choose the statement that matches it.", "பின்வரும் பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("통발입니다.", learnerEnglish="It is a fish trap.", learnerTamil="இது மீன் பொறி.")],
        options=[
            option("reading-question-1-option-1", english="① A long green mesh tube with a round opening at one end and a cord.", tamil="① ஒரு முனையில் வட்டத் திறப்பும் கயிறும் உள்ள நீண்ட பச்சை நிற வலைக் குழாய்."),
            option("reading-question-1-option-2", english="② A green mesh gathered at the top and spreading wide toward the bottom edge.", tamil="② மேலே சேர்த்துக் கட்டப்பட்டு, கீழே அகலமாக விரிந்த பச்சை நிற வலை."),
            option("reading-question-1-option-3", english="③ Four orange floats joined by a line on blue water.", tamil="③ நீல நிற நீரில் ஒரே கயிற்றில் இணைக்கப்பட்ட நான்கு ஆரஞ்சு நிற மிதக்கும் பொருட்கள்."),
            option("reading-question-1-option-4", english="④ A thick brown twisted cord wound into a coil.", tamil="④ வளையமாகச் சுற்றி வைக்கப்பட்ட தடிமனான பழுப்பு நிற முறுக்குக் கயிறு."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        stimulus=[text(f"젖은 그물은 햇빛에 {BLANK} 후에 보관해야 합니다.", learnerEnglish=f"Wet nets must be stored after being {BLANK} in the sunlight.", learnerTamil=f"ஈரமான வலைகளைச் சூரிய ஒளியில் {BLANK} பிறகு பத்திரமாக வைக்க வேண்டும்.")],
        options=[
            option("reading-question-2-option-1", "① 데운", "① heated", "① சூடாக்கிய"),
            option("reading-question-2-option-2", "② 말린", "② dried", "② உலர்த்திய"),
            option("reading-question-2-option-3", "③ 태운", "③ burned", "③ எரித்த"),
            option("reading-question-2-option-4", "④ 녹인", "④ melted", "④ உருக்கிய"),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"지금 사용하는 펌프의 소음이 심합니다. 그래서 새로운 펌프를 {BLANK}.", learnerEnglish=f"The pump we use now is very noisy. So we {BLANK} a new pump.", learnerTamil=f"இப்போது பயன்படுத்தும் பம்பின் சத்தம் அதிகமாக உள்ளது. அதனால் புதிய பம்பை {BLANK}.")],
        options=[
            option("reading-question-3-option-1", "① 청소하려고 합니다", "① are planning to clean", "① சுத்தம் செய்யப் போகிறோம்"),
            option("reading-question-3-option-2", "② 측정하려고 합니다", "② are planning to measure", "② அளவிடப் போகிறோம்"),
            option("reading-question-3-option-3", "③ 보관하려고 합니다", "③ are planning to store", "③ பத்திரமாக வைக்கப் போகிறோம்"),
            option("reading-question-3-option-4", "④ 설치하려고 합니다", "④ are planning to install", "④ பொருத்தப் போகிறோம்"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("양식장에서 물고기를 크기와 건강 상태에 따라 분류하는 작업입니다.", learnerEnglish="It is the work of grouping fish at a fish farm by size and state of health.", learnerTamil="இது மீன் பண்ணையில் மீன்களை அளவு, உடல்நிலை ஆகியவற்றின் அடிப்படையில் வகைப்படுத்தும் வேலை.")],
        options=[
            option("reading-question-4-option-1", "① 제거 작업", "① removal work", "① அகற்றும் வேலை"),
            option("reading-question-4-option-2", "② 선별 작업", "② sorting work", "② தரம் பிரிக்கும் வேலை"),
            option("reading-question-4-option-3", "③ 출하 작업", "③ shipping work", "③ சந்தைக்கு அனுப்பும் வேலை"),
            option("reading-question-4-option-4", "④ 교체 작업", "④ replacement work", "④ மாற்றியமைக்கும் வேலை"),
        ]),
    question("reading-question-5", READING_HEADINGS[4],
        stimulus=[text("양식업은 조개, 해조류, 어류 등을 기르는 산업을 말합니다. 한국에서는 굴, 새우, 조개 등 다양한 수산물이 양식되고 있는데, 고부가가치의 수산물로 범위가 확대되고 있습니다. 한국의 양식업은 생산량을 기준으로 이미 어업의 생산량을 넘어섰으며, 다양한 기술을 도입하여 양식의 효율성을 높이고 있습니다.",
            learnerEnglish="Aquaculture means the industry of raising shellfish, seaweed, fish, and so on. In Korea, various seafood such as oysters, shrimp, and shellfish is farmed, and the range is widening to high-value seafood. In terms of production, Korea’s aquaculture has already passed the production of fishing, and it is raising the efficiency of farming by introducing various technologies.",
            learnerTamil="மீன் வளர்ப்புத் தொழில் என்பது மட்டி, கடற்பாசி, மீன்கள் போன்றவற்றை வளர்க்கும் தொழிலைக் குறிக்கிறது. கொரியாவில் சிப்பி (ஆய்ஸ்டர்), இறால், மட்டி போன்ற பலவகைக் கடல் உணவுகள் வளர்க்கப்படுகின்றன; அதிக மதிப்புள்ள கடல் உணவுகளுக்கும் இது விரிவடைந்து வருகிறது. உற்பத்தி அளவில் கொரியாவின் மீன் வளர்ப்புத் தொழில் ஏற்கெனவே மீன்பிடித் தொழிலின் உற்பத்தியைத் தாண்டிவிட்டது; பல தொழில்நுட்பங்களை அறிமுகப்படுத்தி வளர்ப்பின் செயல்திறனை அதிகரித்து வருகிறது.")],
        options=[
            option("reading-question-5-option-1", "① 한국에서는 조개를 양식하지 않습니다.", "① Shellfish are not farmed in Korea.", "① கொரியாவில் மட்டிகள் வளர்க்கப்படுவதில்லை."),
            option("reading-question-5-option-2", "② 한국은 양식업보다 어업의 생산량이 많습니다.", "② In Korea, fishing produces more than aquaculture.", "② கொரியாவில் மீன் வளர்ப்பைவிட மீன்பிடித் தொழிலின் உற்பத்தி அதிகம்."),
            option("reading-question-5-option-3", "③ 한국에서 양식되는 수산물은 해조류에 한정됩니다.", "③ The seafood farmed in Korea is limited to seaweed.", "③ கொரியாவில் வளர்க்கப்படும் கடல் உணவு கடற்பாசி மட்டுமே."),
            option("reading-question-5-option-4", "④ 한국은 효율적인 양식을 위해 다양한 기술을 도입하고 있습니다.", "④ Korea is introducing various technologies for efficient aquaculture.", "④ செயல்திறன் மிக்க வளர்ப்பிற்காகக் கொரியா பல தொழில்நுட்பங்களை அறிமுகப்படுத்தி வருகிறது."),
        ]),
]
pages.append(page(9, 184,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 184,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 184 EPS-TOPIK reading section with five questions about fishery tools and aquaculture, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's picture choices are described for accessibility. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றில் நீங்கள் கேட்டதுடன் பொருந்துவது எது?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① A person in a purple apron kneeling and holding part of a brown net, with a ship behind.", tamil="① ஊதா நிற ஏப்ரன் அணிந்த ஒருவர் மண்டியிட்டுப் பழுப்பு நிற வலையின் ஒரு பகுதியைப் பிடித்திருக்கிறார்; பின்னால் ஒரு கப்பல்."),
            option("listening-question-1-option-2", english="② A person in a blue helmet at the side of a boat, gripping a net with fish in it above the water.", tamil="② நீலத் தலைக்கவசம் அணிந்த ஒருவர் படகின் ஓரத்தில், மீன்கள் உள்ள வலையைத் தண்ணீருக்கு மேல் பிடித்திருக்கிறார்."),
            option("listening-question-1-option-3", english="③ A person in a blue cap crouching at an edge above the water, with a mesh tube on a line in the air.", tamil="③ நீலத் தொப்பி அணிந்த ஒருவர் தண்ணீருக்கு மேலுள்ள விளிம்பில் குந்தியிருக்கிறார்; கயிற்றில் கட்டிய வலைக் குழாய் காற்றில் உள்ளது."),
            option("listening-question-1-option-4", english="④ A person in a blue helmet squatting at a corner above the water, holding a line with a mesh tube on its end.", tamil="④ நீலத் தலைக்கவசம் அணிந்த ஒருவர் தண்ணீருக்கு மேலுள்ள மூலையில் குந்தி, முனையில் வலைக் குழாய் உள்ள கயிற்றைப் பிடித்திருக்கிறார்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 네, 수조가 커요.", "① Yes, the tank is big.", "① ஆம், தொட்டி பெரியது."),
            option("listening-question-2-option-2", "② 네, 수조가 많아요.", "② Yes, there are many tanks.", "② ஆம், நிறைய தொட்டிகள் உள்ளன."),
            option("listening-question-2-option-3", "③ 아니요, 수조가 더러워요.", "③ No, the tank is dirty.", "③ இல்லை, தொட்டி அழுக்காக உள்ளது."),
            option("listening-question-2-option-4", "④ 아니요, 수조가 너무 깊어요.", "④ No, the tank is too deep.", "④ இல்லை, தொட்டி மிகவும் ஆழமாக உள்ளது."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-3-option-1", "① 작업 시간", "① work hours", "① வேலை நேரம்"),
            option("listening-question-3-option-2", "② 작업 장소", "② work place", "② வேலை இடம்"),
            option("listening-question-3-option-3", "③ 작업 순서", "③ work order (sequence)", "③ வேலை வரிசை"),
            option("listening-question-3-option-4", "④ 작업 복장", "④ work clothing", "④ வேலை உடை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-4-option-1", "① 넓게 펼쳐서 말렸어요.", "① I spread it out wide and dried it.", "① அகலமாக விரித்து உலர்த்தினேன்."),
            option("listening-question-4-option-2", "② 물고기가 많이 잡혔네요.", "② A lot of fish were caught.", "② நிறைய மீன்கள் பிடிபட்டிருக்கின்றனவே."),
            option("listening-question-4-option-3", "③ 고압 분사기를 가져올게요.", "③ I’ll bring the pressure washer.", "③ உயர் அழுத்த நீர்த் தெளிப்பானைக் கொண்டு வருகிறேன்."),
            option("listening-question-4-option-4", "④ 뜰채도 준비하는 게 좋겠어요.", "④ It would be good to prepare a hand net, too.", "④ கைவலையையும் தயார் செய்வது நல்லது."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[4],
        options=[
            option("listening-question-5-option-1", "① 부표는 끌어올리면 안 됩니다.", "① The buoy must not be pulled up.", "① மிதவையை மேலே இழுக்கக் கூடாது."),
            option("listening-question-5-option-2", "② 로프를 부표에 연결해야 합니다.", "② The rope has to be connected to the buoy.", "② கயிற்றை மிதவையுடன் இணைக்க வேண்டும்."),
            option("listening-question-5-option-3", "③ 양망기로 그물을 끌어올릴 겁니다.", "③ They will pull up the net with the net hauler.", "③ வலை இழுக்கும் இயந்திரத்தால் வலையை மேலே இழுப்பார்கள்."),
            option("listening-question-5-option-4", "④ 로프를 발로 잡고 작업해야 합니다.", "④ They have to work while holding the rope with their feet.", "④ கயிற்றைக் காலால் பிடித்துக்கொண்டு வேலை செய்ய வேண்டும்."),
        ]),
]

listening_script = [
    text("1. 여: 선장님, 지금 무슨 작업을 해야 돼요?\n남: 그물을 끌어올려야 돼요.", learnerEnglish="1. Woman: Captain, what work do we have to do now?\nMan: We have to pull up the net.", learnerTamil="1. பெண்: கேப்டன், இப்போது என்ன வேலை செய்ய வேண்டும்?\nஆண்: வலையை மேலே இழுக்க வேண்டும்."),
    text("2. 남: 수조가 깨끗해요?", learnerEnglish="2. Man: Is the tank clean?", learnerTamil="2. ஆண்: தொட்டி சுத்தமாக இருக்கிறதா?"),
    text("3. 여: 배에 오르기 전에 구명조끼를 입으세요.\n남: 네, 빨리 입고 오겠습니다.", learnerEnglish="3. Woman: Put on a life jacket before you board the boat.\nMan: Yes, I’ll put it on quickly and come back.", learnerTamil="3. பெண்: படகில் ஏறுவதற்கு முன் உயிர்காப்பு அங்கியை அணியுங்கள்.\nஆண்: சரி, சீக்கிரம் அணிந்துகொண்டு வருகிறேன்."),
    text("4. 남: 이제 그물 세척을 시작합시다.", learnerEnglish="4. Man: Now let’s start cleaning the net.", learnerTamil="4. ஆண்: இப்போது வலையைக் கழுவத் தொடங்குவோம்."),
    text("5. 여: 그물 위치를 확인했으니 양망기를 준비하고 로프를 연결해 주세요.\n남: 네, 그럼 로프를 연결하고 바로 그물을 끌어올릴까요?\n여: 좋아요. 부표도 같이 올려 주세요. 그리고 끌어올릴 때 로프에 발이 걸리지 않게 조심하세요.", learnerEnglish="5. Woman: We have confirmed where the net is, so please get the net hauler ready and connect the rope.\nMan: Yes, then shall I connect the rope and pull up the net right away?\nWoman: Good. Please bring up the buoy together with it. And when you pull it up, be careful not to catch your foot on the rope.", learnerTamil="5. பெண்: வலை இருக்கும் இடத்தை உறுதிப்படுத்திவிட்டோம்; அதனால் வலை இழுக்கும் இயந்திரத்தைத் தயார் செய்து கயிற்றை இணையுங்கள்.\nஆண்: சரி, அப்படியானால் கயிற்றை இணைத்ததும் உடனே வலையை மேலே இழுக்கட்டுமா?\nபெண்: சரி. மிதவையையும் சேர்த்து மேலே தூக்குங்கள். மேலும், மேலே இழுக்கும்போது கயிற்றில் கால் சிக்காமல் கவனமாக இருங்கள்."),
]
pages.append(page(10, 185,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 185,
            source_note="Printed audio track 262; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 185 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(262),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 185,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 185 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 47,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 176–185. The sidecar preserves the opener and objectives, all 38 vocabulary entries from pages 177 and 180, the unanswered matching exercise and picture conversations, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the aquaculture industry article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 258–262 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-47.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-47-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-47.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-47-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
