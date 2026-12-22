"""Regenerate Chapter 36 learner data and its verified source-book sidecar.

The supplied 36.pdf page scans and reviewed WebP crops live in
public/images/chapter-36/. This script writes the structured chapter data and
the full source-book sidecar under src/data/chapters/.
"""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-36"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"


def text(korean=None, sourceEnglish=None, learnerEnglish=None, learnerTamil=None):
    """Keep printed English and supplementary learner support distinct."""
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
            "src": "/images/chapter-36/" + rel,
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


def page(pdf, printed, title, blocks, verification_note=None):
    result = {
        "pdfPage": pdf,
        "printedPage": printed,
        "title": title,
        "image": f"/images/chapter-36/source-pages/page-{printed}.webp",
        "verification": "verified",
        "blocks": blocks,
    }
    if verification_note:
        result["verificationNote"] = verification_note
    return result


def activity(activity_id, kind, instructions, prompt_items=None, questions=None, note=None, illustration_obj=None):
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
    if illustration_obj:
        result["illustration"] = illustration_obj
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


# Printed Korean headwords and English glosses below were transcribed from
# pp.67 and 70. Tamil meanings, romanization, and example sentences are
# supplementary learner support, not textbook text.
vocabulary_source = [
    # Page 67: the twelve illustrated packaging and loading terms.
    ("싸다/포장하다", "ssada / pojanghada", "싸다: சுற்றிப் பொதிதல்; 포장하다: பொதியிடுதல்.", "to package", "Packaging and Loading Work", 67,
     "깨지기 쉬운 제품을 완충재로 싸요.", "Kkaejigi swiun jepumeul wanchungjaero ssayo.", "உடைந்துவிட எளிதான பொருட்களைத் திணிப்புப் பொருளால் பொதிகிறோம்.", "We wrap fragile products in cushioning material.", "easy"),
    ("담다/넣다", "damda / neohda", "உள்ளே இடுதல்; நிரப்பி வைத்தல்.", "to put in", "Packaging and Loading Work", 67,
     "작업자가 작은 부품을 상자에 넣어요.", "Jageopjaga jageun bupumeul sangjae neoeoyo.", "வேலைக்காரர் சிறிய பாகங்களைப் பெட்டிக்குள் வைக்கிறார்.", "The worker puts small parts in a box.", "easy"),
    ("분류하다", "bunryuhada", "வகைப்படுத்துதல்.", "to sort", "Packaging and Loading Work", 67,
     "완성된 상품을 크기별로 분류해요.", "Wanseongdoen sangpumeul keugibyeollo bunryuhaeyo.", "முடிக்கப்பட்ட பொருட்களை அளவின்படி வகைப்படுத்துகிறோம்.", "We sort the finished goods by size.", "medium"),
    ("묶다", "mukda", "கட்டுதல்; பிணைத்தல்.", "to tie", "Packaging and Loading Work", 67,
     "상자를 끈으로 단단히 묶어요.", "Sangjareul kkeuneuro dandanhi mukkeoyo.", "பெட்டியை கயிறால் உறுதியாகக் கட்டுகிறோம்.", "We tie the box securely with a cord.", "easy"),
    ("밀봉하다", "milbonghada", "காற்றுப் புகாதபடி மூடுதல்.", "to seal", "Packaging and Loading Work", 67,
     "상자를 테이프로 밀봉해요.", "Sangjareul teipeuro milbonghaeyo.", "பெட்டியை ஒட்டுநாடாவால் காற்றுப் புகாதபடி மூடுகிறோம்.", "We seal the box with tape.", "medium"),
    ("라벨을 붙이다", "rabeleul buchida", "லேபிள் ஒட்டுதல்.", "to attach a label", "Packaging and Loading Work", 67,
     "포장한 상자마다 라벨을 붙여요.", "Pojanghan sangjamada rabeleul buchyeoyo.", "பொதியப்பட்ட ஒவ்வொரு பெட்டியிலும் லேபிள் ஒட்டுகிறோம்.", "We attach a label to each packaged box.", "easy"),
    ("나르다", "nareuda", "சுமந்து கொண்டு செல்லுதல்.", "to carry", "Packaging and Loading Work", 67,
     "완성된 상자를 작업장 밖으로 날라요.", "Wanseongdoen sangjareul jageopjang bakke nallayo.", "முடிக்கப்பட்ட பெட்டியை வேலைப்பகுதியிலிருந்து வெளியே எடுத்துச் செல்கிறோம்.", "We carry the finished box out of the work area.", "easy"),
    ("쌓다", "ssahda", "அடுக்குதல்; குவித்தல்.", "to stack", "Packaging and Loading Work", 67,
     "무거운 상자를 아래에 쌓아요.", "Mugeoun sangjareul arae-e ssahayo.", "கனமான பெட்டிகளை கீழே அடுக்குகிறோம்.", "We stack the heavy boxes at the bottom.", "easy"),
    ("포장 기준서", "pojang gijunseo", "பொதியிடல் வழிமுறைகள்.", "packaging instructions", "Packaging and Loading Work", 67,
     "작업자는 포장 기준서를 확인해요.", "Jageopjaneun pojang gijunseoreul hwaginhaeyo.", "பணியாளர் பொதியிடல் வழிமுறைகளைச் சரிபார்க்கிறார்.", "The worker checks the packaging instructions.", "medium"),
    ("완충재", "wanchungjae", "அதிர்ச்சி பாதிப்பைத் தணிக்கும் பொருள்.", "cushioning material", "Packaging and Loading Work", 67,
     "유리 제품을 완충재로 보호해요.", "Yuri jepumeul wanchungjaero bohohaeyo.", "கண்ணாடிப் பொருட்களைத் திணிப்புப் பொருளால் பாதுகாக்கிறோம்.", "We protect glass products with cushioning material.", "medium"),
    ("방청지", "bangcheongji", "துருப்பிடிக்காமல் தடுக்கும் காகிதம்.", "rust-proof paper", "Packaging and Loading Work", 67,
     "금속 부품을 방청지로 감싸요.", "Geumsok bupumeul bangcheongjiro gamssayo.", "உலோகப் பாகங்களை துரு தடுப்புக் காகிதத்தால் சுற்றுகிறோம்.", "We wrap the metal parts in rust-proof paper.", "medium"),
    ("파렛트(팔렛)", "paretteu (palret)", "சரக்கு அடுக்கும் தளம்; பாலெட்.", "pallet", "Packaging and Loading Work", 67,
     "상자를 파렛트 위에 올려요.", "Sangjareul paretteu wie ollyeoyo.", "பெட்டியைப் பாலெட் தளத்தின் மேல் வைக்கிறோம்.", "We put the box on the pallet.", "medium"),
    # Page 67: related terms printed in the blue strip.
    ("깨지다", "kkaejida", "உடைதல்.", "to break", "Packaging and Loading Related Words", 67,
     "상자는 바닥에 떨어지면 깨져요.", "Sangjaneun badage tteoreojimyeon kkaejyeoyo.", "பெட்டி தரையில் விழுந்தால் உடைந்து விடும்.", "The box will break if it falls on the floor.", "easy"),
    ("녹슬다", "nokseulda", "துருப்பிடித்தல்.", "to rust", "Packaging and Loading Related Words", 67,
     "금속 제품은 습기 때문에 녹슬어요.", "Geumsok jepumeun seupgi ttaemune nokseureoyo.", "உலோகப் பொருள் ஈரத்தால் துருப்பிடிக்கிறது.", "Metal products rust because of moisture.", "easy"),
    ("업체", "eopche", "நிறுவனம்; வணிக நிறுவனம்.", "company", "Packaging and Loading Related Words", 67,
     "이 업체에 제품을 납품해요.", "I eopchee jepumeul nappumhaeyo.", "இந்த நிறுவனத்திற்கு பொருட்களை வழங்குகிறோம்.", "We deliver products to this company.", "easy"),
    ("지시하다", "jisihada", "அறிவுறுத்துதல்; உத்தரவிடுதல்.", "to instruct", "Packaging and Loading Related Words", 67,
     "관리자가 작업 순서를 지시해요.", "Gwanlijaga jageop sunseoreul jisihaeyo.", "மேலாளர் வேலை வரிசையை அறிவுறுத்துகிறார்.", "The manager instructs us about the work order.", "medium"),
    ("갖다 놓다", "gatda nota", "எடுத்துச் சென்று வைத்தல்.", "to bring and put", "Packaging and Loading Related Words", 67,
     "새로 받은 자재를 창고에 갖다 놓아요.", "Saero badeun jajaereul changgo-e gatda noayo.", "புதிதாகப் பெற்ற பொருட்களை கிடங்கில் எடுத்துச் சென்று வைக்கிறோம்.", "We bring the newly received materials and put them in the warehouse.", "medium"),
    ("꼼꼼하다", "kkomkkomhada", "கவனமாகவும் நுணுக்கமாகவும் இருத்தல்.", "to be meticulous", "Packaging and Loading Related Words", 67,
     "포장할 때 모서리까지 꼼꼼하게 확인해요.", "Pojanghal ttae moseorikkaji kkomkkomhage hwaginhaeyo.", "பொதியிடும்போது மூலைகளையும் கவனமாகச் சரிபார்க்கிறோம்.", "We carefully check even the corners when packaging.", "medium"),
    ("운송하다", "unsonghada", "போக்குவரத்து மூலம் அனுப்புதல்.", "to ship/transport", "Packaging and Loading Related Words", 67,
     "완성한 제품을 안전하게 운송해요.", "Wanseonghan jepumeul anjeonhage unsonghaeyo.", "முடிக்கப்பட்ட பொருட்களைப் பாதுகாப்பாக அனுப்புகிறோம்.", "We transport the finished products safely.", "medium"),
    ("손상되다", "sonsangdoeda", "சேதமடைதல்.", "to get damaged", "Packaging and Loading Related Words", 67,
     "상자가 운송 중에 손상됐어요.", "Sangjaga unsong junge sonsangdwaesseoyo.", "அனுப்பும் போது பெட்டி சேதமடைந்தது.", "The box was damaged during transport.", "medium"),
    ("신경을 쓰다", "singyeongeul sseuda", "கவனம் செலுத்துதல்; அக்கறை காட்டுதல்.", "to pay attention", "Packaging and Loading Related Words", 67,
     "깨지기 쉬운 물건은 포장할 때 신경을 써요.", "Kkaejigi swiun mulgeoneun pojanghal ttae singyeongeul sseoyo.", "உடைந்துவிட எளிதான பொருட்களைப் பொதியிடும்போது கவனம் செலுத்துகிறோம்.", "We pay attention when packaging fragile goods.", "medium"),
    ("크기", "keugi", "அளவு; பருமன்.", "size", "Packaging and Loading Related Words", 67,
     "제품의 크기에 맞는 상자를 골라요.", "Jepumui keugie manneun sangjareul gollayo.", "பொருளின் அளவுக்குப் பொருந்தும் பெட்டியைத் தேர்ந்தெடுக்கிறோம்.", "We choose a box that fits the product size.", "easy"),
    ("-별", "-byeol", "வகை வாரியாக; ஒவ்வொரு வகையின்படி.", "by (a category)", "Packaging and Loading Related Words", 67,
     "제품을 크기별로 분류해요.", "Jepumeul keugibyeollo bunryuhaeyo.", "பொருட்களை அளவு வாரியாக வகைப்படுத்துகிறோம்.", "We sort the products by size.", "medium"),
    # Page 70: the twelve illustrated shipment-management terms.
    ("입고하다", "ipgohada", "பொருட்களை கிடங்கில் பெறுதல்.", "to receive (goods)", "Shipment Management", 70,
     "입고한 물건의 수량을 확인해요.", "Ipgohan mulgeonui suryangeul hwaginhaeyo.", "கிடங்கில் பெறப்பட்ட பொருட்களின் எண்ணிக்கையைச் சரிபார்க்கிறோம்.", "We check the quantity of the received goods.", "medium"),
    ("출고하다", "chulgohada", "பொருட்களை கிடங்கிலிருந்து வெளியேற்றுதல்.", "to take out (goods)", "Shipment Management", 70,
     "주문한 자재를 창고에서 출고해요.", "Jumunhan jajereul changgoeseo chulgohamnida.", "ஆர்டர் செய்த பொருட்களை கிடங்கிலிருந்து வெளியே எடுக்கிறோம்.", "We take the ordered materials out of the warehouse.", "medium"),
    ("검수하다", "geomsuhada", "பரிசோதித்தல்; சரிபார்த்தல்.", "to inspect", "Shipment Management", 70,
     "출하 전에 제품을 다시 검수해요.", "Chulha jeone jepumeul dasi geomsuhaeyo.", "சரக்கு அனுப்புவதற்கு முன் பொருட்களை மீண்டும் பரிசோதிக்கிறோம்.", "We inspect the products again before shipping.", "medium"),
    ("운반하다", "unbanhada", "எடுத்துச் செல்லுதல்; கொண்டு செல்லுதல்.", "to transport", "Shipment Management", 70,
     "지게차로 무거운 상자를 운반해요.", "Jigecharo mugeoun sangjareul unbanhaeyo.", "ஃபோர்க்லிஃப்ட் மூலம் கனமான பெட்டிகளை எடுத்துச் செல்கிறோம்.", "We transport heavy boxes with a forklift.", "medium"),
    ("싣다/적재하다", "sitda / jeokjaehada", "ஏற்றுதல்; சரக்கை ஏற்றிவைத்தல்.", "to load", "Shipment Management", 70,
     "상자를 트럭에 싣고 출발해요.", "Sangjareul teureoge sitgo chulbalhaeyo.", "பெட்டிகளை லாரியில் ஏற்றி புறப்படுகிறோம்.", "We load the boxes onto the truck and set off.", "medium"),
    ("내리다", "naerida", "இறக்குதல்; கீழே இறக்குதல்.", "to unload", "Shipment Management", 70,
     "차에서 제품을 내려요.", "Chaeseo jepumeul naeryeoyo.", "வாகனத்திலிருந்து பொருட்களை இறக்குகிறோம்.", "We unload the products from the vehicle.", "easy"),
    ("출하하다", "chulhahada", "சரக்குகளை அனுப்புதல்.", "to ship", "Shipment Management", 70,
     "오늘 상품을 창고에서 출하해요.", "Oneul sangpumeul changgoeseo chulha haeyo.", "இன்று பொருட்களை கிடங்கிலிருந்து அனுப்புகிறோம்.", "We ship the goods from the warehouse today.", "medium"),
    ("납품하다", "nappumhada", "பொருட்களை விநியோகித்தல்; வழங்குதல்.", "to deliver", "Shipment Management", 70,
     "주문한 제품을 거래처에 납품해요.", "Jumunhan jepumeul georaecheoe nappumhaeyo.", "ஆர்டர் செய்த பொருட்களை வாடிக்கையாளர் நிறுவனத்திற்கு வழங்குகிறோம்.", "We deliver the ordered products to the client company.", "medium"),
    ("지게차", "jigecha", "ஃபோர்க்லிஃப்ட்; சரக்கு தூக்கும் வண்டி.", "forklift", "Shipment Management", 70,
     "작업자가 지게차로 상자를 옮겨요.", "Jageopjaga jigecharo sangjareul umgyeoyo.", "தொழிலாளர் ஃபோர்க்லிஃப்ட் மூலம் பெட்டியை நகர்த்துகிறார்.", "The worker moves the box with a forklift.", "easy"),
    ("핸드 파렛트(핸드 팔렛)", "haendeu paretteu (haendeu palret)", "கைத் தட்டு வண்டி; கைப் பாலெட்.", "hand pallet", "Shipment Management", 70,
     "핸드 파렛트로 무거운 상자를 옮겨요.", "Haendeu paretteuro mugeoun sangjareul umgyeoyo.", "கைத் தட்டு வண்டியால் கனமான பெட்டியை நகர்த்துகிறோம்.", "We move the heavy box with a hand pallet.", "medium"),
    ("핸드 카트", "haendeu kateu", "கை வண்டி; கைத் தள்ளுவண்டி.", "hand trolley", "Shipment Management", 70,
     "작은 상자는 핸드 카트로 나르세요.", "Jageun sangjaneun haendeu kateuro nareuseyo.", "சிறிய பெட்டிகளை கை வண்டியால் எடுத்துச் செல்லுங்கள்.", "Carry the small boxes with a hand trolley.", "medium"),
    ("대차", "daecha", "சரக்கு தள்ளுவண்டி.", "dolly", "Shipment Management", 70,
     "대차에 제품을 올려서 옮겨요.", "Daechaa jepumeul ollyeoseo umgyeoyo.", "சரக்கு தள்ளுவண்டியில் பொருட்களை வைத்து நகர்த்துகிறோம்.", "We put the products on a dolly and move them.", "medium"),
    # Page 70: related terms printed in the blue strip.
    ("출하량", "chulharyang", "அனுப்பப்படும் சரக்குகளின் அளவு.", "shipment volume", "Shipment Management Related Words", 70,
     "오늘은 출하량이 많아요.", "Oneureun chulharyangi manayo.", "இன்று அனுப்பப்படும் சரக்குகளின் அளவு அதிகம்.", "The shipment volume is high today.", "medium"),
    ("수량", "suryang", "எண்ணிக்கை; அளவு.", "quantity", "Shipment Management Related Words", 70,
     "상품의 수량을 빠짐없이 확인해요.", "Sangpumui suryangeul ppajimeopsi hwaginhaeyo.", "பொருட்களின் எண்ணிக்கையை விடுபடாமல் சரிபார்க்கிறோம்.", "We check the quantity of the goods without exception.", "easy"),
    ("빠짐없이", "ppajimeopsi", "விடுபடாமல்; அனைத்தையும்.", "without exception, perfectly", "Shipment Management Related Words", 70,
     "제품 목록을 빠짐없이 확인해요.", "Jepum mongnogeul ppajimeopsi hwaginhaeyo.", "பொருட்களின் பட்டியலை விடுபடாமல் சரிபார்க்கிறோம்.", "We check the product list without leaving anything out.", "medium"),
    ("수고하다", "sugohada", "சிரமப்பட்டு உழைத்தல்; பாடுபடுதல்.", "to put in effort", "Shipment Management Related Words", 70,
     "오늘도 수고하셨어요.", "Oneuldo sugohasyeosseoyo.", "இன்றும் கடினமாக உழைத்தீர்கள்.", "Thank you for your hard work today too.", "medium"),
    ("맞추다", "matchuda", "பொருத்துதல்; சரியாகச் சரிசெய்தல்.", "to adjust", "Shipment Management Related Words", 70,
     "주문 수량을 맞춰 상자에 담아요.", "Jumun suryangeul matchwo sangjae damayo.", "ஆர்டர் எண்ணிக்கைக்கேற்ப பெட்டிகளில் வைக்கிறோம்.", "We put the goods in boxes to match the ordered quantity.", "medium"),
    ("떨어지다", "tteoreojida", "விழுதல்; கீழே விழுதல்.", "to fall", "Shipment Management Related Words", 70,
     "상자가 바닥으로 떨어지지 않게 조심해요.", "Sangjaga badageuro tteoreojiji anke josimhaeyo.", "பெட்டிகள் தரையில் விழாதபடி கவனமாக இருக்கிறோம்.", "We take care not to let the boxes fall to the floor.", "easy"),
    ("밧줄", "batjul", "கயிறு.", "rope", "Shipment Management Related Words", 70,
     "상자를 밧줄로 단단히 묶어요.", "Sangjareul batjullo dandanhi mukkeoyo.", "பெட்டிகளை கயிறால் உறுதியாகக் கட்டுகிறோம்.", "We tie the boxes securely with rope.", "easy"),
    ("중량", "jungnyang", "எடை; பாரம்.", "weight", "Shipment Management Related Words", 70,
     "화물의 중량을 확인해요.", "Hwamurui jungnyangeul hwaginhaeyo.", "சரக்கின் எடையைச் சரிபார்க்கிறோம்.", "We check the weight of the cargo.", "medium"),
    ("주의하다", "juuihada", "கவனமாக இருத்தல்; எச்சரிக்கையாக இருத்தல்.", "to take caution", "Shipment Management Related Words", 70,
     "운반할 때 주변을 주의해서 살펴요.", "Unbanhal ttae jubyeoneul juuihaeseo salpyeoyo.", "எடுத்துச் செல்லும்போது சுற்றுப்புறத்தை கவனமாகப் பார்த்துக் கொள்கிறோம்.", "We watch our surroundings carefully while transporting goods.", "medium"),
]

