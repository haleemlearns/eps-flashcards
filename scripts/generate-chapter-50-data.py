"""Generate Chapter 50 learner data and its verified source-book sidecar.

Run generate-chapter-50-assets.py against the supplied 50.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-50/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-50"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "50.pdf (user-provided source)"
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
            "src": "/images/chapter-50/" + rel,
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
    image_path = f"/images/chapter-50/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 207 and 210.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
# When the last argument of vocab() is given, it holds the printed English gloss and the
# fourth argument holds a clearer learner-support note.
TREE = "Parts of a Tree"
TOOLS = "Digging and Wrapping Tools"
STEPS = "Trenching and Root Ball Wrapping"
WRAPPING_RELATED = "Root Ball Wrapping Related Words"
LOGGING = "Logging Steps"
MACHINES = "Logging Machines and Tasks"
LOGGING_RELATED = "Logging Site Words"

vocabulary_source = [
    vocab("나무", "namu", "மரம்.", "tree", TREE, 207,
          "산에 나무가 많아요.", "Sane namuga manayo.", "மலையில் நிறைய மரங்கள் இருக்கின்றன.", "There are many trees on the mountain."),
    vocab("잎", "ip", "இலை.", "leaf", TREE, 207,
          "가을에는 잎이 노란색으로 변해요.", "Gaeureneun ipi noransaegeuro byeonhaeyo.", "இலையுதிர் காலத்தில் இலைகள் மஞ்சள் நிறமாக மாறும்.", "The leaves turn yellow in the fall."),
    vocab("가지", "gaji", "கிளை.", "branch", TREE, 207,
          "바람 때문에 가지가 부러졌어요.", "Baram ttaemune gajiga bureojyeosseoyo.", "காற்றால் கிளை முறிந்துவிட்டது.", "The branch broke because of the wind."),
    vocab("줄기", "julgi", "அடிமரம்; தண்டு.", "trunk", TREE, 207,
          "이 나무는 줄기가 아주 굵어요.", "I namuneun julgiga aju gulgeoyo.", "இந்த மரத்தின் அடிமரம் மிகவும் தடிமனாக இருக்கிறது.", "This tree has a very thick trunk."),
    vocab("뿌리", "ppuri", "வேர்.", "root", TREE, 207,
          "뿌리가 땅속에 깊이 있어요.", "Ppuriga ttangsoge gipi isseoyo.", "வேர்கள் நிலத்தின் அடியில் ஆழமாக இருக்கின்றன.", "The roots are deep in the ground."),
    vocab("톱", "top", "ரம்பம்; மரம் அறுக்கும் கருவி.", "saw", TOOLS, 207,
          "톱으로 나무를 잘라요.", "Tobeuro namureul jallayo.", "ரம்பத்தால் மரத்தை அறுக்கிறேன்.", "I cut the wood with a saw."),
    vocab("뿌리 가위", "ppuri gawi", "வேர் வெட்டும் கத்தரி.", "root shears", TOOLS, 207,
          "창고에서 뿌리 가위를 가져오세요.", "Changgoeseo ppuri gawireul gajyeooseyo.", "கிடங்கிலிருந்து வேர் வெட்டும் கத்தரியைக் கொண்டு வாருங்கள்.", "Please bring the root shears from the warehouse."),
    vocab("마대", "madae", "சாக்குப் பை; சணல் துணி.", "burlap bag", TOOLS, 207,
          "마대에 흙을 담아요.", "Madaee heulgeul damayo.", "சாக்குப் பையில் மண்ணை நிரப்புகிறேன்.", "I put soil in the burlap bag."),
    vocab("소형 굴착기", "sohyeong gulchakgi", "சிறிய அகழ்வு இயந்திரம்.", "small excavator", TOOLS, 207,
          "소형 굴착기는 좁은 곳에서도 쓸 수 있어요.", "Sohyeong gulchakgineun jobeun goseseodo sseul su isseoyo.", "சிறிய அகழ்வு இயந்திரத்தைக் குறுகலான இடத்திலும் பயன்படுத்தலாம்.", "A small excavator can be used even in narrow places.", "medium"),
    vocab("굴취", "gulchwi", "மரத்தை வேருடன் தோண்டி எடுத்தல்.", "digging up a tree with its roots", STEPS, 207,
          "나무를 옮겨 심으려면 굴취 작업을 해야 해요.", "Namureul omgyeo simeuryeomyeon gulchwi jageobeul haeya haeyo.", "மரத்தை வேறு இடத்தில் நட வேண்டுமென்றால் அதை வேருடன் தோண்டி எடுக்க வேண்டும்.", "To move a tree and plant it elsewhere, you have to dig it up with its roots.", "medium", "trenching"),
    vocab("분 감기", "bun gamgi", "வேர்மண் கட்டியைச் சுற்றிக் கட்டுதல்.", "root ball wrapping", STEPS, 207,
          "오후에는 분 감기 작업을 할 거예요.", "Ohueneun bun gamgi jageobeul hal geoyeyo.", "பிற்பகலில் வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையைச் செய்வோம்.", "We will do the root ball wrapping in the afternoon.", "medium"),
    vocab("나무 밑동 지름의 2~3배 정도 거리에 원을 그려요.", "namu mitdong jireumui duse bae jeongdo georie woneul geuryeoyo", "அடிமரத்தின் விட்டத்தைப்போல் 2–3 மடங்கு தூரத்தில் வட்டம் வரைதல்.", "Draw a circle about 2-3 times the diameter of the tree base.", STEPS, 207,
          "먼저 나무 주위에 원을 그려요.", "Meonjeo namu juwie woneul geuryeoyo.", "முதலில் மரத்தைச் சுற்றி வட்டம் வரைகிறோம்.", "First, we draw a circle around the tree.", "medium"),
    vocab("삽으로 원을 따라 땅을 파요.", "sabeuro woneul ttara ttangeul payo", "மண்வாரியால் வட்டத்தின் வழியே நிலத்தைத் தோண்டுதல்.", "Dig around the circle with a shovel.", STEPS, 207,
          "원을 다 그리면 삽으로 땅을 파요.", "Woneul da geurimyeon sabeuro ttangeul payo.", "வட்டத்தை வரைந்து முடித்ததும் மண்வாரியால் நிலத்தைத் தோண்டுகிறோம்.", "When the circle is drawn, we dig the ground with a shovel.", "medium"),
    vocab("뿌리 가위로 잔뿌리를 정리해요.", "ppuri gawiro janppurireul jeongnihaeyo", "வேர் வெட்டும் கத்தரியால் சிறு வேர்களை வெட்டிச் சீர்செய்தல்.", "Trim the fine roots with root shears.", STEPS, 207,
          "잔뿌리가 많으면 뿌리 가위로 정리해요.", "Janppuriga maneumyeon ppuri gawiro jeongnihaeyo.", "சிறு வேர்கள் நிறைய இருந்தால் வேர் வெட்டும் கத்தரியால் வெட்டிச் சீர்செய்கிறோம்.", "If there are many fine roots, we trim them with root shears.", "medium"),
    vocab("분(뿌리의 덩어리)을 둥글게 만들어요.", "bun(ppuriui deongeori)eul dunggeulge mandeureoyo", "வேர்மண் கட்டியை உருண்டையாக்குதல்.", "Shape the root ball into a round form.", STEPS, 207,
          "삽으로 분을 둥글게 만들어요.", "Sabeuro buneul dunggeulge mandeureoyo.", "மண்வாரியால் வேர்மண் கட்டியை உருண்டையாக்குகிறோம்.", "We shape the root ball into a round form with a shovel.", "medium"),
    vocab("분을 마대로 한 번 감아요.", "buneul madaero han beon gamayo", "வேர்மண் கட்டியைச் சணல் துணியால் ஒருமுறை சுற்றுதல்.", "Wrap the ball once with burlap.", STEPS, 207,
          "흙이 떨어지지 않게 분을 마대로 감아요.", "Heulgi tteoreojiji anke buneul madaero gamayo.", "மண் உதிராமல் இருக்க வேர்மண் கட்டியைச் சணல் துணியால் சுற்றுகிறோம்.", "We wrap the root ball with burlap so that the soil does not fall off.", "medium"),
    vocab("밴드로 분(뿌리의 덩어리)을 여러 번 감아요.", "baendeuro bun(ppuriui deongeori)eul yeoreo beon gamayo", "வேர்மண் கட்டியைப் பட்டையால் பலமுறை சுற்றுதல்.", "Wrap the ball several times with a band.", STEPS, 207,
          "마지막으로 밴드로 분을 여러 번 감아요.", "Majimageuro baendeuro buneul yeoreo beon gamayo.", "கடைசியாக வேர்மண் கட்டியைப் பட்டையால் பலமுறை சுற்றுகிறோம்.", "Finally, we wrap the root ball several times with a band.", "medium"),
    vocab("아랫부분", "araetbubun", "கீழ்ப்பகுதி.", "lower part", WRAPPING_RELATED, 207,
          "나무 아랫부분을 잡아 주세요.", "Namu araetbubuneul jaba juseyo.", "மரத்தின் கீழ்ப்பகுதியைப் பிடித்துக்கொள்ளுங்கள்.", "Please hold the lower part of the tree."),
    vocab("표시하다", "pyosihada", "குறியிடுதல்; அடையாளம் இடுதல்.", "to mark", WRAPPING_RELATED, 207,
          "자를 곳을 펜으로 표시하세요.", "Jareul goseul peneuro pyosihaseyo.", "வெட்ட வேண்டிய இடத்தைப் பேனாவால் குறியிடுங்கள்.", "Mark the place to cut with a pen."),
    vocab("잔뿌리", "janppuri", "சிறு வேர்கள்; நுண்வேர்.", "fine roots", WRAPPING_RELATED, 207,
          "이 나무는 잔뿌리가 많아요.", "I namuneun janppuriga manayo.", "இந்த மரத்திற்குச் சிறு வேர்கள் நிறைய இருக்கின்றன.", "This tree has many fine roots.", "medium"),
    vocab("분", "bun", "வேர்மண் கட்டி; வேர்களும் மண்ணும் சேர்ந்த உருண்டை.", "root ball", WRAPPING_RELATED, 207,
          "분이 깨지지 않게 조심하세요.", "Buni kkaejiji anke josimhaseyo.", "வேர்மண் கட்டி உடையாமல் கவனமாக இருங்கள்.", "Be careful not to break the root ball.", "medium"),
    vocab("둥글다", "dunggeulda", "வட்டமாக அல்லது உருண்டையாக இருத்தல்.", "to be round", WRAPPING_RELATED, 207,
          "지구는 둥글어요.", "Jiguneun dunggeureoyo.", "பூமி உருண்டையானது.", "The earth is round."),
    vocab("감다", "gamda", "சுற்றுதல்; சுற்றிக் கட்டுதல்.", "to wrap", WRAPPING_RELATED, 207,
          "손에 붕대를 감았어요.", "Sone bungdaereul gamasseoyo.", "கையில் கட்டுத்துணியைச் சுற்றினேன்.", "I wrapped a bandage around my hand."),
    vocab("밴드", "baendeu", "கட்டும் பட்டை.", "band", WRAPPING_RELATED, 207,
          "상자를 밴드로 묶었어요.", "Sangjareul baendeuro mukkeosseoyo.", "பெட்டியைப் பட்டையால் கட்டினேன்.", "I tied the box with a band."),
    vocab("쏟다", "ssotda", "சிந்துதல்; கொட்டுதல்.", "to spill", WRAPPING_RELATED, 207,
          "바닥에 물을 쏟았어요.", "Badage mureul ssodasseoyo.", "தரையில் தண்ணீரைச் சிந்திவிட்டேன்.", "I spilled water on the floor."),
    vocab("풀리다", "pullida", "தளர்தல்; அவிழ்தல்.", "to loosen", WRAPPING_RELATED, 207,
          "신발 끈이 풀렸어요.", "Sinbal kkeuni pullyeosseoyo.", "காலணிக் கயிறு அவிழ்ந்துவிட்டது.", "My shoelace came loose."),
    vocab("부러뜨리다", "bureotteurida", "முறித்தல்; உடைத்தல்.", "to break", WRAPPING_RELATED, 207,
          "실수로 연필을 부러뜨렸어요.", "Silsuro yeonpireul bureotteuryeosseoyo.", "தவறுதலாகப் பென்சிலை முறித்துவிட்டேன்.", "I broke the pencil by mistake.", "medium"),
    vocab("벌목", "beolmok", "மரம் வெட்டிச் சாய்த்தல்.", "felling", LOGGING, 210,
          "벌목을 할 때는 안전모를 써야 해요.", "Beolmogeul hal ttaeneun anjeonmoreul sseoya haeyo.", "மரம் வெட்டிச் சாய்க்கும்போது பாதுகாப்புத் தலைக்கவசம் அணிய வேண்டும்.", "You must wear a safety helmet when felling trees.", "medium"),
    vocab("조재", "jojae", "சாய்த்த மரத்தைக் கிளை நீக்கி, அளவாக அறுத்தல்.", "bucking", LOGGING, 210,
          "벌목이 끝나면 조재 작업을 해요.", "Beolmogi kkeunnamyeon jojae jageobeul haeyo.", "மரம் வெட்டிச் சாய்த்த பிறகு, அதைக் கிளை நீக்கி அளவாக அறுக்கும் வேலையைச் செய்கிறோம்.", "When the felling is finished, we do the bucking work.", "medium"),
    vocab("집재", "jipjae", "மரக்கட்டைகளை ஓரிடத்தில் சேர்த்தல்.", "log gathering", LOGGING, 210,
          "비가 와서 집재 작업을 못 했어요.", "Biga waseo jipjae jageobeul mot haesseoyo.", "மழை பெய்ததால் மரக்கட்டைகளைச் சேர்க்கும் வேலையைச் செய்ய முடியவில்லை.", "We could not do the log gathering because it rained.", "medium"),
    vocab("운재", "unjae", "மரக்கட்டைகளை வேறு இடத்திற்கு எடுத்துச் செல்லுதல்.", "log transporting", LOGGING, 210,
          "운재 작업에는 큰 트럭이 필요해요.", "Unjae jageobeneun keun teureogi piryohaeyo.", "மரக்கட்டைகளை எடுத்துச் செல்லும் வேலைக்குப் பெரிய லாரி தேவை.", "You need a big truck for transporting logs.", "medium"),
    vocab("체인톱", "cheintop", "சங்கிலி ரம்பம்; செயின்சா.", "chainsaw", MACHINES, 210,
          "체인톱은 소리가 아주 커요.", "Cheintobeun soriga aju keoyo.", "சங்கிலி ரம்பத்தின் சத்தம் மிகவும் அதிகம்.", "A chainsaw is very loud."),
    vocab("하베스터", "habeseuteo", "ஹார்வெஸ்டர்; மரம் வெட்டும் வேலைக்கான பெரிய இயந்திரம்.", "harvester", MACHINES, 210,
          "하베스터를 운전할 수 있어요?", "Habeseuteoreul unjeonhal su isseoyo?", "உங்களால் ஹார்வெஸ்டரை ஓட்ட முடியுமா?", "Can you drive a harvester?", "medium"),
    vocab("가지를 치다", "gajireul chida", "கிளைகளை வெட்டி நீக்குதல்.", "to trim branches", MACHINES, 210,
          "봄에 나무의 가지를 쳐요.", "Bome namuui gajireul chyeoyo.", "வசந்த காலத்தில் மரத்தின் கிளைகளை வெட்டி நீக்குகிறோம்.", "We trim the branches of the trees in spring.", "medium"),
    vocab("토막을 내다", "tomageul naeda", "துண்டுகளாக வெட்டுதல்.", "to cut into pieces", MACHINES, 210,
          "긴 나무를 토막을 내요.", "Gin namureul tomageul naeyo.", "நீளமான மரத்தைத் துண்டுகளாக வெட்டுகிறேன்.", "I cut the long wood into pieces.", "medium"),
    vocab("챙기다", "chaenggida", "தேவையானவற்றை எடுத்துவைத்தல்.", "to pack", LOGGING_RELATED, 210,
          "우산을 챙기세요.", "Usaneul chaenggiseyo.", "குடையை எடுத்துக்கொள்ளுங்கள்.", "Take your umbrella."),
    vocab("말뚝", "malttuk", "முளை; தரையில் அடித்து நிறுத்தும் கட்டை.", "stake", LOGGING_RELATED, 210,
          "망치로 땅에 말뚝을 박아요.", "Mangchiro ttange malttugeul bagayo.", "சுத்தியலால் தரையில் முளையை அடிக்கிறேன்.", "I drive a stake into the ground with a hammer.", "medium"),
    vocab("톱질하다", "topjilhada", "ரம்பத்தால் அறுத்தல்.", "to saw", LOGGING_RELATED, 210,
          "톱질할 때는 장갑을 끼세요.", "Topjilhal ttaeneun janggabeul kkiseyo.", "ரம்பத்தால் அறுக்கும்போது கையுறை அணியுங்கள்.", "Wear gloves when you saw."),
    vocab("벌채지", "beolchaeji", "மரம் வெட்டும் இடம்.", "logging site", LOGGING_RELATED, 210,
          "벌채지는 산 위에 있어요.", "Beolchaejineun san wie isseoyo.", "மரம் வெட்டும் இடம் மலையின் மேல் இருக்கிறது.", "The logging site is up on the mountain.", "medium"),
    vocab("집재장", "jipjaejang", "மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடம்.", "log yard", LOGGING_RELATED, 210,
          "트럭이 집재장에 도착했어요.", "Teureogi jipjaejange dochakhaesseoyo.", "லாரி மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்திற்கு வந்துவிட்டது.", "The truck arrived at the log yard.", "medium"),
]

category_descriptions = {
    TREE: "A tree and its four labeled parts from the page 207 drawing.",
    TOOLS: "Four tools and machines for digging and wrapping, pictured on page 207.",
    STEPS: "The two heading terms and the six pictured steps on page 207, in printed order.",
    WRAPPING_RELATED: "Ten useful words printed in the page 207 related-word strip.",
    LOGGING: "The four steps of logging work pictured on page 210, in printed order.",
    MACHINES: "Two machines and two tasks for logging work, pictured on page 210.",
    LOGGING_RELATED: "Five useful words printed in the page 210 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    TREE: "parts-of-a-tree",
    TOOLS: "digging-and-wrapping-tools",
    STEPS: "trenching-and-root-ball-wrapping",
    WRAPPING_RELATED: "root-ball-wrapping-related-words",
    LOGGING: "logging-steps",
    MACHINES: "logging-machines-and-tasks",
    LOGGING_RELATED: "logging-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch50-v{item_index:03d}",
        "chapter": 50,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-50/vocabulary/items/ch50-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-50", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "interruption-daga",
        "koreanPattern": "-다가",
        "tamilTitle": "ஒரு செயல் இடையில் நின்று மாறுதல்: ‘…செய்துகொண்டிருந்து, இடையில்…’",
        "beginnerSummaryTamil": "செய்துகொண்டிருந்த ஒரு செயலோ இருந்த ஒரு நிலையோ இடையில் நின்று வேறொன்றாக மாறும்போது -다가 சேர்க்கப்படுகிறது. ஒன்று நடந்துகொண்டிருக்கும்போதே வேறொன்று நடப்பதையும் இது காட்டும்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் அல்லது பெயரடை + -다가",
                "formula": "파다 → 파다가 · 하다 → 하다가",
                "explanationTamil": "அகராதி வடிவத்தின் 다-வை நீக்கி -다가 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் ஒரே வடிவம்",
                "formula": "받침 ×: 가다가 · 받침 ○: 먹다가",
                "explanationTamil": "வேரில் இறுதி மெய் (받침) இருந்தாலும் இல்லாவிட்டாலும் -다가 மாறாது; வேரும் மாறாது.",
            },
            {
                "titleTamil": "முதல் செயலை நிறுத்தி வேறொன்றைச் செய்தல்",
                "formula": "땅을 파다가 → 쉬고 있어요",
                "explanationTamil": "முதல் செயல் முடிவதற்கு முன்பே நின்று, அடுத்த செயல் தொடங்குகிறது.",
            },
            {
                "titleTamil": "ஒன்று நடக்கும்போதே வேறொன்று நடத்தல்",
                "formula": "점심을 먹다가 → 전화를 받았어요",
                "explanationTamil": "முதல் செயல் நடந்துகொண்டிருக்கும் நேரத்தில் எதிர்பாராமல் வேறொன்று நடக்கிறது. காலத்தை வாக்கியத்தின் கடைசி வினை காட்டும்.",
            },
        ],
        "examples": [
            {
                "korean": "삽으로 땅을 파다가 잠시 쉬고 있어요.",
                "romanization": "Sabeuro ttangeul padaga jamsi swigo isseoyo.",
                "tamilMeaning": "மண்வாரியால் நிலத்தைத் தோண்டிக்கொண்டிருந்து, இப்போது சற்று ஓய்வெடுத்துக்கொண்டிருக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 208,
            },
            {
                "korean": "점심을 먹다가 다라 씨 전화를 받았어요.",
                "romanization": "Jeomsimeul meokdaga Dara ssi jeonhwareul badasseoyo.",
                "tamilMeaning": "மதிய உணவு சாப்பிட்டுக்கொண்டிருக்கும்போது தாராவிடமிருந்து தொலைபேசி அழைப்பு வந்தது.",
                "source": "textbook",
                "sourcePage": 208,
            },
            {
                "korean": "야근을 하다가 저녁을 먹었어요.",
                "romanization": "Yageuneul hadaga jeonyeogeul meogeosseoyo.",
                "tamilMeaning": "இரவு கூடுதல் நேர வேலை செய்துகொண்டிருந்து, இடையில் இரவு உணவு சாப்பிட்டேன்.",
                "source": "textbook",
                "sourcePage": 208,
            },
        ],
        "tipTamil": "38-ஆம் பாடத்தில் படித்த -(으)면서 உடன் குழப்பிக்கொள்ளாதீர்கள்: 먹으면서 전화해요 என்றால் சாப்பிடுவதும் பேசுவதும் ஒரே நேரத்தில் தொடர்கின்றன; 먹다가 전화해요 என்றால் சாப்பிடுவதை இடையில் நிறுத்திவிட்டுப் பேசுகிறோம்.",
        "sourcePages": [208],
    },
    {
        "id": "indirect-quotation-short-forms",
        "koreanPattern": "간접 인용의 축약형",
        "tamilTitle": "மற்றவர் சொன்னதைச் சொல்லும் வடிவங்களின் சுருக்கம்: -대요, -냬요, -래요, -재요",
        "beginnerSummaryTamil": "மற்றவர் சொன்னது, கேட்டது, செய்யச் சொன்னது, சேர்ந்து செய்யலாம் என்றது ஆகியவற்றைப் பேச்சு வழக்கில் சுருக்கமாகச் சொல்ல -대요, -냬요, -래요, -재요 பயன்படுகின்றன. பொருள் -다고/냐고/라고/자고 해요 உடன் ஒன்றேதான்.",
        "rules": [
            {
                "titleTamil": "சொன்ன தகவல்: ‘…என்று சொல்கிறார்’",
                "formula": "-(느)ㄴ다고/다고 해요 → -(느)ㄴ대요/대요 · 먹는다고 해요 → 먹는대요",
                "explanationTamil": "34-ஆம் பாடத்தின் -(ㄴ)다고/다고 하다 வடிவத்தின் சுருக்கம்.",
            },
            {
                "titleTamil": "கேட்ட கேள்வி: ‘…என்று கேட்கிறார்’",
                "formula": "-느냐고/(으)냐고 해요 → -느냬요/(으)냬요 · 바쁘냐고 해요 → 바쁘냬요",
                "explanationTamil": "42-ஆம் பாடத்தின் -느냐고/(으)냐고 하다 வடிவத்தின் சுருக்கம்.",
            },
            {
                "titleTamil": "கட்டளை அல்லது வேண்டுகோள்: ‘…செய்யச் சொல்கிறார்’",
                "formula": "-(으)라고 해요 → -(으)래요 · 청소하라고 해요 → 청소하래요",
                "explanationTamil": "39-ஆம் பாடத்தின் -(으)라고 하다 வடிவத்தின் சுருக்கம்.",
            },
            {
                "titleTamil": "அழைப்பு: ‘…செய்யலாம் என்கிறார்’",
                "formula": "-자고 해요 → -재요 · 가자고 해요 → 가재요",
                "explanationTamil": "37-ஆம் பாடத்தின் -자고 하다 வடிவத்தின் சுருக்கம்.",
            },
        ],
        "examples": [
            {
                "korean": "유수프 씨는 구내식당에서 점심을 먹는대요.",
                "romanization": "Yusupeu ssineun gunaesikdangeseo jeomsimeul meongneundaeyo.",
                "tamilMeaning": "யூசுஃப் நிறுவன உணவகத்தில் மதிய உணவு சாப்பிடுகிறார் என்று சொல்கிறார்கள்.",
                "source": "textbook",
                "sourcePage": 211,
            },
            {
                "korean": "다라 씨가 주말에 바쁘냬요.",
                "romanization": "Dara ssiga jumare bappeunyaeyo.",
                "tamilMeaning": "வார இறுதியில் வேலை அதிகமா என்று தாரா கேட்கிறார்.",
                "source": "textbook",
                "sourcePage": 211,
            },
            {
                "korean": "아궁 씨가 작업장을 청소하래요.",
                "romanization": "Agung ssiga jageopjangeul cheongsoharaeyo.",
                "tamilMeaning": "அகுங் பணியிடத்தைச் சுத்தம் செய்யச் சொல்கிறார்.",
                "source": "textbook",
                "sourcePage": 211,
            },
            {
                "korean": "프엉 씨가 창고에 같이 가재요.",
                "romanization": "Peu-eong ssiga changgoe gachi gajaeyo.",
                "tamilMeaning": "ஃபுவோங் கிடங்கிற்குச் சேர்ந்து போகலாம் என்கிறார்.",
                "source": "textbook",
                "sourcePage": 211,
            },
        ],
        "tipTamil": "20-ஆம் பாடத்தின் -(으)ㄹ래요 உடன் குழப்பிக்கொள்ளாதீர்கள்: 할래요 என்றால் ‘நான் செய்ய விரும்புகிறேன்’; 하래요 என்றால் ‘என்னைச் செய்யச் சொல்கிறார்’. 212-ஆம் பக்க உரையாடலில் வரும் 하랬어요 என்பது 하라고 했어요 (‘செய்யச் சொன்னார்’) என்பதன் சுருக்கம்.",
        "sourcePages": [211],
    },
]

source_limitations = [
    "Tracks 273, 274, 275, 276, and 277 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Picture-dialogue, sentence-writing, sentence-changing, and matching exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The ten related words on page 207 and the five related words on page 210 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "굴취 and 분 감기 are printed in the page 207 headings (Trenching and Root Ball Wrapping), not in the word strip. They are added as two flashcards because the page 207 dialogues and the page 214 reading questions use them; the cards show the printed heading words. ‘Trenching’ is kept as Textbook English for 굴취, with ‘digging up a tree with its roots’ added as learner support.",
    "The page 211 English explanation prints the first short form as -(느)ㄴ대/대요, while the Korean explanation prints -(느)ㄴ대요/대요. Both are kept as printed; the grammar lesson uses the Korean one.",
    "The second English paragraph on page 213 is printed with ‘activites’ and without a final period; both are kept.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 50,
    "slug": "chapter-50",
    "title": "산림 자원 조성",
    "englishTitle": "Forest Resource Management",
    "description": "Learn vocabulary for digging up trees, wrapping root balls, and logging work, say that one action was interrupted by another with -다가, pass on what someone said with the short forms -대요, -냬요, -래요, and -재요, and read about Korea's forests.",
    "heroImage": "/images/chapter-50/hero-forest-resource-management.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "영호 씨가 집재장으로 옮기래요.",
        "romanization": "Yeongho ssiga jipjaejangeuro omgiraeyo.",
        "tamilMeaning": "மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்திற்கு மாற்றும்படி யோங்ஹோ சொல்கிறார்.",
        "englishMeaning": "Yeongho says to move it to the log yard.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 206–215",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 206–215. The source-book sidecar preserves the opener and objectives, the page 207 tree, tool, and root ball wrapping vocabulary with its unanswered picture dialogues, the page 210 logging vocabulary with its unanswered matching exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the forest resources article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(206, 216)),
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
    return [f"ch50-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 206,
    text("산림 자원 조성", "Forest Resource Management", learnerTamil="வன வளங்களை உருவாக்குதல்"),
    [
        block("chapter-opening", "chapter-intro", text("산림 자원 조성", "Forest Resource Management", learnerTamil="வன வளங்களை உருவாக்குதல்"), 1, 206,
            illustration=illustration("hero-forest-resource-management.webp", "Printed page 206 Chapter 50 opener showing a worker in a helmet and face shield cutting a log with a chainsaw in an autumn forest, plus two speech bubbles about where to move the wood."),
            paragraphs=[
                text("문법: -다가 · 간접 인용의 축약형", learnerEnglish="Grammar: -다가 · short forms of indirect quotation", learnerTamil="இலக்கணம்: -다가 · மற்றவர் சொன்னதைச் சொல்லும் வடிவங்களின் சுருக்கம்"),
                text("굴취 및 분 감기 관련 어휘", "Vocabulary Related to Trenching and Root Ball Wrapping", learnerTamil="மரத்தை வேருடன் தோண்டி எடுத்தல், வேர்மண் கட்டியைச் சுற்றிக் கட்டுதல் தொடர்பான சொற்கள்"),
                text("벌목 작업 관련 어휘", "Vocabulary Related to Logging Work", learnerTamil="மரம் வெட்டும் வேலை தொடர்பான சொற்கள்"),
                text("문화와 정보: 한국의 산림 자원", "Culture & Information: Korea's Forest Resources", learnerTamil="கலாச்சாரமும் தகவலும்: கொரியாவின் வன வளங்கள்"),
            ],
            examples=[
                text("나무를 어디로 옮길까요?", learnerEnglish="Where shall I move the wood?", learnerTamil="மரத்தை எங்கே மாற்றட்டும்?"),
                text("영호 씨가 집재장으로 옮기래요.", learnerEnglish="Yeongho says to move it to the log yard.", learnerTamil="மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்திற்கு மாற்றும்படி யோங்ஹோ சொல்கிறார்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 206,
            paragraphs=[
                text("분 감기 작업의 절차에 대해 말할 수 있다.", "Can talk about the procedures for root-ball wrapping.", learnerTamil="வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையின் படிமுறைகளைப் பற்றிப் பேச முடியும்."),
                text("조재 작업에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about bucking tasks.", learnerTamil="சாய்த்த மரத்தைக் கிளை நீக்கி அறுக்கும் வேலையைப் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

PICTURE_DIALOGUES = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(2, 207,
    text("어휘 1 · 굴취 및 분 감기 관련 어휘", "VOCABULARY 1 · Trenching and Root Ball Wrapping", learnerTamil="சொற்கள் 1 · மரத்தை வேருடன் தோண்டி எடுத்தல், வேர்மண் கட்டியைச் சுற்றிக் கட்டுதல்"),
    [
        block("tree-and-tools-vocabulary", "vocabulary", text("나무", "tree", learnerEnglish="Parts of a tree and work tools", learnerTamil="மரத்தின் பகுதிகளும் வேலைக் கருவிகளும்"), 2, 207,
            illustration=illustration("vocabulary/tree-and-tools.webp", "Printed page 207 drawing of a tree with its leaf, branch, trunk, and root labeled, beside four labeled pictures: a saw, root shears, a burlap bag, and a small excavator."),
            vocabularyIds=vocabulary_ids(1, 9)),
        block("root-ball-wrapping-steps", "vocabulary", text("굴취 작업과 분 감기 작업의 순서", "steps for trenching and root ball wrapping", learnerTamil="மரத்தை வேருடன் தோண்டி எடுத்து, வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையின் வரிசை"), 2, 207,
            source_note="The six steps are numbered ① to ⑥ in the source and linked by red arrows. The first two cards show the words printed in the page heading.",
            illustration=illustration("vocabulary/root-ball-wrapping-steps.webp", "Printed page 207 six numbered drawings joined by arrows: drawing a circle around a tree, digging along it, trimming the fine roots, shaping the root ball, wrapping it with burlap, and tying it with a band."),
            vocabularyIds=vocabulary_ids(10, 17)),
        block("root-ball-wrapping-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 207,
            source_note="The blue strip below the six steps contains ten related words.",
            vocabularyIds=vocabulary_ids(18, 27)),
        block("root-ball-picture-dialogue-practice", "activity", PICTURE_DIALOGUES, 2, 207,
            illustration=illustration("practice/root-ball-picture-conversations.webp", "Printed page 207 four picture prompts (a small yellow machine on tracks, a spade beside a hole around a thin tree, a brown cloth sack tied at the top, and a long-handled cutting tool with orange grips), each beside a short dialogue with one unanswered blank."),
            activities=[activity("root-ball-picture-dialogue-completion", "open-response", PICTURE_DIALOGUES,
                questions=[
                    question("root-ball-picture-dialogue-1", text(f"(1) 가: 삽으로 땅을 파면 돼요?\n나: 아니요, {BLANK}(으)로 팔 거예요.", learnerEnglish=f"(1) A: Should I dig the ground with a shovel?\nB: No, we will dig with {BLANK}.", learnerTamil=f"(1) அ: மண்வாரியால் நிலத்தைத் தோண்டினால் போதுமா?\nஆ: இல்லை, {BLANK} ஆல் தோண்டுவோம்.")),
                    question("root-ball-picture-dialogue-2", text(f"(2) 가: 이제 뭐 해야 해요?\n나: 땅을 파고 나무를 뽑는 {BLANK} 작업을 할 거예요.", learnerEnglish=f"(2) A: What do we have to do now?\nB: We will do the {BLANK} work, digging the ground and pulling out the tree.", learnerTamil=f"(2) அ: இப்போது என்ன செய்ய வேண்டும்?\nஆ: நிலத்தைத் தோண்டி மரத்தைப் பிடுங்கும் {BLANK} வேலையைச் செய்வோம்.")),
                    question("root-ball-picture-dialogue-3", text(f"(3) 가: 밴드로 분을 감을까요?\n나: 아니요. 먼저 {BLANK}(으)로 감은 후에 밴드로 감아요.", learnerEnglish=f"(3) A: Shall I wrap the root ball with a band?\nB: No. First wrap it with {BLANK}, and then wrap it with a band.", learnerTamil=f"(3) அ: வேர்மண் கட்டியைப் பட்டையால் சுற்றட்டுமா?\nஆ: இல்லை. முதலில் {BLANK} ஆல் சுற்றிய பிறகு பட்டையால் சுற்றுங்கள்.")),
                    question("root-ball-picture-dialogue-4", text(f"(4) 가: 영호 씨는 지금 뭐 하고 있어요?\n나: {BLANK}(으)로 잔뿌리를 정리하고 있어요.", learnerEnglish=f"(4) A: What is Yeongho doing now?\nB: He is trimming the fine roots with {BLANK}.", learnerTamil=f"(4) அ: யோங்ஹோ இப்போது என்ன செய்துகொண்டிருக்கிறார்?\nஆ: {BLANK} ஆல் சிறு வேர்களை வெட்டிச் சீர்செய்துகொண்டிருக்கிறார்.")),
                ],
                note="All four blanks remain unanswered.")]),
    ]))

WRITE_SENTENCES = text("[보기]와 같이 문장을 쓰세요.", "Write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்.")
SPEAK_LIKE_EXAMPLE = text("[보기]와 같이 말해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்.")
pages.append(page(3, 208,
    text("문법 1 · -다가", "GRAMMAR 1 · -다가", learnerTamil="இலக்கணம் 1 · -다가"),
    [
        block("daga-grammar", "grammar", text(korean="-다가", learnerEnglish="Grammar: -다가", learnerTamil="ஒரு செயல் இடையில் நின்று மாறுவதைக் காட்டும் -다가"), 3, 208,
            illustration=illustration("grammar/daga-pattern.webp", "Printed page 208 explanation of -다가 in Korean and English, with three example sentences."),
            paragraphs=[
                text("‘-다가’는 동사, 형용사에 붙어 어떤 행위나 상태가 도중에 중단되고 다른 행위나 상태로 바뀌거나 어떤 상황이 이루어지는 동안 다른 상황이 나타남을 나타낸다.", "‘-다가’ is attached to verbs and adjectives to indicate that one action or state is interrupted and changed to another action or state, or that one situation occurs during another.", learnerTamil="‘-다가’ வினைச்சொல்லுடனும் பெயரடையுடனும் சேர்ந்து, ஒரு செயலோ நிலையோ இடையில் நின்று வேறொரு செயலாகவோ நிலையாகவோ மாறுவதை, அல்லது ஒரு சூழல் நடந்துகொண்டிருக்கும்போது வேறொரு சூழல் ஏற்படுவதைக் காட்டுகிறது."),
            ],
            examples=[
                text("삽으로 땅을 파다가 잠시 쉬고 있어요.", learnerEnglish="I was digging the ground with a shovel, and now I am taking a short break.", learnerTamil="மண்வாரியால் நிலத்தைத் தோண்டிக்கொண்டிருந்து, இப்போது சற்று ஓய்வெடுத்துக்கொண்டிருக்கிறேன்."),
                text("점심을 먹다가 다라 씨 전화를 받았어요.", learnerEnglish="I got a call from Dara while I was having lunch.", learnerTamil="மதிய உணவு சாப்பிட்டுக்கொண்டிருக்கும்போது தாராவிடமிருந்து தொலைபேசி அழைப்பு வந்தது."),
                text("야근을 하다가 저녁을 먹었어요.", learnerEnglish="I was working overtime and stopped to have dinner.", learnerTamil="இரவு கூடுதல் நேர வேலை செய்துகொண்டிருந்து, இடையில் இரவு உணவு சாப்பிட்டேன்."),
            ]),
        block("daga-sentence-practice", "activity", WRITE_SENTENCES, 3, 208,
            illustration=illustration("practice/daga-sentences.webp", "Printed page 208 one completed example and four pairs of phrases, each followed by a blank answer line."),
            examples=[text("상자에 포도를 담다, 잠시 쉬다\n상자에 포도를 담다가 잠시 쉬었어요.", learnerEnglish="put grapes in a box, rest for a while\nI was putting grapes in a box and then rested for a while.", learnerTamil="பெட்டியில் திராட்சையை இடுதல், சற்று ஓய்வெடுத்தல்\nபெட்டியில் திராட்சையை இட்டுக்கொண்டிருந்து, இடையில் சற்று ஓய்வெடுத்தேன்.")],
            activities=[activity("daga-sentence-writing", "open-response", WRITE_SENTENCES,
                questions=[
                    question("daga-sentence-1", text(f"(1) 회사에 가다, 자하라 씨를 만나다\n{BLANK}.", learnerEnglish=f"(1) go to the company, meet Zahara\n{BLANK}.", learnerTamil=f"(1) நிறுவனத்திற்குச் செல்லுதல், ஜஹாராவைச் சந்தித்தல்\n{BLANK}.")),
                    question("daga-sentence-2", text(f"(2) 페인트를 칠하다, 바닥에 쏟다\n{BLANK}.", learnerEnglish=f"(2) apply paint, spill it on the floor\n{BLANK}.", learnerTamil=f"(2) பெயிண்ட் பூசுதல், தரையில் சிந்துதல்\n{BLANK}.")),
                    question("daga-sentence-3", text(f"(3) 기계로 염색을 하다, 원단이 엉키다\n{BLANK}.", learnerEnglish=f"(3) dye with a machine, the fabric gets tangled\n{BLANK}.", learnerTamil=f"(3) இயந்திரத்தால் சாயமிடுதல், துணி சிக்கிக்கொள்ளுதல்\n{BLANK}.")),
                    question("daga-sentence-4", text(f"(4) 기계가 잘 작동하다, 갑자기 멈추다\n{BLANK}.", learnerEnglish=f"(4) the machine works well, it suddenly stops\n{BLANK}.", learnerTamil=f"(4) இயந்திரம் நன்றாக இயங்குதல், திடீரென்று நிற்றல்\n{BLANK}.")),
                ],
                note="Only the printed example is complete; the other four answer lines remain blank.")]),
        block("daga-speaking-practice", "activity", SPEAK_LIKE_EXAMPLE, 3, 208,
            illustration=illustration("practice/daga-speaking.webp", "Printed page 208 one example pair and three more pairs of phrase boxes joined by arrows, with the completed example sentence in a speech bubble below."),
            examples=[text("분 감기 작업을 하다 ➡ 점심을 먹으러 가다\n분 감기 작업을 하다가 점심을 먹으러 갔어요.", learnerEnglish="do the root ball wrapping ➡ go to eat lunch\nI was doing the root ball wrapping and then went to eat lunch.", learnerTamil="வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலை செய்தல் ➡ மதிய உணவு சாப்பிடச் செல்லுதல்\nவேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையைச் செய்துகொண்டிருந்து, இடையில் மதிய உணவு சாப்பிடச் சென்றேன்.")],
            activities=[activity("daga-speaking-cues", "speaking", SPEAK_LIKE_EXAMPLE,
                prompt_items=[
                    text("(1) 분을 감다 ➡ 밴드가 풀리다", learnerEnglish="(1) wrap the root ball ➡ the band comes loose", learnerTamil="(1) வேர்மண் கட்டியைச் சுற்றுதல் ➡ பட்டை தளர்தல்"),
                    text("(2) 잔뿌리를 정리하다 ➡ 뿌리 가위를 부러뜨리다", learnerEnglish="(2) trim the fine roots ➡ break the root shears", learnerTamil="(2) சிறு வேர்களை வெட்டிச் சீர்செய்தல் ➡ வேர் வெட்டும் கத்தரியை உடைத்தல்"),
                    text("(3) 일을 마치고 나오다 ➡ 영호 씨를 보다", learnerEnglish="(3) come out after finishing work ➡ see Yeongho", learnerTamil="(3) வேலையை முடித்து வெளியே வருதல் ➡ யோங்ஹோவைப் பார்த்தல்"),
                ],
                note="Only the printed example is complete; the other three pairs remain speaking cues.")]),
    ]))

pages.append(page(4, 209,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Wrapping the root ball", learnerTamil="உரையாடல் 1 · வேர்மண் கட்டியைச் சுற்றிக் கட்டுதல்"),
    [
        block("root-ball-wrapping-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 209,
            source_note="Printed audio track 273; no playable recording was supplied or found.",
            illustration=illustration("conversation/root-ball-wrapping-dialogue.webp", "Printed page 209 conversation between the foreman and Min Min Aung about wrapping a root ball, with a photo of a wrapped root ball and a tool with an orange handle beside a hole."),
            audio=unavailable_audio(273),
            dialogue=[
                turn("반장님", "Foreman", "오늘은 분 감기 작업을 합시다. 해 본 적 있어요?", "Let's do the root ball wrapping work today. Have you done it before?", "இன்று வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையைச் செய்வோம். இதற்கு முன் செய்திருக்கிறீர்களா?"),
                turn("민민아웅", "Min Min Aung", "아니요, 분 감기는 해 본 적이 없습니다.", "No, I've never done root ball wrapping before.", "இல்லை, வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையை இதுவரை செய்ததில்லை."),
                turn("반장님", "Foreman", "그럼 내가 보여 줄 테니까 잘 보세요. 먼저 나무의 아랫부분에 있는 가지는 이렇게 위로 올려서 밴드로 묶어야 돼요.", "Then I'll show you, so watch closely. First, raise the branches at the lower part of the tree like this and tie them up with a band.", "அப்படியானால் நான் செய்து காட்டுகிறேன், நன்றாகப் பாருங்கள். முதலில் மரத்தின் கீழ்ப்பகுதியில் இருக்கும் கிளைகளை இப்படி மேலே தூக்கிப் பட்டையால் கட்ட வேண்டும்."),
                turn("민민아웅", "Min Min Aung", "아, 네. 그다음에는 뭘 해야 돼요?", "Oh, okay. What should I do next?", "ஓ, சரி. அதற்குப் பிறகு என்ன செய்ய வேண்டும்?"),
                turn("반장님", "Foreman", "밴드로 묶었으면 삽으로 나무 주변을 둥글게 파다가 잔뿌리가 나오면 뿌리 가위로 잘라요. 그리고 마대로 한 번 감은 후에 밴드로 다시 감아야 하는데요. 내가 밴드를 당길 테니까 민민아웅 씨가 한번 감아 볼래요?", "After tying with the band, dig around the tree in a circular shape with a shovel. When you encounter fine roots, cut them with root shears. Then wrap the root ball once with a burlap bag and then again with a band. I'll pull the band, so will you try wrapping it?", "பட்டையால் கட்டிய பிறகு, மண்வாரியால் மரத்தைச் சுற்றி வட்டமாகத் தோண்டிக்கொண்டிருக்கும்போது சிறு வேர்கள் தெரிந்தால், அவற்றை வேர் வெட்டும் கத்தரியால் வெட்டுங்கள். பிறகு சணல் துணியால் ஒருமுறை சுற்றிவிட்டு, மீண்டும் பட்டையால் சுற்ற வேண்டும். நான் பட்டையை இழுக்கிறேன்; மின் மின் ஆங், நீங்கள் ஒருமுறை சுற்றிப் பார்க்கிறீர்களா?"),
                turn("민민아웅", "Min Min Aung", "네, 반장님. 알겠습니다.", "Yes, Banjangnim. Understood.", "சரி, மேற்பார்வையாளரே. புரிந்தது."),
            ]),
        block("root-ball-wrapping-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 209,
            illustration=illustration("practice/root-ball-wrapping-answer-me.webp", "Printed page 209 two unanswered comprehension questions about the fine roots and the root ball wrapping."),
            activities=[activity("root-ball-wrapping-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("root-ball-wrapping-question-1", text("잔뿌리는 어떻게 처리해야 돼요?", "How should the fine roots be handled?", learnerTamil="சிறு வேர்களை என்ன செய்ய வேண்டும்?")),
                    question("root-ball-wrapping-question-2", text("분 감기 작업은 어떻게 해요?", "How do they wrap the root ball?", learnerTamil="வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையை எப்படிச் செய்வார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("trenching-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 209,
            illustration=illustration("practice/trenching-speaking.webp", "Printed page 209 completed sample dialogue and two speaking cue sets, beside a photo of a tree being dug up and a picture of root shears."),
            examples=[text("가: 지금 뭐 하고 있어요?\n나: 굴취 작업을 하고 있어요.\n가: 그런데 영호 씨가 안 보이네요.\n나: 방금 전까지 굴취 작업을 하다가 뿌리 가위를 가지러 창고에 갔어요.", learnerEnglish="A: What are you doing now?\nB: We are digging up a tree.\nA: But I don't see Yeongho.\nB: He was digging until just now, and then went to the warehouse to get the root shears.", learnerTamil="அ: இப்போது என்ன செய்துகொண்டிருக்கிறீர்கள்?\nஆ: மரத்தை வேருடன் தோண்டி எடுக்கும் வேலையைச் செய்துகொண்டிருக்கிறோம்.\nஅ: ஆனால் யோங்ஹோவைக் காணவில்லையே.\nஆ: சற்று முன்பு வரை தோண்டிக்கொண்டிருந்தார்; இடையில் வேர் வெட்டும் கத்தரியை எடுக்கக் கிடங்கிற்குச் சென்றார்.")],
            activities=[activity("trenching-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("굴취 작업을 하다, 뿌리 가위", learnerEnglish="dig up a tree, root shears", learnerTamil="மரத்தை வேருடன் தோண்டி எடுத்தல், வேர் வெட்டும் கத்தரி"),
                    text("분 감기 작업을 하다, 마대", learnerEnglish="do the root ball wrapping, burlap bag", learnerTamil="வேர்மண் கட்டியைச் சுற்றிக் கட்டுதல், சாக்குப் பை"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("nieun-next-to-rieul-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 209,
            source_note="Printed audio track 274; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/nieun-next-to-rieul.webp", "Printed page 209 pronunciation rule for ㄴ next to ㄹ, with seven example words and their pronunciation in brackets."),
            audio=unavailable_audio(274),
            paragraphs=[text("‘ㄴ’은 ‘ㄹ’의 앞이나 뒤에서 [ㄹ]로 발음한다.", "‘ㄴ’ is pronounced as [ㄹ] when it comes before or after ‘ㄹ’.", learnerTamil="‘ㄴ’, ‘ㄹ’-க்கு முன்னாலோ பின்னாலோ வரும்போது [ㄹ] என்று உச்சரிக்கப்படுகிறது.")],
            examples=[
                text("(1) 관리[괄리], 신랑[실랑], 연락[열락], 편리[펼리]", learnerEnglish="management, bridegroom, contact, convenience", learnerTamil="நிர்வாகம், மணமகன், தொடர்பு, வசதி"),
                text("(2) 설날[설랄], 오늘날[오늘랄], 줄넘기[줄럼끼]", learnerEnglish="Lunar New Year's Day, nowadays, jump rope", learnerTamil="கொரியப் புத்தாண்டு நாள், இன்றைய காலம், கயிறு தாண்டுதல்"),
            ]),
    ]))

RELATED_ITEMS = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்.")
pages.append(page(5, 210,
    text("어휘 2 · 벌목 작업 관련 어휘", "VOCABULARY 2 · Logging Work", learnerTamil="சொற்கள் 2 · மரம் வெட்டும் வேலை"),
    [
        block("logging-work-vocabulary", "vocabulary", text("벌목 작업 관련 어휘", "Logging Work", learnerTamil="மரம் வெட்டும் வேலை தொடர்பான சொற்கள்"), 5, 210,
            source_note="Red arrows link the first four pictures in the order 벌목, 조재, 집재, 운재.",
            illustration=illustration("vocabulary/logging-work.webp", "Printed page 210 four photos joined by arrows (felling a tree, cutting up the fallen tree, gathering logs with a crane, and a truck loaded with logs), then four labeled photos: a chainsaw, a harvester, trimming branches, and cutting a log into pieces."),
            vocabularyIds=vocabulary_ids(28, 35)),
        block("logging-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 210,
            source_note="The blue strip below the page 210 pictures contains five related words.",
            vocabularyIds=vocabulary_ids(36, 40)),
        block("logging-work-matching-practice", "activity", RELATED_ITEMS, 5, 210,
            illustration=illustration("practice/logging-work-matching.webp", "Printed page 210 four logging words to match with four descriptions; none is connected."),
            activities=[activity("logging-work-matching", "matching", RELATED_ITEMS,
                prompt_items=[
                    text("(1) 벌목", learnerEnglish="(1) felling", learnerTamil="(1) மரம் வெட்டிச் சாய்த்தல்"),
                    text("(2) 조재", learnerEnglish="(2) bucking", learnerTamil="(2) சாய்த்த மரத்தைக் கிளை நீக்கி அறுத்தல்"),
                    text("(3) 집재", learnerEnglish="(3) log gathering", learnerTamil="(3) மரக்கட்டைகளைச் சேர்த்தல்"),
                    text("(4) 운재", learnerEnglish="(4) log transporting", learnerTamil="(4) மரக்கட்டைகளை எடுத்துச் செல்லுதல்"),
                    text("나무를 다듬고 잘라요.", learnerEnglish="You trim the tree and cut it.", learnerTamil="மரத்தைச் சீர்செய்து வெட்டுகிறார்கள்."),
                    text("원목을 한곳에 모아요.", learnerEnglish="You collect the logs in one place.", learnerTamil="மரக்கட்டைகளை ஒரே இடத்தில் சேர்க்கிறார்கள்."),
                    text("원목을 다른 곳으로 옮겨요.", learnerEnglish="You move the logs to another place.", learnerTamil="மரக்கட்டைகளை வேறு இடத்திற்கு மாற்றுகிறார்கள்."),
                    text("숲의 나무를 베요.", learnerEnglish="You cut down trees in the forest.", learnerTamil="காட்டில் உள்ள மரங்களை வெட்டுகிறார்கள்."),
                ],
                note="The four terms and four descriptions are printed in source order; no matching lines are drawn and no matches are assigned.")]),
    ]))

CHANGE_SENTENCES = text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்.")
READ_AND_CHANGE = text("글을 읽고 문장을 바꾸세요.", "Read the text and change the sentences.", learnerTamil="உரையைப் படித்து வாக்கியங்களை மாற்றுங்கள்.")
pages.append(page(6, 211,
    text("문법 2 · 간접 인용의 축약형", "GRAMMAR 2 · 간접 인용의 축약형", learnerEnglish="Short forms of indirect quotation", learnerTamil="இலக்கணம் 2 · மற்றவர் சொன்னதைச் சொல்லும் வடிவங்களின் சுருக்கம்"),
    [
        block("indirect-quotation-grammar", "grammar", text(korean="간접 인용의 축약형", learnerEnglish="Grammar: short forms of indirect quotation", learnerTamil="மற்றவர் சொன்னதைச் சொல்லும் வடிவங்களின் சுருக்கம்"), 6, 211,
            source_note="The English explanation prints -(느)ㄴ대/대요 where the Korean explanation prints -(느)ㄴ대요/대요. Both are kept as printed.",
            illustration=illustration("grammar/indirect-quotation-short-forms.webp", "Printed page 211 explanation of the short forms of indirect quotation in Korean and English, with four example sentences."),
            paragraphs=[
                text("간접 인용에 쓰이는 ‘-(느)ㄴ다고/다고 해요’, ‘-느냐고/(으)냐고 해요’, ‘-(으)라고 해요’, ‘-자고 해요’는 구어에서 각각 ‘-(느)ㄴ대요/대요’, ‘-느냬요/(으)냬요’, ‘-(으)래요’, ‘-재요’로 줄여 사용할 수 있다.", "The forms used for indirect quotation, ‘-(느)ㄴ다고/다고 해요’, ‘-느냐고/(으)냐고 해요’, ‘-(으)라고 해요’, ‘-자고 해요’, can be shortened in spoken language to ‘-(느)ㄴ대/대요’, ‘-느냬요/(으)냬요’, ‘-(으)래요’, ‘-재요’.", learnerTamil="மற்றவர் சொன்னதைச் சொல்லப் பயன்படும் ‘-(느)ㄴ다고/다고 해요’, ‘-느냐고/(으)냐고 해요’, ‘-(으)라고 해요’, ‘-자고 해요’ ஆகியவற்றைப் பேச்சு வழக்கில் முறையே ‘-(느)ㄴ대요/대요’, ‘-느냬요/(으)냬요’, ‘-(으)래요’, ‘-재요’ என்று சுருக்கிப் பயன்படுத்தலாம்."),
            ],
            examples=[
                text("유수프 씨는 구내식당에서 점심을 먹는대요.", learnerEnglish="They say Yusuf eats lunch in the cafeteria.", learnerTamil="யூசுஃப் நிறுவன உணவகத்தில் மதிய உணவு சாப்பிடுகிறார் என்று சொல்கிறார்கள்."),
                text("다라 씨가 주말에 바쁘냬요.", learnerEnglish="Dara is asking if you are busy on the weekend.", learnerTamil="வார இறுதியில் வேலை அதிகமா என்று தாரா கேட்கிறார்."),
                text("아궁 씨가 작업장을 청소하래요.", learnerEnglish="Agung says to clean the workplace.", learnerTamil="அகுங் பணியிடத்தைச் சுத்தம் செய்யச் சொல்கிறார்."),
                text("프엉 씨가 창고에 같이 가재요.", learnerEnglish="Phuong suggests going to the warehouse together.", learnerTamil="ஃபுவோங் கிடங்கிற்குச் சேர்ந்து போகலாம் என்கிறார்."),
            ]),
        block("indirect-quotation-sentence-practice", "activity", CHANGE_SENTENCES, 6, 211,
            illustration=illustration("practice/indirect-quotation-sentences.webp", "Printed page 211 one completed example and four quotations beside drawings of the speakers' faces, each followed by a blank answer line."),
            examples=[text("샤흐조드: “저는 오후에 벌채지에 가요.”\n➡ 샤흐조드 씨가 오후에 벌채지에 간대요.", learnerEnglish="Shahzod: “I am going to the logging site in the afternoon.”\n➡ Shahzod says he is going to the logging site in the afternoon.", learnerTamil="ஷஹ்ஜோத்: “நான் பிற்பகலில் மரம் வெட்டும் இடத்திற்குச் செல்கிறேன்.”\n➡ ஷஹ்ஜோத் பிற்பகலில் மரம் வெட்டும் இடத்திற்குச் செல்வதாகச் சொல்கிறார்.")],
            activities=[activity("indirect-quotation-sentence-changes", "open-response", CHANGE_SENTENCES,
                questions=[
                    question("indirect-quotation-sentence-1", text(f"(1) 영호: “저는 집재장에 있어요.”\n➡ {BLANK}.", learnerEnglish=f"(1) Yeongho: “I am at the log yard.”\n➡ {BLANK}.", learnerTamil=f"(1) யோங்ஹோ: “நான் மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்தில் இருக்கிறேன்.”\n➡ {BLANK}.")),
                    question("indirect-quotation-sentence-2", text(f"(2) 마두: “상자를 크기별로 분류하세요.”\n➡ {BLANK}.", learnerEnglish=f"(2) Madhu: “Sort the boxes by size.”\n➡ {BLANK}.", learnerTamil=f"(2) மாது: “பெட்டிகளை அளவு வாரியாக வகைப்படுத்துங்கள்.”\n➡ {BLANK}.")),
                    question("indirect-quotation-sentence-3", text(f"(3) 민민아웅: “체인톱으로 가지를 칩시다.”\n➡ {BLANK}.", learnerEnglish=f"(3) Min Min Aung: “Let's trim the branches with a chainsaw.”\n➡ {BLANK}.", learnerTamil=f"(3) மின் மின் ஆங்: “சங்கிலி ரம்பத்தால் கிளைகளை வெட்டி நீக்குவோம்.”\n➡ {BLANK}.")),
                    question("indirect-quotation-sentence-4", text(f"(4) 유수프: “비계 기둥을 다 세웠어요?”\n➡ {BLANK}.", learnerEnglish=f"(4) Yusuf: “Have you set up all the scaffold poles?”\n➡ {BLANK}.", learnerTamil=f"(4) யூசுஃப்: “சாரத் தூண்கள் அனைத்தையும் நிறுத்திவிட்டீர்களா?”\n➡ {BLANK}.")),
                ],
                note="Only the printed example is complete; the other four answer lines remain blank.")]),
        block("phone-message-practice", "activity", READ_AND_CHANGE, 6, 211,
            source_note="The left box prints what Yeongho said on the phone, with three underlined sentences. The right box prints the message to Shahzod with three blanks.",
            illustration=illustration("practice/phone-message.webp", "Printed page 211 phone message from Yeongho with three underlined sentences, beside a box with three blank lines for passing the message on to Shahzod."),
            paragraphs=[
                text("영호 씨가 민민아웅 씨한테 전화했어요.", learnerEnglish="Yeongho called Min Min Aung.", learnerTamil="யோங்ஹோ மின் மின் ஆங்கிற்குத் தொலைபேசியில் அழைத்தார்."),
                text("“민민아웅 씨, 샤흐조드 씨에게 전해 주세요.\n(1) 벌목 작업이 끝났어요.\n(2) 같이 조재 작업을 하러 갑시다.\n(3) 올 때 체인톱을 가져오세요.”", learnerEnglish="“Min Min Aung, please tell Shahzod.\n(1) The felling work is finished.\n(2) Let's go to do the bucking work together.\n(3) Bring the chainsaw when you come.”", learnerTamil="“மின் மின் ஆங், ஷஹ்ஜோத்திடம் சொல்லுங்கள்.\n(1) மரம் வெட்டிச் சாய்க்கும் வேலை முடிந்துவிட்டது.\n(2) சாய்த்த மரத்தை அறுக்கும் வேலையைச் செய்யச் சேர்ந்து போவோம்.\n(3) வரும்போது சங்கிலி ரம்பத்தைக் கொண்டு வாருங்கள்.”"),
                text("민민아웅 씨가 샤흐조드 씨한테 전해 줘요.", learnerEnglish="Min Min Aung passes the message on to Shahzod.", learnerTamil="மின் மின் ஆங் அந்தச் செய்தியை ஷஹ்ஜோத்திடம் சொல்கிறார்."),
            ],
            activities=[activity("phone-message-changes", "open-response", READ_AND_CHANGE,
                questions=[
                    question("phone-message-1", text(f"“샤흐조드 씨, 영호 씨한테서 연락이 왔어요.\n(1) {BLANK}.", learnerEnglish=f"“Shahzod, I heard from Yeongho.\n(1) {BLANK}.", learnerTamil=f"“ஷஹ்ஜோத், யோங்ஹோவிடமிருந்து செய்தி வந்தது.\n(1) {BLANK}.")),
                    question("phone-message-2", text(f"(2) {BLANK}.", learnerEnglish=f"(2) {BLANK}.", learnerTamil=f"(2) {BLANK}.")),
                    question("phone-message-3", text(f"그리고 (3) {BLANK}.”", learnerEnglish=f"And (3) {BLANK}.”", learnerTamil=f"மேலும் (3) {BLANK}.”")),
                ],
                note="All three blanks remain unanswered.")]),
    ]))

pages.append(page(7, 212,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Getting ready for bucking work", learnerTamil="உரையாடல் 2 · மரம் அறுக்கும் வேலைக்குத் தயாராகுதல்"),
    [
        block("bucking-work-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 212,
            source_note="Printed audio track 275; no playable recording was supplied or found.",
            illustration=illustration("conversation/bucking-work-dialogue.webp", "Printed page 212 conversation between Yeongho and Min Min Aung about bucking work, with a photo of a worker in a red helmet cutting a fallen tree with a chainsaw."),
            audio=unavailable_audio(275),
            dialogue=[
                turn("영호", "Yeongho", "벌채지에서 연락이 왔어요. 벌목이 끝났대요.", "We got a call from the logging site. They said the felling is finished.", "மரம் வெட்டும் இடத்திலிருந்து செய்தி வந்தது. மரங்களை வெட்டிச் சாய்க்கும் வேலை முடிந்துவிட்டதாம்."),
                turn("민민아웅", "Min Min Aung", "그럼 조재 작업을 하러 가야겠네요.", "Then we should go to do the bucking work.", "அப்படியானால் சாய்த்த மரங்களை அறுக்கும் வேலையைச் செய்யப் போக வேண்டும்."),
                turn("영호", "Yeongho", "네. 체인톱을 챙겼지요? 참, 말뚝도 가져가야 돼요. 톱질을 하다 보면 나무가 움직일 수 있으니까요.", "Yes. Did you pack the chainsaw? Oh, and you need to bring stakes too. The trees could sway while sawing.", "ஆம். சங்கிலி ரம்பத்தை எடுத்துக்கொண்டீர்கள் அல்லவா? அட, முளைகளையும் கொண்டு போக வேண்டும். அறுத்துக்கொண்டிருக்கும்போது மரம் அசையலாம்."),
                turn("민민아웅", "Min Min Aung", "네, 체인톱이랑 말뚝을 챙기겠습니다. 토막 내기도 벌채지에서 해요?", "Yes, I'll pack the chainsaw and stakes. Do we also cut them into pieces at the logging site?", "சரி, சங்கிலி ரம்பத்தையும் முளைகளையும் எடுத்துக்கொள்கிறேன். துண்டுகளாக வெட்டும் வேலையையும் மரம் வெட்டும் இடத்திலேயே செய்வோமா?"),
                turn("영호", "Yeongho", "아니요, 반장님이 벌채지에서는 가지치기만 하고 집재장에서 나머지 작업을 하랬어요. 그렇게 해야 빨리 끝낼 수 있대요.", "No, the banjangnim said to only do the branch trimming at the logging site and do the rest at the log yard. He said we can finish quickly if we do it that way.", "இல்லை, மரம் வெட்டும் இடத்தில் கிளைகளை வெட்டும் வேலையை மட்டும் செய்துவிட்டு, மீதி வேலையை மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்தில் செய்யும்படி மேற்பார்வையாளர் சொன்னார். அப்படிச் செய்தால்தான் விரைவாக முடிக்க முடியுமாம்."),
                turn("민민아웅", "Min Min Aung", "아, 네. 알겠습니다. 얼른 가서 체인톱이랑 말뚝 챙겨 오겠습니다.", "Oh, okay. I'll go grab the chainsaw and stakes right away.", "ஓ, சரி. புரிந்தது. உடனே போய் சங்கிலி ரம்பத்தையும் முளைகளையும் எடுத்து வருகிறேன்."),
            ]),
        block("bucking-work-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 212,
            illustration=illustration("practice/bucking-work-answer-me.webp", "Printed page 212 two unanswered comprehension questions about the stakes and the work at the log yard."),
            activities=[activity("bucking-work-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("bucking-work-question-1", text("말뚝을 왜 가져가야 해요?", "Why do they need to bring stakes?", learnerTamil="முளைகளை ஏன் கொண்டு போக வேண்டும்?")),
                    question("bucking-work-question-2", text("집재장에서 무슨 작업을 할 거예요?", "What work will they do at the log yard?", learnerTamil="மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்தில் என்ன வேலை செய்யப் போகிறார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("text-message-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 212,
            source_note="The phone drawing shows the time 19:30, the name 영호 씨, and the date 10월 10일(목).",
            illustration=illustration("practice/text-message-speaking.webp", "Printed page 212 phone screen with three text messages between Yeongho and Min Min Aung, beside a completed sample dialogue and two speaking cue sets."),
            paragraphs=[
                text("영호 씨: 민민아웅 씨, 조재 작업을 하러 가세요.", learnerEnglish="Yeongho: Min Min Aung, please go to do the bucking work.", learnerTamil="யோங்ஹோ: மின் மின் ஆங், சாய்த்த மரத்தை அறுக்கும் வேலையைச் செய்யப் போங்கள்."),
                text("네, 알겠습니다. 무엇을 가져갈까요?", learnerEnglish="Yes, understood. What shall I bring?", learnerTamil="சரி, புரிந்தது. என்ன கொண்டு போகட்டும்?"),
                text("영호 씨: 체인톱하고 말뚝을 가져가야 돼요.", learnerEnglish="Yeongho: You need to bring the chainsaw and stakes.", learnerTamil="யோங்ஹோ: சங்கிலி ரம்பத்தையும் முளைகளையும் கொண்டு போக வேண்டும்."),
            ],
            examples=[text("가: 영호 씨가 뭐라고 했어요?\n나: 조재 작업을 하러 가래요.\n가: 뭘 가져가야 돼요?\n나: 체인톱하고 말뚝을 가져가야 된대요.", learnerEnglish="A: What did Yeongho say?\nB: He says to go and do the bucking work.\nA: What do we need to bring?\nB: He says we need to bring the chainsaw and stakes.", learnerTamil="அ: யோங்ஹோ என்ன சொன்னார்?\nஆ: சாய்த்த மரத்தை அறுக்கும் வேலையைச் செய்யப் போகச் சொல்கிறார்.\nஅ: என்ன கொண்டு போக வேண்டும்?\nஆ: சங்கிலி ரம்பத்தையும் முளைகளையும் கொண்டு போக வேண்டும் என்கிறார்.")],
            activities=[activity("text-message-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("“조재 작업을 하러 가세요.”\n“체인톱하고 말뚝을 가져가야 돼요.”", learnerEnglish="“Go and do the bucking work.”\n“You need to bring the chainsaw and stakes.”", learnerTamil="“சாய்த்த மரத்தை அறுக்கும் வேலையைச் செய்யப் போங்கள்.”\n“சங்கிலி ரம்பத்தையும் முளைகளையும் கொண்டு போக வேண்டும்.”"),
                    text("“분 감기 작업을 하러 갑시다.”\n“마대하고 밴드를 가져가야 돼요.”", learnerEnglish="“Let's go and do the root ball wrapping.”\n“We need to bring the burlap bag and the band.”", learnerTamil="“வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையைச் செய்யப் போவோம்.”\n“சாக்குப் பையையும் பட்டையையும் கொண்டு போக வேண்டும்.”"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-i-feel-motivated-to-work", "useful-expression", text("일할 맛이 나요.", "I feel motivated to work.", learnerTamil="வேலை செய்ய உற்சாகமாக இருக்கிறது."), 7, 212,
            source_note="Printed audio track 276; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/i-feel-motivated-to-work.webp", "Printed page 212 useful expression 일할 맛이 나요., meaning ‘I feel motivated to work.’, with a short exchange about getting a bonus."),
            audio=unavailable_audio(276),
            examples=[
                text("가: 상여금을 받아서 기분이 좋네요.", "I’m in a good mood because I got my bonus.", learnerTamil="அ: போனஸ் கிடைத்ததால் மனதுக்கு மகிழ்ச்சியாக இருக்கிறது."),
                text("나: 맞아요. 일할 맛이 나요.", "That's right. I feel motivated to work.", learnerTamil="ஆ: ஆமாம். வேலை செய்ய உற்சாகமாக இருக்கிறது."),
            ]),
    ]))

pages.append(page(8, 213,
    text("문화와 정보 · 한국의 산림 자원", "CULTURE & INFORMATION · Korea's Forest Resources", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் வன வளங்கள்"),
    [
        block("korea-forest-resources-culture", "culture", text("한국의 산림 자원", "Korea's Forest Resources", learnerTamil="கொரியாவின் வன வளங்கள்"), 8, 213,
            source_note="The second English paragraph is printed with ‘activites’ and without a final period; both are kept.",
            illustration=illustration("culture/korea-forest-resources.webp", "Printed page 213 article on Korea's forest resources in Korean and English, with a photo of a path between tall trees."),
            paragraphs=[
                text(
                    "한국은 국토의 60% 이상이 산이지만 과거에는 산림 자원이 풍부하지 못했습니다. 한국 정부에서는 식목일(4월 5일)을 제정하여 나무 심기를 장려하는 한편 그린벨트와 산림보호구역을 지정하고 산림청을 설립하는 등 산림 자원의 보호와 육성을 위해 다양한 정책을 추진하였습니다. 그 결과 현재는 울창한 숲을 자랑하고 있습니다.",
                    "Korea is more than 60% covered by mountains, but in the past, it did not have abundant forest resources. The Korean government has implemented various policies in order to protect and cultivate forest resources, such as establishing Arbor Day (April 5th) to encourage tree planting, designating green belts and forest protection areas, and establishing the Korea Forest Service. As a result, Korea now boasts lush forests.",
                    learnerTamil="கொரியாவின் நிலப்பரப்பில் 60%-க்கும் மேல் மலைகளாக இருந்தாலும், கடந்த காலத்தில் வன வளம் அதிகமாக இருக்கவில்லை. கொரிய அரசு மரம் நடும் நாளை (ஏப்ரல் 5) அறிவித்து மரம் நடுவதை ஊக்குவித்தது; அதோடு பசுமைப் பகுதிகளையும் வனப் பாதுகாப்புப் பகுதிகளையும் வரையறுத்து, கொரிய வனத்துறையையும் நிறுவியது. இவ்வாறு வன வளங்களைப் பாதுகாக்கவும் வளர்க்கவும் பல்வேறு கொள்கைகளை நடைமுறைப்படுத்தியது. அதன் விளைவாக, இன்று கொரியா அடர்ந்த காடுகளைப் பெருமையுடன் கொண்டுள்ளது.",
                ),
                text(
                    "새롭게 조성된 울창한 산림은 목재와 임산물을 제공해 줄 뿐만 아니라 다양한 동식물의 서식지가 되어 생물 다양성을 풍부하게 하고 있습니다. 또한 이산화탄소를 흡수하여 대기의 질을 개선하는 역할을 하기 때문에 기후 변화에 대처하는 데도 도움을 줍니다. 최근에는 휴양, 관광, 스포츠, 레크리에이션 등의 공간으로도 활용되고 있습니다.",
                    "The newly established lush forests not only provide timber and forest products but also enrich biodiversity by serving as habitats for a variety of plants and animals. Additionally, by absorbing carbon dioxide, they play a role in improving air quality and help mitigate climate change. Recently, these forests are also being utilized for leisure, tourism, sports, and recreation activites",
                    learnerTamil="புதிதாக உருவாக்கப்பட்ட அடர்ந்த காடுகள் மரப்பொருட்களையும் வன விளைபொருட்களையும் தருவதோடு, பல்வேறு விலங்குகளுக்கும் தாவரங்களுக்கும் வாழிடமாக இருந்து உயிரினப் பன்மையையும் வளப்படுத்துகின்றன. மேலும், கரியமில வாயுவை உறிஞ்சிக் காற்றின் தரத்தை மேம்படுத்துவதால், காலநிலை மாற்றத்தை எதிர்கொள்ளவும் உதவுகின்றன. அண்மைக் காலத்தில் ஓய்வு, சுற்றுலா, விளையாட்டு, பொழுதுபோக்கு போன்றவற்றுக்கான இடங்களாகவும் பயன்படுத்தப்படுகின்றன.",
                ),
                text(
                    "인간에게 다양한 혜택을 주는 산림을 보호하기 위해서는 불법 벌목을 방지하고, 산불 안전 수칙을 준수하여 산불을 예방하는 것이 중요합니다. 그런데도 산불이 나면 피해를 최소화할 수 있도록 신속하게 대응하는 것도 잊어서는 안 됩니다. 이러한 노력이 있어야만 산림의 다양한 가치와 기능을 유지할 수 있고 미래 세대에게 건강한 산림을 남길 수 있습니다.",
                    "Forests provide a wide variety of benefits to humans, and in order to protect them it is crucial to prevent illegal logging and avoid forest fires by adhering to fire safety rules. Along with this, it is also important to respond quickly to minimize damage in the event of a fire. Only through these efforts can the diverse value and functions of forests be maintained, ensuring that healthy forests are preserved for future generations.",
                    learnerTamil="மனிதர்களுக்குப் பல்வேறு நன்மைகளைத் தரும் காடுகளைப் பாதுகாக்க, சட்டவிரோதமாக மரம் வெட்டுவதைத் தடுப்பதும், காட்டுத்தீ பாதுகாப்பு விதிகளைப் பின்பற்றிக் காட்டுத்தீ ஏற்படாமல் தடுப்பதும் முக்கியம். அப்படியிருந்தும் காட்டுத்தீ ஏற்பட்டால், சேதத்தைக் குறைக்க விரைவாகச் செயல்படுவதையும் மறக்கக் கூடாது. இத்தகைய முயற்சிகள் இருந்தால்தான் காடுகளின் பல்வேறு மதிப்புகளையும் செயல்பாடுகளையும் பேணவும், வருங்காலத் தலைமுறைக்கு ஆரோக்கியமான காடுகளை விட்டுச் செல்லவும் முடியும்.",
                ),
            ]),
        block("forest-resource-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 213,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 213 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["trenching-and-root-ball-wrapping", "logging-work", "interrupted-actions"],
            paragraphs=[
                text("굴취 및 분 감기 작업의 과정에 대해 묻고 답할 수 있다.", "I can ask and answer questions about the processes of trenching and root ball wrapping.", learnerTamil="மரத்தை வேருடன் தோண்டி எடுக்கும் வேலையையும் வேர்மண் கட்டியைச் சுற்றிக் கட்டும் வேலையையும் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("벌목 작업에 대해 이야기할 수 있다.", "I can talk about logging work.", learnerTamil="மரம் வெட்டும் வேலையைப் பற்றி என்னால் பேச முடியும்."),
                text("어떤 행동이 중단되고 다른 행동으로 전환됨을 표현할 수 있다.", "I can express when one action is interrupted and transitions into another action.", learnerTamil="ஒரு செயல் இடையில் நின்று வேறொரு செயலாக மாறுவதை என்னால் சொல்ல முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 그림과 관계있는 내용은 무엇입니까?", "What is related to the following picture?", "பின்வரும் படத்துடன் தொடர்புடையது எது?"),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the passage and choose the statement that matches it.", "பின்வரும் உரையைப் படித்து, அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text(learnerEnglish="Picture: a hand tool with a long gray blade with teeth along one edge and a red and black handle.", learnerTamil="படம்: ஒரு விளிம்பில் பற்கள் உள்ள நீண்ட சாம்பல் நிறத் தகடும் சிவப்பு-கருப்புக் கைப்பிடியும் கொண்ட கைக்கருவி.")],
        options=[
            option("reading-question-1-option-1", "① 톱 - 나무를 잘라요.", "① saw - It cuts wood.", "① ரம்பம் - மரத்தை அறுக்கும்."),
            option("reading-question-1-option-2", "② 톱 - 구멍을 뚫어요.", "② saw - It makes holes.", "② ரம்பம் - துளையிடும்."),
            option("reading-question-1-option-3", "③ 망치 - 나무를 잘라요.", "③ hammer - It cuts wood.", "③ சுத்தியல் - மரத்தை அறுக்கும்."),
            option("reading-question-1-option-4", "④ 망치 - 구멍을 뚫어요.", "④ hammer - It makes holes.", "④ சுத்தியல் - துளையிடும்."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        options=[
            option("reading-question-2-option-1", "① 마대로 분을 뿌렸어요.", "① I sprinkled the root ball with a burlap bag.", "① சாக்குப் பையால் வேர்மண் கட்டியைத் தெளித்தேன்."),
            option("reading-question-2-option-2", "② 굴착기로 땅을 팠어요.", "② I dug the ground with an excavator.", "② அகழ்வு இயந்திரத்தால் நிலத்தைத் தோண்டினேன்."),
            option("reading-question-2-option-3", "③ 가지를 밴드로 잘랐어요.", "③ I cut the branch with a band.", "③ கிளையைப் பட்டையால் வெட்டினேன்."),
            option("reading-question-2-option-4", "④ 벌목한 나무의 가지를 켰어요.", "④ I turned on (or: sawed lengthwise) the branches of the felled tree.", "④ வெட்டிச் சாய்த்த மரத்தின் கிளைகளை இயக்கினேன் (அல்லது: நீளவாக்கில் அறுத்தேன்)."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"오늘 처음으로 {BLANK} 작업을 했습니다. 삽으로 땅을 파고 나무를 뽑았습니다.", learnerEnglish=f"Today I did {BLANK} work for the first time. I dug the ground with a shovel and pulled out a tree.", learnerTamil=f"இன்று முதன்முறையாக {BLANK} வேலை செய்தேன். மண்வாரியால் நிலத்தைத் தோண்டி மரத்தைப் பிடுங்கினேன்.")],
        options=[
            option("reading-question-3-option-1", "① 도색", "① painting", "① வண்ணம் பூசுதல்"),
            option("reading-question-3-option-2", "② 용접", "② welding", "② வெல்டிங்"),
            option("reading-question-3-option-3", "③ 재단", "③ cutting (materials to size)", "③ அளவாக வெட்டுதல்"),
            option("reading-question-3-option-4", "④ 굴취", "④ trenching", "④ வேருடன் தோண்டி எடுத்தல்"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("산림 내에서 얻은 나무를 운반하기 쉽도록 적당한 크기로 자르는 작업입니다.", learnerEnglish="This is the work of cutting wood obtained in the forest to a suitable size so that it is easy to carry.", learnerTamil="காட்டில் கிடைத்த மரத்தை எளிதாக எடுத்துச் செல்லும்படி பொருத்தமான அளவில் வெட்டும் வேலை இது.")],
        options=[
            option("reading-question-4-option-1", "① 벌목", "① felling", "① மரம் வெட்டிச் சாய்த்தல்"),
            option("reading-question-4-option-2", "② 조재", "② bucking", "② சாய்த்த மரத்தைக் கிளை நீக்கி அறுத்தல்"),
            option("reading-question-4-option-3", "③ 집재", "③ log gathering", "③ மரக்கட்டைகளைச் சேர்த்தல்"),
            option("reading-question-4-option-4", "④ 운재", "④ log transporting", "④ மரக்கட்டைகளை எடுத்துச் செல்லுதல்"),
        ]),
    question("reading-question-5", READING_HEADINGS[4],
        stimulus=[text("한국은 과거에 산림 자원이 부족했으나, 정부의 산림 보호 정책 덕분에 지금은 울창한 숲을 갖추게 되었습니다. 숲은 목재와 임산물을 제공하고 다양한 동식물의 서식지가 되어 생물 다양성을 증가시킵니다. 또한, 이산화탄소를 흡수해 기후 변화에 대응하게 해 줍니다. 최근에는 휴양과 관광, 스포츠 공간으로도 활용되고 있습니다.",
            learnerEnglish="Korea lacked forest resources in the past, but thanks to the government's forest protection policies, it now has dense forests. Forests provide timber and forest products, and they increase biodiversity by serving as habitats for various animals and plants. They also absorb carbon dioxide and help us respond to climate change. Recently, they are also being used as places for rest, tourism, and sports.",
            learnerTamil="கொரியாவில் கடந்த காலத்தில் வன வளம் குறைவாக இருந்தது; ஆனால் அரசின் வனப் பாதுகாப்புக் கொள்கைகளால் இப்போது அடர்ந்த காடுகள் உருவாகியுள்ளன. காடுகள் மரப்பொருட்களையும் வன விளைபொருட்களையும் தருகின்றன; பல்வேறு விலங்குகளுக்கும் தாவரங்களுக்கும் வாழிடமாக இருந்து உயிரினப் பன்மையை அதிகரிக்கின்றன. மேலும், கரியமில வாயுவை உறிஞ்சிக் காலநிலை மாற்றத்தை எதிர்கொள்ள உதவுகின்றன. அண்மைக் காலத்தில் ஓய்வு, சுற்றுலா, விளையாட்டு ஆகியவற்றுக்கான இடங்களாகவும் பயன்படுத்தப்படுகின்றன.")],
        options=[
            option("reading-question-5-option-1", "① 한국은 과거부터 산림 자원이 풍부했습니다.", "① Korea has been rich in forest resources since the past.", "① கொரியாவில் கடந்த காலம் முதலே வன வளம் நிறைய இருந்தது."),
            option("reading-question-5-option-2", "② 숲은 오래전부터 스포츠 공간으로 활용되어 왔습니다.", "② Forests have been used as places for sports for a long time.", "② காடுகள் நீண்ட காலமாக விளையாட்டுக்கான இடங்களாகப் பயன்படுத்தப்பட்டு வருகின்றன."),
            option("reading-question-5-option-3", "③ 정부는 산림 보호를 위해 특별한 정책을 시행했습니다.", "③ The government carried out special policies to protect the forests.", "③ காடுகளைப் பாதுகாக்க அரசு சிறப்புக் கொள்கைகளை நடைமுறைப்படுத்தியது."),
            option("reading-question-5-option-4", "④ 숲은 이산화탄소를 흡수하여 생물 다양성을 감소시킵니다.", "④ Forests absorb carbon dioxide and reduce biodiversity.", "④ காடுகள் கரியமில வாயுவை உறிஞ்சி உயிரினப் பன்மையைக் குறைக்கின்றன."),
        ]),
]
pages.append(page(9, 214,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 214,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 214 EPS-TOPIK reading section with five questions about a tool, tree and logging work, and Korea's forests, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The picture in question 1 is described for accessibility. In question 2 the underlined parts are 뿌렸어요, 팠어요, 잘랐어요, and 켰어요; no option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("남자가 이어서 할 행동은 무엇입니까?", "What will the man do next?", "ஆண் அடுத்து என்ன செய்வார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① A person in a white helmet reaching up to the top of a tall pile of logs.", tamil="① வெள்ளைத் தலைக்கவசம் அணிந்த ஒருவர் உயரமான மரக்கட்டைக் குவியலின் மேல்பகுதியைத் தொடுகிறார்."),
            option("listening-question-1-option-2", english="② Two people in white helmets holding one log between them.", tamil="② வெள்ளைத் தலைக்கவசம் அணிந்த இருவர் ஒரு மரக்கட்டையை இருபுறமும் பிடித்திருக்கிறார்கள்."),
            option("listening-question-1-option-3", english="③ A kneeling person holding a green strip along a small stack of logs.", tamil="③ மண்டியிட்டிருக்கும் ஒருவர் சிறிய மரக்கட்டை அடுக்கின் மேல் பச்சை நிறப் பட்டை ஒன்றைப் பிடித்திருக்கிறார்."),
            option("listening-question-1-option-4", english="④ A person in a helmet and mask holding a yellow machine against a large log.", tamil="④ தலைக்கவசமும் முகக்கவசமும் அணிந்த ஒருவர் பெரிய மரக்கட்டையின் மேல் மஞ்சள் நிற இயந்திரம் ஒன்றைப் பிடித்திருக்கிறார்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 오후에 작업해요.", "① We work in the afternoon.", "① பிற்பகலில் வேலை செய்கிறோம்."),
            option("listening-question-2-option-2", "② 집재장에서 작업해요.", "② We work at the log yard.", "② மரக்கட்டைகளைச் சேர்த்துவைக்கும் இடத்தில் வேலை செய்கிறோம்."),
            option("listening-question-2-option-3", "③ 체인톱으로 작업해요.", "③ We work with a chainsaw.", "③ சங்கிலி ரம்பத்தால் வேலை செய்கிறோம்."),
            option("listening-question-2-option-4", "④ 영호 씨하고 작업해요.", "④ I work with Yeongho.", "④ யோங்ஹோவுடன் வேலை செய்கிறேன்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-3-option-1", "① 작업 방법", "① how to do the work", "① வேலை செய்யும் முறை"),
            option("listening-question-3-option-2", "② 작업 복장", "② work clothes", "② வேலை உடை"),
            option("listening-question-3-option-3", "③ 작업 환경", "③ work environment", "③ வேலைச் சூழல்"),
            option("listening-question-3-option-4", "④ 작업 일정", "④ work schedule", "④ வேலை அட்டவணை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-4-option-1", "① 삽을 더 가져올까요?", "① Shall I bring more shovels?", "① இன்னும் மண்வாரிகள் கொண்டு வரட்டுமா?"),
            option("listening-question-4-option-2", "② 땅을 더 깊게 파야겠어요.", "② I think we have to dig the ground deeper.", "② நிலத்தை இன்னும் ஆழமாகத் தோண்ட வேண்டும் போலிருக்கிறது."),
            option("listening-question-4-option-3", "③ 굴착기로 하는 게 어때요?", "③ How about doing it with an excavator?", "③ அகழ்வு இயந்திரத்தால் செய்தால் என்ன?"),
            option("listening-question-4-option-4", "④ 시간이 없어서 아직 못했어요.", "④ I haven't done it yet because I had no time.", "④ நேரம் இல்லாததால் இன்னும் செய்யவில்லை."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[4],
        options=[
            option("listening-question-5-option-1", "① 벌채지에 갑니다.", "① He goes to the logging site.", "① மரம் வெட்டும் இடத்திற்குச் செல்வார்."),
            option("listening-question-5-option-2", "② 체인톱을 고칩니다.", "② He repairs the chainsaw.", "② சங்கிலி ரம்பத்தைப் பழுதுபார்ப்பார்."),
            option("listening-question-5-option-3", "③ 체인톱을 찾습니다.", "③ He looks for a chainsaw.", "③ சங்கிலி ரம்பத்தைத் தேடுவார்."),
            option("listening-question-5-option-4", "④ 벌목 작업을 합니다.", "④ He does the felling work.", "④ மரம் வெட்டிச் சாய்க்கும் வேலையைச் செய்வார்."),
        ]),
]

listening_script = [
    text("1. 남: 영호 씨는 지금 뭐 하고 있어요?\n여: 나무를 자르고 있어요.", learnerEnglish="1. Man: What is Yeongho doing now?\nWoman: He is cutting wood.", learnerTamil="1. ஆண்: யோங்ஹோ இப்போது என்ன செய்துகொண்டிருக்கிறார்?\nபெண்: மரத்தை வெட்டிக்கொண்டிருக்கிறார்."),
    text("2. 남: 어디에서 토막 내기 작업을 해요?", learnerEnglish="2. Man: Where do you do the work of cutting logs into pieces?", learnerTamil="2. ஆண்: துண்டுகளாக வெட்டும் வேலையை எங்கே செய்கிறீர்கள்?"),
    text("3. 남: 분 감기는 어떻게 해야 돼요?\n여: 먼저 마대로 분을 감은 후에 밴드로 다시 감아야 해요.", learnerEnglish="3. Man: How should I do the root ball wrapping?\nWoman: You have to wrap the root ball with burlap first and then wrap it again with a band.", learnerTamil="3. ஆண்: வேர்மண் கட்டியை எப்படிச் சுற்றிக் கட்ட வேண்டும்?\nபெண்: முதலில் சணல் துணியால் வேர்மண் கட்டியைச் சுற்றிய பிறகு, மீண்டும் பட்டையால் சுற்ற வேண்டும்."),
    text("4. 여: 삽으로 땅을 파면 시간이 오래 걸릴 것 같아요.", learnerEnglish="4. Woman: I think it will take a long time if we dig the ground with a shovel.", learnerTamil="4. பெண்: மண்வாரியால் நிலத்தைத் தோண்டினால் நீண்ட நேரம் ஆகும் என்று நினைக்கிறேன்."),
    text("5. 여: 민민아웅 씨, 안 바쁘면 영호 씨한테 체인톱 좀 가져다줄 수 있어요?\n남: 네. 어디로 가면 돼요?\n여: 벌채지로 가면 돼요. 지금 벌목 작업을 하고 있는데 체인톱이 고장났대요.\n남: 네. 체인톱을 찾아서 얼른 가 볼게요.", learnerEnglish="5. Woman: Min Min Aung, if you are not busy, could you take a chainsaw to Yeongho?\nMan: Yes. Where should I go?\nWoman: You can go to the logging site. He is felling trees now, and he says his chainsaw broke down.\nMan: Okay. I will find a chainsaw and go right away.", learnerTamil="5. பெண்: மின் மின் ஆங், வேலை அதிகம் இல்லையென்றால் யோங்ஹோவிடம் சங்கிலி ரம்பத்தைக் கொண்டு கொடுக்க முடியுமா?\nஆண்: சரி. எங்கே போக வேண்டும்?\nபெண்: மரம் வெட்டும் இடத்திற்குப் போனால் போதும். இப்போது மரம் வெட்டிச் சாய்க்கும் வேலை நடக்கிறது; சங்கிலி ரம்பம் பழுதாகிவிட்டதாம்.\nஆண்: சரி. சங்கிலி ரம்பத்தைத் தேடி எடுத்து உடனே போகிறேன்."),
]
pages.append(page(10, 215,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 215,
            source_note="Printed audio track 277; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 215 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(277),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 215,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 215 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 50,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 206–215. The sidecar preserves the opener and objectives, all 40 vocabulary entries from pages 207 and 210 including the six root ball wrapping steps, the unanswered picture-dialogue and matching exercises, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the forest resources article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 273–277 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-50.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-50-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-50.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-50-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
