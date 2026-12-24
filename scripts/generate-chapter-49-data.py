"""Generate Chapter 49 learner data and its verified source-book sidecar.

Run generate-chapter-49-assets.py against the supplied 49.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-49/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-49"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "49.pdf (user-provided source)"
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
            "src": "/images/chapter-49/" + rel,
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
    image_path = f"/images/chapter-49/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 197 and 200.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
# When the last argument of vocab() is given, it holds the printed English gloss and the
# fourth argument holds a clearer learner-support note.
TUNNELS = "Mine Tunnels and Work Areas"
MINERS = "Miners and Mine Machines"
TUNNEL_RELATED = "Coal Mine Related Words"
OPERATIONS = "Mining and Coal Handling"
EQUIPMENT = "Mining Tools and Equipment"
MINING_RELATED = "Mining Related Words"

vocabulary_source = [
    vocab("갱도", "gaengdo", "சுரங்கப் பாதை.", "tunnel", TUNNELS, 197,
          "갱도 안은 어두워요.", "Gaengdo aneun eoduwoyo.", "சுரங்கப் பாதையின் உள்ளே இருட்டாக இருக்கிறது.", "It is dark inside the tunnel."),
    vocab("갱구", "gaenggu", "சுரங்க நுழைவாயில்.", "tunnel entrance", TUNNELS, 197,
          "아침 8시에 갱구 앞에서 만나요.", "Achim yeodeol sie gaenggu apeseo mannayo.", "காலை 8 மணிக்குச் சுரங்க நுழைவாயிலின் முன் சந்திப்போம்.", "Let's meet in front of the tunnel entrance at 8 in the morning."),
    vocab("선탄장", "seontanjang", "நிலக்கரி கழுவும் இடம்; நிலக்கரியைத் தரம் பிரிக்கும் இடம்.", "coal washery", TUNNELS, 197,
          "캐낸 석탄을 선탄장으로 보내요.", "Kaenaen seoktaneul seontanjangeuro bonaeyo.", "வெட்டியெடுத்த நிலக்கரியை அது கழுவப்படும் இடத்திற்கு அனுப்புகிறோம்.", "We send the coal we dug out to the coal washery.", "medium"),
    vocab("사갱", "sagaeng", "சாய்வான சுரங்கப் பாதை.", "inclined shaft", TUNNELS, 197,
          "사갱은 비스듬하게 내려가요.", "Sagaengeun biseudeumhage naeryeogayo.", "இந்தச் சுரங்கப் பாதை சாய்வாகக் கீழே இறங்குகிறது.", "The inclined shaft goes down at a slant.", "medium", "shaft"),
    vocab("수평갱", "supyeonggaeng", "கிடைமட்டச் சுரங்கப் பாதை.", "horizontal shaft", TUNNELS, 197,
          "인차가 수평갱을 지나가요.", "Inchaga supyeonggaengeul jinagayo.", "ஆட்களை ஏற்றும் வண்டி கிடைமட்டச் சுரங்கப் பாதையில் செல்கிறது.", "The mantrip passes through the horizontal shaft.", "medium"),
    vocab("수갱", "sugaeng", "செங்குத்தான சுரங்கக் குழி.", "vertical shaft", TUNNELS, 197,
          "수갱은 아주 깊어요.", "Sugaengeun aju gipeoyo.", "செங்குத்தான சுரங்கக் குழி மிகவும் ஆழமானது.", "The vertical shaft is very deep.", "medium", "drainage shaft"),
    vocab("막장/채광장", "makjang/chaegwangjang", "சுரங்கத்தின் உள்முனை; கனிமம் தோண்டும் இடம்.", "mine/mining site", TUNNELS, 197,
          "막장에서는 안전모를 꼭 써야 해요.", "Makjangeseoneun anjeonmoreul kkok sseoya haeyo.", "கனிமம் தோண்டும் இடத்தில் கட்டாயம் பாதுகாப்புத் தலைக்கவசம் அணிய வேண்டும்.", "You must wear a safety helmet at the mining site.", "medium"),
    vocab("티플링실", "tipeullingsil", "டிப்ளிங் அறை; வண்டிகளைக் கவிழ்த்து நிலக்கரியைக் கொட்டும் இடம்.", "tippling room", TUNNELS, 197,
          "광차가 티플링실에 도착했어요.", "Gwangchaga tipeullingsire dochakhaesseoyo.", "கனிம வண்டி டிப்ளிங் அறைக்கு வந்துவிட்டது.", "The mine cart arrived at the tippling room.", "medium"),
    vocab("인차", "incha", "தொழிலாளர்களை ஏற்றிச் செல்லும் சுரங்க வண்டி.", "mantrip", MINERS, 197,
          "우리는 인차를 타고 들어가요.", "Urineun inchareul tago deureogayo.", "நாங்கள் ஆட்களை ஏற்றும் சுரங்க வண்டியில் உள்ளே செல்கிறோம்.", "We ride the mantrip in.", "medium"),
    vocab("광부", "gwangbu", "சுரங்கத் தொழிலாளர்.", "miner", MINERS, 197,
          "형은 광부로 일하고 있어요.", "Hyeongeun gwangburo ilhago isseoyo.", "என் அண்ணன் சுரங்கத் தொழிலாளராக வேலை செய்கிறார்.", "My older brother works as a miner."),
    vocab("권양기", "gwonyanggi", "வின்ச்; ஆட்களையும் சுமைகளையும் மேலும் கீழும் கொண்டு செல்லும் இயந்திரம்.", "winch", MINERS, 197,
          "권양기를 타고 위로 올라갔어요.", "Gwonyanggireul tago wiro ollagasseoyo.", "வின்ச்சில் ஏறி மேலே சென்றேன்.", "I went up on the winch.", "medium"),
    vocab("광차", "gwangcha", "கனிம வண்டி; கனிமத்தை ஏற்றிச் செல்லும் சுரங்க வண்டி.", "mine cart", MINERS, 197,
          "광차에 석탄이 가득 있어요.", "Gwangchae seoktani gadeuk isseoyo.", "கனிம வண்டியில் நிலக்கரி நிறைய இருக்கிறது.", "The mine cart is full of coal.", "medium"),
    vocab("일손", "ilson", "வேலை செய்ய ஆட்கள்; உதவி ஆட்கள்.", "worker", TUNNEL_RELATED, 197,
          "요즘 일손이 부족해요.", "Yojeum ilsoni bujokhaeyo.", "இப்போது வேலை செய்ய ஆட்கள் போதவில்லை.", "We are short of workers these days."),
    vocab("탄광", "tangwang", "நிலக்கரிச் சுரங்கம்.", "coal mine", TUNNEL_RELATED, 197,
          "이 마을에는 큰 탄광이 있어요.", "I maeureneun keun tangwangi isseoyo.", "இந்த ஊரில் ஒரு பெரிய நிலக்கரிச் சுரங்கம் இருக்கிறது.", "There is a big coal mine in this village.", "easy", "coal mining"),
    vocab("석탄", "seoktan", "நிலக்கரி.", "coal", TUNNEL_RELATED, 197,
          "석탄은 검은색이에요.", "Seoktaneun geomeunsaegieyo.", "நிலக்கரி கறுப்பு நிறமானது.", "Coal is black."),
    vocab("석회석", "seokhoeseok", "சுண்ணாம்புக்கல்.", "limestone", TUNNEL_RELATED, 197,
          "석회석으로 시멘트를 만들어요.", "Seokhoeseogeuro simenteureul mandeureoyo.", "சுண்ணாம்புக்கல்லால் சிமெண்ட் தயாரிக்கிறார்கள்.", "Cement is made from limestone.", "medium"),
    vocab("바위에 구멍을 뚫다", "bawie gumeongeul ttulta", "பாறையில் துளையிடுதல்.", "to drill a hole in the rock", OPERATIONS, 200,
          "기계로 바위에 구멍을 뚫어요.", "Gigyero bawie gumeongeul ttureoyo.", "இயந்திரத்தால் பாறையில் துளையிடுகிறோம்.", "We drill a hole in the rock with a machine.", "medium"),
    vocab("폭약을 설치하다", "pogyageul seolchihada", "வெடிமருந்தைப் பொருத்துதல்.", "to install explosives", OPERATIONS, 200,
          "전문가가 폭약을 설치해요.", "Jeonmungaga pogyageul seolchihaeyo.", "நிபுணர் வெடிமருந்தைப் பொருத்துகிறார்.", "A specialist installs the explosives.", "medium"),
    vocab("발파하다/폭파하다", "balpahada/pokpahada", "வெடி வைத்துத் தகர்த்தல்.", "to blast", OPERATIONS, 200,
          "발파하기 전에 모두 밖으로 나가세요.", "Balpahagi jeone modu bakkeuro nagaseyo.", "வெடி வைத்துத் தகர்ப்பதற்கு முன் எல்லோரும் வெளியே செல்லுங்கள்.", "Everyone, go outside before the blasting.", "medium"),
    vocab("버력을 골라내다", "beoryeogeul gollanaeda", "கழிவுக் கற்களைப் பொறுக்கி அகற்றுதல்.", "to pick out impurities", OPERATIONS, 200,
          "석탄에서 버력을 골라내요.", "Seoktaneseo beoryeogeul gollanaeyo.", "நிலக்கரியிலிருந்து கழிவுக் கற்களைப் பொறுக்கி அகற்றுகிறோம்.", "We pick the impurities out of the coal.", "medium"),
    vocab("지주를 세우다", "jijureul seuda", "தாங்கு தூண்களை நிறுத்துதல்.", "to set up supports", OPERATIONS, 200,
          "천장이 무너지지 않게 지주를 세워요.", "Cheonjangi muneojiji anke jijureul sewoyo.", "மேற்கூரை இடிந்து விழாமல் இருக்கத் தாங்கு தூண்களை நிறுத்துகிறோம்.", "We set up supports so that the ceiling does not collapse.", "medium"),
    vocab("레일을 깔다", "reireul kkalda", "தண்டவாளம் அமைத்தல்.", "to lay rails", OPERATIONS, 200,
          "갱도에 레일을 깔았어요.", "Gaengdoe reireul kkarasseoyo.", "சுரங்கப் பாதையில் தண்டவாளம் அமைத்தோம்.", "We laid rails in the tunnel.", "medium"),
    vocab("석탄을 부수다/깨다", "seoktaneul busuda/kkaeda", "நிலக்கரியை உடைத்தல்.", "to break up coal", OPERATIONS, 200,
          "큰 석탄을 작게 부숴요.", "Keun seoktaneul jakge buswoyo.", "பெரிய நிலக்கரியைச் சிறியதாக உடைக்கிறோம்.", "We break the large coal into small pieces."),
    vocab("석탄을 퍼 올리다", "seoktaneul peo ollida", "நிலக்கரியை அள்ளி மேலே போடுதல்.", "to scoop up coal", OPERATIONS, 200,
          "삽으로 석탄을 퍼 올려요.", "Sabeuro seoktaneul peo ollyeoyo.", "மண்வாரியால் நிலக்கரியை அள்ளி மேலே போடுகிறோம்.", "We scoop up the coal with a shovel.", "medium"),
    vocab("착암기", "chagamgi", "பாறையில் துளையிடும் இயந்திரம்.", "rock drill", EQUIPMENT, 200,
          "착암기를 쓸 때는 귀마개를 하세요.", "Chagamgireul sseul ttaeneun gwimagaereul haseyo.", "பாறை துளையிடும் இயந்திரத்தைப் பயன்படுத்தும்போது காதடைப்பான் அணியுங்கள்.", "Wear earplugs when you use the rock drill.", "medium"),
    vocab("함마(해머)", "hamma(haemeo)", "சம்மட்டி; பெரிய சுத்தியல்.", "sledgehammer", EQUIPMENT, 200,
          "이 함마는 아주 무거워요.", "I hammaneun aju mugeowoyo.", "இந்தச் சம்மட்டி மிகவும் கனமானது.", "This sledgehammer is very heavy."),
    vocab("컨베이어", "keonbeieo", "கன்வேயர்; பொருட்களைத் தொடர்ந்து நகர்த்தும் பட்டை.", "conveyor belt", EQUIPMENT, 200,
          "컨베이어가 갑자기 멈췄어요.", "Keonbeieoga gapjagi meomchwosseoyo.", "கன்வேயர் திடீரென்று நின்றுவிட்டது.", "The conveyor belt suddenly stopped."),
    vocab("스크레이퍼", "seukeureipeo", "ஸ்கிரேப்பர்; நிலக்கரியையும் கற்களையும் வாரும் வாளி போன்ற கருவி.", "scraper", EQUIPMENT, 200,
          "스크레이퍼로 석탄을 모아요.", "Seukeureipeoro seoktaneul moayo.", "ஸ்கிரேப்பரால் நிலக்கரியைச் சேர்க்கிறோம்.", "We gather the coal with a scraper.", "medium"),
    vocab("덩어리", "deongeori", "கட்டி; பெரிய துண்டு.", "lump", MINING_RELATED, 200,
          "얼음 덩어리가 너무 커요.", "Eoreum deongeoriga neomu keoyo.", "பனிக்கட்டித் துண்டு மிகவும் பெரியதாக இருக்கிறது.", "The lump of ice is too big."),
    vocab("채탄", "chaetan", "நிலக்கரி வெட்டியெடுத்தல்.", "coal mining", MINING_RELATED, 200,
          "오늘 채탄 작업은 오후에 시작해요.", "Oneul chaetan jageobeun ohue sijakhaeyo.", "இன்றைய நிலக்கரி வெட்டியெடுக்கும் வேலை பிற்பகலில் தொடங்கும்.", "Today's coal mining work starts in the afternoon.", "medium"),
    vocab("간격", "gangyeok", "இடைவெளி.", "space, interval", MINING_RELATED, 200,
          "의자 사이의 간격이 좁아요.", "Uija saiui gangyeogi jobayo.", "நாற்காலிகளுக்கு இடையிலான இடைவெளி குறைவாக இருக்கிறது.", "The space between the chairs is narrow."),
]

category_descriptions = {
    TUNNELS: "Eight tunnels, shafts, and work areas labeled on the page 197 mine drawing.",
    MINERS: "A miner, a winch, and two vehicles labeled on the page 197 mine drawing.",
    TUNNEL_RELATED: "Four useful words printed in the page 197 related-word strip.",
    OPERATIONS: "Eight mining and coal handling tasks pictured on page 200.",
    EQUIPMENT: "Four tools and machines for mining work, pictured on page 200.",
    MINING_RELATED: "Three useful words printed in the page 200 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    TUNNELS: "mine-tunnels-and-work-areas",
    MINERS: "miners-and-mine-machines",
    TUNNEL_RELATED: "coal-mine-related-words",
    OPERATIONS: "mining-and-coal-handling",
    EQUIPMENT: "mining-tools-and-equipment",
    MINING_RELATED: "mining-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch49-v{item_index:03d}",
        "chapter": 49,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-49/vocabulary/items/ch49-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-49", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "past-recollection-deon",
        "koreanPattern": "-던",
        "tamilTitle": "கடந்தகாலத்தை நினைவுகூர்ந்து பெயர்ச்சொல்லை விவரித்தல்: ‘…செய்துகொண்டிருந்த; …ஆக இருந்த’",
        "beginnerSummaryTamil": "முன்பு நடந்த ஒரு செயலையோ இருந்த ஒரு நிலையையோ நினைவுகூர்ந்து, அடுத்து வரும் பெயர்ச்சொல்லை விவரிக்க -던 சேர்க்கப்படுகிறது. வினைச்சொல்லுடன் வந்தால் அந்தச் செயல் முடிவடையவில்லை என்பதையும், பெயரடையுடன் வந்தால் முன்பு இருந்த நிலையையும் காட்டுகிறது.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -던 + பெயர்ச்சொல்",
                "formula": "하다 → 하던 일 · 쓰다 → 쓰던 것",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -던 சேர்க்கவும். செய்துகொண்டிருந்த, ஆனால் இன்னும் முடிக்காத செயலைக் குறிக்கும்.",
            },
            {
                "titleTamil": "பெயரடை + -던 + பெயர்ச்சொல்",
                "formula": "조용하다 → 조용하던 마을 · 작다 → 작던 아이",
                "explanationTamil": "பெயரடையின் 다-வை நீக்கி -던 சேர்க்கவும். முன்பு அப்படி இருந்த நிலையைக் குறிக்கும்.",
            },
            {
                "titleTamil": "இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் ஒரே வடிவம்",
                "formula": "받침 ×: 쓰던 · 받침 ○: 읽던",
                "explanationTamil": "வேரில் இறுதி மெய் (받침) இருந்தாலும் இல்லாவிட்டாலும் -던 மாறாது; வேரும் மாறாது.",
            },
        ],
        "examples": [
            {
                "korean": "작업대 위에 있던 플라이어가 안 보여요.",
                "romanization": "Jageopdae wie itdeon peullaieoga an boyeoyo.",
                "tamilMeaning": "வேலை மேசையின் மேல் இருந்த பிளையர்ஸைக் காணவில்லை.",
                "source": "textbook",
                "sourcePage": 198,
            },
            {
                "korean": "새 기계는 전에 쓰던 것보다 작동이 잘 돼요.",
                "romanization": "Sae gigyeneun jeone sseudeon geotboda jakdongi jal dwaeyo.",
                "tamilMeaning": "புதிய இயந்திரம் முன்பு பயன்படுத்தியதைவிட நன்றாக இயங்குகிறது.",
                "source": "textbook",
                "sourcePage": 198,
            },
            {
                "korean": "사장님이 부르셔서 하던 일을 멈추고 사무실로 갔어요.",
                "romanization": "Sajangnimi bureusyeoseo hadeon ireul meomchugo samusillo gasseoyo.",
                "tamilMeaning": "முதலாளி அழைத்ததால் செய்துகொண்டிருந்த வேலையை நிறுத்திவிட்டு அலுவலகத்திற்குச் சென்றேன்.",
                "source": "textbook",
                "sourcePage": 198,
            },
        ],
        "tipTamil": "-(으)ㄴ உடன் ஒப்பிட்டுப் பாருங்கள்: 읽은 책 என்றால் ‘படித்து முடித்த புத்தகம்’; 읽던 책 என்றால் ‘படித்துக்கொண்டிருந்த, இன்னும் முடிக்காத புத்தகம்’.",
        "sourcePages": [198],
    },
    {
        "id": "reason-for-negative-result-neurago",
        "koreanPattern": "-느라고",
        "tamilTitle": "எதிர்மறையான விளைவுக்கான காரணத்தைச் சொல்லுதல்: ‘…செய்துகொண்டிருந்ததால்’",
        "beginnerSummaryTamil": "ஒரு செயலைச் செய்துகொண்டிருந்ததால் வேறொன்றைச் செய்ய முடியவில்லை, தாமதமாகியது, களைப்பாக இருந்தது போன்ற நல்லதல்லாத விளைவு ஏற்பட்டது என்று சொல்ல வினைச்சொல்லுடன் -느라고 சேர்க்கப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -느라고",
                "formula": "고치다 → 고치느라고 · 뽑다 → 뽑느라고",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -느라고 சேர்க்கவும். இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் ஒரே வடிவம்.",
            },
            {
                "titleTamil": "வேர் ㄹ இல் முடிந்தால்",
                "formula": "받침 ‘ㄹ’ → ㄹ × + -느라고 · 만들다 → 만드느라고",
                "explanationTamil": "வேரின் இறுதி மெய் ㄹ ஆக இருந்தால் அந்த ㄹ நீங்கும்.",
            },
            {
                "titleTamil": "பெயரடையுடன் வராது; இறந்தகால ஈறும் சேராது",
                "formula": "준비했느라고 (×) → 준비하느라고 (○)",
                "explanationTamil": "-느라고 வினைச்சொல்லுடன் மட்டுமே வரும். இறந்தகாலத்தைப் பற்றிப் பேசினாலும் -느라고-க்கு முன் -았/었- சேர்க்கக் கூடாது; காலத்தை வாக்கியத்தின் கடைசி வினை காட்டும்.",
            },
            {
                "titleTamil": "இரண்டு பகுதிகளுக்கும் ஒரே எழுவாய்",
                "formula": "(제가) 정리하느라고 (제가) 늦게 퇴근했어요.",
                "explanationTamil": "காரணமான செயலைச் செய்தவரும் விளைவைச் சந்தித்தவரும் ஒரே நபராக இருக்க வேண்டும்.",
            },
        ],
        "examples": [
            {
                "korean": "작업장을 정리하느라고 조금 늦게 퇴근했어요.",
                "romanization": "Jageopjangeul jeongnihaneurago jogeum neutge toegeunhaesseoyo.",
                "tamilMeaning": "பணியிடத்தை ஒழுங்குபடுத்தியதால் சிறிது தாமதமாக வேலை முடித்துச் சென்றேன்.",
                "source": "textbook",
                "sourcePage": 201,
            },
            {
                "korean": "오전에는 장비를 고치느라고 다른 일을 못 했어요.",
                "romanization": "Ojeoneneun jangbireul gochineurago dareun ireul mot haesseoyo.",
                "tamilMeaning": "முற்பகலில் உபகரணத்தைப் பழுதுபார்த்துக்கொண்டிருந்ததால் வேறு வேலை செய்ய முடியவில்லை.",
                "source": "textbook",
                "sourcePage": 201,
            },
            {
                "korean": "아지자 씨는 밭에서 잡초를 뽑느라고 바쁜 것 같아요.",
                "romanization": "Ajija ssineun bateseo japchoreul ppomneurago bappeun geot gatayo.",
                "tamilMeaning": "அசிசா வயலில் களை பிடுங்குவதில் மும்முரமாக இருப்பதாகத் தெரிகிறது.",
                "source": "textbook",
                "sourcePage": 201,
            },
        ],
        "tipTamil": "எதிர்மறையான விளைவுக்கு -느라고; நல்ல விளைவுக்கு 48-ஆம் பாடத்தில் படித்த -는/(으)ㄴ 덕분에. -느라고-க்குப் பின் ‘செய்யுங்கள்’, ‘செய்வோம்’ போன்ற கட்டளையோ அழைப்போ வராது.",
        "sourcePages": [201],
    },
]

source_limitations = [
    "Tracks 268, 269, 270, 271, and 272 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Matching, blank-filling, word-bank and grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The four related words on page 197 and the three related words on page 200 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "Page 197 glosses 사갱 as shaft, 수갱 as drainage shaft, and 탄광 as coal mining. These glosses are kept as Textbook English. The page 197 drawing shows 사갱 as a sloping passage and 수갱 as an upright shaft with the winch, so the cards add inclined shaft and vertical shaft as learner support; the 탄광 card adds coal mine.",
    "Page 197 glosses 막장 as mine/mining site, while the conversations on pages 199 and 202 translate it as section. Page 200 translates 버력 as impurities, and the page 199 conversation uses the same English word for 불순물. All printed translations are kept.",
    "Three small print oddities are kept as printed: the page 198 example says 권양기 타고 without 를 in the question but 권양기를 타고 in the answer, page 200 dialogue 1 ends with an extra period, and the page 202 English says gottan instead of gotten.",
    "The page 203 wire-connection steps are kept as printed and are for reading practice only. They are not a safety guide for electrical work.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 49,
    "slug": "chapter-49",
    "title": "광물 자원 개발 생산",
    "englishTitle": "Mineral Resource Development and Production",
    "description": "Learn vocabulary for mine tunnels, mining work, and ore transport, describe past actions and states with -던, give the reason for a negative result with -느라고, and read how to connect electric wires.",
    "heroImage": "/images/chapter-49/hero-mineral-resource-development.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "반장님은 폭약 작업을 하느라고 바쁘실 거예요.",
        "romanization": "Banjangnimeun pogyak jageobeul haneurago bappeusil geoyeyo.",
        "tamilMeaning": "மேற்பார்வையாளர் வெடிமருந்து வேலை செய்துகொண்டிருப்பதால் மும்முரமாக இருப்பார்.",
        "englishMeaning": "The foreman is probably busy working with the explosives.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 196–205",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 196–205. The source-book sidecar preserves the opener and objectives, the page 197 tunnel facilities vocabulary with its unanswered matching and blank-filling exercises, the page 200 mining and ore transport vocabulary with its unanswered picture dialogues, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the wire-connection article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(196, 206)),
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
    return [f"ch49-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 196,
    text("광물 자원 개발 생산", "Mineral Resource Development and Production", learnerTamil="கனிம வள மேம்பாடும் உற்பத்தியும்"),
    [
        block("chapter-opening", "chapter-intro", text("광물 자원 개발 생산", "Mineral Resource Development and Production", learnerTamil="கனிம வள மேம்பாடும் உற்பத்தியும்"), 1, 196,
            illustration=illustration("hero-mineral-resource-development.webp", "Printed page 196 Chapter 49 opener showing two hands holding lumps of black coal, plus two speech bubbles about bringing the foreman, who is busy with explosives."),
            paragraphs=[
                text("문법: -던 · -느라고", learnerEnglish="Grammar: -던 · -느라고"),
                text("갱도 시설 관련 어휘", "Vocabulary Related to Tunnel Facilities", learnerTamil="சுரங்கப் பாதை வசதிகள் தொடர்பான சொற்கள்"),
                text("채광 및 광석 운반 작업 관련 어휘", "Vocabulary Related to Mining and Ore Transport Operations", learnerTamil="கனிமம் வெட்டியெடுத்தல், கனிமத்தை எடுத்துச் செல்லுதல் தொடர்பான சொற்கள்"),
                text("문화와 정보: 전선 접속 방법", "Culture & Information: Method of Connecting Electric Wires", learnerTamil="கலாச்சாரமும் தகவலும்: மின்கம்பிகளை இணைக்கும் முறை"),
            ],
            examples=[
                text("반장님을 모셔 올까요?", learnerEnglish="Shall I bring the foreman here?", learnerTamil="மேற்பார்வையாளரை அழைத்து வரட்டுமா?"),
                text("반장님은 폭약 작업을 하느라고 바쁘실 거예요.", learnerEnglish="The foreman is probably busy working with the explosives.", learnerTamil="மேற்பார்வையாளர் வெடிமருந்து வேலை செய்துகொண்டிருப்பதால் மும்முரமாக இருப்பார்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 196,
            paragraphs=[
                text("갱도 시설에 대해 말할 수 있다.", "Can talk about tunnel facilities.", learnerTamil="சுரங்கப் பாதை வசதிகளைப் பற்றிப் பேச முடியும்."),
                text("채광 및 광석 운반 작업에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about mining and ore transport operations.", learnerTamil="கனிமம் வெட்டியெடுக்கும் வேலையையும் கனிமத்தை எடுத்துச் செல்லும் வேலையையும் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

RELATED_ITEMS = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்.")
WRITE_BLANKS = text("빈칸에 알맞은 말을 쓰세요.", "Write the correct words in the blanks.", learnerTamil="வெற்றிடங்களில் பொருத்தமான சொற்களை எழுதுங்கள்.")
pages.append(page(2, 197,
    text("어휘 1 · 갱도 시설 관련 어휘", "VOCABULARY 1 · Tunnel Facilities", learnerTamil="சொற்கள் 1 · சுரங்கப் பாதை வசதிகள்"),
    [
        block("tunnel-facilities-vocabulary", "vocabulary", text("갱도 시설 관련 어휘", "Tunnel Facilities", learnerTamil="சுரங்கப் பாதை வசதிகள் தொடர்பான சொற்கள்"), 2, 197,
            source_note="사갱 is glossed there as shaft and 수갱 as drainage shaft. The drawing shows a sloping passage and an upright shaft.",
            illustration=illustration("vocabulary/tunnel-facilities.webp", "Printed page 197 cutaway drawing of a coal mine with twelve labels: a tunnel entrance and coal washery above ground, and shafts, work areas, a mantrip, mine carts, a winch, and a miner below ground."),
            vocabularyIds=vocabulary_ids(1, 12)),
        block("tunnel-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 197,
            source_note="The blue strip below the page 197 drawing contains four related words. 탄광 is glossed there as coal mining.",
            vocabularyIds=vocabulary_ids(13, 16)),
        block("tunnel-facilities-matching-practice", "activity", RELATED_ITEMS, 2, 197,
            illustration=illustration("practice/tunnel-facilities-matching.webp", "Printed page 197 four mine words to match with four descriptions; none is connected."),
            activities=[activity("tunnel-facilities-matching", "matching", RELATED_ITEMS,
                prompt_items=[
                    text("(1) 권양기", learnerEnglish="(1) winch", learnerTamil="(1) வின்ச்"),
                    text("(2) 갱구", learnerEnglish="(2) tunnel entrance", learnerTamil="(2) சுரங்க நுழைவாயில்"),
                    text("(3) 막장", learnerEnglish="(3) mine/mining site", learnerTamil="(3) சுரங்கத்தின் உள்முனை"),
                    text("(4) 광차", learnerEnglish="(4) mine cart", learnerTamil="(4) கனிம வண்டி"),
                    text("갱의 입구", learnerEnglish="the entrance to a mine", learnerTamil="சுரங்கத்தின் நுழைவுப் பகுதி"),
                    text("수갱을 이동할 때 타는 기구", learnerEnglish="a device you ride when moving through the vertical shaft", learnerTamil="செங்குத்தான சுரங்கக் குழியில் நகரும்போது ஏறிச் செல்லும் சாதனம்"),
                    text("갱도의 가장 마지막 장소", learnerEnglish="the very last place in a tunnel", learnerTamil="சுரங்கப் பாதையின் கடைசி இடம்"),
                    text("광석을 운반할 때 사용하는 기구", learnerEnglish="a device used for carrying ore", learnerTamil="கனிமக் கல்லை எடுத்துச் செல்லப் பயன்படும் சாதனம்"),
                ],
                note="The four terms and four descriptions are printed in source order; no matching lines are drawn and no matches are assigned.")]),
        block("tunnel-facilities-blank-practice", "activity", WRITE_BLANKS, 2, 197,
            illustration=illustration("practice/tunnel-facilities-blanks.webp", "Printed page 197 four short dialogues, each with one unanswered blank."),
            activities=[activity("tunnel-facilities-blanks", "open-response", WRITE_BLANKS,
                questions=[
                    question("tunnel-facilities-blank-1", text(f"(1) 가: 직업이 뭐예요?\n나: 저는 {BLANK}이에요/예요. 석회석을 캐는 일을 해요.", learnerEnglish=f"(1) A: What is your job?\nB: I am {BLANK}. My work is digging limestone.", learnerTamil=f"(1) அ: உங்கள் தொழில் என்ன?\nஆ: நான் {BLANK}. சுண்ணாம்புக்கல் வெட்டியெடுக்கும் வேலை செய்கிறேன்.")),
                    question("tunnel-facilities-blank-2", text(f"(2) 가: 캐낸 석탄은 어디에 모아요?\n나: 갱 안에 있는 {BLANK}에 모았다가 선탄장으로 보내요.", learnerEnglish=f"(2) A: Where do you gather the coal you have dug out?\nB: We gather it in {BLANK} inside the mine and then send it to the coal washery.", learnerTamil=f"(2) அ: வெட்டியெடுத்த நிலக்கரியை எங்கே சேர்ப்பீர்கள்?\nஆ: சுரங்கத்தின் உள்ளே இருக்கும் {BLANK} இல் சேர்த்து, பிறகு நிலக்கரி கழுவும் இடத்திற்கு அனுப்புவோம்.")),
                    question("tunnel-facilities-blank-3", text(f"(3) 가: {BLANK}에서는 무슨 일을 해요?\n나: 못 쓰는 돌을 골라내고 출하 준비를 해요.", learnerEnglish=f"(3) A: What work do you do in {BLANK}?\nB: We pick out the useless stones and prepare for shipping.", learnerTamil=f"(3) அ: {BLANK} இல் என்ன வேலை செய்வீர்கள்?\nஆ: பயன்படாத கற்களைப் பொறுக்கி அகற்றி, வெளியே அனுப்பத் தயார் செய்வோம்.")),
                    question("tunnel-facilities-blank-4", text(f"(4) 가: 지금 뭐 하고 있어요?\n나: {BLANK}에 석탄을 싣고 있어요.", learnerEnglish=f"(4) A: What are you doing now?\nB: I am loading coal into {BLANK}.", learnerTamil=f"(4) அ: இப்போது என்ன செய்துகொண்டிருக்கிறீர்கள்?\nஆ: {BLANK} இல் நிலக்கரியை ஏற்றிக்கொண்டிருக்கிறேன்.")),
                ],
                note="All four blanks remain unanswered.")]),
    ]))

CORRECT_OPTIONS = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_SPEAKING = text("그림을 보고 [보기]와 같이 대화해 보세요.", "Look at the pictures and practice speaking as shown in the example.", learnerTamil="படங்களைப் பார்த்து, எடுத்துக்காட்டைப் போல உரையாடிப் பயிற்சி செய்யுங்கள்.")
pages.append(page(3, 198,
    text("문법 1 · -던", "GRAMMAR 1 · -던", learnerTamil="இலக்கணம் 1 · -던"),
    [
        block("deon-grammar", "grammar", text(korean="-던", learnerEnglish="Grammar: -던", learnerTamil="கடந்தகாலத்தை நினைவுகூரும் -던"), 3, 198,
            illustration=illustration("grammar/deon-pattern.webp", "Printed page 198 explanation of -던 in Korean and English, with three example sentences."),
            paragraphs=[
                text("‘-던’은 동사, 형용사에 붙어 뒤에 오는 명사를 꾸며 주면서 과거의 어떤 일이나 상태를 다시 떠올림을 나타낸다. 동사에 붙으면 과거의 어떤 일이 완료되지 않았음을 나타내고, 형용사에 붙으면 과거의 어떤 상태를 나타낸다.", "‘-던’ is attached to verbs and adjectives to modify the following noun that indicates recollection about a past event or state. When attached to a verb, it indicates that a past event was not completed, and when attached to an adjective, it indicates a past state.", learnerTamil="‘-던’ வினைச்சொல்லுடனும் பெயரடையுடனும் சேர்ந்து, அடுத்து வரும் பெயர்ச்சொல்லை விவரித்து, கடந்தகால நிகழ்வையோ நிலையையோ மீண்டும் நினைவுகூர்வதைக் காட்டுகிறது. வினைச்சொல்லுடன் சேர்ந்தால் கடந்தகால நிகழ்வு முடிவடையவில்லை என்பதையும், பெயரடையுடன் சேர்ந்தால் கடந்தகால நிலையையும் காட்டுகிறது."),
            ],
            examples=[
                text("작업대 위에 있던 플라이어가 안 보여요.", learnerEnglish="I cannot see the pliers that were on the workbench.", learnerTamil="வேலை மேசையின் மேல் இருந்த பிளையர்ஸைக் காணவில்லை."),
                text("새 기계는 전에 쓰던 것보다 작동이 잘 돼요.", learnerEnglish="The new machine works better than the one we used before.", learnerTamil="புதிய இயந்திரம் முன்பு பயன்படுத்தியதைவிட நன்றாக இயங்குகிறது."),
                text("사장님이 부르셔서 하던 일을 멈추고 사무실로 갔어요.", learnerEnglish="The boss called me, so I stopped what I was doing and went to the office.", learnerTamil="முதலாளி அழைத்ததால் செய்துகொண்டிருந்த வேலையை நிறுத்திவிட்டு அலுவலகத்திற்குச் சென்றேன்."),
            ]),
        block("deon-word-bank-practice", "activity", CORRECT_OPTIONS, 3, 198,
            illustration=illustration("practice/deon-word-bank.webp", "Printed page 198 four-item word bank above four sentences with unanswered blanks."),
            activities=[activity("deon-word-bank-completion", "open-response", CORRECT_OPTIONS,
                prompt_items=[
                    text("일하다", learnerEnglish="to work", learnerTamil="வேலை செய்தல்"),
                    text("있다", learnerEnglish="to be, to exist", learnerTamil="இருத்தல்"),
                    text("사용하다", learnerEnglish="to use", learnerTamil="பயன்படுத்துதல்"),
                    text("싣다", learnerEnglish="to load", learnerTamil="ஏற்றுதல்"),
                ],
                questions=[
                    question("deon-word-bank-1", text(f"(1) 막장에서 광차에 석탄을 {BLANK} 분이 반장님이에요.", learnerEnglish=f"(1) The person who {BLANK} coal into the mine cart at the mining site is the foreman.", learnerTamil=f"(1) தோண்டும் இடத்தில் கனிம வண்டியில் நிலக்கரியை {BLANK} நபர்தான் மேற்பார்வையாளர்.")),
                    question("deon-word-bank-2", text(f"(2) 저기가 제가 {BLANK} 탄광이에요.", learnerEnglish=f"(2) Over there is the coal mine where I {BLANK}.", learnerTamil=f"(2) அங்கே இருப்பதுதான் நான் {BLANK} நிலக்கரிச் சுரங்கம்.")),
                    question("deon-word-bank-3", text(f"(3) 휴게실에 {BLANK} 선풍기는 어디로 가져갔어요?", learnerEnglish=f"(3) Where did you take the fan that {BLANK} in the break room?", learnerTamil=f"(3) ஓய்வறையில் {BLANK} மின்விசிறியை எங்கே கொண்டு சென்றீர்கள்?")),
                    question("deon-word-bank-4", text(f"(4) 이 컴퓨터는 아궁 씨가 {BLANK} 거예요.", learnerEnglish=f"(4) This computer is the one that Agung {BLANK}.", learnerTamil=f"(4) இந்தக் கணினி அகுங் {BLANK} கணினி.")),
                ],
                note="No example is completed in this exercise; the word bank and all four blanks remain unanswered.")]),
        block("deon-picture-practice", "activity", PICTURE_SPEAKING, 3, 198,
            source_note="In the example, the question prints 권양기 타고 without 를, while the answer prints 권양기를 타고. Both are kept as printed.",
            illustration=illustration("practice/deon-picture-conversations.webp", "Printed page 198 one completed example with a person on a winch, and four picture prompts: carts in the tippling room, a man putting up a net fence, a welder, and concrete being poured."),
            examples=[text("권양기를 타고 내려가다 / 반장님\n가: 권양기 타고 내려가던 사람이 누구예요?\n나: 권양기를 타고 내려가던 사람은 반장님이에요.", learnerEnglish="go down on the winch / the foreman\nA: Who was the person going down on the winch?\nB: The person going down on the winch was the foreman.", learnerTamil="வின்ச்சில் ஏறிக் கீழே இறங்குதல் / மேற்பார்வையாளர்\nஅ: வின்ச்சில் கீழே இறங்கிக்கொண்டிருந்தவர் யார்?\nஆ: வின்ச்சில் கீழே இறங்கிக்கொண்டிருந்தவர் மேற்பார்வையாளர்.")],
            activities=[activity("deon-picture-speaking-cues", "speaking", PICTURE_SPEAKING,
                prompt_items=[
                    text("(1) 티플링실에서 일하다 / 왕민", learnerEnglish="(1) work in the tippling room / Wangmin", learnerTamil="(1) டிப்ளிங் அறையில் வேலை செய்தல் / வாங்மின்"),
                    text("(2) 울타리망을 치다 / 다린두", learnerEnglish="(2) put up a net fence / Thalindu", learnerTamil="(2) வலை வேலி அமைத்தல் / தரிந்து"),
                    text("(3) 아까 용접을 하다 / 아궁", learnerEnglish="(3) weld a while ago / Agung", learnerTamil="(3) சற்று முன் வெல்டிங் செய்தல் / அகுங்"),
                    text("(4) 콘크리트를 타설하다 / 유수프", learnerEnglish="(4) pour concrete / Yusuf", learnerTamil="(4) கான்கிரீட் ஊற்றுதல் / யூசுஃப்"),
                ],
                note="Only the printed example is complete; the four picture prompts remain speaking cues.")]),
    ]))

pages.append(page(4, 199,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Working at the coal washery", learnerTamil="உரையாடல் 1 · நிலக்கரி கழுவும் இடத்தில் வேலை"),
    [
        block("coal-washery-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 199,
            source_note="Printed audio track 268; no playable recording was supplied or found. This page translates 막장 as section.",
            illustration=illustration("conversation/coal-washery-dialogue.webp", "Printed page 199 conversation between Wangmin and the foreman about moving to the coal washery, with a photo of two miners in helmets drilling into a rock wall."),
            audio=unavailable_audio(268),
            dialogue=[
                turn("왕민", "Wangmin", "반장님, 오늘도 4번 막장에서 작업하면 돼요?", "Banjangnim, can we work in section 4 today again?", "மேற்பார்வையாளரே, இன்றும் 4-ஆம் எண் தோண்டும் இடத்தில் வேலை செய்யலாமா?"),
                turn("반장님", "Foreman", "아니요, 왕민 씨하고 장웨이 씨는 선탄장으로 가세요. 내일 석탄 출하를 해야 돼서 일손이 더 필요하대요.", "No, could you and Zhangwei please go to the coal washery? They said they need more workers because they have to ship the coal tomorrow.", "இல்லை, வாங்மின், நீங்களும் ஜாங்வெய்யும் நிலக்கரி கழுவும் இடத்திற்குச் செல்லுங்கள். நாளை நிலக்கரியை வெளியே அனுப்ப வேண்டியிருப்பதால் வேலைக்கு இன்னும் ஆட்கள் தேவை என்று சொன்னார்கள்."),
                turn("왕민", "Wangmin", "선탄장요? 거기서는 뭘 하면 돼요?", "The coal washery? What shall we do there?", "நிலக்கரி கழுவும் இடமா? அங்கே என்ன செய்ய வேண்டும்?"),
                turn("반장님", "Foreman", "선탄장에서는 큰 석탄을 부수고 불순물을 골라내야 돼요. 세척도 하고요. 내일까지 거기서 일하고 모레부터는 다시 4번 막장으로 오세요.", "In the coal washery we need to break up the large coal and pick out the impurities. We'll also need to clean it. Work there until tomorrow and come back to section 4 the day after.", "அங்கே பெரிய நிலக்கரியை உடைத்து, அசுத்தங்களைப் பொறுக்கி அகற்ற வேண்டும். கழுவும் வேலையும் செய்ய வேண்டும். நாளை வரை அங்கே வேலை செய்துவிட்டு, நாளை மறுநாள் முதல் மீண்டும் 4-ஆம் எண் தோண்டும் இடத்திற்கு வாருங்கள்."),
                turn("왕민", "Wangmin", "알겠습니다. 그런데 선탄장은 어디 있어요?", "Got it. But where is the coal washery?", "சரி. ஆனால் நிலக்கரி கழுவும் இடம் எங்கே இருக்கிறது?"),
                turn("반장님", "Foreman", "갱구 오른쪽에 있어요.", "It's on the right side of the tunnel entrance.", "சுரங்க நுழைவாயிலின் வலது பக்கத்தில் இருக்கிறது."),
            ]),
        block("coal-washery-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 199,
            illustration=illustration("practice/coal-washery-answer-me.webp", "Printed page 199 two unanswered comprehension questions about where Wangmin will work and what is done in the coal washery."),
            activities=[activity("coal-washery-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("coal-washery-question-1", text("왕민 씨는 오늘 어디에서 작업할 거예요?", "Where will Wangmin work today?", learnerTamil="வாங்மின் இன்று எங்கே வேலை செய்யப் போகிறார்?")),
                    question("coal-washery-question-2", text("선탄장에서는 무슨 일을 해요?", "What do they do in the coal washery?", learnerTamil="நிலக்கரி கழுவும் இடத்தில் என்ன வேலை செய்வார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("tippling-room-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 199,
            illustration=illustration("practice/tippling-room-speaking.webp", "Printed page 199 completed sample dialogue and two speaking cue sets about places in the mine, beside a drawing of two mine carts loaded with coal."),
            examples=[text("가: 티플링실이 어디예요?\n나: 우리가 어제 일하던 곳이 티플링실이에요. 그런데 왜요?\n가: 반장님이 거기로 오라고 하셔서요.", learnerEnglish="A: Where is the tippling room?\nB: The place where we were working yesterday is the tippling room. But why?\nA: Because the foreman told us to come there.", learnerTamil="அ: டிப்ளிங் அறை எங்கே இருக்கிறது?\nஆ: நாம் நேற்று வேலை செய்துகொண்டிருந்த இடம்தான் டிப்ளிங் அறை. ஆனால் ஏன் கேட்கிறீர்கள்?\nஅ: மேற்பார்வையாளர் அங்கே வரச் சொன்னார், அதனால்தான்.")],
            activities=[activity("tippling-room-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("티플링실, 우리가 어제 일하다", learnerEnglish="the tippling room, we worked yesterday", learnerTamil="டிப்ளிங் அறை, நாம் நேற்று வேலை செய்தல்"),
                    text("4번 막장, 아까 우리가 컨베이어를 설치하다", learnerEnglish="mining site 4, we installed the conveyor belt a while ago", learnerTamil="4-ஆம் எண் தோண்டும் இடம், சற்று முன் நாம் கன்வேயரைப் பொருத்துதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("hieut-after-final-consonants-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 199,
            source_note="Printed audio track 269; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/hieut-after-final-consonants.webp", "Printed page 199 pronunciation rule for the final consonants ㄱ, ㄷ, ㅂ, and ㅈ followed by ㅎ, with seven example words and their pronunciation in brackets."),
            audio=unavailable_audio(269),
            paragraphs=[text("받침 ‘ㄱ, ㄷ, ㅂ, ㅈ’이 뒤 음절 첫소리 ‘ㅎ’와 결합되는 경우, 두 음을 합쳐서 [ㅋ, ㅌ, ㅍ, ㅊ]로 발음한다.", "When final consonants ‘ㄱ, ㄷ, ㅂ, ㅈ’ combine with the initial consonant ‘ㅎ’ in the following syllable, the two sounds combine and are pronounced as [ㅋ, ㅌ, ㅍ, ㅊ] respectively.", learnerTamil="இறுதி மெய் ‘ㄱ, ㄷ, ㅂ, ㅈ’ அடுத்த அசையின் முதல் ஒலியான ‘ㅎ’-உடன் சேரும்போது, இரண்டு ஒலிகளும் இணைந்து முறையே [ㅋ, ㅌ, ㅍ, ㅊ] என்று உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("(1) 특히[트키], 역할[여칼], 맏형[마텽], 입학[이팍]", learnerEnglish="especially, role, eldest brother, entering a school", learnerTamil="குறிப்பாக, பங்கு (கடமை), மூத்த அண்ணன், பள்ளியில் சேர்தல்"),
                text("(2) 먹히다[머키다], 좁히다[조피다], 꽂히다[꼬치다]", learnerEnglish="to be eaten, to make narrower, to be stuck in", learnerTamil="உண்ணப்படுதல், இடைவெளியைக் குறைத்தல், குத்தி நிற்குமாறு செருகப்படுதல்"),
            ]),
    ]))

PICTURE_DIALOGUES = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(5, 200,
    text("어휘 2 · 채광 및 광석 운반 작업 관련 어휘", "VOCABULARY 2 · Mining and Ore Transport Operations", learnerTamil="சொற்கள் 2 · கனிமம் வெட்டியெடுத்தல், எடுத்துச் செல்லுதல்"),
    [
        block("mining-and-ore-transport-vocabulary", "vocabulary", text("채광 및 광석 운반 작업 관련 어휘", "Mining and Ore Transport Operations", learnerTamil="கனிமம் வெட்டியெடுத்தல், கனிமத்தை எடுத்துச் செல்லுதல் தொடர்பான சொற்கள்"), 5, 200,
            illustration=illustration("vocabulary/mining-and-ore-transport.webp", "Printed page 200 grid of twelve labeled pictures: eight mining tasks from drilling and blasting to scooping up coal, then a rock drill, a sledgehammer, a conveyor belt, and a scraper."),
            vocabularyIds=vocabulary_ids(17, 28)),
        block("mining-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 200,
            source_note="The blue strip below the page 200 pictures contains three related words. 채탄 is glossed there as coal mining, the same English that page 197 prints for 탄광.",
            vocabularyIds=vocabulary_ids(29, 31)),
        block("mining-picture-dialogue-practice", "activity", PICTURE_DIALOGUES, 5, 200,
            source_note="Dialogue 1 is printed with an extra period at the end; it is kept.",
            illustration=illustration("practice/mining-picture-conversations.webp", "Printed page 200 four picture prompts (a long-handled tool with a heavy metal head, a worker sorting a tray of black lumps, an orange power tool, and two metal bars fixed on wooden ties), each beside a short dialogue with unanswered blanks."),
            activities=[activity("mining-picture-dialogue-completion", "open-response", PICTURE_DIALOGUES,
                questions=[
                    question("mining-picture-dialogue-1", text(f"(1) 가: 뭘 가지고 올까요?\n나: {BLANK}을/를 가지고 오세요. .", learnerEnglish=f"(1) A: What should I bring?\nB: Please bring {BLANK}.", learnerTamil=f"(1) அ: என்ன கொண்டு வரட்டும்?\nஆ: {BLANK} கொண்டு வாருங்கள்.")),
                    question("mining-picture-dialogue-2", text(f"(2) 가: {BLANK}이/가 뭐예요?\n나: 못 쓰는 돌을 {BLANK}(이)라고 해요.", learnerEnglish=f"(2) A: What is {BLANK}?\nB: Useless stones are called {BLANK}.", learnerTamil=f"(2) அ: {BLANK} என்றால் என்ன?\nஆ: பயன்படாத கற்களை {BLANK} என்று சொல்வார்கள்.")),
                    question("mining-picture-dialogue-3", text(f"(3) 가: 이제 뭐 할까요?\n나: {BLANK}(으)로 바위에 구멍을 뚫으세요.", learnerEnglish=f"(3) A: What should I do now?\nB: Drill a hole in the rock with {BLANK}.", learnerTamil=f"(3) அ: இப்போது என்ன செய்யட்டும்?\nஆ: {BLANK} ஆல் பாறையில் துளையிடுங்கள்.")),
                    question("mining-picture-dialogue-4", text(f"(4) 가: 뭘 해야 돼요?\n나: {BLANK}을/를 깔아야 돼요.", learnerEnglish=f"(4) A: What do we have to do?\nB: We have to lay {BLANK}.", learnerTamil=f"(4) அ: என்ன செய்ய வேண்டும்?\nஆ: {BLANK} அமைக்க வேண்டும்.")),
                ],
                note="All blanks in the four picture dialogues remain unanswered.")]),
    ]))

EXAMPLE_DIALOGUES = text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(6, 201,
    text("문법 2 · -느라고", "GRAMMAR 2 · -느라고", learnerTamil="இலக்கணம் 2 · -느라고"),
    [
        block("neurago-grammar", "grammar", text(korean="-느라고", learnerEnglish="Grammar: -느라고", learnerTamil="எதிர்மறையான விளைவுக்கான காரணத்தைச் சொல்லும் -느라고"), 6, 201,
            illustration=illustration("grammar/neurago-pattern.webp", "Printed page 201 explanation of -느라고 in Korean and English, with three example sentences."),
            paragraphs=[
                text("‘-느라고’는 동사에 붙어 앞의 내용이 부정적인 결과에 대한 이유나 원인임을 나타낸다.", "‘-느라고’ is attached to a verb to indicate that the preceding content is the reason or cause for a negative result.", learnerTamil="‘-느라고’ வினைச்சொல்லுடன் சேர்ந்து, முன்னால் சொன்னது ஓர் எதிர்மறையான விளைவுக்கான காரணம் என்பதைக் காட்டுகிறது."),
            ],
            examples=[
                text("작업장을 정리하느라고 조금 늦게 퇴근했어요.", learnerEnglish="I left work a little late because I was tidying up the workplace.", learnerTamil="பணியிடத்தை ஒழுங்குபடுத்தியதால் சிறிது தாமதமாக வேலை முடித்துச் சென்றேன்."),
                text("오전에는 장비를 고치느라고 다른 일을 못 했어요.", learnerEnglish="In the morning I could not do other work because I was repairing the equipment.", learnerTamil="முற்பகலில் உபகரணத்தைப் பழுதுபார்த்துக்கொண்டிருந்ததால் வேறு வேலை செய்ய முடியவில்லை."),
                text("아지자 씨는 밭에서 잡초를 뽑느라고 바쁜 것 같아요.", learnerEnglish="Aziza seems to be busy pulling weeds in the field.", learnerTamil="அசிசா வயலில் களை பிடுங்குவதில் மும்முரமாக இருப்பதாகத் தெரிகிறது."),
            ]),
        block("neurago-word-bank-practice", "activity", CORRECT_OPTIONS, 6, 201,
            illustration=illustration("practice/neurago-word-bank.webp", "Printed page 201 four-item word bank above four sentences with unanswered blanks."),
            activities=[activity("neurago-word-bank-completion", "open-response", CORRECT_OPTIONS,
                prompt_items=[
                    text("도와주다", learnerEnglish="to help", learnerTamil="உதவி செய்தல்"),
                    text("받다", learnerEnglish="to receive", learnerTamil="பெறுதல்"),
                    text("깔다", learnerEnglish="to lay", learnerTamil="விரித்தல்; அமைத்தல்"),
                    text("깨다", learnerEnglish="to break", learnerTamil="உடைத்தல்"),
                ],
                questions=[
                    question("neurago-word-bank-1", text(f"(1) 어제는 프엉 씨를 {BLANK} 늦게 퇴근했어요.", learnerEnglish=f"(1) Yesterday I left work late because I {BLANK} Phuong.", learnerTamil=f"(1) நேற்று ஃபுவோங்கிற்கு {BLANK} தாமதமாக வேலை முடித்துச் சென்றேன்.")),
                    question("neurago-word-bank-2", text(f"(2) 큰 석탄을 {BLANK} 왕민 씨가 부르는 걸 못 들었어요.", learnerEnglish=f"(2) I did not hear Wangmin calling because I {BLANK} the large coal.", learnerTamil=f"(2) பெரிய நிலக்கரியை {BLANK} வாங்மின் அழைத்தது எனக்குக் கேட்கவில்லை.")),
                    question("neurago-word-bank-3", text(f"(3) 오전에는 안전 교육을 {BLANK} 일을 못 했어요.", learnerEnglish=f"(3) In the morning I could not work because I {BLANK} safety training.", learnerTamil=f"(3) முற்பகலில் பாதுகாப்புப் பயிற்சி {BLANK} வேலை செய்ய முடியவில்லை.")),
                    question("neurago-word-bank-4", text(f"(4) 왕민 씨는 지금 레일을 {BLANK} 바쁜 것 같아요.", learnerEnglish=f"(4) Wangmin seems to be busy now because he {BLANK} the rails.", learnerTamil=f"(4) வாங்மின் இப்போது தண்டவாளம் {BLANK} மும்முரமாக இருப்பதாகத் தெரிகிறது.")),
                ],
                note="No example is completed in this exercise; the word bank and all four blanks remain unanswered.")]),
        block("neurago-dialogue-practice", "activity", EXAMPLE_DIALOGUES, 6, 201,
            illustration=illustration("practice/neurago-conversations.webp", "Printed page 201 one completed example and four short dialogues with blank answer lines, each followed by a cue in parentheses."),
            examples=[text("가: 왜 아직 점심을 못 먹었어요?\n나: 채탄 준비를 하느라고 점심을 못 먹었어요. (채탄 준비를 하다)", learnerEnglish="A: Why haven't you had lunch yet?\nB: I couldn't have lunch because I was preparing for coal mining. (prepare for coal mining)", learnerTamil="அ: ஏன் இன்னும் மதிய உணவு சாப்பிடவில்லை?\nஆ: நிலக்கரி வெட்டியெடுக்கத் தயார் செய்துகொண்டிருந்ததால் மதிய உணவு சாப்பிட முடியவில்லை. (நிலக்கரி வெட்டியெடுக்கத் தயார் செய்தல்)")],
            activities=[activity("neurago-dialogue-completion", "open-response", EXAMPLE_DIALOGUES,
                questions=[
                    question("neurago-dialogue-1", text(f"(1) 가: 왜 아직 퇴근을 못 했어요?\n나: {BLANK}. (푸캄 씨를 기다리다)", learnerEnglish=f"(1) A: Why haven't you left work yet?\nB: {BLANK}. (wait for Phukham)", learnerTamil=f"(1) அ: ஏன் இன்னும் வேலை முடித்துச் செல்லவில்லை?\nஆ: {BLANK}. (புகாமுக்காகக் காத்திருத்தல்)")),
                    question("neurago-dialogue-2", text(f"(2) 가: 왜 내가 부르는 소리를 못 들었어요?\n나: {BLANK}. (다른 생각을 하다)", learnerEnglish=f"(2) A: Why didn't you hear me calling?\nB: {BLANK}. (think about something else)", learnerTamil=f"(2) அ: நான் அழைத்த சத்தம் ஏன் உங்களுக்குக் கேட்கவில்லை?\nஆ: {BLANK}. (வேறு எதையோ யோசித்தல்)")),
                    question("neurago-dialogue-3", text(f"(3) 가: 왜 옷이 젖었어요?\n나: {BLANK}. (선탄장에서 세척 작업을 하다)", learnerEnglish=f"(3) A: Why are your clothes wet?\nB: {BLANK}. (do cleaning work at the coal washery)", learnerTamil=f"(3) அ: ஏன் உடை நனைந்திருக்கிறது?\nஆ: {BLANK}. (நிலக்கரி கழுவும் இடத்தில் கழுவும் வேலை செய்தல்)")),
                    question("neurago-dialogue-4", text(f"(4) 가: 왜 아직 작업을 시작 못 했어요?\n나: {BLANK}. (오늘 할 일을 점검하다)", learnerEnglish=f"(4) A: Why haven't you started the work yet?\nB: {BLANK}. (check today's tasks)", learnerTamil=f"(4) அ: ஏன் இன்னும் வேலையைத் தொடங்கவில்லை?\nஆ: {BLANK}. (இன்று செய்ய வேண்டிய வேலைகளைச் சரிபார்த்தல்)")),
                ],
                note="Only the printed example is complete; the other four answer lines remain blank.")]),
    ]))

pages.append(page(7, 202,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Installing explosives", learnerTamil="உரையாடல் 2 · வெடிமருந்தைப் பொருத்துதல்"),
    [
        block("explosives-installation-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 202,
            source_note="Printed audio track 270; no playable recording was supplied or found. The English prints ‘gottan’ for ‘gotten’ and translates 막장 as section; both are kept.",
            illustration=illustration("conversation/explosives-installation-dialogue.webp", "Printed page 202 conversation between Jihun and Wangmin about installing explosives, with a photo of a miner walking on rails through a timbered tunnel."),
            audio=unavailable_audio(270),
            dialogue=[
                turn("지훈", "Jihun", "왕민 씨, 이제 폭약을 설치해도 되겠지요?", "Wangmin, is it okay to install the explosives now?", "வாங்மின், இப்போது வெடிமருந்தைப் பொருத்தலாம் அல்லவா?"),
                turn("왕민", "Wangmin", "네, 석탄이 거의 다 나온 것 같아요. 오늘은 석탄 덩어리가 크네요. 버력도 많고요.", "Yes, it looks like we've gottan almost all of the coal out. The coal lumps are quite large today, and there are many impurities too.", "ஆம், நிலக்கரி கிட்டத்தட்ட முழுவதும் வெளியே வந்துவிட்டது போலிருக்கிறது. இன்று நிலக்கரிக் கட்டிகள் பெரியதாக இருக்கின்றன. கழிவுக் கற்களும் நிறைய இருக்கின்றன."),
                turn("지훈", "Jihun", "그렇죠? 그러면 이번에는 폭약 설치 간격을 좀 좁게 해야 될 것 같네요.", "Yeah, right? Then this time I think we need to shorten the space between each explosive when we install them.", "ஆமாம் அல்லவா? அப்படியானால் இந்த முறை வெடிமருந்து பொருத்தும் இடைவெளியைச் சற்றுக் குறைக்க வேண்டும் என்று நினைக்கிறேன்."),
                turn("왕민", "Wangmin", "과장님이 폭약을 설치하시죠? 과장님 모시고 올까요?", "Shouldn't the gwajangnim install the explosives? Should I bring him here?", "மேலாளர்தானே வெடிமருந்தைப் பொருத்துவார்? மேலாளரை அழைத்து வரட்டுமா?"),
                turn("지훈", "Jihun", "과장님은 지금 식사 중이세요. 다른 막장의 지주가 흔들려서 다시 설치하느라고 점심을 못 드셨대요. 식사 끝나면 이쪽으로 오실 거예요.", "The gwajangnim is currently having lunch. He said he couldn’t eat because he had to reinstall the supports in another section since it was shaking. He will come here once he finishes eating.", "மேலாளர் இப்போது சாப்பிட்டுக்கொண்டிருக்கிறார். வேறொரு தோண்டும் இடத்தில் தாங்கு தூண்கள் ஆடியதால், அவற்றை மீண்டும் பொருத்திக்கொண்டிருந்ததில் மதிய உணவு சாப்பிட முடியவில்லையாம். சாப்பிட்டு முடித்ததும் இங்கே வருவார்."),
                turn("왕민", "Wangmin", "그럼 기다리는 동안 버력을 좀 골라내고 있을게요.", "Then I’ll pick out some impurities while we wait.", "அப்படியானால் காத்திருக்கும் நேரத்தில் கழிவுக் கற்களைப் பொறுக்கிக்கொண்டிருக்கிறேன்."),
            ]),
        block("explosives-installation-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 202,
            illustration=illustration("practice/explosives-installation-answer-me.webp", "Printed page 202 two unanswered comprehension questions about the space between explosives and the manager's lunch."),
            activities=[activity("explosives-installation-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("explosives-installation-question-1", text("왜 오늘은 폭약 설치 간격을 좁게 해야 돼요?", "Why do they need to shorten the space between each explosive today?", learnerTamil="இன்று ஏன் வெடிமருந்து பொருத்தும் இடைவெளியைக் குறைக்க வேண்டும்?")),
                    question("explosives-installation-question-2", text("과장님은 왜 지금 점심을 드세요?", "Why is the gwajangnim having lunch now?", learnerTamil="மேலாளர் ஏன் இப்போது மதிய உணவு சாப்பிடுகிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("rail-repair-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 202,
            illustration=illustration("practice/rail-repair-speaking.webp", "Printed page 202 completed sample dialogue and two speaking cue sets about a coworker who is busy, beside a drawing of rails on wooden ties."),
            examples=[text("가: 왕민 씨는 어디 있어요? 같이 막장으로 이동하죠.\n나: 왕민 씨는 지금 레일을 손보느라고 바쁠 거예요.\n가: 그럼 레일을 다 손보고 같이 가자고 해 주세요.", learnerEnglish="A: Where is Wangmin? Let's move to the mining site together.\nB: Wangmin is probably busy fixing the rails now.\nA: Then please tell him that we should go together after he has fixed all the rails.", learnerTamil="அ: வாங்மின் எங்கே இருக்கிறார்? சேர்ந்து தோண்டும் இடத்திற்குச் செல்வோம்.\nஆ: வாங்மின் இப்போது தண்டவாளத்தைச் சரிசெய்வதில் மும்முரமாக இருப்பார்.\nஅ: அப்படியானால் தண்டவாளத்தை முழுவதும் சரிசெய்த பிறகு சேர்ந்து போகலாம் என்று அவரிடம் சொல்லுங்கள்.")],
            activities=[activity("rail-repair-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("막장으로 이동하다, 레일을 손보다, 레일을 다 손보고 같이 가다", learnerEnglish="move to the mining site, fix the rails, go together after fixing all the rails", learnerTamil="தோண்டும் இடத்திற்குச் செல்லுதல், தண்டவாளத்தைச் சரிசெய்தல், தண்டவாளத்தை முழுவதும் சரிசெய்த பிறகு சேர்ந்து செல்லுதல்"),
                    text("버력을 골라내다, 지주를 점검하다, 지주를 다 점검하고 같이 작업하다", learnerEnglish="pick out the impurities, inspect the supports, work together after inspecting all the supports", learnerTamil="கழிவுக் கற்களைப் பொறுக்கி அகற்றுதல், தாங்கு தூண்களை ஆய்வு செய்தல், தாங்கு தூண்கள் அனைத்தையும் ஆய்வு செய்த பிறகு சேர்ந்து வேலை செய்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-we-work-well-together", "useful-expression", text("손발이 잘 맞아요.", "We work well together.", learnerTamil="நாங்கள் ஒற்றுமையாக, நன்றாக இணைந்து வேலை செய்கிறோம்."), 7, 202,
            source_note="Printed audio track 271; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/we-work-well-together.webp", "Printed page 202 useful expression 손발이 잘 맞아요., meaning ‘We work well together.’, with a short exchange about Tuan's team."),
            audio=unavailable_audio(271),
            examples=[
                text("가: 투안 씨 팀은 항상 분위기가 좋은 것 같아요.", "I feel like Tuan’s team always has a good atmosphere.", learnerTamil="அ: துவானின் குழுவில் எப்போதும் நல்ல சூழல் இருப்பதாகத் தோன்றுகிறது."),
                text("나: 네, 팀원들끼리 손발이 잘 맞아요.", "Yes, the team members work well together.", learnerTamil="ஆ: ஆம், குழு உறுப்பினர்கள் ஒருவருக்கொருவர் நன்றாக இணைந்து வேலை செய்கிறார்கள்."),
            ]),
    ]))

pages.append(page(8, 203,
    text("문화와 정보 · 전선 접속 방법", "CULTURE & INFORMATION · Method of Connecting Electric Wires", learnerTamil="கலாச்சாரமும் தகவலும் · மின்கம்பிகளை இணைக்கும் முறை"),
    [
        block("connecting-electric-wires-culture", "culture", text("전선 접속 방법", "Method of Connecting Electric Wires", learnerTamil="மின்கம்பிகளை இணைக்கும் முறை"), 8, 203,
            source_note="The four labeled photos print ‘long-nosed pliers’, while the English paragraphs print ‘long-nose pliers’. The last two of the eight step photos are marked ○ and ✕. The steps are for reading practice only and are not a safety guide for electrical work.",
            illustration=illustration("culture/connecting-electric-wires.webp", "Printed page 203 article on connecting electric wires, with four labeled photos of materials and tools, and eight step photos ending with three neat joints marked with a circle and one loose joint marked with a cross."),
            paragraphs=[
                text("전선", "electrical wires", learnerTamil="மின்கம்பிகள்"),
                text("안전장갑", "safety gloves", learnerTamil="பாதுகாப்புக் கையுறை"),
                text("롱 노즈 플라이어", "long-nosed pliers", learnerTamil="நீள்முனை பிளையர்ஸ்"),
                text("자", "ruler", learnerTamil="அளவுகோல்"),
                text(
                    "전선을 접속할 때는 먼저 안전장갑, 롱 노즈 플라이어, 자를 준비합니다.",
                    "When connecting electrical wires, first prepare safety gloves, long-nose pliers, and a ruler.",
                    learnerTamil="மின்கம்பிகளை இணைக்கும்போது முதலில் பாதுகாப்புக் கையுறை, நீள்முனை பிளையர்ஸ், அளவுகோல் ஆகியவற்றைத் தயார் செய்ய வேண்டும்.",
                ),
                text(
                    "전선을 접속하기 전에 안전을 위하여 안전장갑을 착용하고 전원에서 전선을 분리합니다. 전선이 전원에 연결된 상태에서 작업을 하거나 젖은 손으로 작업을 하면 감전 사고가 발생할 수 있기 때문에 위험합니다.",
                    "Before connecting the electrical wires, put on safety gloves and disconnect the wires from the power source for safety. It can be dangerous to work with wires still connected to the power source or with wet hands, as this may cause electrical shock.",
                    learnerTamil="மின்கம்பிகளை இணைக்கும் முன், பாதுகாப்புக்காகப் பாதுகாப்புக் கையுறை அணிந்து, மின்கம்பியை மின்மூலத்திலிருந்து துண்டிக்க வேண்டும். மின்கம்பி மின்மூலத்துடன் இணைந்திருக்கும் நிலையிலோ ஈரமான கைகளுடனோ வேலை செய்தால் மின்சாரம் தாக்கும் விபத்து ஏற்படலாம் என்பதால் அது ஆபத்தானது.",
                ),
                text(
                    "그 다음 자를 이용하여 한쪽 전선의 끝부분에서 6cm 정도 되는 위치를 재고, 롱 노즈 플라이어를 사용하여 전선 피복을 벗깁니다. 그리고 다른 전선도 동일한 방법으로 피복을 벗깁니다.",
                    "Next, use a ruler to measure approximately 6 cm from the end of one wire and strip the insulation using the long-nose pliers. Repeat the same process for the other wire.",
                    learnerTamil="அடுத்து, அளவுகோலைப் பயன்படுத்தி ஒரு கம்பியின் முனையிலிருந்து சுமார் 6 செ.மீ. தூரத்தை அளந்து, நீள்முனை பிளையர்ஸால் கம்பியின் மேலுறையை உரிக்க வேண்டும். மற்றொரு கம்பியின் மேலுறையையும் அதே முறையில் உரிக்க வேண்டும்.",
                ),
                text(
                    "다음으로 롱 노즈 플라이어를 사용하여 피복을 벗겨낸 두 개의 구리선을 트위스트 방식으로 묶습니다. 두 구리선은 간격이 생기지 않도록 촘촘하게 묶어야 하고, 다 묶은 뒤에 구리선의 끝부분은 롱 노즈 플라이어를 사용하여 깔끔하게 고정시켜야 합니다.",
                    "Next, use long-nose pliers to twist the two stripped copper wires together. The wires should be twisted tightly to avoid any gaps, and once twisted, the ends of the copper wires should be neatly secured with the long-nose pliers.",
                    learnerTamil="அதன் பிறகு, நீள்முனை பிளையர்ஸைப் பயன்படுத்தி, மேலுறை உரிக்கப்பட்ட இரண்டு செப்புக் கம்பிகளையும் முறுக்கி இணைக்க வேண்டும். இரண்டு செப்புக் கம்பிகளுக்கும் இடையில் இடைவெளி ஏற்படாதவாறு நெருக்கமாக முறுக்க வேண்டும்; முறுக்கி முடித்த பிறகு, செப்புக் கம்பிகளின் முனைகளை நீள்முனை பிளையர்ஸால் நேர்த்தியாகப் பொருத்த வேண்டும்.",
                ),
            ]),
        block("mineral-resource-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 203,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 203 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["tunnel-facilities", "mining-and-ore-transport-operations", "reasons-for-negative-outcomes"],
            paragraphs=[
                text("갱도 시설에 대해 말할 수 있다.", "I can talk about tunnel facilities.", learnerTamil="சுரங்கப் பாதை வசதிகளைப் பற்றி என்னால் பேச முடியும்."),
                text("채광 및 광석 운반 작업에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about mining and ore transport operations.", learnerTamil="கனிமம் வெட்டியெடுக்கும் வேலையையும் கனிமத்தை எடுத்துச் செல்லும் வேலையையும் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("부정적인 결과의 이유나 원인을 설명할 수 있다.", "I can explain the reasons or causes for negative outcomes.", learnerTamil="எதிர்மறையான விளைவுகளுக்கான காரணங்களை என்னால் விளக்க முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following.", "பின்வருவதுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 그림과 관계있는 내용은 무엇입니까?", "What is related to the following picture?", "பின்வரும் படத்துடன் தொடர்புடையது எது?"),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("스크레이퍼", learnerEnglish="scraper", learnerTamil="ஸ்கிரேப்பர்")],
        options=[
            option("reading-question-1-option-1", english="① A long wooden handle with a heavy dark metal head.", tamil="① நீண்ட மரக் கைப்பிடியும் கனமான கருநிற உலோகத் தலையும் கொண்ட கருவி."),
            option("reading-question-1-option-2", english="② A hand tool with red handles and short black jaws.", tamil="② சிவப்புக் கைப்பிடிகளும் குட்டையான கருநிறத் தாடைகளும் கொண்ட கைக்கருவி."),
            option("reading-question-1-option-3", english="③ A dark gray metal bucket with teeth along the bottom edge and two arms that meet at the top.", tamil="③ கீழ் விளிம்பில் பற்களும், மேலே சேரும் இரண்டு கைகளும் கொண்ட கருஞ்சாம்பல் நிற உலோக வாளி."),
            option("reading-question-1-option-4", english="④ A clear straight strip with measuring marks.", tamil="④ அளவுக் குறிகள் உள்ள, ஒளி ஊடுருவும் நேரான பட்டை."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        stimulus=[text(learnerEnglish="Picture: an orange power tool with a long black steel rod at one end and a handle at the other.", learnerTamil="படம்: ஒரு முனையில் நீண்ட கருநிற எஃகுத் தண்டும் மறு முனையில் கைப்பிடியும் கொண்ட ஆரஞ்சு நிற இயந்திரக் கருவி.")],
        options=[
            option("reading-question-2-option-1", "① 착암기 - 바위를 뚫어요.", "① rock drill - It drills through rock.", "① பாறை துளையிடும் இயந்திரம் - பாறையைத் துளையிடும்."),
            option("reading-question-2-option-2", "② 착암기 - 광석을 운반해요.", "② rock drill - It carries ore.", "② பாறை துளையிடும் இயந்திரம் - கனிமக் கல்லை எடுத்துச் செல்லும்."),
            option("reading-question-2-option-3", "③ 컨베이어 - 바위를 뚫어요.", "③ conveyor belt - It drills through rock.", "③ கன்வேயர் - பாறையைத் துளையிடும்."),
            option("reading-question-2-option-4", "④ 컨베이어 - 광석을 운반해요.", "④ conveyor belt - It carries ore.", "④ கன்வேயர் - கனிமக் கல்லை எடுத்துச் செல்லும்."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"발파 작업 후에는 먼저 석탄으로 사용할 수 없는 {BLANK}을 골라내야 합니다.", learnerEnglish=f"After blasting work, you must first pick out {BLANK} that cannot be used as coal.", learnerTamil=f"வெடி வைத்துத் தகர்க்கும் வேலைக்குப் பிறகு, நிலக்கரியாகப் பயன்படுத்த முடியாத {BLANK} ஐ முதலில் பொறுக்கி அகற்ற வேண்டும்.")],
        options=[
            option("reading-question-3-option-1", "① 버력", "① waste rock, impurities", "① கழிவுக் கற்கள்"),
            option("reading-question-3-option-2", "② 폭약", "② explosives", "② வெடிமருந்து"),
            option("reading-question-3-option-3", "③ 전선", "③ electrical wires", "③ மின்கம்பி"),
            option("reading-question-3-option-4", "④ 레일", "④ rails", "④ தண்டவாளம்"),
        ]),
    question("reading-question-4", READING_HEADINGS[2],
        stimulus=[text(f"컨베이어에 퍼 올릴 수 없을 정도로 큰 석탄은 함마를 이용해서 {BLANK} 됩니다.", learnerEnglish=f"Coal that is too large to scoop up onto the conveyor belt can be dealt with by {BLANK} it with a sledgehammer.", learnerTamil=f"கன்வேயரில் அள்ளிப் போட முடியாத அளவுக்குப் பெரிய நிலக்கரியைச் சம்மட்டியால் {BLANK} போதும்.")],
        options=[
            option("reading-question-4-option-1", "① 붙이면", "① if you attach it", "① ஒட்டினால்"),
            option("reading-question-4-option-2", "② 부수면", "② if you break it up", "② உடைத்தால்"),
            option("reading-question-4-option-3", "③ 고르면", "③ if you choose it", "③ தேர்ந்தெடுத்தால்"),
            option("reading-question-4-option-4", "④ 박으면", "④ if you drive it in", "④ அடித்து இறக்கினால்"),
        ]),
    question("reading-question-5", READING_HEADINGS[3],
        stimulus=[text("롱 노즈 플라이어를 사용하여 피복을 벗겨낸 두 개의 구리선을 트위스트 방식으로 묶습니다. 두 구리선은 간격이 생기지 않도록 촘촘하게 묶어야 하고, 다 묶은 뒤에 구리선의 끝부분은 롱 노즈 플라이어를 사용하여 깔끔하게 고정시켜야 합니다.",
            learnerEnglish="Use long-nose pliers to twist the two stripped copper wires together. The two copper wires should be twisted tightly so that there is no gap, and after twisting, the ends of the copper wires should be neatly secured with the long-nose pliers.",
            learnerTamil="நீள்முனை பிளையர்ஸைப் பயன்படுத்தி, மேலுறை உரிக்கப்பட்ட இரண்டு செப்புக் கம்பிகளையும் முறுக்கி இணைக்க வேண்டும். இரண்டு செப்புக் கம்பிகளுக்கும் இடையில் இடைவெளி ஏற்படாதவாறு நெருக்கமாக முறுக்க வேண்டும்; முறுக்கி முடித்த பிறகு, செப்புக் கம்பிகளின் முனைகளை நீள்முனை பிளையர்ஸால் நேர்த்தியாகப் பொருத்த வேண்டும்.")],
        options=[
            option("reading-question-5-option-1", "① 전선 접속 방법", "① how to connect electric wires", "① மின்கம்பிகளை இணைக்கும் முறை"),
            option("reading-question-5-option-2", "② 전선 절단 방법", "② how to cut electric wires", "② மின்கம்பிகளை வெட்டும் முறை"),
            option("reading-question-5-option-3", "③ 전선 교체 방법", "③ how to replace electric wires", "③ மின்கம்பிகளை மாற்றும் முறை"),
            option("reading-question-5-option-4", "④ 전선 운반 방법", "④ how to carry electric wires", "④ மின்கம்பிகளை எடுத்துச் செல்லும் முறை"),
        ]),
]
pages.append(page(9, 204,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 204,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 204 EPS-TOPIK reading section with five questions about mining tools, coal work, and electric wires, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Questions 3 and 4 share one printed instruction. The picture choices in question 1 and the picture in question 2 are described for accessibility; no option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றில் கேட்ட தகவலுடன் பொருந்துவது எது?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① Four people in yellow helmets sitting in two small yellow cars pulled along a rail.", tamil="① தண்டவாளத்தில் இழுத்துச் செல்லப்படும் இரண்டு சிறிய மஞ்சள் நிறப் பெட்டிகளில் மஞ்சள் தலைக்கவசம் அணிந்த நான்கு பேர் அமர்ந்திருக்கிறார்கள்."),
            option("listening-question-1-option-2", english="② One person in a yellow helmet standing on a blue platform inside an upright shaft.", tamil="② செங்குத்தான குழியின் உள்ளே நீல நிற மேடையில் மஞ்சள் தலைக்கவசம் அணிந்த ஒருவர் நிற்கிறார்."),
            option("listening-question-1-option-3", english="③ A kneeling person holding the handle of a red box joined by a wire to a rock.", tamil="③ பாறையுடன் கம்பியால் இணைக்கப்பட்ட சிவப்புப் பெட்டியின் கைப்பிடியைப் பிடித்தபடி ஒருவர் மண்டியிட்டிருக்கிறார்."),
            option("listening-question-1-option-4", english="④ A person breaking up a large dark lump with a red power tool.", tamil="④ சிவப்பு நிற இயந்திரக் கருவியால் ஒருவர் பெரிய கருநிறக் கட்டியை உடைக்கிறார்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 사람들을 부를 거예요.", "① I will call people.", "① ஆட்களை அழைப்பேன்."),
            option("listening-question-2-option-2", "② 아무 소리도 안 들려요.", "② I can't hear any sound.", "② எந்தச் சத்தமும் கேட்கவில்லை."),
            option("listening-question-2-option-3", "③ 이쪽으로 가까이 오세요.", "③ Please come closer this way.", "③ இந்தப் பக்கம் அருகில் வாருங்கள்."),
            option("listening-question-2-option-4", "④ 좀 더 이따가 할 거예요.", "④ We will do it a little later.", "④ இன்னும் சற்று நேரம் கழித்துச் செய்வோம்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 한번 알아볼게요.", "① I will look into it.", "① நான் விசாரித்துப் பார்க்கிறேன்."),
            option("listening-question-3-option-2", "② 이제 시작할 거예요.", "② We will start now.", "② இப்போது தொடங்குவோம்."),
            option("listening-question-3-option-3", "③ 이 정도는 괜찮지요?", "③ This much is okay, right?", "③ இந்த அளவு பரவாயில்லை அல்லவா?"),
            option("listening-question-3-option-4", "④ 석탄을 실어야 되지요?", "④ We have to load the coal, right?", "④ நிலக்கரியை ஏற்ற வேண்டும் அல்லவா?"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 작업 순서", "① work order (sequence)", "① வேலை வரிசை"),
            option("listening-question-4-option-2", "② 작업 장소", "② work place", "② வேலை இடம்"),
            option("listening-question-4-option-3", "③ 작업 시간", "③ working hours", "③ வேலை நேரம்"),
            option("listening-question-4-option-4", "④ 작업 복장", "④ work clothes", "④ வேலை உடை"),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 반장님은 발파 계획에 대해 모르고 있습니다.", "① The foreman does not know about the blasting plan.", "① வெடி வைத்துத் தகர்க்கும் திட்டத்தைப் பற்றி மேற்பார்வையாளருக்குத் தெரியாது."),
            option("listening-question-5-option-2", "② 왕민 씨는 지금 기계 사용법을 배우고 있습니다.", "② Wangmin is now learning how to use a machine.", "② வாங்மின் இப்போது இயந்திரத்தைப் பயன்படுத்தும் முறையைக் கற்றுக்கொண்டிருக்கிறார்."),
            option("listening-question-5-option-3", "③ 반장님은 왕민 씨와 발파 작업을 하고 있습니다.", "③ The foreman is doing blasting work with Wangmin.", "③ மேற்பார்வையாளர் வாங்மினுடன் வெடி வைத்துத் தகர்க்கும் வேலையைச் செய்துகொண்டிருக்கிறார்."),
            option("listening-question-5-option-4", "④ 왕민 씨는 작업을 멈추고 작업장에서 나가야 합니다.", "④ Wangmin has to stop working and leave the workplace.", "④ வாங்மின் வேலையை நிறுத்திவிட்டுப் பணியிடத்திலிருந்து வெளியேற வேண்டும்."),
        ]),
]

listening_script = [
    text("1. 남: 작업장까지 어떻게 가요?\n여: 인차를 타고 갈 거예요.", learnerEnglish="1. Man: How do we get to the workplace?\nWoman: We will ride the mantrip.", learnerTamil="1. ஆண்: பணியிடத்திற்கு எப்படிச் செல்வது?\nபெண்: ஆட்களை ஏற்றும் சுரங்க வண்டியில் செல்வோம்."),
    text("2. 남: 지금 발파할 거예요?", learnerEnglish="2. Man: Are you going to blast now?", learnerTamil="2. ஆண்: இப்போது வெடி வைத்துத் தகர்க்கப் போகிறீர்களா?"),
    text("3. 남: 석탄을 너무 많이 실으면 안 돼요.", learnerEnglish="3. Man: You must not load too much coal.", learnerTamil="3. ஆண்: நிலக்கரியை அளவுக்கு அதிகமாக ஏற்றக் கூடாது."),
    text("4. 여: 반장님, 레일을 깔기 시작할까요?\n남: 지주부터 세우고 레일을 깔아야 해요.", learnerEnglish="4. Woman: Foreman, shall we start laying the rails?\nMan: We have to set up the supports first and then lay the rails.", learnerTamil="4. பெண்: மேற்பார்வையாளரே, தண்டவாளம் அமைக்கத் தொடங்கலாமா?\nஆண்: முதலில் தாங்கு தூண்களை நிறுத்திவிட்டு, பிறகு தண்டவாளம் அமைக்க வேண்டும்."),
    text("5. 여: 왕민 씨, 발파한다는 소리 못 들었어요?\n남: 죄송합니다, 반장님. 기계 소리 때문에 못 들었어요.\n여: 5분 후에 발파할 거니까 하던 일 멈추고 얼른 나가세요.", learnerEnglish="5. Woman: Wangmin, didn't you hear that we are going to blast?\nMan: I'm sorry, Foreman. I couldn't hear it because of the machine noise.\nWoman: We are going to blast in five minutes, so stop what you were doing and leave quickly.", learnerTamil="5. பெண்: வாங்மின், வெடி வைத்துத் தகர்க்கப் போகிறோம் என்று சொன்னது உங்களுக்குக் கேட்கவில்லையா?\nஆண்: மன்னிக்கவும், மேற்பார்வையாளரே. இயந்திரத்தின் சத்தத்தால் கேட்கவில்லை.\nபெண்: 5 நிமிடங்களில் வெடி வைத்துத் தகர்க்கப் போகிறோம்; அதனால் செய்துகொண்டிருந்த வேலையை நிறுத்திவிட்டு உடனே வெளியே செல்லுங்கள்."),
]
pages.append(page(10, 205,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 205,
            source_note="Printed audio track 272; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 205 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(272),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Questions 2 and 3 share one printed instruction. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 205,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 205 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 49,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 196–205. The sidecar preserves the opener and objectives, all 31 vocabulary entries from pages 197 and 200, the unanswered matching, blank-filling, and picture-dialogue exercises, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the wire-connection article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 268–272 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-49.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-49-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-49.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-49-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