category_tags = {
    "Packaging and Loading Work": "packaging-and-loading",
    "Packaging and Loading Related Words": "packaging-and-loading-related-words",
    "Shipment Management": "shipment-management",
    "Shipment Management Related Words": "shipment-management-related-words",
}

vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    item_id = f"ch36-v{index:03d}"
    vocabulary.append({
        "id": item_id,
        "chapter": 36,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-36/vocabulary/items/{item_id}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-36", category_tags[category]],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 36,
    "slug": "chapter-36",
    "title": "출하 관리",
    "englishTitle": "Shipment Management",
    "description": "Understand the packaging process and discuss shipment progress using -(으)ㄴ and -겠-.",
    "heroImage": "/images/chapter-36/hero-shipment-management.webp",
    "categoryDescriptions": {
        "Packaging and Loading Work": "Twelve illustrated terms printed on page 67 for packaging and loading work.",
        "Packaging and Loading Related Words": "Eleven related terms printed in the page 67 blue strip.",
        "Shipment Management": "Twelve illustrated terms printed on page 70 for goods receipt, dispatch, and delivery.",
        "Shipment Management Related Words": "Nine related terms printed in the page 70 blue strip.",
    },
    "practicePattern": {
        "korean": "그럼, 출하 시간에 맞춰 차에 실어 놓겠습니다.",
        "romanization": "Geureom, chulha sigane matchwo cha-e sireo nohgesseumnida.",
        "tamilMeaning": "அப்படியானால், சரக்கு அனுப்பும் நேரத்திற்கேற்ப வாகனத்தில் ஏற்றி வைப்பேன்.",
        "englishMeaning": "Then, I will load the goods onto the vehicle in time for shipment.",
        "note": "Printed chapter-opening speech bubble from page 66; romanization and Tamil are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "past-verb-noun-modifier-eun",
            "koreanPattern": "-(으)ㄴ",
            "tamilTitle": "கடந்த காலச் செயலைக் குறிக்கும் பெயர்ச்சொல் முன்னொட்டு -(으)ㄴ",
            "beginnerSummaryTamil": "வினைச்சொல்லுடன் -(으)ㄴ சேர்த்து அடுத்துவரும் பெயர்ச்சொல்லை விவரிக்கலாம். கடந்த காலத்தில் நடந்த செயலை அல்லது முடிந்த செயலின் விளைவு தொடர்வதைக் குறிக்கிறது.",
            "rules": [
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து உள்ள வினைச்சொற்கள்",
                    "formula": "받침 ○ → -은 · 담다 → 담은",
                    "explanationTamil": "வினைச்சொல் வேரில் இறுதி மெய்யெழுத்து இருந்தால் -은 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்கள்",
                    "formula": "받침 X·ㄹ → -ㄴ · 배우다 → 배운 · 만들다 → 만든",
                    "explanationTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்களுடன் -ㄴ பயன்படுகிறது.",
                },
            ],
            "examples": [
                {"korean": "완충재로 싼 제품은 저한테 주세요.", "romanization": "Wanchungjaero ssan jepumeun jeohante juseyo.", "tamilMeaning": "திணிப்புப் பொருளால் பொதியப்பட்ட பொருளை என்னிடம் கொடுங்கள்.", "source": "textbook", "sourcePage": 68},
                {"korean": "제가 여기에 둔 포장 기준서 못 봤어요?", "romanization": "Jega yeogie dun pojang gijunseo mot bwasseoyo?", "tamilMeaning": "நான் இங்கே வைத்த பொதியிடல் வழிமுறைகளைப் பார்க்கவில்லையா?", "source": "textbook", "sourcePage": 68},
                {"korean": "파렛트에 쌓아 놓은 물건을 창고로 옮기세요.", "romanization": "Paretteue ssaha noeun mulgeoneul changgoro umgiseyo.", "tamilMeaning": "பாலெட்டில் அடுக்கி வைத்த பொருட்களை கிடங்கிற்கு நகர்த்துங்கள்.", "source": "textbook", "sourcePage": 68},
                {"korean": "저와 친했던 동료가 고향으로 돌아갔어요.", "romanization": "Jeowa chinhaetdeon dongnyoga gohyangeuro doragasseoyo.", "tamilMeaning": "என்னுடன் நெருக்கமாக இருந்த சக ஊழியர் சொந்த ஊருக்குத் திரும்பினார்.", "source": "textbook", "sourcePage": 68},
            ],
            "tipTamil": "பெயரடைகளுடன் ‘-던’ அல்லது ‘-았던/었던’ வடிவங்கள் வருகின்றன. எடுத்துக்காட்டு: ‘저와 친했던 동료가 고향으로 돌아갔어요.’",
            "sourcePages": [68],
        },
        {
            "id": "speaker-intention-and-prediction-get",
            "koreanPattern": "-겠-",
            "tamilTitle": "நோக்கம், கணிப்பு மற்றும் மரியாதையான கூற்றுக்கான -겠-",
            "beginnerSummaryTamil": "முதலாம் நபர் பேசுபவரின் நோக்கத்தைச் சொல்ல வினைச்சொல்லுடன் -겠- சேர்க்கப்படுகிறது. மரியாதையாகவும் மறைமுகமாகவும் பேசவும், மூன்றாம் நபர் அல்லது சூழ்நிலை குறித்து கணிக்கவும் இது பயன்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "முதலாம் நபரின் நோக்கம்",
                    "formula": "1인칭 주어 + 동사 어간 + -겠- · 분류하다 → 분류하겠습니다",
                    "explanationTamil": "பேசுபவர் தாம் செய்யத் திட்டமிடும் செயலைக் கூறும்போது -겠- பயன்படுத்தப்படுகிறது.",
                },
                {
                    "titleTamil": "மரியாதையான அல்லது மறைமுகமான கூற்று",
                    "formula": "공손하고 완곡하게 · 처음 뵙겠습니다",
                    "explanationTamil": "மரியாதையாகவும் மென்மையாகவும் பேசும்போது இந்த வடிவம் பயன்படுகிறது.",
                },
                {
                    "titleTamil": "மூன்றாம் நபர் அல்லது சூழ்நிலை பற்றிய கணிப்பு",
                    "formula": "3인칭 주어 + -겠- · 재고 파악이 쉽겠어요",
                    "explanationTamil": "பேசுபவரின் எண்ணத்தை அடிப்படையாகக் கொண்டு வேறொருவரின் செயல் அல்லது சூழ்நிலையை ஊகிக்கலாம்.",
                },
            ],
            "examples": [
                {"korean": "다음부터 회사에 일찍 오겠습니다.", "romanization": "Daeumbuteo hoesae iljjik ogesseumnida.", "tamilMeaning": "இனிமேல் நிறுவனத்திற்கு சீக்கிரமாக வருவேன்.", "source": "textbook", "sourcePage": 71},
                {"korean": "상자를 크기별로 분류하겠습니다.", "romanization": "Sangjareul keugibyeollo bunryuhagesseumnida.", "tamilMeaning": "பெட்டிகளை அளவு வாரியாக வகைப்படுத்துவேன்.", "source": "textbook", "sourcePage": 71},
                {"korean": "바로 나가서 덮개로 덮어 놓겠습니다.", "romanization": "Baro nagaseo deopgaero deopeo nohgesseumnida.", "tamilMeaning": "உடனே வெளியே சென்று மூடியால் மூடி வைப்பேன்.", "source": "textbook", "sourcePage": 71},
                {"korean": "처음 뵙겠습니다.", "romanization": "Cheoeum boepgesseumnida.", "tamilMeaning": "முதன்முறையாகச் சந்திப்பதில் மகிழ்ச்சி.", "source": "textbook", "sourcePage": 71},
                {"korean": "아궁 씨, 좀 도와주시겠습니까?", "romanization": "Agung ssi, jom dowajusigetseumnikka?", "tamilMeaning": "அகுங், கொஞ்சம் உதவ முடியுமா?", "source": "textbook", "sourcePage": 71},
                {"korean": "재고 정리를 잘해서 재고 파악이 쉽겠어요.", "romanization": "Jaego jeongrireul jalhaeseo jaego paagi swipgesseoyo.", "tamilMeaning": "இருப்புச் சரக்கை நன்றாக ஒழுங்குபடுத்துவதால் அதைக் கணக்கிடுவது எளிதாக இருக்கும்.", "source": "textbook", "sourcePage": 71},
            ],
            "tipTamil": "‘-겠-’ என்பது முதலாம் நபரின் நோக்கம் மட்டுமல்ல; பேச்சாளரின் எண்ணத்தின் அடிப்படையில் மூன்றாம் நபர் அல்லது சூழ்நிலை பற்றி கணிக்கவும் பயன்படுகிறது.",
            "sourcePages": [71],
        },
    ],
    "source": {
        "file": "36.pdf (user-provided source)",
        "pages": "Printed pages 66–75",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 66–75. The chapter opener and objectives, both complete vocabulary spreads and related-word strips, both grammar lessons and exercises, both conversations, pronunciation lesson, speaking practice, useful expression, Korean-trade article, unmarked self-assessment, five reading questions, five listening questions, and all five printed listening-script items are represented in the source-book sidecar. Source illustrations and original page scans are local WebP assets. Printed Korean and English remain source content; Tamil translations, romanization, grammar summaries, and vocabulary examples are supplementary learner support.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(66, 76)),
        "limitations": [
            "Tracks 203, 204, 205, 206, and 207 are printed in the supplied pages, but no playable source recordings were supplied or found in repository media or the upload directory. Each track is marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. All workbook blanks, reading and listening choices, and the three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are filled.",
            "Tamil translations, romanization, grammar summaries, and vocabulary example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Packaging and Loading Work",
        "Packaging and Loading Related Words",
        "Shipment Management",
        "Shipment Management Related Words",
    ],
    "vocabulary": vocabulary,
}

unavailable_audio = (
    "The supplied page references track {track}, but no playable recording was supplied or found in repository media or the upload directory. "
    "The track is marked unavailable; no generated speech is presented as textbook audio."
)

pages = []
pages.append(page(1, 66,
    text("출하 관리", "Shipment Management", learnerTamil="சரக்கு அனுப்பல் மேலாண்மை"),
    [
        block("chapter-opening", "chapter-intro", text("출하 관리", "Shipment Management", learnerTamil="சரக்கு அனுப்பல் மேலாண்மை"), 1, 66,
            illustration=illustration("hero-shipment-management.webp", "Chapter 36 opening image showing a loaded van outside a shipment warehouse, with the printed title and speech bubbles."),
            paragraphs=[
                text("문법: -(으)ㄴ · -겠-", learnerEnglish="Grammar: -(으)ㄴ · -겠-", learnerTamil="இலக்கணம்: -(으)ㄴ · -겠-"),
                text("어휘: 포장 및 적재 작업 관련 어휘 · 출하 관리 관련 어휘", learnerEnglish="Vocabulary: packaging and loading work · shipment management", learnerTamil="சொற்கள்: பொதியிடல் மற்றும் ஏற்றுதல் · சரக்கு அனுப்பல் மேலாண்மை"),
                text("문화와 정보: 한국의 무역 특성", learnerEnglish="Culture & Information: Characteristics of Korean Trade", learnerTamil="கலாச்சாரத் தகவல்: கொரிய வர்த்தகத்தின் சிறப்பியல்புகள்"),
            ],
            examples=[
                text("출하 준비를 아주 잘했네요.", "You did a very good job preparing the shipment.", learnerTamil="சரக்கு அனுப்புவதற்கான தயாரிப்பை நீங்கள் மிகவும் நன்றாகச் செய்துள்ளீர்கள்."),
                text("감사합니다. 그럼, 출하 시간에 맞춰 차에 실어 놓겠습니다.", "Thank you. Then, I will load the goods onto the vehicle in time for shipment.", learnerTamil="நன்றி. அப்படியானால், சரக்கு அனுப்பும் நேரத்திற்கேற்ப வாகனத்தில் ஏற்றி வைப்பேன்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 66,
            paragraphs=[
                text("포장 작업 과정에 대해 듣고 이해할 수 있다.", "Can listen to and understand the elements of the packaging process.", learnerTamil="பொதியிடும் பணியின் படிகளைக் கேட்டு புரிந்துகொள்ள முடியும்."),
                text("출하 작업 진행 상황에 대해 말할 수 있다.", "Can talk about the progress of the shipping process.", learnerTamil="சரக்கு அனுப்பும் பணியின் முன்னேற்றம் பற்றி பேச முடியும்."),
            ]),
    ]))

pages.append(page(2, 67,
    text("어휘 1 · 포장 및 적재 작업", "Vocabulary 1 · Packaging and Loading Work", learnerTamil="சொற்கள் 1 · பொதியிடல் மற்றும் ஏற்றுதல்"),
    [
        block("packaging-loading-vocabulary", "vocabulary", text("포장 및 적재 작업 관련 어휘", "Packaging and Loading Work", learnerTamil="பொதியிடல் மற்றும் ஏற்றுதல் தொடர்பான சொற்கள்"), 2, 67,
            illustration=illustration("vocabulary/packaging-and-loading-work.webp", "Printed page 67 vocabulary spread with twelve illustrated packaging and loading terms."),
            vocabularyIds=[item["id"] for item in vocabulary[:12]]),
        block("packaging-loading-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 67,
            source_note="These eleven Korean terms and printed English glosses appear in the blue related-word strip; they have no separate pictograms.",
            illustration=illustration("vocabulary/packaging-and-loading-related-words.webp", "Printed page 67 blue related-word strip, preserved locally."),
            vocabularyIds=[item["id"] for item in vocabulary[12:23]]),
        block("packaging-loading-vocabulary-exercise", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 2, 67,
            examples=[text("깨지기 쉬우니까 하나씩 조심해서 나르세요.", learnerEnglish="Since they can break easily, carry them carefully one by one.", learnerTamil="உடைந்துவிட எளிதானதால் ஒவ்வொன்றையும் கவனமாக எடுத்துச் செல்லுங்கள்.")],
            activities=[activity("packaging-loading-picture-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("packaging-loading-exercise-1", text("(1) 이물질이 들어갈 수 있으니까 테이프로 상자를 ____________________.", learnerEnglish="Foreign matter could get inside, so ____________________ the box with tape.", learnerTamil="வெளிப்பொருள் உள்ளே செல்லக்கூடும் என்பதால், பெட்டியை ஒட்டுநாடாவால் ____________________.")),
                    question("packaging-loading-exercise-2", text("(2) 무거운 상자는 아래에, 가벼운 상자는 위에 ____________________.", learnerEnglish="Put the heavy boxes at the bottom and the light boxes on top: ____________________. ", learnerTamil="கனமான பெட்டிகளைக் கீழேயும் இலகுவான பெட்டிகளை மேலேயும் ____________________.")),
                    question("packaging-loading-exercise-3", text("(3) 녹슬 수 있으니까 방청지로 ____________________.", learnerEnglish="It may rust, so ____________________ it with rust-proof paper.", learnerTamil="துருப்பிடிக்கக்கூடும் என்பதால், துரு தடுப்புக் காகிதத்தால் ____________________.")),
                    question("packaging-loading-exercise-4", text("(4) 포장이 끝나면 큰 것은 큰 것끼리, 작은 것은 작은 것끼리 ____________________.", learnerEnglish="When packaging is finished, ____________________ large items with large ones and small items with small ones.", learnerTamil="பொதியிடல் முடிந்ததும் பெரியவற்றை பெரியவற்றோடும் சிறியவற்றை சிறியவற்றோடும் ____________________.")),
                ],
                note="The printed example is completed; all four exercise blanks remain unanswered.",
                illustration_obj=illustration("practice/packaging-vocabulary-exercise.webp", "Printed page 67 picture-based packaging and loading exercise; the example is shown and four prompts remain blank."))]),
    ]))

pages.append(page(3, 68,
    text("문법 1 · -(으)ㄴ", "Grammar 1 · -(으)ㄴ", learnerTamil="இலக்கணம் 1 · -(으)ㄴ"),
    [
        block("past-noun-modifier-grammar", "grammar", text("-(으)ㄴ", "Grammar 1 · -(으)ㄴ", learnerTamil="கடந்தகாலச் செயலைக் குறிக்கும் -(으)ㄴ"), 3, 68,
            illustration=illustration("grammar/past-noun-modifier-pattern.webp", "Printed page 68 -(으)ㄴ explanation, conjugation table, adjective tip, and examples."),
            paragraphs=[
                text("‘-(으)ㄴ’은 동사에 붙어 뒤에 오는 명사를 꾸며 주면서 어떤 일이 과거에 일어난 것임을 나타내거나 완료된 일의 결과가 유지되고 있음을 나타낸다.", "‘-(으)ㄴ’ is attached to a verb to describe the noun that follows and indicates that the action took place in the past or that the result of a completed action is maintained.", learnerTamil="‘-(으)ㄴ’ வினைச்சொல்லுடன் சேர்ந்து அடுத்துவரும் பெயர்ச்சொல்லை விவரிக்கிறது; கடந்தகாலச் செயலை அல்லது முடிந்த செயலின் விளைவு தொடர்வதைக் குறிக்கிறது."),
                text("받침 ○ → -은 · 담다 → 담은 · 받침 X, 받침 ㄹ → -ㄴ · 배우다 → 배운 · 만들다 → 만든", learnerEnglish="A verb stem with a final consonant takes -은; a stem without a final consonant or ending in ㄹ takes -ㄴ.", learnerTamil="இறுதி மெய்யெழுத்துள்ள வினைச்சொல் வேருடன் -은 சேர்க்கப்படுகிறது; இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வேருடன் -ㄴ சேர்க்கப்படுகிறது."),
                text("형용사에는 ‘-던’이나 ‘-았던/었던’을 붙인다.", "When used with adjectives, it takes the forms ‘-던’ or ‘-았던/었던’.", learnerTamil="பெயரடைகளுடன் ‘-던’ அல்லது ‘-았던/었던’ வடிவங்கள் சேர்க்கப்படுகின்றன."),
            ],
            examples=[
                text("완충재로 싼 제품은 저한테 주세요.", learnerEnglish="Please give me the product wrapped in cushioning material.", learnerTamil="திணிப்புப் பொருளால் பொதியப்பட்ட பொருளை என்னிடம் கொடுங்கள்."),
                text("제가 여기에 둔 포장 기준서 못 봤어요?", learnerEnglish="Have you seen the packaging instructions I put here?", learnerTamil="நான் இங்கே வைத்த பொதியிடல் வழிமுறைகளைப் பார்த்தீர்களா?"),
                text("파렛트에 쌓아 놓은 물건을 창고로 옮기세요.", learnerEnglish="Move the goods stacked on the pallet to the warehouse.", learnerTamil="பாலெட்டில் அடுக்கி வைத்த பொருட்களை கிடங்கிற்கு நகர்த்துங்கள்."),
                text("저와 친했던 동료가 고향으로 돌아갔어요.", learnerEnglish="A coworker who was close to me returned to their hometown.", learnerTamil="என்னுடன் நெருக்கமாக இருந்த சக ஊழியர் சொந்த ஊருக்குத் திரும்பினார்."),
            ]),
        block("past-noun-modifier-option-exercise", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 68,
            examples=[text("어제 작업장을 정리한 사람은 닛차난 씨예요.", learnerEnglish="The person who organized the work area yesterday is Nitchanan.", learnerTamil="நேற்று வேலைப்பகுதியை ஒழுங்குபடுத்தியவர் நிட்சனன்." )],
            activities=[activity("past-noun-modifier-option-sentences", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[text("받다"), text("붙이다"), text("일하다"), text("만들다"), text("정리하다")],
                questions=[
                    question("past-noun-modifier-option-1", text("(1) 라벨을 ____________________ 상자는 여기에 쌓아 주세요.")),
                    question("past-noun-modifier-option-2", text("(2) 오후까지 주문을 ____________________ 물건을 포장해야 돼요.")),
                    question("past-noun-modifier-option-3", text("(3) 오전에 공장에서 ____________________ 제품을 주문 업체에 보냈어요.")),
                    question("past-noun-modifier-option-4", text("(4) 회사에서 성실하게 ____________________ 직원에게 휴가를 보내 준다고 해요.")),
                ],
                note="The source example and option bank are preserved; all four exercise blanks remain unanswered.",
                illustration_obj=illustration("grammar/past-noun-modifier-option-practice.webp", "Printed page 68 option-bank exercise with the source example and four unanswered blanks."))]),
        block("past-noun-modifier-sentence-combining", "activity", text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."), 3, 68,
            examples=[text("오전에 반장님이 작업을 지시하셨어요. + 그 작업을 아직 못 했어요. → 오전에 반장님이 지시하신 작업을 아직 못 했어요.", learnerEnglish="The foreman gave instructions about the work this morning. + I have not done that work yet. → I have not done the work the foreman instructed me to do this morning yet.", learnerTamil="காலையில் மேற்பார்வையாளர் பணியை அறிவுறுத்தினார். + அந்தப் பணியை இன்னும் செய்யவில்லை. → காலையில் மேற்பார்வையாளர் அறிவுறுத்திய பணியை இன்னும் செய்யவில்லை." )],
            activities=[activity("past-noun-modifier-sentence-combining-prompts", "open-response",
                text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."),
                questions=[
                    question("past-noun-modifier-combine-1", text("(1) 방금 자재가 도착했어요. + 그 자재를 작업장에 갖다 놓으세요. → ________________________________.")),
                    question("past-noun-modifier-combine-2", text("(2) 파렛트에 상자를 쌓아 놓았어요. + 그 상자를 창고로 옮기세요. → ________________________________.")),
                    question("past-noun-modifier-combine-3", text("(3) 재고 상품을 상자에 담았어요. + 그 재고 상품을 차에 실었어요. → ________________________________.")),
                    question("past-noun-modifier-combine-4", text("(4) 제품을 방청지로 싸지 않았어요. + 그 제품은 녹슬 수 있어요. → ________________________________.")),
                ],
                note="Only the printed example is completed; all four sentence-combining prompts remain unanswered.",
                illustration_obj=illustration("grammar/past-noun-modifier-sentence-combining.webp", "Printed page 68 sentence-combining exercise with one completed example and four unanswered prompts."))]),
    ]))

pages.append(page(4, 69,
    text("대화 1 · 포장 작업", "Conversation 1 · Packaging", learnerTamil="உரையாடல் 1 · பொதியிடும் வேலை"),
    [
        block("packaging-process-conversation", "conversation", text("대화 1 · 포장 작업", "Conversation 1 · Packaging", learnerTamil="உரையாடல் 1 · பொதியிடும் வேலை"), 4, 69,
            illustration=illustration("conversation/packaging-process-dialogue.webp", "Printed page 69 conversation about starting packaging, using cushioning material, and stacking boxes by size."),
            audio={"track": 203, "status": "unavailable", "note": unavailable_audio.format(track=203)},
            dialogue=[
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("반장님, 이제 포장 작업을 시작하면 될까요?", "Banjangnim, can we start the packaging process now?", learnerTamil="மேற்பார்வையாளரே, இப்போது பொதியிடும் வேலையைத் தொடங்கலாமா?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("상자하고 포장지, 완충재 모두 갖다 놓았지요?", "You have prepared the boxes, packaging material, and cushioning materials, right?", learnerTamil="பெட்டிகள், பொதியிடும் காகிதம், திணிப்புப் பொருள் ஆகிய அனைத்தையும் கொண்டு வந்து வைத்துவிட்டீர்கள் அல்லவா?")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("네, 작업장에 준비해 놓았어요.", "Yes, I have prepared and put everything on the work space.", learnerTamil="ஆம், வேலைப்பகுதியில் எல்லாவற்றையும் தயாராக வைத்து விட்டேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("포장할 때 완충재로 제품을 꼼꼼하게 싸는 게 중요해요. 그렇게 하지 않으면 운송할 때 제품이 손상될 수 있어요.", "It’s important to wrap the product carefully with cushioning materials when packaging. If not, the product might get damaged during transport.", learnerTamil="பொதியிடும்போது பொருளைத் திணிப்புப் பொருளால் கவனமாகச் சுற்றுவது முக்கியம். அப்படிச் செய்யாவிட்டால் போக்குவரத்தின் போது பொருள் சேதமடையலாம்.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("네, 신경 써서 할게요. 포장 작업은 5시 전까지 끝내면 되지요?", "Yes, I’ll make sure to pay attention to that. We should finish the packaging process before 5 o’clock, right?", learnerTamil="சரி, கவனமாகச் செய்கிறேன். பொதியிடும் வேலையை ஐந்து மணிக்கு முன் முடித்தால் போதுமல்லவா?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("맞아요. 포장이 끝난 상자는 크기별로 분류해서 파렛트에 쌓아 놓으세요.", "That’s right. Once the packaging is done, sort the boxes by size and stack them on the pallets.", learnerTamil="சரி. பொதியிடல் முடிந்த பெட்டிகளை அளவு வாரியாக வகைப்படுத்தி பாலெட்டுகளில் அடுக்கி வையுங்கள்.")]},
            ]),
        block("packaging-process-comprehension", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 69,
            activities=[activity("packaging-process-answer-me", "open-response",
                text("Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("packaging-process-question-1", text("① 제품을 포장할 때 뭐가 중요해요?", "What is important when packaging a product?", learnerTamil="ஒரு பொருளைப் பொதியிடும்போது எது முக்கியம்?")),
                    question("packaging-process-question-2", text("② 포장이 끝나면 무엇을 해야 돼요?", "What should they do after finishing the packaging?", learnerTamil="பொதியிடலை முடித்த பிறகு என்ன செய்ய வேண்டும்?")),
                ],
                note="The two printed conversation questions remain unanswered.",
                illustration_obj=illustration("practice/packaging-answer-me.webp", "Printed page 69 Answer Me box with two unanswered packaging-conversation questions."))]),
        block("packaging-process-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 69,
            examples=[text("가: 완충재로 제품을 포장했어요. 이제 어떻게 할까요? 나: 포장한 제품을 상자에 담으면 돼요. 가: 네, 알겠습니다.", learnerEnglish="A: I packaged the product with cushioning material. What should I do now? B: Put the packaged product in a box. A: Okay, understood.", learnerTamil="அ: பொருளைத் திணிப்புப் பொருளால் பொதிந்தேன். இப்போது என்ன செய்ய வேண்டும்? ஆ: பொதிந்த பொருளைப் பெட்டிக்குள் வையுங்கள். அ: சரி, புரிந்தது." )],
            activities=[activity("packaging-process-speaking-cues", "speaking",
                text("Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்திப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("완충재로 제품을 포장하다 · 상자에 담다"),
                    text("상자에 라벨을 붙이다 · 파렛트에 쌓다"),
                ],
                note="The printed sample conversation and both cue sets are preserved; no additional responses are supplied.",
                illustration_obj=illustration("practice/packaging-speaking.webp", "Printed page 69 speaking practice with source sample dialogue and two expression cue sets."))]),
        block("pronunciation-d-tensing", "pronunciation", text("발음 · 된소리되기", "PRONUNCIATION", learnerTamil="உச்சரிப்பு · வலியொலியாக மாறுதல்"), 4, 69,
            illustration=illustration("pronunciation/d-tensing-pattern.webp", "Printed page 69 pronunciation rule, unavailable recording marker, and six examples."),
            audio={"track": 204, "status": "unavailable", "note": unavailable_audio.format(track=204)},
            paragraphs=[
                text("받침 ‘ㄷ, ㅌ, ㅅ, ㅆ, ㅈ, ㅊ’ 뒤에 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’가 연결되는 경우, 앞 자음은 파열되지 않은 [ㄷ]으로 발음하고 뒤 자음은 된소리로 발음한다.", "When the consonants ‘ㄷ, ㅌ, ㅅ, ㅆ, ㅈ, ㅊ’ are followed by ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’, the preceding consonant is pronounced as an unreleased [ㄷ] and the following consonant is pronounced as a tense sound.", learnerTamil="‘ㄷ, ㅌ, ㅅ, ㅆ, ㅈ, ㅊ’ இறுதி மெய்யெழுத்துகளுக்குப் பின் ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ வரும்போது, முதல் மெய் வெடிப்பின்றி [ㄷ] என ஒலிக்கும்; அடுத்த மெய் வலியொலியாக ஒலிக்கும்."),
            ],
            examples=[
                text("단다[단따] · 술밥[술빱] · 아랫집[아랟찝]"),
                text("있던[읻떤] · 낮잠[낟짬] · 꽃다발[꼳따발]"),
            ]),
    ]))

pages.append(page(5, 70,
    text("어휘 2 · 출하 관리", "Vocabulary 2 · Shipment Management", learnerTamil="சொற்கள் 2 · சரக்கு அனுப்பல் மேலாண்மை"),
    [
        block("shipment-management-vocabulary", "vocabulary", text("출하 관리 관련 어휘", "Shipment Management", learnerTamil="சரக்கு அனுப்பல் மேலாண்மை தொடர்பான சொற்கள்"), 5, 70,
            illustration=illustration("vocabulary/shipment-management.webp", "Printed page 70 shipment-management vocabulary spread with twelve illustrated terms."),
            vocabularyIds=[item["id"] for item in vocabulary[23:35]]),
        block("shipment-management-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 70,
            source_note="These nine Korean terms and printed English glosses appear in the blue related-word strip; they have no separate pictograms.",
            illustration=illustration("vocabulary/shipment-management-related-words.webp", "Printed page 70 blue related-word strip, preserved locally."),
            vocabularyIds=[item["id"] for item in vocabulary[35:44]]),
        block("shipment-management-vocabulary-exercise", "activity", text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 5, 70,
            activities=[activity("shipment-management-picture-conversations", "open-response",
                text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("shipment-management-exercise-1", text("(1) 가: 포장이 끝났습니다. 나: 물건이 많지 않으니까 ____________________로 옮깁시다.")),
                    question("shipment-management-exercise-2", text("(2) 가: 상자가 좀 무겁네요. 나: ____________________로 나르면 괜찮을 거예요.")),
                    question("shipment-management-exercise-3", text("(3) 가: 오늘은 출하량이 좀 많네요. 나: ____________________로 운반하는 게 좋겠어요.")),
                    question("shipment-management-exercise-4", text("(4) 가: 반장님이 창고에 있는 물건을 나르라고 하셨어요. 나: 제가 ____________________로 옮길게요.")),
                ],
                note="All four printed conversation blanks remain unanswered; the pictures are retained in the source image.",
                illustration_obj=illustration("practice/shipment-vocabulary-practice.webp", "Printed page 70 picture-based dialogue exercise with four unanswered blanks."))]),
    ]))

pages.append(page(6, 71,
    text("문법 2 · -겠-", "Grammar 2 · -겠-", learnerTamil="இலக்கணம் 2 · -겠-"),
    [
        block("speaker-intention-and-prediction-grammar", "grammar", text("-겠-", "Grammar 2 · -겠-", learnerTamil="நோக்கம், கணிப்பு மற்றும் மரியாதையான கூற்றுக்கான -겠-"), 6, 71,
            illustration=illustration("grammar/future-intention-pattern.webp", "Printed page 71 -겠- explanation, first-person examples, prediction tip, and polite expressions."),
            paragraphs=[
                text("‘-겠-’은 동사에 붙어 말하는 사람의 의지를 나타낸다. 주어는 1인칭이 된다.", "‘-겠-’ is attached to a verb to express the speaker’s intention. The subject must be in the first person.", learnerTamil="‘-겠-’ வினைச்சொல்லுடன் சேர்ந்து பேசுபவரின் நோக்கத்தைக் குறிக்கிறது; எழுவாய் முதலாம் நபராக இருக்கும்."),
                text("※ 공손하고 완곡하게 말할 때도 사용한다.", "It is also used to speak politely and indirectly.", learnerTamil="மரியாதையாகவும் மென்மையாகவும் பேசவும் இது பயன்படுகிறது."),
                text("‘-겠-’은 또한 동사, 형용사에 붙어 말하는 사람의 생각을 근거로 다른 사람의 일이나 어떤 상황을 추측함을 나타낸다. 주어는 3인칭이 된다.", "‘-겠-’ can also be attached to a verb or adjective to indicate that the speaker is making a prediction about someone’s work or a situation based on their thoughts. The subject must then be in the third person.", learnerTamil="‘-겠-’ வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, பேசுபவரின் எண்ணத்தின் அடிப்படையில் மற்றொருவரின் செயல் அல்லது சூழ்நிலை பற்றிய கணிப்பைக் குறிக்கலாம்; அப்போது எழுவாய் மூன்றாம் நபராக இருக்கும்."),
            ],
            examples=[
                text("다음부터 회사에 일찍 오겠습니다.", learnerEnglish="From now on, I will come to work early.", learnerTamil="இனிமேல் நிறுவனத்திற்கு சீக்கிரமாக வருவேன்."),
                text("상자를 크기별로 분류하겠습니다.", learnerEnglish="I will sort the boxes by size.", learnerTamil="பெட்டிகளை அளவு வாரியாக வகைப்படுத்துவேன்."),
                text("가: 밖에 자재를 쌓아 놓았지요? 오후에 비가 온다고 해요. 나: 바로 나가서 덮개로 덮어 놓겠습니다.", learnerEnglish="A: The materials are stacked outside, right? They say it will rain this afternoon. B: I’ll go out right away and cover them with a cover.", learnerTamil="அ: பொருட்களை வெளியே அடுக்கி வைத்திருக்கிறோம் அல்லவா? பிற்பகலில் மழை வரும் என்கிறார்கள். ஆ: உடனே வெளியே சென்று மூடியால் மூடி வைப்பேன்."),
                text("처음 뵙겠습니다.", learnerEnglish="It is nice to meet you.", learnerTamil="முதன்முறையாகச் சந்திப்பதில் மகிழ்ச்சி."),
                text("아궁 씨, 좀 도와주시겠습니까?", learnerEnglish="Agung, could you help me?", learnerTamil="அகுங், கொஞ்சம் உதவ முடியுமா?"),
                text("재고 정리를 잘해서 재고 파악이 쉽겠어요.", learnerEnglish="Since the inventory is organized well, it should be easy to check the stock.", learnerTamil="இருப்புச் சரக்கை நன்றாக ஒழுங்குபடுத்துவதால் அதைக் கணக்கிடுவது எளிதாக இருக்கும்."),
            ]),
        block("speaker-intention-conversation-exercise", "activity", text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 71,
            examples=[text("가: 출하할 상품을 모두 검수했어요. 나: 그럼 트럭에 물건을 싣겠습니다.", learnerEnglish="A: I inspected all the goods to be shipped. B: Then I will load the goods onto the truck.", learnerTamil="அ: அனுப்ப வேண்டிய பொருட்கள் அனைத்தையும் பரிசோதித்தேன். ஆ: அப்படியானால் பொருட்களை லாரியில் ஏற்றுவேன்." )],
            activities=[activity("speaker-intention-conversation-prompts", "open-response",
                text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("speaker-intention-conversation-1", text("(1) 가: 작업대가 좀 지저분하네요. 나: 제가 금방 ________________________________.")),
                    question("speaker-intention-conversation-2", text("(2) 가: 작업에 필요한 자재가 도착했어요. 나: 직원들과 가서 자재를 ________________________________.")),
                    question("speaker-intention-conversation-3", text("(3) 가: 파렛트에 쌓아 놓은 물건을 옮겨야 돼요. 나: 제가 지게차로 ________________________________.")),
                    question("speaker-intention-conversation-4", text("(4) 가: 물건을 방청지로 다 포장했어요. 나: 그럼 제가 상자에 ________________________________.")),
                ],
                note="The printed example is completed; all four dialogue blanks remain unanswered.",
                illustration_obj=illustration("grammar/future-intention-conversation-practice.webp", "Printed page 71 -겠- conversation exercise with its example and four unanswered prompts."))]),
        block("speaker-intention-checklist-exercise", "activity", text("그림을 보고 [보기]와 같이 문장을 쓰세요.", "Look at the picture and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படத்தைப் பார்த்து வாக்கியங்களை எழுதுங்கள்."), 6, 71,
            examples=[text("제가 포장 기준서를 확인하겠습니다.", learnerEnglish="I will check the packaging instructions.", learnerTamil="நான் பொதியிடல் வழிமுறைகளைச் சரிபார்ப்பேன்." )],
            activities=[activity("speaker-intention-checklist-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 쓰세요.", "Look at the picture and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படத்தைப் பார்த்து வாக்கியங்களை எழுதுங்கள்."),
                prompt_items=[
                    text("포장 기준서를 확인해야 돼요."),
                    text("완충재를 가지고 와야 돼요."),
                    text("만든 물건을 창고에 갖다 놓아야 돼요."),
                    text("핸드 파렛트로 상자를 운반해야 돼요."),
                    text("물건을 트럭에 실어야 돼요."),
                ],
                questions=[
                    question("speaker-intention-checklist-1", text("(1) _____________________________________________________________.")),
                    question("speaker-intention-checklist-2", text("(2) _____________________________________________________________.")),
                    question("speaker-intention-checklist-3", text("(3) _____________________________________________________________.")),
                    question("speaker-intention-checklist-4", text("(4) _____________________________________________________________.")),
                ],
                note="The source example and five task-list items are preserved; all four response lines remain blank.",
                illustration_obj=illustration("grammar/future-intention-checklist-practice.webp", "Printed page 71 checklist writing exercise with one source example and four blank response lines."))]),
    ]))

pages.append(page(7, 72,
    text("대화 2 · 출하 작업", "Conversation 2 · Shipment Work", learnerTamil="உரையாடல் 2 · சரக்கு அனுப்பும் வேலை"),
    [
        block("shipment-progress-conversation", "conversation", text("대화 2 · 출하 작업", "Conversation 2 · Shipment Work", learnerTamil="உரையாடல் 2 · சரக்கு அனுப்பும் வேலை"), 7, 72,
            illustration=illustration("conversation/shipment-management-dialogue.webp", "Printed page 72 conversation about checking prepared goods, loading boxes, and safe stacking."),
            audio={"track": 205, "status": "unavailable", "note": unavailable_audio.format(track=205)},
            dialogue=[
                {"speaker": "관리자", "speakerEnglish": "Manager", "lines": [text("오늘 납품할 상품은 모두 준비됐지요?", "Are all the products ready for delivery today?", learnerTamil="இன்று வழங்க வேண்டிய பொருட்கள் அனைத்தும் தயாராக உள்ளன அல்லவா?")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("네, 이쪽에 있는 물건들이 오늘 출하할 상품입니다.", "Yes, the items over here are the products to be shipped today.", learnerTamil="ஆம், இங்கே உள்ள பொருட்கள்தான் இன்று அனுப்ப வேண்டிய சரக்குகள்.")]},
                {"speaker": "관리자", "speakerEnglish": "Manager", "lines": [text("한번 봅시다. 수량도 맞고 상자에 라벨도 빠짐없이 붙여 놓았네요. 수고했어요.", "Let’s have a look. The quantities are correct, and all the labels have been attached to the boxes perfectly. Good job.", learnerTamil="ஒருமுறை பார்ப்போம். எண்ணிக்கையும் சரியாக உள்ளது; பெட்டிகளில் எல்லா லேபிள்களையும் விடுபடாமல் ஒட்டியுள்ளீர்கள். நன்றாகச் செய்தீர்கள்.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("아닙니다. 그럼, 출하 시간에 맞춰서 상자를 차에 실어 놓겠습니다.", "Thank you. Then, I will load the boxes onto the vehicle in time for the shipping.", learnerTamil="பரவாயில்லை. அப்படியானால், சரக்கு அனுப்பும் நேரத்திற்கேற்ப பெட்டிகளை வாகனத்தில் ஏற்றி வைப்பேன்.")]},
                {"speaker": "관리자", "speakerEnglish": "Manager", "lines": [text("출하량이 많으니까 지게차로 옮기는 게 좋겠어요. 그리고 차에 상자를 실을 때 너무 높게 쌓지 마세요. 운송할 때 위험할 수 있어요.", "Since there is a large quantity to be shipped, it’s better to move them with a forklift. Also, don’t stack the boxes too high when loading them onto the vehicle. It could be dangerous during transport.", learnerTamil="அனுப்ப வேண்டிய சரக்குகள் அதிகமாக இருப்பதால் ஃபோர்க்லிஃப்ட் மூலம் நகர்த்துவது நல்லது. மேலும், வாகனத்தில் ஏற்றும்போது பெட்டிகளை மிகவும் உயரமாக அடுக்காதீர்கள். போக்குவரத்தின்போது ஆபத்தாக இருக்கலாம்.")]},
            ]),
        block("shipment-progress-comprehension", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 72,
            activities=[activity("shipment-progress-answer-me", "open-response",
                text("Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("shipment-progress-question-1", text("① 마두 씨는 어떤 물건을 준비했어요?", "What kind of items did Madhu prepare?", learnerTamil="மாது எந்த வகையான பொருட்களைத் தயாரித்தார்?")),
                    question("shipment-progress-question-2", text("② 차에 상자를 실을 때 마두 씨는 어떤 것을 주의해야 돼요?", "What does Madhu have to take caution of when loading the boxes into the vehicle?", learnerTamil="வாகனத்தில் பெட்டிகளை ஏற்றும்போது மாது எதைக் கவனிக்க வேண்டும்?")),
                ],
                note="The two printed conversation questions remain unanswered.",
                illustration_obj=illustration("practice/shipment-answer-me.webp", "Printed page 72 Answer Me box with two unanswered shipment-conversation questions."))]),
        block("shipment-progress-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 72,
            examples=[text("가: 반장님, 물건을 트럭에 다 실었습니다. 나: 한번 봅시다. 물건이 떨어질 수 있으니까 밧줄로 잘 묶어야 돼요. 가: 다음부터 신경을 써서 적재하겠습니다.", learnerEnglish="A: Foreman, I have loaded all the goods onto the truck. B: Let’s have a look. The goods could fall, so you need to tie them securely with rope. A: From now on, I will pay attention when loading.", learnerTamil="அ: மேற்பார்வையாளரே, எல்லா பொருட்களையும் லாரியில் ஏற்றிவிட்டேன். ஆ: ஒருமுறை பார்ப்போம். பொருட்கள் விழக்கூடும்; ஆகவே கயிறால் நன்றாகக் கட்ட வேண்டும். அ: இனிமேல் ஏற்றும்போது கவனம் செலுத்துவேன்." )],
            activities=[activity("shipment-progress-speaking-cues", "speaking",
                text("Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்திப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("물건이 떨어지다 · 밧줄로 잘 묶다 · 신경을 쓰다"),
                    text("사고가 나다 · 적재 중량을 지키다 · 주의하다"),
                ],
                note="The printed sample dialogue and two cue sets are preserved; no additional responses are supplied.",
                illustration_obj=illustration("practice/shipment-speaking.webp", "Printed page 72 speaking practice with the sample dialogue and two safety-expression cue sets."))]),
        block("useful-expression-pass-regards", "useful-expression", text("유용한 표현 · 안부 전해 주세요.", "USEFUL EXPRESSION · Pass my regards.", learnerTamil="பயனுள்ள சொற்றொடர் · என் நல்வாழ்த்துகளைத் தெரிவியுங்கள்."), 7, 72,
            illustration=illustration("useful-expression/pass-my-regards.webp", "Printed page 72 useful expression 안부 전해 주세요 (Pass my regards) and its example dialogue."),
            audio={"track": 206, "status": "unavailable", "note": unavailable_audio.format(track=206)},
            examples=[
                text("안부 전해 주세요.", "Pass my regards.", learnerTamil="என் நல்வாழ்த்துகளைத் தெரிவியுங்கள்."),
                text("가: 오랜만에 프엉 씨를 만나기로 했어요. 나: 안부 전해 주세요.", "A: I’m going to meet Phuong after not having seen her for a long time. B: Pass my regards.", learnerTamil="அ: நீண்ட நாட்களுக்குப் பிறகு புவோங்கைச் சந்திக்கப் போகிறேன். ஆ: என் நல்வாழ்த்துகளைத் தெரிவியுங்கள்."),
            ]),
    ]))

pages.append(page(8, 73,
    text("한국의 무역 특성", "Characteristics of Korean Trade", learnerTamil="கொரிய வர்த்தகத்தின் சிறப்பியல்புகள்"),
    [
        block("korean-trade-characteristics", "culture", text("한국의 무역 특성", "Characteristics of Korean Trade", learnerTamil="கொரிய வர்த்தகத்தின் சிறப்பியல்புகள்"), 8, 73,
            illustration=illustration("culture/korean-trade-characteristics.webp", "Printed bilingual page 73 article on Korean trade, with a container ship at a port."),
            paragraphs=[
                text("한국은 무역 의존도가 높은 국가라고 할 수 있습니다. 천연자원이 부족하고 내수시장이 작은 편이기 때문에 한국 정부는 지속적으로 수출 주도 정책을 펴 왔습니다. 이와 같은 정책에 따라 한국은 국제 무역을 통하여 성장하기 시작하여 2010년대에는 무역 규모가 1조 달러를 돌파하였습니다.", "Korea is a country with a high dependence on trade. Due to its lack of natural resources and its relatively small domestic market, the Korean government has consistently pursued export-driven policies. As a result Korea began to grow through international trade, and by the 2010s, its trade volume surpassed 1 trillion dollars.", learnerTamil="கொரியா வர்த்தகத்தை அதிகம் சார்ந்த நாடாகும். இயற்கை வளங்கள் குறைவாகவும் உள்நாட்டுச் சந்தை சிறியதாகவும் இருப்பதால், கொரிய அரசு தொடர்ந்து ஏற்றுமதி சார்ந்த கொள்கைகளைப் பின்பற்றி வந்துள்ளது. இதன் விளைவாக சர்வதேச வர்த்தகத்தின் மூலம் கொரியா வளரத் தொடங்கி, 2010களில் அதன் வர்த்தக அளவு ஒரு டிரில்லியன் டாலரைத் தாண்டியது."),
                text("한국의 무역은 부족한 천연자원은 수입하고, 이를 혁신적인 기술로 가공하여 고부가가치 제품을 만들어 수출하는 특성을 보입니다. 주요 수입 품목은 원유, 천연가스, 철강 원자재, 산업 기계 및 장비, 농산물 및 식료품 등이고, 주요 수출 품목은 반도체, 스마트폰, 자동차, 조선, 석유화학 제품, 배터리 등입니다. 한국과 무역 거래를 가장 많이 하는 국가는 중국이며, 미국, 일본, 베트남 등이 그 뒤를 잇고 있습니다.", "Korea’s trade is characterized by importing scarce natural resources and processing them with innovative technologies to create high value-added products for export. Major imports include crude oil, natural gas, steel raw materials, industrial machinery and equipment, and agricultural products and food. Its key export items are semiconductors, smartphones, automobiles, shipbuilding, petrochemical products, and batteries. Korea’s largest trading partner is China, followed by the United States, Japan, and Vietnam.", learnerTamil="குறைவாக உள்ள இயற்கை வளங்களை இறக்குமதி செய்து, புதுமையான தொழில்நுட்பத்தால் அவற்றைச் செயலாக்கி அதிக மதிப்புக் கூட்டிய பொருட்களை ஏற்றுமதி செய்வது கொரிய வர்த்தகத்தின் சிறப்பாகும். கச்சா எண்ணெய், இயற்கை எரிவாயு, எஃகு மூலப்பொருட்கள், தொழில்துறை இயந்திரங்கள் மற்றும் உபகரணங்கள், வேளாண் பொருட்கள் மற்றும் உணவுப் பொருட்கள் முக்கிய இறக்குமதிகள். அரைக்கடத்திகள், திறன்பேசிகள், வாகனங்கள், கப்பல் கட்டுதல், பெட்ரோஇரசாயனப் பொருட்கள், மின்கலங்கள் முக்கிய ஏற்றுமதிப் பொருட்கள். கொரியாவின் மிகப்பெரிய வர்த்தகப் பங்காளர் சீனா; அதற்குப் பின் அமெரிக்கா, ஜப்பான், வியட்நாம் உள்ளன."),
                text("무역 의존도가 높은 한국은 다양한 국가와 자유무역협정(FTA)을 체결하여 무역의 장벽을 줄이고, 글로벌 시장에서의 경쟁력을 강화하고 있습니다. 아울러 특정 산업에 대한 의존도를 낮추고, 새로운 시장으로 진출하고자 수출 다변화를 위해 지속적으로 노력하고 있습니다.", "As a country with a high dependence on trade, Korea has signed various Free Trade Agreements (FTAs) with other countries to reduce trade barriers and strengthen its competitiveness in the global market. Additionally, Korea is making continuous efforts to diversify its exports, aiming to lower dependence on specific industries and expand into new markets.", learnerTamil="வர்த்தகத்தை அதிகம் சார்ந்துள்ள கொரியா பல நாடுகளுடன் சுதந்திர வர்த்தக ஒப்பந்தங்களில் (FTA) கையெழுத்திட்டு வர்த்தகத் தடைகளைக் குறைத்து, உலகச் சந்தையில் போட்டித்திறனை வலுப்படுத்துகிறது. குறிப்பிட்ட தொழில்களைச் சார்ந்திருப்பதைக் குறைத்து புதிய சந்தைகளில் நுழைய, ஏற்றுமதியைப் பல்வகைப்படுத்தவும் தொடர்ந்து முயற்சி செய்கிறது."),
            ]),
        block("shipment-self-assessment", "self-assessment", text("확인해요", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 73,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 73 self-assessment box with all three checkboxes unmarked."),
            selfAssessmentIds=["understand-packaging-process", "discuss-shipment-progress", "explain-own-tasks"],
            paragraphs=[
                text("포장 작업 과정에 대해 듣고 이해할 수 있다.", "I can listen to and understand the elements of the packaging process.", learnerTamil="பொதியிடும் பணியின் படிகளைக் கேட்டு புரிந்துகொள்ள முடியும்."),
                text("출하 작업 진행 상황에 대해 말할 수 있다.", "I can discuss the progress of the shipping process.", learnerTamil="சரக்கு அனுப்பும் பணியின் முன்னேற்றம் பற்றி பேச முடியும்."),
                text("자신이 할 일에 대해 상대방에게 말할 수 있다.", "I can tell others about the tasks I will do.", learnerTamil="தான் செய்ய வேண்டிய பணிகளை மற்றவரிடம் கூற முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("지게차입니다.", learnerEnglish="It is a forklift.", learnerTamil="இது ஒரு ஃபோர்க்லிஃப்ட்.")]),
    question("reading-question-2",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-2-option-1", "① 냉장 창고의 온도를 덮어요.", "Cover the temperature of the refrigerated warehouse.", "குளிர்பதனக் கிடங்கின் வெப்பநிலையை மூடுகிறேன்."),
            option("reading-question-2-option-2", "② 포장한 상자에 라벨을 붙여요.", "Attach a label to the packaged box.", "பொதியப்பட்ட பெட்டியில் லேபிள் ஒட்டுகிறேன்."),
            option("reading-question-2-option-3", "③ 드릴을 사용해서 구멍을 박아요.", "Use a drill to punch a hole.", "துளையிடும் கருவியைப் பயன்படுத்தி துளையை அடிக்கிறேன்."),
            option("reading-question-2-option-4", "④ 날씨가 좋으면 콘크리트를 조립해요.", "If the weather is nice, assemble the concrete.", "வானிலை நன்றாக இருந்தால் கான்கிரீட்டைச் சேர்க்கிறேன்."),
        ]),
    question("reading-question-3",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-3-option-1", "① 검수", "inspection", "பரிசோதனை"),
            option("reading-question-3-option-2", "② 연마", "polishing", "மெருகூட்டுதல்"),
            option("reading-question-3-option-3", "③ 분류", "sorting", "வகைப்படுத்துதல்"),
            option("reading-question-3-option-4", "④ 중지", "stop", "நிறுத்தம்"),
        ],
        stimulus=[text("제품 포장이 끝나면 크기별로 __________를 합니다. 큰 것은 큰 것끼리, 작은 것은 작은 것끼리 나눠서 쌓습니다.", learnerEnglish="When packaging the products is finished, __________ them by size. Stack large items with large ones and small items with small ones.", learnerTamil="பொருட்களைப் பொதியிட்டதும் அளவு வாரியாக __________ செய்கிறோம். பெரியவற்றைப் பெரியவற்றோடும் சிறியவற்றைச் சிறியவற்றோடும் பிரித்து அடுக்குகிறோம்.")]),
    question("reading-question-4",
        text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What is being described?", learnerTamil="எதைப் பற்றிய விளக்கம் இது?"),
        options=[
            option("reading-question-4-option-1", "① 바이스", "vise", "வைஸ் கருவி"),
            option("reading-question-4-option-2", "② 첨가제", "additive", "சேர்க்கைப் பொருள்"),
            option("reading-question-4-option-3", "③ 파렛트", "pallet", "பாலெட்"),
            option("reading-question-4-option-4", "④ 완충재", "cushioning material", "அதிர்ச்சி தணிக்கும் பொருள்"),
        ],
        stimulus=[text("제품이 운송 중에 손상되지 않도록 보호하는 데 사용하는 재료입니다.", learnerEnglish="A material used to protect products from damage during transport.", learnerTamil="போக்குவரத்தின் போது பொருட்கள் சேதமடையாமல் பாதுகாக்கப் பயன்படுத்தும் பொருள்." )]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-5-option-1", "① 한국은 주로 원유, 천연가스 등을 수출합니다.", "Korea mainly exports crude oil and natural gas.", "கொரியா முக்கியமாக கச்சா எண்ணெய் மற்றும் இயற்கை எரிவாயுவை ஏற்றுமதி செய்கிறது."),
            option("reading-question-5-option-2", "② 한국은 미국과 무역 거래를 가장 많이 합니다.", "Korea trades most with the United States.", "கொரியா அமெரிக்காவுடன் மிக அதிகமாக வர்த்தகம் செய்கிறது."),
            option("reading-question-5-option-3", "③ 한국은 무역 시장을 넓히기 위해 노력하고 있습니다.", "Korea is making efforts to expand its trade markets.", "வர்த்தகச் சந்தைகளை விரிவுபடுத்த கொரியா முயற்சி செய்கிறது."),
            option("reading-question-5-option-4", "④ 한국은 자유무역협정으로 인해 무역에 어려움이 있습니다.", "Korea has difficulty trading because of free trade agreements.", "சுதந்திர வர்த்தக ஒப்பந்தங்களால் கொரியாவுக்கு வர்த்தகத்தில் சிரமம் உள்ளது."),
        ],
        stimulus=[text("한국은 천연자원이 부족하고 내수 시장이 작아 정부에서 지속적으로 수출 주도 정책을 펴 왔습니다. 주요 수출 품목은 반도체, 스마트폰 등이고 원유, 천연가스 등을 주로 수입합니다. 한국의 무역 상대국 1위는 중국이며, 미국, 일본 등이 그 뒤를 잇고 있습니다. 한국은 다양한 국가와 자유무역협정을 체결하여 무역의 장벽을 줄이고, 새로운 시장으로 진출하고자 노력하고 있습니다.", learnerEnglish="Korea lacks natural resources and has a small domestic market, so its government has consistently pursued export-led policies. Major exports include semiconductors and smartphones, while crude oil and natural gas are among its main imports. China is Korea’s largest trading partner, followed by the United States and Japan. Korea has signed free trade agreements with various countries to reduce trade barriers and is working to enter new markets.", learnerTamil="இயற்கை வளங்கள் குறைவாகவும் உள்நாட்டுச் சந்தை சிறியதாகவும் இருப்பதால், கொரிய அரசு தொடர்ந்து ஏற்றுமதி சார்ந்த கொள்கைகளைப் பின்பற்றியுள்ளது. அரைக்கடத்திகள், திறன்பேசிகள் முக்கிய ஏற்றுமதிகள்; கச்சா எண்ணெய் மற்றும் இயற்கை எரிவாயு முக்கிய இறக்குமதிகள். கொரியாவின் முதன்மை வர்த்தகப் பங்காளர் சீனா; அதற்குப் பின் அமெரிக்கா, ஜப்பான் உள்ளன. வர்த்தகத் தடைகளைக் குறைத்து புதிய சந்தைகளில் நுழைய பல நாடுகளுடன் சுதந்திர வர்த்தக ஒப்பந்தங்களை கொரியா செய்துள்ளது." )]),
]
pages.append(page(9, 74,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 74,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 74 EPS-TOPIK reading exercise with all five unanswered questions, picture choices, sentence options, and passage."),
            paragraphs=[
                text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
                text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
                text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1’s four picture choices are preserved in the source image; no answer is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① A worker inspecting goods stacked on a pallet.", tamil="① பாலெட்டில் அடுக்கப்பட்ட பொருட்களை ஒரு தொழிலாளர் பரிசோதிக்கிறார்."),
            option("listening-question-1-option-2", english="② A worker sorting boxes by size.", tamil="② ஒரு தொழிலாளர் பெட்டிகளை அளவின்படி வகைப்படுத்துகிறார்."),
            option("listening-question-1-option-3", english="③ A worker loading boxes onto a truck.", tamil="③ ஒரு தொழிலாளர் பெட்டிகளை லாரியில் ஏற்றுகிறார்."),
            option("listening-question-1-option-4", english="④ A worker stacking goods beside a vehicle.", tamil="④ ஒரு தொழிலாளர் வாகனத்தின் அருகே பொருட்களை அடுக்குகிறார்."),
        ]),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the appropriate answer to the question.", learnerTamil="கேட்டு, வினாவிற்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 아궁 씨가 운반했어요.", "Agung transported it.", "அகுங் அதை எடுத்துச் சென்றார்."),
            option("listening-question-2-option-2", "② 핸드 파렛트로 운반했어요.", "It was transported with a hand pallet.", "கைத் தட்டு வண்டியால் எடுத்துச் சென்றோம்."),
            option("listening-question-2-option-3", "③ 점심시간 전에 운반했어요.", "It was transported before lunchtime.", "மதிய உணவு நேரத்திற்கு முன் எடுத்துச் சென்றோம்."),
            option("listening-question-2-option-4", "④ 오십 상자 정도 운반했어요.", "About fifty boxes were transported.", "சுமார் ஐம்பது பெட்டிகள் எடுத்துச் செல்லப்பட்டன."),
        ]),
    question("listening-question-3",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
        options=[
            option("listening-question-3-option-1", "① 작동 방법", "how to operate", "இயக்கும் முறை"),
            option("listening-question-3-option-2", "② 사용 시간", "time of use", "பயன்படுத்தும் நேரம்"),
            option("listening-question-3-option-3", "③ 주의 사항", "precautions", "கவனிக்க வேண்டியவை"),
            option("listening-question-3-option-4", "④ 시설 관리", "facility management", "வசதி மேலாண்மை"),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 내일 창고 정리를 해야겠어요.", "I should organize the warehouse tomorrow.", "நாளை கிடங்கை ஒழுங்குபடுத்த வேண்டும்."),
            option("listening-question-4-option-2", "② 지금 가서 얼른 준비해 놓을게요.", "I’ll go and prepare it right away.", "இப்போது சென்று உடனே தயாராக வைக்கிறேன்."),
            option("listening-question-4-option-3", "③ 다음에는 더 잘할 수 있을 거예요.", "I think I can do better next time.", "அடுத்த முறை இன்னும் நன்றாகச் செய்ய முடியும்."),
            option("listening-question-4-option-4", "④ 포장 기준서에 있으니까 확인해 보세요.", "It’s in the packaging instructions, so please check.", "பொதியிடல் வழிமுறைகளில் உள்ளது; சரிபார்த்துப் பாருங்கள்."),
        ]),
    question("listening-question-5",
        text("여자가 이어서 할 행동은 무엇입니까?", learnerEnglish="What will the woman do next?", learnerTamil="பெண் அடுத்து என்ன செய்வார்?"),
        options=[
            option("listening-question-5-option-1", "① 제품을 분류합니다.", "Sort the products.", "பொருட்களை வகைப்படுத்துவார்."),
            option("listening-question-5-option-2", "② 물건을 운반합니다.", "Transport the goods.", "பொருட்களை எடுத்துச் செல்வார்."),
            option("listening-question-5-option-3", "③ 방청지를 가지러 갑니다.", "Go to get the rust-proof paper.", "துரு தடுப்புக் காகிதத்தை எடுக்கச் செல்வார்."),
            option("listening-question-5-option-4", "④ 동료에게 포장 작업을 부탁합니다.", "Ask a coworker to do the packaging work.", "சக ஊழியரிடம் பொதியிடும் வேலையைச் செய்யச் சொல்வார்."),
        ]),
]

listening_script = [
    text("1. 여: 오전에 무슨 작업을 했어요? 남: 납품할 물건을 트럭에 실었어요.", learnerEnglish="1. Woman: What work did you do in the morning? Man: I loaded the goods for delivery onto the truck.", learnerTamil="1. பெண்: காலையில் என்ன வேலை செய்தீர்கள்? ஆண்: வழங்க வேண்டிய பொருட்களை லாரியில் ஏற்றினேன்."),
    text("2. 여: 어떻게 상자를 운반했어요?", learnerEnglish="2. Woman: How did you transport the boxes?", learnerTamil="2. பெண்: பெட்டிகளை எப்படிக் கொண்டு சென்றீர்கள்?"),
    text("3. 남: 상자를 차에 옮겨 실으면 될까요? 여: 네, 위험할 수 있으니까 너무 높게 쌓지 않도록 하세요.", learnerEnglish="3. Man: May I move the boxes and load them onto the vehicle? Woman: Yes. It could be dangerous, so do not stack them too high.", learnerTamil="3. ஆண்: பெட்டிகளை வாகனத்திற்கு மாற்றி ஏற்றலாமா? பெண்: ஆம். ஆபத்தாக இருக்கலாம்; ஆகவே அவற்றை மிகவும் உயரமாக அடுக்காதீர்கள்."),
    text("4. 여: 상자와 완충재를 얼마나 준비할까요?", learnerEnglish="4. Woman: How many boxes and how much cushioning material shall I prepare?", learnerTamil="4. பெண்: எத்தனை பெட்டிகளையும் எவ்வளவு திணிப்புப் பொருளையும் தயாரிக்க வேண்டும்?"),
    text("5. 남: 아까 부탁한 방청지 갖다 놓았지요? 여: 죄송해요. 제품을 분류하느라 아직 준비 못 했어요. 남: 곧 포장 작업을 시작해야 되니까 얼른 가져오세요. 여: 네, 바로 가서 준비하겠습니다.", learnerEnglish="5. Man: You brought and put down the rust-proof paper I asked for earlier, right? Woman: I’m sorry. I haven’t prepared it yet because I was sorting the products. Man: We need to start packaging soon, so please bring it quickly. Woman: Yes, I’ll go and prepare it right away.", learnerTamil="5. ஆண்: முன்பு கேட்ட துரு தடுப்புக் காகிதத்தை எடுத்துவந்து வைத்தீர்களா? பெண்: மன்னிக்கவும். பொருட்களை வகைப்படுத்திக் கொண்டிருந்ததால் இன்னும் தயாரிக்கவில்லை. ஆண்: விரைவில் பொதியிடும் வேலையைத் தொடங்க வேண்டும்; ஆகவே சீக்கிரம் எடுத்துவாருங்கள். பெண்: சரி, உடனே சென்று தயாரிக்கிறேன்."),
]
pages.append(page(10, 75,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 75,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 75 EPS-TOPIK listening exercise with all five unanswered questions, picture choices, and written options."),
            audio={"track": 207, "status": "unavailable", "note": unavailable_audio.format(track=207)},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the appropriate answer to the question.", learnerTamil="கேட்டு, வினாவிற்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1’s picture choices are preserved in the source image. Track 207 is unavailable; no answer or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 75,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 75 listening script for all five EPS-TOPIK items; the script is not audio."),
            paragraphs=listening_script),
    ]))

limitations = chapter_content["source"]["limitations"]
book = {
    "chapter": 36,
    "sourceFile": "36.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 66–75. The sidecar preserves the chapter opener and objectives, both complete vocabulary spreads and related-word strips, both grammar rules and all printed exercises, the two conversations and comprehension/speaking prompts, the pronunciation rule and six examples, the useful expression, Korea’s trade article, all three unmarked self-assessment statements, all five reading questions, all five listening questions, and all five printed listening-script items. Tracks 203–207 are marked unavailable because playable recordings were not supplied; no source audio is invented or replaced.",
    "limitations": limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-36.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-36-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-36.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-36-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
