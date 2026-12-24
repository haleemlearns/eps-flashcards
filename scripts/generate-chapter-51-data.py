"""Generate Chapter 51 learner data and its verified source-book sidecar.

Run generate-chapter-51-assets.py against the supplied 51.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-51/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-51"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-24"
SOURCE_FILE = "51.pdf (user-provided source)"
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
            "src": "/images/chapter-51/" + rel,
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
    image_path = f"/images/chapter-51/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 217 and 220.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
# When the last argument of vocab() is given, it holds the printed English gloss and the
# fourth argument holds a clearer learner-support note.
SUPPLY = "Supply Room Items"
TOOLS = "Cleaning Tools"
CART = "Housekeeping Cart"
AMENITY = "Bathroom Amenities"
SUPPLY_RELATED = "Hotel Supply Words"
ROOM = "In the Guest Room"
ITEMS = "Guest Room Items"
CLEANING_RELATED = "Room Care Words"

vocabulary_source = [
    vocab("비품실/린넨실(리넨실)", "bipumsil/rinnensil (rinensil)", "பொருட்கள் சேமிப்பு அறை; துணிகள் வைக்கும் அறை.", "supply room/linen room", SUPPLY, 217,
          "비품실에서 수건을 가져왔어요.", "Bipumsireseo sugeoneul gajyeowasseoyo.", "பொருட்கள் சேமிப்பு அறையிலிருந்து துண்டுகளைக் கொண்டு வந்தேன்.", "I brought towels from the supply room.", "medium"),
    vocab("수건", "sugeon", "துண்டு; துவாலை.", "towel", SUPPLY, 217,
          "욕실에 수건을 두 장 놓으세요.", "Yoksire sugeoneul du jang noeuseyo.", "குளியலறையில் இரண்டு துண்டுகளை வையுங்கள்.", "Please put two towels in the bathroom."),
    vocab("시트", "siteu", "படுக்கை விரிப்பு; பெட்ஷீட்.", "bed sheet", SUPPLY, 217,
          "새 시트는 선반 위에 있어요.", "Sae siteuneun seonban wie isseoyo.", "புதிய படுக்கை விரிப்புகள் அலமாரித் தட்டின் மேல் இருக்கின்றன.", "The new bed sheets are on the shelf."),
    vocab("목욕 가운", "mogyok gaun", "குளியல் அங்கி.", "bathrobe", SUPPLY, 217,
          "목욕 가운을 옷장에 걸어요.", "Mogyok gauneul otjange georeoyo.", "குளியல் அங்கியை அலமாரியில் தொங்கவிடுகிறேன்.", "I hang the bathrobe in the closet."),
    vocab("청소도구함", "cheongsodoguham", "சுத்தம் செய்யும் கருவிகள் வைக்கும் பெட்டி அல்லது அலமாரி.", "cleaning tool box", TOOLS, 217,
          "청소가 끝나면 도구를 청소도구함에 넣으세요.", "Cheongsoga kkeunnamyeon dogureul cheongsodoguhame neoeuseyo.", "சுத்தம் செய்து முடித்ததும் கருவிகளை அதற்கான அலமாரியில் வையுங்கள்.", "When you finish cleaning, put the tools in the cleaning tool box.", "medium"),
    vocab("방향제", "banghyangje", "வாசனைத் தெளிப்பான்; நறுமணப் பொருள்.", "air freshener", TOOLS, 217,
          "이 방향제는 향기가 좋아요.", "I banghyangjeneun hyanggiga joayo.", "இந்த வாசனைத் தெளிப்பானின் மணம் நன்றாக இருக்கிறது.", "This air freshener has a nice scent."),
    vocab("마른걸레", "mareungeolle", "உலர்ந்த துடைப்புத் துணி.", "dry cloth", TOOLS, 217,
          "마른걸레를 두 장 가져오세요.", "Mareungeollereul du jang gajyeooseyo.", "உலர்ந்த துடைப்புத் துணிகள் இரண்டு கொண்டு வாருங்கள்.", "Please bring two dry cloths."),
    vocab("대걸레", "daegeolle", "தரை துடைப்பான்; மாப்.", "mop", TOOLS, 217,
          "대걸레로 복도를 닦았어요.", "Daegeollero bokdoreul dakkasseoyo.", "தரை துடைப்பானால் நடைபாதையைத் துடைத்தேன்.", "I cleaned the hallway with a mop."),
    vocab("플러그를 꽂다/빼다", "peulleogeureul kkotda/ppaeda", "மின்செருகியைச் செருகுதல்/பிடுங்குதல்.", "to plug in/unplug a plug", TOOLS, 217,
          "청소기를 쓰기 전에 플러그를 꽂아요.", "Cheongsogireul sseugi jeone peulleogeureul kkojayo.", "தூசி உறிஞ்சியைப் பயன்படுத்தும் முன் மின்செருகியைச் செருகுகிறேன்.", "I plug it in before I use the vacuum cleaner."),
    vocab("하우스키핑 카트", "hauseukiping kateu", "ஹவுஸ்கீப்பிங் தள்ளுவண்டி; அறைகளைச் சுத்தம் செய்யும் பொருட்களை எடுத்துச் செல்லும் வண்டி.", "housekeeping cart", CART, 217,
          "하우스키핑 카트에 수건을 실었어요.", "Hauseukiping kateue sugeoneul sireosseoyo.", "ஹவுஸ்கீப்பிங் தள்ளுவண்டியில் துண்டுகளை ஏற்றினேன்.", "I loaded towels onto the housekeeping cart.", "medium"),
    vocab("마스터키를 대다/떼다", "maseuteokireul daeda/tteda", "மாஸ்டர் சாவியைப் பூட்டின் மேல் வைத்தல்/எடுத்தல்.", "to tap/remove a master key", CART, 217,
          "마스터키를 대면 문이 열려요.", "Maseuteokireul daemyeon muni yeollyeoyo.", "மாஸ்டர் சாவியைப் பூட்டின் மேல் வைத்தால் கதவு திறக்கும்.", "The door opens when you tap the master key.", "medium"),
    vocab("손잡이", "sonjabi", "கைப்பிடி.", "handle", CART, 217,
          "손잡이를 잡고 문을 여세요.", "Sonjabireul japgo muneul yeoseyo.", "கைப்பிடியைப் பிடித்துக் கதவைத் திறங்கள்.", "Hold the handle and open the door."),
    vocab("생수", "saengsu", "பாட்டில் குடிநீர்.", "bottled water", CART, 217,
          "냉장고에 생수가 세 병 있어요.", "Naengjanggoe saengsuga se byeong isseoyo.", "குளிர்சாதனப் பெட்டியில் மூன்று பாட்டில் குடிநீர் இருக்கிறது.", "There are three bottles of water in the refrigerator."),
    vocab("수거함", "sugeoham", "சேகரிப்புத் தொட்டி.", "collection bin", CART, 217,
          "사용한 수건은 수거함에 넣어요.", "Sayonghan sugeoneun sugeohame neoeoyo.", "பயன்படுத்திய துண்டுகளைச் சேகரிப்புத் தொட்டியில் போடுகிறேன்.", "I put the used towels in the collection bin."),
    vocab("소모품/어메니티", "somopum/eomeniti", "பயன்படுத்தித் தீரும் பொருட்கள்; விருந்தினருக்கு வழங்கும் குளியலறைப் பொருட்கள்.", "consumable/amenity", AMENITY, 217,
          "소모품이 부족하면 더 가져오세요.", "Somopumi bujokhamyeon deo gajyeooseyo.", "பயன்படுத்தித் தீரும் பொருட்கள் போதவில்லை என்றால் இன்னும் கொண்டு வாருங்கள்.", "If there are not enough consumables, please bring more.", "medium"),
    vocab("샴푸", "syampu", "ஷாம்பு.", "shampoo", AMENITY, 217,
          "샴푸로 머리를 감아요.", "Syampuro meorireul gamayo.", "ஷாம்புவால் தலைமுடியைக் கழுவுகிறேன்.", "I wash my hair with shampoo."),
    vocab("린스", "rinseu", "கண்டிஷனர்; தலைமுடியை மென்மையாக்கும் திரவம்.", "(hair) conditioner", AMENITY, 217,
          "샴푸를 한 다음에 린스를 해요.", "Syampureul han daeume rinseureul haeyo.", "ஷாம்பு போட்ட பிறகு கண்டிஷனர் போடுகிறேன்.", "I use conditioner after shampoo."),
    vocab("바디워시", "badiwosi", "உடல் கழுவும் திரவம்.", "body wash", AMENITY, 217,
          "바디워시가 다 떨어졌어요.", "Badiwosiga da tteoreojyeosseoyo.", "உடல் கழுவும் திரவம் தீர்ந்துவிட்டது.", "The body wash has run out."),
    vocab("비누", "binu", "சோப்பு.", "soap", AMENITY, 217,
          "비누로 손을 씻으세요.", "Binuro soneul ssiseuseyo.", "சோப்பால் கைகளைக் கழுவுங்கள்.", "Please wash your hands with soap."),
    vocab("치약", "chiyak", "பற்பசை.", "toothpaste", AMENITY, 217,
          "치약을 새것으로 바꿨어요.", "Chiyageul saegeoseuro bakkwosseoyo.", "பற்பசையைப் புதியதாக மாற்றினேன்.", "I replaced the toothpaste with a new one."),
    vocab("칫솔", "chitsol", "பல் துலக்கி.", "toothbrush", AMENITY, 217,
          "손님이 칫솔을 하나 더 달라고 했어요.", "Sonnimi chitsoreul hana deo dallago haesseoyo.", "விருந்தினர் இன்னொரு பல் துலக்கி கேட்டார்.", "The guest asked for one more toothbrush."),
    vocab("전화선", "jeonhwaseon", "தொலைபேசி வயர்.", "phone cord", SUPPLY_RELATED, 217,
          "전화선이 빠져 있어요.", "Jeonhwaseoni ppajyeo isseoyo.", "தொலைபேசி வயர் கழன்றிருக்கிறது.", "The phone cord is unplugged."),
    vocab("전동식", "jeondongsik", "மின்மோட்டாரால் இயங்கும் வகை.", "motor operated", SUPPLY_RELATED, 217,
          "이 문은 전동식이에요.", "I muneun jeondongsigieyo.", "இந்தக் கதவு மின்மோட்டாரால் இயங்குகிறது.", "This door is motor operated.", "medium"),
    vocab("커튼을 치다", "keoteuneul chida", "திரைச்சீலையை இழுத்து மூடுதல்.", "to draw (close) the curtains", SUPPLY_RELATED, 217,
          "밤에는 커튼을 쳐요.", "Bameneun keoteuneul chyeoyo.", "இரவில் திரைச்சீலையை இழுத்து மூடுகிறேன்.", "I draw the curtains at night.", "easy", "to draw the curtains"),
    vocab("객실", "gaeksil", "விருந்தினர் அறை.", "guest room", ROOM, 220,
          "이 호텔에는 객실이 백 개 있어요.", "I hoteleneun gaeksiri baek gae isseoyo.", "இந்த ஹோட்டலில் நூறு விருந்தினர் அறைகள் இருக்கின்றன.", "This hotel has one hundred guest rooms."),
    vocab("전등", "jeondeung", "மின்விளக்கு.", "light", ROOM, 220,
          "전등이 너무 어두워요.", "Jeondeungi neomu eoduwoyo.", "மின்விளக்கின் வெளிச்சம் மிகவும் குறைவாக இருக்கிறது.", "The light is too dim."),
    vocab("스위치를 켜다/끄다", "seuwichireul kyeoda/kkeuda", "சுவிட்சை இயக்குதல்/அணைத்தல்.", "to turn on/off the switch", ROOM, 220,
          "방에서 나갈 때 스위치를 꺼요.", "Bangeseo nagal ttae seuwichireul kkeoyo.", "அறையிலிருந்து வெளியே போகும்போது சுவிட்சை அணைக்கிறேன்.", "I turn off the switch when I leave the room."),
    vocab("시트를 교체하다", "siteureul gyochehada", "படுக்கை விரிப்பை மாற்றுதல்.", "to change the sheets", ROOM, 220,
          "매일 시트를 교체해요.", "Maeil siteureul gyochehaeyo.", "தினமும் படுக்கை விரிப்பை மாற்றுகிறேன்.", "I change the sheets every day."),
    vocab("이불보", "ibulbo", "போர்வை உறை.", "duvet cover", ROOM, 220,
          "이불보를 세탁했어요.", "Ibulboreul setakhaesseoyo.", "போர்வை உறையைத் துவைத்தேன்.", "I washed the duvet cover."),
    vocab("얼룩", "eolluk", "கறை.", "stain", ROOM, 220,
          "수건에 얼룩이 있어요.", "Sugeone eollugi isseoyo.", "துண்டில் கறை இருக்கிறது.", "There is a stain on the towel."),
    vocab("침대보", "chimdaebo", "கட்டில் விரிப்பு; மெத்தையின் மேல் விரிக்கும் துணி.", "bed sheet", ROOM, 220,
          "침대보를 깔았어요.", "Chimdaeboreul kkarasseoyo.", "கட்டில் விரிப்பை விரித்தேன்.", "I spread the bed sheet."),
    vocab("쓰레기를 줍다", "sseuregireul jupda", "குப்பையைப் பொறுக்குதல்.", "to pick up trash", ROOM, 220,
          "바닥에 있는 쓰레기를 주워요.", "Badage inneun sseuregireul juwoyo.", "தரையில் இருக்கும் குப்பையைப் பொறுக்குகிறேன்.", "I pick up the trash on the floor."),
    vocab("객실 전화기", "gaeksil jeonhwagi", "விருந்தினர் அறைத் தொலைபேசி.", "room phone", ROOM, 220,
          "객실 전화기로 프런트에 전화했어요.", "Gaeksil jeonhwagiro peureonteue jeonhwahaesseoyo.", "விருந்தினர் அறைத் தொலைபேசியில் வரவேற்பு மேசைக்கு அழைத்தேன்.", "I called the front desk on the room phone."),
    vocab("화장대", "hwajangdae", "ஒப்பனை மேசை.", "dressing table", ROOM, 220,
          "화장대 위를 닦았어요.", "Hwajangdae wireul dakkasseoyo.", "ஒப்பனை மேசையின் மேல்பகுதியைத் துடைத்தேன்.", "I wiped the top of the dressing table."),
    vocab("미니바", "miniba", "மினிபார்; அறையில் உள்ள சிறிய குளிர்சாதனப் பெட்டி.", "mini bar", ROOM, 220,
          "미니바에 음료수가 있어요.", "Minibae eumnyosuga isseoyo.", "மினிபாரில் குளிர்பானங்கள் இருக்கின்றன.", "There are drinks in the mini bar."),
    vocab("객실 용품", "gaeksil yongpum", "விருந்தினர் அறைப் பொருட்கள்.", "room amenities", ITEMS, 220,
          "부족한 객실 용품을 채워요.", "Bujokhan gaeksil yongpumeul chaewoyo.", "குறைவாக உள்ள விருந்தினர் அறைப் பொருட்களை நிரப்புகிறேன்.", "I refill the room amenities that are running low.", "medium"),
    vocab("리모컨", "rimokeon", "ரிமோட்.", "remote control", ITEMS, 220,
          "리모컨으로 텔레비전을 켜요.", "Rimokeoneuro tellebijeoneul kyeoyo.", "ரிமோட்டால் தொலைக்காட்சியை இயக்குகிறேன்.", "I turn on the TV with the remote control."),
    vocab("헤어드라이어", "heeodeuraieo", "தலைமுடி உலர்த்தி.", "hair dryer", ITEMS, 220,
          "헤어드라이어로 머리를 말려요.", "Heeodeuraieoro meorireul mallyeoyo.", "தலைமுடி உலர்த்தியால் முடியை உலர்த்துகிறேன்.", "I dry my hair with a hair dryer."),
    vocab("슬리퍼", "seullipeo", "ஸ்லிப்பர்கள்; வீட்டுக்குள் அணியும் செருப்பு.", "slippers", ITEMS, 220,
          "객실에서는 슬리퍼를 신어요.", "Gaeksireseoneun seullipeoreul sineoyo.", "விருந்தினர் அறையில் ஸ்லிப்பர்களை அணிகிறேன்.", "I wear slippers in the guest room."),
    vocab("옷걸이", "otgeori", "துணி மாட்டும் ஹேங்கர்.", "hanger", ITEMS, 220,
          "옷걸이에 재킷을 걸었어요.", "Otgeorie jaekiseul georeosseoyo.", "ஹேங்கரில் ஜாக்கெட்டை மாட்டினேன்.", "I hung the jacket on the hanger."),
    vocab("스낵", "seunaek", "சிற்றுண்டி; நொறுக்குத் தீனி.", "snacks", CLEANING_RELATED, 220,
          "스낵은 테이블 위에 있어요.", "Seunaegeun teibeul wie isseoyo.", "சிற்றுண்டி மேசையின் மேல் இருக்கிறது.", "The snacks are on the table."),
    vocab("DND 카드", "diendi kadeu", "‘தொந்தரவு செய்ய வேண்டாம்’ அட்டை.", "do not disturb card", CLEANING_RELATED, 220,
          "문에 DND 카드가 걸려 있어요.", "Mune diendi kadeuga geollyeo isseoyo.", "கதவில் ‘தொந்தரவு செய்ய வேண்டாம்’ அட்டை தொங்குகிறது.", "There is a do not disturb card hanging on the door.", "medium"),
    vocab("메이드 보고서", "meideu bogoseo", "அறைப் பணியாளர் அறிக்கை.", "maid report", CLEANING_RELATED, 220,
          "청소하기 전에 메이드 보고서를 확인해요.", "Cheongsohagi jeone meideu bogoseoreul hwaginhaeyo.", "சுத்தம் செய்யும் முன் அறைப் பணியாளர் அறிக்கையைச் சரிபார்க்கிறேன்.", "I check the maid report before I clean.", "medium"),
    vocab("메이크업 카드", "meikeueop kadeu", "‘அறையைச் சுத்தம் செய்யவும்’ அட்டை.", "a card asking for the room to be cleaned", CLEANING_RELATED, 220,
          "손님이 문에 메이크업 카드를 걸었어요.", "Sonnimi mune meikeueop kadeureul georeosseoyo.", "விருந்தினர் கதவில் ‘அறையைச் சுத்தம் செய்யவும்’ அட்டையைத் தொங்கவிட்டார்.", "The guest hung the makeup card on the door.", "medium", "makeup card"),
    vocab("가져다 놓다", "gajyeoda nota", "எடுத்துச் சென்று வைத்தல்.", "to place/put down", CLEANING_RELATED, 220,
          "객실에 새 수건을 가져다 놓았어요.", "Gaeksire sae sugeoneul gajyeoda noasseoyo.", "விருந்தினர் அறையில் புதிய துண்டுகளைக் கொண்டு போய் வைத்தேன்.", "I took new towels to the guest room and put them there."),
]

category_descriptions = {
    SUPPLY: "The supply room and three things kept in it, pictured on page 217.",
    TOOLS: "The cleaning tool box, three cleaning items, and using a plug, pictured on page 217.",
    CART: "The housekeeping cart and four labels around it from the page 217 drawing.",
    AMENITY: "The amenities heading and six bathroom items pictured on page 217.",
    SUPPLY_RELATED: "Three useful words printed in the page 217 related-word strip.",
    ROOM: "The guest room and ten labels from the page 220 drawing.",
    ITEMS: "The room amenities heading and four items pictured on page 220.",
    CLEANING_RELATED: "Five useful words printed in the page 220 related-word box.",
}
categories = list(category_descriptions)
category_tags = {
    SUPPLY: "supply-room-items",
    TOOLS: "cleaning-tools",
    CART: "housekeeping-cart",
    AMENITY: "bathroom-amenities",
    SUPPLY_RELATED: "hotel-supply-related-words",
    ROOM: "in-the-guest-room",
    ITEMS: "guest-room-items",
    CLEANING_RELATED: "room-care-related-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch51-v{item_index:03d}",
        "chapter": 51,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-51/vocabulary/items/ch51-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-51", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "completed-action-atdaga-eotdaga",
        "koreanPattern": "-았다가/었다가",
        "tamilTitle": "ஒரு செயல் முடிந்த பிறகு வேறொரு செயல் நடத்தல்: ‘…செய்துவிட்டு, பிறகு…’",
        "beginnerSummaryTamil": "ஒரு செயலை முழுமையாகச் செய்து முடித்த பிறகு வேறொரு செயல் நடப்பதைச் சொல்ல வினைச்சொல்லுடன் -았다가/었다가 சேர்க்கப்படுகிறது. இரண்டாவது செயல் பெரும்பாலும் முதல் செயலுக்கு எதிரானதாக இருக்கும்: போட்டுவிட்டுக் கழற்றுதல், அணைத்துவிட்டு இயக்குதல்.",
        "rules": [
            {
                "titleTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ",
                "formula": "ㅏ, ㅗ → -았다가 · 오다 → 왔다가",
                "explanationTamil": "இறந்தகால வடிவமான 왔- உடன் 다가 சேர்ந்தது என்று நினைவில் கொள்ளலாம்.",
            },
            {
                "titleTamil": "மற்ற உயிரெழுத்துகள்",
                "formula": "ㅓ, ㅜ, ㅣ… → -었다가 · 마시다 → 마셨다가",
                "explanationTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ, ㅗ அல்லாமல் வேறு எழுத்து என்றால் -었다가 சேர்க்கவும்.",
            },
            {
                "titleTamil": "-하다 வினைகள்",
                "formula": "-하다 → -했다가 · 약속하다 → 약속했다가",
                "explanationTamil": "하다 எப்போதும் 했다가 என்று மாறும்.",
            },
            {
                "titleTamil": "முதல் செயலுக்கு எதிரான செயல்",
                "formula": "입다 → 벗다 · 입었다가 벗었어요",
                "explanationTamil": "முதல் செயல் முடிந்து, அதன் நிலை சிறிது நேரம் இருந்த பிறகு அதை மாற்றும் செயல் நடக்கிறது. காலத்தை வாக்கியத்தின் கடைசி வினை காட்டும்.",
            },
        ],
        "examples": [
            {
                "korean": "아시아마트에 갔다가 우연히 고향 사람을 만났어요.",
                "romanization": "Asiamateue gatdaga uyeonhi gohyang sarameul mannasseoyo.",
                "tamilMeaning": "ஆசியா மார்ட்டுக்குச் சென்றபோது அங்கே எதிர்பாராமல் சொந்த ஊர்க்காரரைச் சந்தித்தேன்.",
                "source": "textbook",
                "sourcePage": 218,
            },
            {
                "korean": "추워서 점퍼를 입었다가 더워서 다시 벗었어요.",
                "romanization": "Chuwoseo jeompeoreul ibeotdaga deowoseo dasi beoseosseoyo.",
                "tamilMeaning": "குளிராக இருந்ததால் ஜாக்கெட்டைப் போட்டேன்; பிறகு வெப்பமாக இருந்ததால் மீண்டும் கழற்றிவிட்டேன்.",
                "source": "textbook",
                "sourcePage": 218,
            },
            {
                "korean": "다라 씨와 만날 약속을 했다가 급한 일이 있어서 취소했어요.",
                "romanization": "Dara ssiwa mannal yaksogeul haetdaga geuphan iri isseoseo chwisohaesseoyo.",
                "tamilMeaning": "தாராவைச் சந்திப்பதாக ஏற்பாடு செய்திருந்தேன்; பிறகு அவசர வேலை வந்ததால் ரத்து செய்துவிட்டேன்.",
                "source": "textbook",
                "sourcePage": 218,
            },
        ],
        "tipTamil": "50-ஆம் பாடத்தின் -다가 உடன் குழப்பிக்கொள்ளாதீர்கள்: 가다가 만났어요 என்றால் போகும் வழியில் (செயல் முடிவதற்கு முன்) சந்தித்தேன்; 갔다가 만났어요 என்றால் அங்கே போய்ச் சேர்ந்த பிறகு சந்தித்தேன்.",
        "sourcePages": [218],
    },
    {
        "id": "banmal-non-honorific-speech",
        "koreanPattern": "반말",
        "tamilTitle": "நெருங்கியவர்களிடம் பேசும் சாதாரணப் பேச்சு (பன்மல்)",
        "beginnerSummaryTamil": "நெருங்கிய நண்பர்களிடமும் நம்மைவிட இளையவர்களிடமும், முறைசாராத சூழலில், மரியாதை வடிவம் இல்லாமல் பேசும் பேச்சு 반말. இதை வாக்கியத்தின் கடைசி விகுதியை வைத்து அடையாளம் காணலாம்.",
        "rules": [
            {
                "titleTamil": "தகவல் சொல்லும் வாக்கியம் (평서문)",
                "formula": "-아/어 · 청소해요 → 청소해",
                "explanationTamil": "-아요/어요 வடிவத்திலிருந்து 요-வை நீக்கினால் சாதாரணப் பேச்சு கிடைக்கும்.",
            },
            {
                "titleTamil": "கேள்வி (의문문)",
                "formula": "-아/어, -느냐/(으)냐, -니/(으)니 · 가다 → 가? / 가니?",
                "explanationTamil": "-아/어 உடன் குரலை உயர்த்திக் கேட்கலாம்; அல்லது -니, -냐 போன்ற விகுதிகளைச் சேர்க்கலாம்.",
            },
            {
                "titleTamil": "சேர்ந்து செய்ய அழைத்தல் (청유문)",
                "formula": "-아/어, -자 · 만들다 → 만들자",
                "explanationTamil": "‘செய்யலாம், வா’ என்று அழைக்க -자 சேர்க்கவும். இது -(으)ㅂ시다 வடிவத்தின் சாதாரணப் பேச்சு.",
            },
            {
                "titleTamil": "கட்டளை (명령문)",
                "formula": "-아/어(라) · 교체하세요 → 교체해",
                "explanationTamil": "-아/어 மட்டும் போதும். -아라/어라 சேர்த்தால் கட்டளை இன்னும் நேரடியாக ஒலிக்கும்.",
            },
            {
                "titleTamil": "பெயர்ச்சொல்லுடன்",
                "formula": "받침 ○ → 이야: 비품실이야 · 받침 × → 야: 대걸레야",
                "explanationTamil": "பெயர்ச்சொல்லுடன் 이에요/예요 என்பதற்குப் பதிலாக (이)야 வரும்.",
            },
            {
                "titleTamil": "ஆம், இல்லை",
                "formula": "예 → 응 · 아니요 → 아니",
                "explanationTamil": "ஆம் என்று பதில் சொல்ல 응, இல்லை என்று சொல்ல 아니 பயன்படுத்தவும்.",
            },
        ],
        "examples": [
            {
                "korean": "시트를 새것으로 교체해.",
                "romanization": "Siteureul saegeoseuro gyochehae.",
                "tamilMeaning": "படுக்கை விரிப்பைப் புதியதாக மாற்று.",
                "source": "textbook",
                "sourcePage": 221,
            },
            {
                "korean": "매일 자전거를 타고 회사에 가니?",
                "romanization": "Maeil jajeongeoreul tago hoesae gani?",
                "tamilMeaning": "தினமும் சைக்கிளில் நிறுவனத்திற்குப் போகிறாயா?",
                "source": "textbook",
                "sourcePage": 221,
            },
            {
                "korean": "명절에는 우리집에 모여서 같이 음식을 만들자.",
                "romanization": "Myeongjeoreneun urijibe moyeoseo gachi eumsigeul mandeulja.",
                "tamilMeaning": "பண்டிகை நாளில் எங்கள் வீட்டில் கூடிச் சேர்ந்து உணவு செய்யலாம்.",
                "source": "textbook",
                "sourcePage": 221,
            },
            {
                "korean": "여기는 비품실이야.",
                "romanization": "Yeogineun bipumsiriya.",
                "tamilMeaning": "இது பொருட்கள் சேமிப்பு அறை.",
                "source": "textbook",
                "sourcePage": 221,
            },
            {
                "korean": "이건 대걸레야.",
                "romanization": "Igeon daegeolleya.",
                "tamilMeaning": "இது தரை துடைப்பான்.",
                "source": "textbook",
                "sourcePage": 221,
            },
        ],
        "tipTamil": "மேலதிகாரி, வயதில் மூத்தவர், முதல்முறை சந்திப்பவர் ஆகியோரிடம் 반말 பேசக் கூடாது (29, 31-ஆம் பாடங்கள்). 222-ஆம் பக்க உரையாடலில் மூத்த சக ஊழியர் ஜயாவிடம் 반말 பேசுகிறார்; ஆனால் ஜயா அவருக்கு மரியாதை வடிவத்திலேயே பதில் சொல்கிறார்.",
        "sourcePages": [221],
    },
]

source_limitations = [
    "Tracks 278, 279, 280, 281, and 282 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Fill-in, conversation-completion, sentence-writing, sentence-changing, and matching exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The printed chapter title and page footers spell ‘Accomodation’ with one m. The app title uses the standard spelling ‘Accommodation’; the page 216 source text keeps the printed spelling.",
    "객실 (guest room) is printed twice: in the page 217 related-word strip and as the page 220 heading. It has one flashcard, placed with the page 220 drawing.",
    "The remaining three related words on page 217 and the five related words on page 220 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "시트 and 침대보 are both glossed ‘bed sheet’ in the source, so both keep that Textbook English.",
    "‘Makeup card’ is kept as Textbook English for 메이크업 카드, with ‘a card asking for the room to be cleaned’ added as learner support.",
    "The culture topic is printed as ‘Tourist Spots in Korea’ on page 216 and ‘Korea’s Tourist Attractions’ on page 223. The page 223 English prints ‘is another a great mountain’. Both are kept as printed.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 51,
    "slug": "chapter-51",
    "title": "숙박 서비스",
    "englishTitle": "Accommodation Services",
    "description": "Learn vocabulary for hotel supplies, bathroom amenities, and guest room cleaning, say that one action was finished before another with -았다가/었다가, use non-honorific speech (반말) with close coworkers, and read about Korea's tourist attractions.",
    "heroImage": "/images/chapter-51/hero-accommodation-services.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "살짝 당겼다가 앞으로 밀어 봐.",
        "romanization": "Saljjak danggyeotdaga apeuro mireo bwa.",
        "tamilMeaning": "லேசாக இழுத்துவிட்டு, பிறகு முன்னால் தள்ளிப் பார்.",
        "englishMeaning": "Pull it slightly and then push it forward.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 216–225",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 216–225. The source-book sidecar preserves the opener and objectives, the page 217 supply room, cleaning tool, housekeeping cart, and amenity vocabulary with its unanswered fill-in exercise, the page 220 guest room vocabulary with its unanswered matching exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the tourist attractions article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(216, 226)),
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
    return [f"ch51-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 216,
    text("숙박 서비스", "Accomodation Services", learnerTamil="தங்குமிட சேவைகள்"),
    [
        block("chapter-opening", "chapter-intro", text("숙박 서비스", "Accomodation Services", learnerTamil="தங்குமிட சேவைகள்"), 1, 216,
            source_note="The English title is printed with one m, ‘Accomodation’; it is kept here as printed.",
            illustration=illustration("hero-accommodation-services.webp", "Printed page 216 Chapter 51 opener showing a hotel worker in a white apron beside a housekeeping cart in a hallway, plus two speech bubbles about a cart that does not move."),
            paragraphs=[
                text("문법: -았다가/었다가 · 반말", learnerEnglish="Grammar: -았다가/었다가 · non-honorific speech", learnerTamil="இலக்கணம்: -았다가/었다가 · சாதாரணப் பேச்சு"),
                text("호텔 비품실 물품 관련 어휘", "Vocabulary Related to Hotel Supplies Room Items", learnerTamil="ஹோட்டலின் பொருட்கள் சேமிப்பு அறையில் உள்ள பொருட்கள் தொடர்பான சொற்கள்"),
                text("객실 정비 관련 어휘", "Vocabulary Related to Room Cleaning", learnerTamil="விருந்தினர் அறையைச் சுத்தம் செய்து தயார்படுத்துதல் தொடர்பான சொற்கள்"),
                text("문화와 정보: 한국의 관광지", "Culture & Information: Tourist Spots in Korea", learnerTamil="கலாச்சாரமும் தகவலும்: கொரியாவின் சுற்றுலா இடங்கள்"),
            ],
            examples=[
                text("하우스키핑 카트가 안 움직여.", learnerEnglish="The housekeeping cart isn't moving.", learnerTamil="ஹவுஸ்கீப்பிங் தள்ளுவண்டி நகரவில்லை."),
                text("살짝 당겼다가 앞으로 밀어 봐.", learnerEnglish="Pull it slightly and then push it forward.", learnerTamil="லேசாக இழுத்துவிட்டு, பிறகு முன்னால் தள்ளிப் பார்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 216,
            paragraphs=[
                text("객실 정비 업무와 관련한 대화를 할 수 있다.", "Can engage in conversations related to room cleaning tasks.", learnerTamil="விருந்தினர் அறையைச் சுத்தம் செய்யும் வேலை தொடர்பாக உரையாட முடியும்."),
                text("객실 정비 중 발생한 문제점에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about problems encountered during room cleaning.", learnerTamil="விருந்தினர் அறையைச் சுத்தம் செய்யும்போது ஏற்பட்ட பிரச்சினைகளைப் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

CHOOSE_WORDS = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(2, 217,
    text("어휘 1 · 호텔 비품실 물품 관련 어휘", "VOCABULARY 1 · Hotel Supplies Room Items", learnerTamil="சொற்கள் 1 · ஹோட்டலின் பொருட்கள் சேமிப்பு அறையில் உள்ள பொருட்கள்"),
    [
        block("supply-room-and-tools-vocabulary", "vocabulary", text("비품실/린넨실(리넨실) · 청소도구함", "supply room/linen room · cleaning tool box", learnerTamil="பொருட்கள் சேமிப்பு அறை · சுத்தம் செய்யும் கருவிகள் வைக்கும் அலமாரி"), 2, 217,
            source_note="The first card of each group shows the whole headed drawing.",
            illustration=illustration("vocabulary/supply-room-and-cleaning-tools.webp", "Printed page 217 two labeled drawings: a supply room with towels, bed sheets, and bathrobes, and a cleaning tool box with an air freshener, dry cloths, a mop, and a vacuum cleaner beside a socket."),
            vocabularyIds=vocabulary_ids(1, 9)),
        block("housekeeping-cart-and-amenities-vocabulary", "vocabulary", text("하우스키핑 카트 · 소모품/어메니티", "housekeeping cart · consumable/amenity", learnerTamil="ஹவுஸ்கீப்பிங் தள்ளுவண்டி · விருந்தினருக்கு வழங்கும் குளியலறைப் பொருட்கள்"), 2, 217,
            illustration=illustration("vocabulary/housekeeping-cart-and-amenities.webp", "Printed page 217 labeled drawing of a worker with a housekeeping cart tapping a master key at door 401, beside six labeled amenities, with a strip of four related words below."),
            vocabularyIds=vocabulary_ids(10, 21)),
        block("hotel-supplies-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 217,
            source_note="The blue strip prints four related words: 전화선, 객실, 전동식, and 커튼을 치다. 객실 is also the page 220 heading, so its card is shown with page 220.",
            vocabularyIds=vocabulary_ids(22, 24)),
        block("hotel-supplies-sentence-practice", "activity", CHOOSE_WORDS, 2, 217,
            illustration=illustration("practice/hotel-supplies-sentences.webp", "Printed page 217 four-item word bank and four sentences, each with one unanswered blank."),
            paragraphs=[text("비품실 · 방향제 · 마른걸레 · 하우스키핑 카트", learnerEnglish="Word bank: supply room · air freshener · dry cloth · housekeeping cart", learnerTamil="சொற்கள்: பொருட்கள் சேமிப்பு அறை · வாசனைத் தெளிப்பான் · உலர்ந்த துடைப்புத் துணி · ஹவுஸ்கீப்பிங் தள்ளுவண்டி")],
            activities=[activity("hotel-supplies-sentence-completion", "open-response", CHOOSE_WORDS,
                questions=[
                    question("hotel-supplies-sentence-1", text(f"(1) 방에 냄새가 나니까 청소한 후에 {BLANK}을/를 꼭 뿌려 주세요.", learnerEnglish=f"(1) The room smells, so be sure to spray {BLANK} after cleaning.", learnerTamil=f"(1) அறையில் துர்நாற்றம் வருவதால், சுத்தம் செய்த பிறகு {BLANK} கட்டாயம் தெளியுங்கள்.")),
                    question("hotel-supplies-sentence-2", text(f"(2) 객실 청소에 필요한 물품은 {BLANK}에 있어요.", learnerEnglish=f"(2) The items needed for cleaning the guest rooms are in the {BLANK}.", learnerTamil=f"(2) விருந்தினர் அறையைச் சுத்தம் செய்யத் தேவையான பொருட்கள் {BLANK} இல் இருக்கின்றன.")),
                    question("hotel-supplies-sentence-3", text(f"(3) 욕실 물청소 후에는 바닥이 미끄러우니까 꼭 {BLANK}(으)로 닦아 주세요.", learnerEnglish=f"(3) The floor is slippery after washing the bathroom with water, so be sure to wipe it with a {BLANK}.", learnerTamil=f"(3) குளியலறையைத் தண்ணீரால் கழுவிய பிறகு தரை வழுக்கும் என்பதால், கட்டாயம் {BLANK} ஆல் துடையுங்கள்.")),
                    question("hotel-supplies-sentence-4", text(f"(4) 청소용품, 수건, 생수, 휴지를 싣고 객실에 갈 때 {BLANK}을/를 사용하세요.", learnerEnglish=f"(4) Use the {BLANK} when you load cleaning supplies, towels, bottled water, and tissue and go to the guest rooms.", learnerTamil=f"(4) சுத்தம் செய்யும் பொருட்கள், துண்டுகள், பாட்டில் குடிநீர், டிஷ்யூ ஆகியவற்றை ஏற்றிக்கொண்டு விருந்தினர் அறைக்குச் செல்லும்போது {BLANK} பயன்படுத்துங்கள்.")),
                ],
                note="All four blanks remain unanswered.")]),
    ]))

COMPLETE_CONVERSATIONS = text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")
COMPLETE_SENTENCES = text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(3, 218,
    text("문법 1 · -았다가/었다가", "GRAMMAR 1 · -았다가/었다가", learnerTamil="இலக்கணம் 1 · -았다가/었다가"),
    [
        block("atdaga-eotdaga-grammar", "grammar", text(korean="-았다가/었다가", learnerEnglish="Grammar: -았다가/었다가", learnerTamil="ஒரு செயல் முடிந்த பிறகு வேறொரு செயல் நடந்ததைக் காட்டும் -았다가/었다가"), 3, 218,
            illustration=illustration("grammar/atdaga-pattern.webp", "Printed page 218 explanation of -았다가/었다가 in Korean and English, with a three-row table and three example sentences."),
            paragraphs=[
                text("‘-았다가/었다가’는 동사에 붙어 어떤 행위가 끝난 후에 다른 행위가 이루어졌음을 나타낸다.", "‘-았다가/었다가’ is attached to a verb to indicate that after one action is completed, another action occurs.", learnerTamil="‘-았다가/었다가’ வினைச்சொல்லுடன் சேர்ந்து, ஒரு செயல் முடிந்த பிறகு வேறொரு செயல் நடந்ததைக் காட்டுகிறது."),
                text("ㅏ, ㅗ: -았다가 (오다 → 왔다가)\nㅓ, ㅜ, ㅣ…: -었다가 (마시다 → 마셨다가)\n-하다: -했다가 (약속하다 → 약속했다가)", learnerEnglish="Use -았다가 after ㅏ or ㅗ, -었다가 after ㅓ, ㅜ, ㅣ and other vowels, and -했다가 for -하다 verbs.", learnerTamil="ㅏ, ㅗ-க்குப் பின் -았다가; ㅓ, ㅜ, ㅣ போன்றவற்றுக்குப் பின் -었다가; -하다 இல் முடியும் வினைகளுக்கு -했다가."),
            ],
            examples=[
                text("아시아마트에 갔다가 우연히 고향 사람을 만났어요.", learnerEnglish="I went to Asia Mart and happened to meet someone from my hometown.", learnerTamil="ஆசியா மார்ட்டுக்குச் சென்றபோது அங்கே எதிர்பாராமல் சொந்த ஊர்க்காரரைச் சந்தித்தேன்."),
                text("추워서 점퍼를 입었다가 더워서 다시 벗었어요.", learnerEnglish="I was cold, so I put on a jacket, but then I got hot and took it off again.", learnerTamil="குளிராக இருந்ததால் ஜாக்கெட்டைப் போட்டேன்; பிறகு வெப்பமாக இருந்ததால் மீண்டும் கழற்றிவிட்டேன்."),
                text("다라 씨와 만날 약속을 했다가 급한 일이 있어서 취소했어요.", learnerEnglish="I made plans to meet Dara, but then something urgent came up, so I canceled.", learnerTamil="தாராவைச் சந்திப்பதாக ஏற்பாடு செய்திருந்தேன்; பிறகு அவசர வேலை வந்ததால் ரத்து செய்துவிட்டேன்."),
            ]),
        block("atdaga-conversation-practice", "activity", COMPLETE_CONVERSATIONS, 3, 218,
            illustration=illustration("practice/atdaga-conversations.webp", "Printed page 218 one completed example and three short conversations, each with one unanswered blank and a verb in brackets."),
            examples=[text("가: 고향에 갔다고 들었는데 안 갔어요?\n나: 고향에 갔다가 지난주에 돌아왔어요. (가다)", learnerEnglish="A: I heard you went to your hometown. Didn't you go?\nB: I went to my hometown and came back last week. (go)", learnerTamil="அ: சொந்த ஊருக்குப் போனீர்கள் என்று கேள்விப்பட்டேன்; போகவில்லையா?\nஆ: சொந்த ஊருக்குப் போய்விட்டுக் கடந்த வாரம் திரும்பி வந்தேன். (போதல்)")],
            activities=[activity("atdaga-conversation-completion", "open-response", COMPLETE_CONVERSATIONS,
                questions=[
                    question("atdaga-conversation-1", text(f"(1) 가: 객실 텔레비전 전원이 안 켜져요.\n나: 플러그를 {BLANK} 다시 꽂아 보세요. (빼다)", learnerEnglish=f"(1) A: The guest room TV won't turn on.\nB: Try {BLANK} the plug and plugging it in again. (unplug)", learnerTamil=f"(1) அ: விருந்தினர் அறைத் தொலைக்காட்சி இயங்கவில்லை.\nஆ: மின்செருகியை {BLANK} மீண்டும் செருகிப் பாருங்கள். (பிடுங்குதல்)")),
                    question("atdaga-conversation-2", text(f"(2) 가: 이 마스터키는 어떻게 사용해요?\n나: 손잡이 위쪽에 {BLANK} 떼면 돼요. (대다)", learnerEnglish=f"(2) A: How do I use this master key?\nB: You {BLANK} above the handle and then take it off. (tap)", learnerTamil=f"(2) அ: இந்த மாஸ்டர் சாவியை எப்படிப் பயன்படுத்துவது?\nஆ: கைப்பிடியின் மேல்பக்கத்தில் {BLANK} எடுத்தால் போதும். (தொடும்படி வைத்தல்)")),
                    question("atdaga-conversation-3", text(f"(3) 가: 하우스키핑 카트가 안 움직여요.\n나: {BLANK} 밀면 움직일 거예요. (당기다)", learnerEnglish=f"(3) A: The housekeeping cart isn't moving.\nB: It will move if you {BLANK} and then push. (pull)", learnerTamil=f"(3) அ: ஹவுஸ்கீப்பிங் தள்ளுவண்டி நகரவில்லை.\nஆ: {BLANK} தள்ளினால் நகரும். (இழுத்தல்)")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
        block("atdaga-sentence-practice", "activity", COMPLETE_SENTENCES, 3, 218,
            illustration=illustration("practice/atdaga-sentences.webp", "Printed page 218 one completed example and three phrase boxes, each beside a short conversation with an unanswered line."),
            examples=[text("객실에 올라가다 / 내려오다\n가: 왜 객실에 안 올라갔어요?\n나: 열쇠를 두고 가서 객실에 올라갔다가 내려왔어요.", learnerEnglish="go up to the guest room / come down\nA: Why didn't you go up to the guest room?\nB: I left the key behind, so I went up to the room and came back down.", learnerTamil="விருந்தினர் அறைக்கு மேலே போதல் / கீழே வருதல்\nஅ: ஏன் விருந்தினர் அறைக்கு மேலே போகவில்லை?\nஆ: சாவியை எடுக்காமல் போனதால், அறைக்கு மேலே போய்விட்டுக் கீழே வந்தேன்.")],
            activities=[activity("atdaga-sentence-completion", "open-response", COMPLETE_SENTENCES,
                questions=[
                    question("atdaga-sentence-1", text(f"(1) 에어컨을 켜다 / 끄다\n가: 청소하기 전에 에어컨을 켜 봤어요?\n나: 네, 잘 작동하는지 확인하려고 {BLANK}.", learnerEnglish=f"(1) turn on the air conditioner / turn it off\nA: Did you try turning on the air conditioner before cleaning?\nB: Yes, to check whether it works well, {BLANK}.", learnerTamil=f"(1) குளிரூட்டியை இயக்குதல் / அணைத்தல்\nஅ: சுத்தம் செய்யும் முன் குளிரூட்டியை இயக்கிப் பார்த்தீர்களா?\nஆ: ஆம், நன்றாக இயங்குகிறதா என்று சரிபார்க்க {BLANK}.")),
                    question("atdaga-sentence-2", text(f"(2) 커튼을 열다 / 다시 치다\n가: 청소 마치고 객실 커튼을 쳤어요?\n나: 네, 청소할 때 {BLANK}.", learnerEnglish=f"(2) open the curtains / draw them again\nA: Did you draw the curtains in the guest room after cleaning?\nB: Yes, when I was cleaning, {BLANK}.", learnerTamil=f"(2) திரைச்சீலையைத் திறத்தல் / மீண்டும் மூடுதல்\nஅ: சுத்தம் செய்து முடித்ததும் விருந்தினர் அறையின் திரைச்சீலையை மூடினீர்களா?\nஆ: ஆம், சுத்தம் செய்யும்போது {BLANK}.")),
                    question("atdaga-sentence-3", text(f"(3) 시트를 수거함에 넣다 / 다시 꺼내다\n가: 왜 수거함에서 시트를 다시 꺼냈어요?\n나: 손님이 잃어버린 물건이 있는지 확인하려고 {BLANK}.", learnerEnglish=f"(3) put the sheets in the collection bin / take them out again\nA: Why did you take the sheets out of the collection bin again?\nB: To check whether there was anything the guest had lost, {BLANK}.", learnerTamil=f"(3) படுக்கை விரிப்பைச் சேகரிப்புத் தொட்டியில் போடுதல் / மீண்டும் வெளியே எடுத்தல்\nஅ: ஏன் சேகரிப்புத் தொட்டியிலிருந்து படுக்கை விரிப்பை மீண்டும் எடுத்தீர்கள்?\nஆ: விருந்தினர் தொலைத்த பொருள் இருக்கிறதா என்று சரிபார்க்க {BLANK}.")),
                ],
                note="Only the printed example is complete; the other three answer lines remain blank.")]),
    ]))

pages.append(page(4, 219,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Using the new housekeeping cart", learnerTamil="உரையாடல் 1 · புதிய ஹவுஸ்கீப்பிங் தள்ளுவண்டியைப் பயன்படுத்துதல்"),
    [
        block("motor-operated-cart-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 219,
            source_note="Printed audio track 278; no playable recording was supplied or found.",
            illustration=illustration("conversation/motor-operated-cart-dialogue.webp", "Printed page 219 conversation between a manager and Jaya about a housekeeping cart that does not move, with a photo of a hotel worker beside a cart."),
            audio=unavailable_audio(278),
            dialogue=[
                turn("실장님", "Manager", "오늘부터 연휴 시작이라서 예약한 손님이 많아요. 객실 청소에 신경 써 주세요. 그럼 청소 시작하세요.", "Starting today we have a lot of guests checking in for the holidays, so please pay extra attention when cleaning the rooms. Now, let's begin cleaning.", "இன்று முதல் நீண்ட விடுமுறை தொடங்குவதால் முன்பதிவு செய்த விருந்தினர்கள் நிறையப் பேர் இருக்கிறார்கள். விருந்தினர் அறைகளைச் சுத்தம் செய்வதில் கூடுதல் கவனம் செலுத்துங்கள். சரி, சுத்தம் செய்யத் தொடங்குங்கள்."),
                turn("자야", "Jaya", "네, 알겠습니다.", "Yes, understood.", "சரி, புரிந்தது."),
                turn("실장님", "Manager", "자야 씨, 무슨 문제가 있어요? 왜 청소하러 안 가요?", "Jaya, is there a problem? Why aren't you going to clean?", "ஜயா, ஏதாவது பிரச்சினையா? ஏன் சுத்தம் செய்யப் போகவில்லை?"),
                turn("자야", "Jaya", "하우스키핑 카트가 안 움직여서요.", "The housekeeping cart isn't moving.", "ஹவுஸ்கீப்பிங் தள்ளுவண்டி நகரவில்லை, அதனால்தான்."),
                turn("실장님", "Manager", "아, 이번에 바뀐 하우스키핑 카트는 전동식이에요. 그래서 이 버튼을 눌렀다가 떼어야 작동해요. 한번 해 보세요.", "Oh, the new housekeeping carts are motor operated. So you need to press this button and then release it for it to work. Try it.", "ஓ, இந்த முறை மாற்றிய ஹவுஸ்கீப்பிங் தள்ளுவண்டி மின்மோட்டாரால் இயங்குவது. அதனால் இந்தப் பொத்தானை அழுத்திவிட்டுக் கையை எடுத்தால்தான் இயங்கும். ஒருமுறை செய்து பாருங்கள்."),
                turn("자야", "Jaya", "네, 그렇게 하니까 되네요. 감사합니다. 그럼 청소하러 가겠습니다.", "Yes, it works now. Thank you. I'll start cleaning now.", "ஆம், அப்படிச் செய்தால் இயங்குகிறது. நன்றி. சரி, சுத்தம் செய்யப் போகிறேன்."),
            ]),
        block("motor-operated-cart-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 219,
            illustration=illustration("practice/motor-operated-cart-answer-me.webp", "Printed page 219 two unanswered comprehension questions about why Jaya did not go to clean and how the new cart is used."),
            activities=[activity("motor-operated-cart-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("motor-operated-cart-question-1", text("자야 씨는 왜 청소하러 안 갔어요?", "Why didn't Jaya go to clean?", learnerTamil="ஜயா ஏன் சுத்தம் செய்யப் போகவில்லை?")),
                    question("motor-operated-cart-question-2", text("이번에 바뀐 하우스키핑 카트는 어떻게 사용해요?", "How do they use the new housekeeping cart?", learnerTamil="இந்த முறை மாற்றிய ஹவுஸ்கீப்பிங் தள்ளுவண்டியை எப்படிப் பயன்படுத்த வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("room-problem-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 219,
            illustration=illustration("practice/room-problem-speaking.webp", "Printed page 219 completed sample dialogue and two speaking cue sets, beside a drawing of a worker on the phone reporting an air conditioner problem."),
            examples=[text("가: 301호 에어컨이 고장난 것 같아요. 찬바람이 안 나와요.\n나: 전원을 껐다가 다시 켜 보세요.\n가: 네. 해 보고 안 되면 다시 전화드릴게요.", learnerEnglish="A: I think the air conditioner in room 301 is broken. No cold air is coming out.\nB: Try turning the power off and then on again.\nA: Okay. I'll try it, and if it doesn't work, I'll call again.", learnerTamil="அ: 301-ஆம் எண் அறையின் குளிரூட்டி பழுதாகிவிட்டது போலிருக்கிறது. குளிர்ந்த காற்று வரவில்லை.\nஆ: மின்சாரத்தை அணைத்துவிட்டு மீண்டும் இயக்கிப் பாருங்கள்.\nஅ: சரி. செய்து பார்க்கிறேன்; இயங்கவில்லை என்றால் மீண்டும் அழைக்கிறேன்.")],
            activities=[activity("room-problem-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("에어컨, 찬바람이 안 나오다, 전원을 끄다, 다시 켜다", learnerEnglish="air conditioner, no cold air comes out, turn off the power, turn it on again", learnerTamil="குளிரூட்டி, குளிர்ந்த காற்று வராமல் இருத்தல், மின்சாரத்தை அணைத்தல், மீண்டும் இயக்குதல்"),
                    text("전화기, 이상한 소리가 나다, 전화선을 빼다, 다시 꽂다", learnerEnglish="telephone, it makes a strange sound, unplug the phone cord, plug it in again", learnerTamil="தொலைபேசி, வித்தியாசமான சத்தம் வருதல், தொலைபேசி வயரைப் பிடுங்குதல், மீண்டும் செருகுதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("sino-korean-rieul-as-nieun-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 219,
            source_note="Printed audio track 279; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/sino-korean-rieul-as-nieun.webp", "Printed page 219 pronunciation rule for ㄹ said as ㄴ in three-syllable Sino-Korean words, with six example words and their pronunciation in brackets."),
            audio=unavailable_audio(279),
            paragraphs=[text("3음절 한자어에서 앞의 두 음절이 단독으로 쓰이는 낱말들은 세 번째 음절의 ‘ㄹ’를 [ㄴ]로 발음한다.", "In three-syllable Sino-Korean words, if the first two syllables can stand alone together, the ‘ㄹ’ in the third syllable is pronounced as [ㄴ].", learnerTamil="மூன்று அசைகள் கொண்ட சீன-கொரியச் சொற்களில், முதல் இரண்டு அசைகளும் தனிச் சொல்லாகப் பயன்படுமானால், மூன்றாவது அசையின் ‘ㄹ’ [ㄴ] என்று உச்சரிக்கப்படுகிறது.")],
            examples=[
                text("(1) 생산량[생산냥], 의견란[의견난], 결단력[결딴녁]", learnerEnglish="production volume, comment section, decisiveness", learnerTamil="உற்பத்தி அளவு, கருத்து எழுதும் பகுதி, முடிவெடுக்கும் திறன்"),
                text("(2) 입원료[이붠뇨], 공권력[공꿘녁], 상견례[상견네]", learnerEnglish="hospitalization fee, governmental authority, formal meeting between the families before a wedding", learnerTamil="மருத்துவமனையில் தங்கும் கட்டணம், அரசு அதிகாரம், திருமணத்திற்கு முன் இரு குடும்பங்களும் முறையாகச் சந்தித்தல்"),
            ]),
    ]))

RELATED_ITEMS = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்.")
pages.append(page(5, 220,
    text("어휘 2 · 객실 정비 관련 어휘", "VOCABULARY 2 · Room Cleaning", learnerTamil="சொற்கள் 2 · விருந்தினர் அறையைச் சுத்தம் செய்து தயார்படுத்துதல்"),
    [
        block("guest-room-vocabulary", "vocabulary", text("객실 · 객실 용품", "guest room · room amenities", learnerTamil="விருந்தினர் அறை · விருந்தினர் அறைப் பொருட்கள்"), 5, 220,
            source_note="The first card shows the whole guest room drawing; the 객실 용품 card shows the whole room amenities box.",
            illustration=illustration("vocabulary/guest-room-and-amenities.webp", "Printed page 220 labeled drawing of two workers cleaning a guest room, above photos of a remote control, a hair dryer, slippers, and hangers, with a box of five related words."),
            vocabularyIds=vocabulary_ids(25, 40)),
        block("room-cleaning-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 220,
            source_note="The blue box beside the room amenities contains five related words.",
            vocabularyIds=vocabulary_ids(41, 45)),
        block("room-cleaning-matching-practice", "activity", RELATED_ITEMS, 5, 220,
            illustration=illustration("practice/room-cleaning-matching.webp", "Printed page 220 four room cleaning words to match with four descriptions; none is connected."),
            activities=[activity("room-cleaning-matching", "matching", RELATED_ITEMS,
                prompt_items=[
                    text("(1) DND 카드", learnerEnglish="(1) do not disturb card", learnerTamil="(1) ‘தொந்தரவு செய்ய வேண்டாம்’ அட்டை"),
                    text("(2) 메이드 보고서", learnerEnglish="(2) maid report", learnerTamil="(2) அறைப் பணியாளர் அறிக்கை"),
                    text("(3) 객실 미니바", learnerEnglish="(3) guest room mini bar", learnerTamil="(3) விருந்தினர் அறை மினிபார்"),
                    text("(4) 메이크업 카드", learnerEnglish="(4) makeup card", learnerTamil="(4) மேக்கப் கார்டு"),
                    text("객실 청소나 서비스를 요청할 때 사용해요.", learnerEnglish="You use it to ask for room cleaning or service.", learnerTamil="அறையைச் சுத்தம் செய்யவோ சேவையோ கேட்கும்போது பயன்படுத்துகிறார்கள்."),
                    text("객실 청소나 서비스를 거절할 때 사용해요.", learnerEnglish="You use it to refuse room cleaning or service.", learnerTamil="அறையைச் சுத்தம் செய்வதையோ சேவையையோ வேண்டாம் என்று சொல்லும்போது பயன்படுத்துகிறார்கள்."),
                    text("객실에 필요한 물품의 이름과 수량이 적힌 종이예요.", learnerEnglish="It is a sheet of paper with the names and quantities of the items needed in the guest room.", learnerTamil="விருந்தினர் அறைக்குத் தேவையான பொருட்களின் பெயரும் எண்ணிக்கையும் எழுதப்பட்ட தாள்."),
                    text("주류, 스낵 등 판매용 물품이 보관된 객실의 작은 냉장고 또는 그것들이 진열된 선반이에요.", learnerEnglish="It is a small refrigerator in the guest room that holds items for sale such as alcohol and snacks, or a shelf where they are displayed.", learnerTamil="மதுபானம், சிற்றுண்டி போன்ற விற்பனைப் பொருட்கள் வைக்கப்பட்டுள்ள, விருந்தினர் அறையில் உள்ள சிறிய குளிர்சாதனப் பெட்டி அல்லது அவை அடுக்கப்பட்ட அலமாரித் தட்டு."),
                ],
                note="The four terms and four descriptions are printed in source order; no matching lines are drawn and no matches are assigned.")]),
    ]))

CHANGE_SENTENCES = text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்.")
PICTURE_SPEAKING = text("그림을 보고 [보기]와 같이 말해 보세요.", "Look at the pictures and practice speaking as shown in the example.", learnerTamil="படங்களைப் பார்த்து, எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்.")
pages.append(page(6, 221,
    text("문법 2 · 반말", "GRAMMAR 2 · 반말", learnerEnglish="Non-honorific speech", learnerTamil="இலக்கணம் 2 · சாதாரணப் பேச்சு"),
    [
        block("banmal-grammar", "grammar", text(korean="반말", learnerEnglish="Grammar: non-honorific speech (banmal)", learnerTamil="நெருங்கியவர்களிடம் பேசும் சாதாரணப் பேச்சு"), 6, 221,
            source_note="The English explanation begins with a lowercase ‘non-honorific’; it is kept as printed.",
            illustration=illustration("grammar/banmal.webp", "Printed page 221 explanation of non-honorific speech in Korean and English, with a table of endings for four sentence types, five examples, a note on nouns, and a tip on 응 and 아니."),
            paragraphs=[
                text("반말은 비격식적 상황에서 아랫사람이나 친근한 관계의 사람에게 높이려는 의도가 없이 쓰는 말로, 일반적으로 종결어미에 의해 구별된다. ‘-아/어, -느냐/(으)냐, -니/(으)니, -자, -아/어(라)’ 등이 반말 종결어미이다.", "non-honorific speech (banmal) is used in informal situations, usually between close acquaintances or when addressing someone younger or of lower status without the intention of elevating them. It is generally distinguished by sentence endings, such as ‘-아/어, -느냐/(으)냐, -니/(으)니, -자, -아/어(라).’", learnerTamil="சாதாரணப் பேச்சு (பன்மல்) என்பது முறைசாராத சூழலில், இளையவர்களிடமோ நெருங்கியவர்களிடமோ, உயர்த்திப் பேசும் எண்ணம் இல்லாமல் பயன்படுத்தும் பேச்சு. பொதுவாக இதை வாக்கியத்தின் கடைசி விகுதியால் அடையாளம் காணலாம். ‘-아/어, -느냐/(으)냐, -니/(으)니, -자, -아/어(라)’ போன்றவை அந்த விகுதிகள்."),
                text("평서문: -아/어\n의문문: -아/어, -느냐/(으)냐, -니/(으)니\n청유문: -아/어, -자\n명령문: -아/어(라)", learnerEnglish="Statement: -아/어\nQuestion: -아/어, -느냐/(으)냐, -니/(으)니\nSuggestion: -아/어, -자\nCommand: -아/어(라)", learnerTamil="தகவல் சொல்லும் வாக்கியம்: -아/어\nகேள்வி: -아/어, -느냐/(으)냐, -니/(으)니\nசேர்ந்து செய்ய அழைத்தல்: -아/어, -자\nகட்டளை: -아/어(라)"),
                text("※ 명사와 함께 사용될 때는 ‘(이)야’의 형태가 된다.", "When used with a noun, formal ‘이에요/예요’ takes the form ‘(이)야’.", learnerTamil="※ பெயர்ச்சொல்லுடன் வரும்போது, ‘이에요/예요’ என்பது ‘(이)야’ என்ற வடிவமாக மாறும்."),
                text("Tip: 응, 아니\n격식체에서 사용하는 ‘예/아니요’에 대응한다. 상대방이 묻는 말에 긍정적으로 대답할 때는 ‘응’, 부정적으로 대답할 때는 ‘아니’를 사용한다.", "‘응/아니’ correspond to the formal expressions ‘예/아니요’. When responding affirmatively, use ‘응’, and when responding negatively, use ‘아니’.", learnerTamil="குறிப்பு: ‘응/아니’ என்பவை மரியாதைப் பேச்சில் வரும் ‘예/아니요’ என்பவற்றுக்கு இணையானவை. கேட்டதற்கு ஆம் என்று பதில் சொல்ல ‘응’, இல்லை என்று சொல்ல ‘아니’ பயன்படுத்துகிறார்கள்."),
            ],
            examples=[
                text("시트를 새것으로 교체해.", learnerEnglish="Change the sheet to a new one.", learnerTamil="படுக்கை விரிப்பைப் புதியதாக மாற்று."),
                text("매일 자전거를 타고 회사에 가니?", learnerEnglish="Do you go to work by bicycle every day?", learnerTamil="தினமும் சைக்கிளில் நிறுவனத்திற்குப் போகிறாயா?"),
                text("명절에는 우리집에 모여서 같이 음식을 만들자.", learnerEnglish="Let's get together at our house on the holiday and make food together.", learnerTamil="பண்டிகை நாளில் எங்கள் வீட்டில் கூடிச் சேர்ந்து உணவு செய்யலாம்."),
                text("여기는 비품실이야.", learnerEnglish="Noun example: This is the supply room.", learnerTamil="பெயர்ச்சொல் எடுத்துக்காட்டு: இது பொருட்கள் சேமிப்பு அறை."),
                text("이건 대걸레야.", learnerEnglish="Noun example: This is a mop.", learnerTamil="பெயர்ச்சொல் எடுத்துக்காட்டு: இது தரை துடைப்பான்."),
                text("가: 내일은 늦지 마.\n나: 응, 일찍 올게.", learnerEnglish="Tip example: A: Don't be late tomorrow.\nB: Okay, I'll come early.", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: அ: நாளைக்குத் தாமதமாக வராதே.\nஆ: சரி, சீக்கிரம் வருகிறேன்."),
                text("가: 전원을 켰어?\n나: 아니, 안 켰어.", learnerEnglish="Tip example: A: Did you turn on the power?\nB: No, I didn't.", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: அ: மின்சாரத்தை இயக்கினாயா?\nஆ: இல்லை, இயக்கவில்லை."),
            ]),
        block("banmal-sentence-practice", "activity", CHANGE_SENTENCES, 6, 221,
            illustration=illustration("practice/banmal-sentences.webp", "Printed page 221 one completed example and four polite sentences, each followed by a blank answer line."),
            examples=[text("자야 씨는 객실에서 청소해요. ➡ 자야는 객실에서 청소해.", learnerEnglish="Jaya is cleaning in the guest room. (polite) ➡ Jaya is cleaning in the guest room. (non-honorific)", learnerTamil="ஜயா விருந்தினர் அறையில் சுத்தம் செய்கிறார். ➡ ஜயா விருந்தினர் அறையில் சுத்தம் செய்கிறாள்.")],
            activities=[activity("banmal-sentence-changes", "open-response", CHANGE_SENTENCES,
                questions=[
                    question("banmal-sentence-1", text(f"(1) 슬리퍼와 목욕 가운은 어디에 둡니까?\n➡ {BLANK}?", learnerEnglish=f"(1) Where do you put the slippers and bathrobes?\n➡ {BLANK}?", learnerTamil=f"(1) ஸ்லிப்பர்களையும் குளியல் அங்கிகளையும் எங்கே வைக்கிறீர்கள்?\n➡ {BLANK}?")),
                    question("banmal-sentence-2", text(f"(2) 청소하기 전에 객실 스위치를 전부 켜세요.\n➡ {BLANK}.", learnerEnglish=f"(2) Turn on all the switches in the guest room before cleaning.\n➡ {BLANK}.", learnerTamil=f"(2) சுத்தம் செய்யும் முன் விருந்தினர் அறையின் சுவிட்சுகள் அனைத்தையும் இயக்குங்கள்.\n➡ {BLANK}.")),
                    question("banmal-sentence-3", text(f"(3) 침대 밑을 청소해야 하니까 침대를 같이 듭시다.\n➡ {BLANK}.", learnerEnglish=f"(3) We have to clean under the bed, so let's lift the bed together.\n➡ {BLANK}.", learnerTamil=f"(3) கட்டிலுக்கு அடியில் சுத்தம் செய்ய வேண்டும் என்பதால், கட்டிலைச் சேர்ந்து தூக்குவோம்.\n➡ {BLANK}.")),
                    question("banmal-sentence-4", text(f"(4) 청소도구함에 대걸레와 세제를 넣었어요.\n➡ {BLANK}.", learnerEnglish=f"(4) I put the mop and detergent in the cleaning tool box.\n➡ {BLANK}.", learnerTamil=f"(4) சுத்தம் செய்யும் கருவிகள் வைக்கும் அலமாரியில் தரை துடைப்பானையும் சுத்தம் செய்யும் திரவத்தையும் வைத்தேன்.\n➡ {BLANK}.")),
                ],
                note="Only the printed example is complete; the other four answer lines remain blank.")]),
        block("banmal-speaking-practice", "activity", PICTURE_SPEAKING, 6, 221,
            illustration=illustration("practice/banmal-speaking.webp", "Printed page 221 one completed example and four drawings of hotel workers (at a window, beside an open mini bar, with a vacuum cleaner, and at a bed), each beside a polite sentence."),
            examples=[text("청소가 끝나면 커튼을 치세요. ➡ 청소가 끝나면 커튼을 쳐.", learnerEnglish="Please draw the curtains when the cleaning is finished. (polite) ➡ Draw the curtains when the cleaning is finished. (non-honorific)", learnerTamil="சுத்தம் செய்து முடித்ததும் திரைச்சீலையை மூடுங்கள். ➡ சுத்தம் செய்து முடித்ததும் திரைச்சீலையை மூடு.")],
            activities=[activity("banmal-speaking-cues", "speaking", PICTURE_SPEAKING,
                prompt_items=[
                    text("(1) 미니바에 생수를 몇 병 넣습니까?", learnerEnglish="(1) How many bottles of water do you put in the mini bar?", learnerTamil="(1) மினிபாரில் எத்தனை பாட்டில் குடிநீர் வைக்கிறீர்கள்?"),
                    text("(2) 바닥에 먼지가 많으니까 청소기부터 돌리세요.", learnerEnglish="(2) There is a lot of dust on the floor, so run the vacuum cleaner first.", learnerTamil="(2) தரையில் தூசி அதிகமாக இருப்பதால் முதலில் தூசி உறிஞ்சியை இயக்குங்கள்."),
                    text("(3) 시트 교체하기가 힘드니까 같이 해요.", learnerEnglish="(3) Changing the sheets is hard, so let's do it together.", learnerTamil="(3) படுக்கை விரிப்பை மாற்றுவது கடினமாக இருப்பதால் சேர்ந்து செய்வோம்."),
                ],
                note="Only the printed example is complete; the other three sentences remain speaking cues.")]),
    ]))

pages.append(page(7, 222,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Handling a guest's belongings", learnerTamil="உரையாடல் 2 · விருந்தினரின் பொருட்களைக் கையாளுதல்"),
    [
        block("guest-belongings-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 222,
            source_note="Printed audio track 280; no playable recording was supplied or found.",
            illustration=illustration("conversation/guest-belongings-dialogue.webp", "Printed page 222 conversation between a senior coworker and Jaya about a guest's belongings, with a photo of two hotel workers, one of them wiping a table."),
            audio=unavailable_audio(280),
            dialogue=[
                turn("선배", "Senior coworker", "자야, 지금 손님 물건을 옮기고 있어?", "Jaya, are you moving the guest's belongings?", "ஜயா, இப்போது விருந்தினரின் பொருட்களை நகர்த்துகிறாயா?"),
                turn("자야", "Jaya", "네, 테이블 위가 더러워서 청소하려고요. 청소하는 동안 잠시 옮겨 놓으면 안 될까요?", "Yes, I was going to clean the table because it's dirty. Can't I just move them temporarily while I clean?", "ஆம், மேசையின் மேல்பகுதி அழுக்காக இருப்பதால் சுத்தம் செய்யப் போகிறேன். சுத்தம் செய்யும்போது சிறிது நேரம் நகர்த்தி வைக்கக் கூடாதா?"),
                turn("선배", "Senior coworker", "손님들 물건은 함부로 만지거나 옮기면 안 돼. 손님들이 방에 들어왔을 때 물건이 제자리에 없으면 오해하실 수 있거든.", "You must never move or touch a guest's belongings without permission. If guests find their belongings out of place when they return, there might be a misunderstanding.", "விருந்தினர்களின் பொருட்களை அனுமதியின்றித் தொடவோ நகர்த்தவோ கூடாது. விருந்தினர்கள் அறைக்குள் வரும்போது பொருட்கள் உரிய இடத்தில் இல்லையென்றால் தவறாகப் புரிந்துகொள்ளலாம்."),
                turn("자야", "Jaya", "네, 알겠습니다. 그럼 테이블 위는 어떻게 청소할까요?", "I understand. Then how should I clean the table top?", "சரி, புரிந்தது. அப்படியானால் மேசையின் மேல்பகுதியை எப்படிச் சுத்தம் செய்யட்டும்?"),
                turn("선배", "Senior coworker", "테이블 위에 있는 휴지를 버리고 바닥은 손걸레로 깨끗이 닦으면 돼. 안내 책자하고 잡지는 제자리에 놓고.", "Throw away the tissues on the table, and wipe the surface clean with a cloth. Make sure the guidebook and magazines are placed where they belong.", "மேசையின் மேல் இருக்கும் டிஷ்யூக்களை எறிந்துவிட்டு, மேற்பரப்பைக் கைத்துணியால் சுத்தமாகத் துடைத்தால் போதும். வழிகாட்டிப் புத்தகத்தையும் இதழ்களையும் உரிய இடத்தில் வை."),
                turn("자야", "Jaya", "네, 그렇게 할게요. 다음부터는 조심하겠습니다.", "Alright, I'll do that. I'll be more careful from now on.", "சரி, அப்படியே செய்கிறேன். இனிமேல் கவனமாக இருப்பேன்."),
            ]),
        block("guest-belongings-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 222,
            illustration=illustration("practice/guest-belongings-answer-me.webp", "Printed page 222 two unanswered comprehension questions about Jaya's mistake and cleaning the guest room table."),
            activities=[activity("guest-belongings-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("guest-belongings-question-1", text("자야 씨는 청소하면서 무슨 실수를 했어요?", "What mistake did Jaya make while cleaning?", learnerTamil="ஜயா சுத்தம் செய்யும்போது என்ன தவறு செய்தார்?")),
                    question("guest-belongings-question-2", text("객실 테이블 위는 어떻게 청소해야 돼요?", "How should the guest room table be cleaned?", learnerTamil="விருந்தினர் அறை மேசையின் மேல்பகுதியை எப்படிச் சுத்தம் செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("room-check-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 222,
            illustration=illustration("practice/room-check-speaking.webp", "Printed page 222 completed sample dialogue and two speaking cue sets, beside a drawing of a lit lamp and a hand pressing a wall switch."),
            examples=[text("가: 객실 점검 시간까지 이제 5분 남았어. 다 마무리되었지?\n나: 응. 그런데 쓰레기통을 비워야 돼.\n가: 그건 내가 할게. 빨리 전등을 끄고 객실 문을 닫자.\n나: 알았어. 고마워.", learnerEnglish="A: There are five minutes left until the room inspection. Is everything finished?\nB: Yes. But we have to empty the trash can.\nA: I'll do that. Let's hurry and turn off the light and close the guest room door.\nB: Okay. Thanks.", learnerTamil="அ: அறையை ஆய்வு செய்யும் நேரத்திற்கு இன்னும் ஐந்து நிமிடம்தான் இருக்கிறது. எல்லாம் முடிந்ததுதானே?\nஆ: ஆமாம். ஆனால் குப்பைத் தொட்டியைக் காலி செய்ய வேண்டும்.\nஅ: அதை நான் செய்கிறேன். சீக்கிரம் மின்விளக்கை அணைத்துவிட்டு அறைக் கதவை மூடுவோம்.\nஆ: சரி. நன்றி.")],
            activities=[activity("room-check-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("쓰레기통을 비우다, 전등을 끄고 객실 문을 닫다", learnerEnglish="empty the trash can, turn off the light and close the guest room door", learnerTamil="குப்பைத் தொட்டியைக் காலி செய்தல், மின்விளக்கை அணைத்துவிட்டு அறைக் கதவை மூடுதல்"),
                    text("욕실에 소모품을 가져다 놓다, 커튼을 치고 나가다", learnerEnglish="take the consumables to the bathroom and put them there, draw the curtains and leave", learnerTamil="குளியலறையில் பயன்படுத்தித் தீரும் பொருட்களைக் கொண்டு போய் வைத்தல், திரைச்சீலையை மூடிவிட்டு வெளியே போதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-i-will-be-more-careful-next-time", "useful-expression", text("다음부터 주의하겠습니다.", "I’ll be more careful next time.", learnerTamil="இனிமேல் கவனமாக இருப்பேன்."), 7, 222,
            source_note="Printed audio track 281; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/i-will-be-more-careful-next-time.webp", "Printed page 222 useful expression 다음부터 주의하겠습니다., meaning ‘I’ll be more careful next time.’, with a short exchange about turning off a machine."),
            audio=unavailable_audio(281),
            examples=[
                text("가: 기계를 사용한 다음에는 전원을 꺼야 돼요.", "You need to turn off the power after using the machine.", learnerTamil="அ: இயந்திரத்தைப் பயன்படுத்திய பிறகு மின்சாரத்தை அணைக்க வேண்டும்."),
                text("나: 네, 다음부터 주의하겠습니다.", "Ok, I’ll be more careful next time.", learnerTamil="ஆ: சரி, இனிமேல் கவனமாக இருப்பேன்."),
            ]),
    ]))

pages.append(page(8, 223,
    text("문화와 정보 · 한국의 관광지", "CULTURE & INFORMATION · Korea’s Tourist Attractions", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் சுற்றுலா இடங்கள்"),
    [
        block("korea-tourist-attractions-culture", "culture", text("한국의 관광지", "Korea’s Tourist Attractions", learnerTamil="கொரியாவின் சுற்றுலா இடங்கள்"), 8, 223,
            source_note="The third English paragraph is printed with ‘is another a great mountain’; it is kept. The map labels provinces and cities in Korean only.",
            illustration=illustration("culture/korea-tourist-attractions.webp", "Printed page 223 article on Korea's tourist attractions in Korean and English, with a map of Korea that marks provinces, major cities, Andong, Jeonju, Gyeongju, and Jeju Island."),
            paragraphs=[
                text(
                    "한국은 풍부한 문화유산과 다양한 관광 명소를 지닌 매력적인 나라입니다. 역사적인 유적지, 아름다운 자연 경관, 맛있는 음식을 즐길 수 있어 많은 외국인 관광객들이 한국을 찾고 있습니다. 코로나19가 유행하기 이전인 2019년에는 1,750만 명이 넘는 외국인 관광객이 한국을 찾았습니다.",
                    "Korea is a beautiful country with a rich cultural heritage and a variety of tourist destinations. Visitors can enjoy historical sites, beautiful natural scenery, and delicious food, making Korea a popular destination for many foreign tourists. In 2019 more than 17.5 million foreign tourists visited Korea before the COVID-19 pandemic.",
                    learnerTamil="கொரியா வளமான பண்பாட்டுப் பாரம்பரியமும் பல்வேறு சுற்றுலா இடங்களும் கொண்ட கவர்ச்சியான நாடு. வரலாற்றுச் சின்னங்கள், அழகான இயற்கைக் காட்சிகள், சுவையான உணவு ஆகியவற்றை அனுபவிக்க முடிவதால், பல வெளிநாட்டுச் சுற்றுலாப் பயணிகள் கொரியாவுக்கு வருகிறார்கள். கோவிட்-19 பரவுவதற்கு முந்தைய 2019-ஆம் ஆண்டில், 1 கோடியே 75 இலட்சத்துக்கும் மேற்பட்ட வெளிநாட்டுச் சுற்றுலாப் பயணிகள் கொரியாவுக்கு வந்தார்கள்.",
                ),
                text(
                    "한국의 역사와 전통문화를 즐길 수 있는 도시로는 경주, 안동, 전주가 있습니다. 경주는 신라의 역사와 문화를 한눈에 볼 수 있을 만큼 다양한 유산이 산재해 있는 곳입니다. 불국사와 석굴암은 한국의 불교문화를 대표하는 사찰입니다. 안동은 한국의 전통적인 건축물과 유교문화를 체험할 수 있는 하회마을, 도산서원 등이 있는 곳입니다. 전주는 한국의 전통 가옥인 한옥이 모여 있는 한옥마을이 있어 한국의 전통 문화와 역사를 체험할 수 있습니다.",
                    "Cities where visitors can enjoy Korea’s history and traditional culture include Gyeongju, Andong, and Jeonju. Gyeongju is filled with various heritage sites that showcase the history and culture of the Silla Dynasty. The Bulguksa Temple and Seokguram Grotto are iconic examples of Korean Buddhist culture. Andong offers experiences of traditional Korean architecture and Confucian culture, with sites like Hahoe Village and Dosan Seowon. And Jeonju has its Hanok Village, a collection of traditional Korean houses where visitors can experience Korea's traditional culture and history.",
                    learnerTamil="கொரியாவின் வரலாற்றையும் பாரம்பரியப் பண்பாட்டையும் அனுபவிக்கக்கூடிய நகரங்களாகக் க்யோங்ஜு, ஆன்டோங், ஜொன்ஜு ஆகியவை உள்ளன. க்யோங்ஜுவில் சில்லா அரசின் வரலாற்றையும் பண்பாட்டையும் ஒரே பார்வையில் காணும் அளவுக்குப் பல்வேறு பாரம்பரியச் சின்னங்கள் பரவியுள்ளன. புல்குக்சா, சொக்குராம் ஆகியவை கொரியாவின் பௌத்தப் பண்பாட்டைப் பிரதிநிதித்துவப்படுத்தும் கோயில்கள். ஆன்டோங்கில் கொரியாவின் பாரம்பரியக் கட்டிடங்களையும் கன்பூசியப் பண்பாட்டையும் அனுபவிக்கக்கூடிய ஹாஹோ கிராமம், தோசான் சோவொன் போன்றவை உள்ளன. ஜொன்ஜுவில் கொரியாவின் பாரம்பரிய வீடுகளான ஹனோக்குகள் கூடியிருக்கும் ஹனோக் கிராமம் இருப்பதால், கொரியாவின் பாரம்பரியப் பண்பாட்டையும் வரலாற்றையும் அனுபவிக்கலாம்.",
                ),
                text(
                    "아름다운 자연 경관을 즐기기에 좋은 곳으로는 제주도와 설악산이 있습니다. 제주도는 한국에서 가장 큰 섬으로 멋진 해변과 한국에서 가장 높은 한라산의 위엄이 한데 어우러져 독특한 아름다움을 선사합니다. 설악산은 계절에 따라 다양한 모습을 보여 주는 웅장한 산으로 다양한 등산로가 있어 등산객들에게 인기가 있습니다.",
                    "Jejudo Island and Seoraksan Mountain are great places to enjoy beautiful natural scenery. Jeju Island, the largest island in Korea, offers unique beauty with its stunning beaches and the majestic Hallasan, the highest mountain in Korea. Seoraksan Mountain is another a great mountain that displays diverse scenery that changes each season. It is popular among hikers for its various trails.",
                    learnerTamil="அழகான இயற்கைக் காட்சிகளை அனுபவிக்க ஏற்ற இடங்களாக ஜெஜு தீவும் சொராக்சான் மலையும் உள்ளன. ஜெஜு கொரியாவின் மிகப் பெரிய தீவு; அழகிய கடற்கரைகளும் கொரியாவின் மிக உயரமான ஹல்லாசான் மலையின் கம்பீரமும் ஒன்றாக இணைந்து தனித்துவமான அழகைத் தருகின்றன. சொராக்சான் பருவத்துக்கேற்ப வெவ்வேறு தோற்றத்தைக் காட்டும் கம்பீரமான மலை; பல்வேறு மலையேற்றப் பாதைகள் இருப்பதால் மலையேறுபவர்களிடையே பிரபலமாக உள்ளது.",
                ),
                text(
                    "서울, 부산, 대구 등의 대도시에서는 쇼핑, 음식, 한류 문화를 즐길 수 있습니다. 특히 한국의 수도인 서울은 과거와 현대가 공존하는 곳으로, 경복궁, 명동, 남산타워 등이 유명합니다. 바다에 인접한 부산은 맛집 여행으로 인기가 많고, 근대사의 흔적이 남아 있는 대구는 골목을 따라 걷는 근대골목투어가 관광객들로부터 사랑을 받습니다.",
                    "In major cities like Seoul, Busan, and Daegu, visitors can enjoy shopping, food, and Korean Wave culture (Hallyu). Seoul, the capital of Korea, is a place where the past and present coexist, with famous sites such as Gyeongbokgung Palace, Myeongdong, and Namsan Tower. Located by the sea, Busan is popular for food tours, while Daegu, with its remnants of modern history, is loved for its Daegu Alleyway History Tour, where tourists can stroll through historic neighborhoods.",
                    learnerTamil="சியோல், பூசான், டேகு போன்ற பெரிய நகரங்களில் பொருட்கள் வாங்குதல், உணவு, கொரிய அலைப் பண்பாடு (ஹல்யு) ஆகியவற்றை அனுபவிக்கலாம். குறிப்பாக, கொரியாவின் தலைநகரான சியோலில் பழமையும் நவீனமும் இணைந்திருக்கின்றன; க்யோங்போகுங் அரண்மனை, மியோங்டோங், நம்சான் கோபுரம் போன்றவை அங்கே புகழ்பெற்றவை. கடலை ஒட்டிய பூசான் உணவுச் சுற்றுலாவுக்குப் பிரபலமானது. நவீன கால வரலாற்றின் சுவடுகள் எஞ்சியுள்ள டேகுவில், சந்துகளின் வழியே நடந்து செல்லும் நவீன வரலாற்றுச் சந்துச் சுற்றுலாவைச் சுற்றுலாப் பயணிகள் விரும்புகிறார்கள்.",
                ),
            ]),
        block("accommodation-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 223,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 223 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["room-cleaning-conversations", "room-cleaning-problems", "non-honorific-speech-with-coworkers"],
            paragraphs=[
                text("객실 정비 업무와 관련한 대화를 할 수 있다.", "I can engage in conversations related to room cleaning tasks.", learnerTamil="விருந்தினர் அறையைச் சுத்தம் செய்யும் வேலை தொடர்பாக என்னால் உரையாட முடியும்."),
                text("객실 정비 중 발생한 문제점에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about problems encountered during room cleaning.", learnerTamil="விருந்தினர் அறையைச் சுத்தம் செய்யும்போது ஏற்பட்ட பிரச்சினைகளைப் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("일하는 동료들과 반말을 사용할 수 있다.", "I can use non-honorific speech with coworkers.", learnerTamil="சக ஊழியர்களுடன் என்னால் சாதாரணப் பேச்சைப் பயன்படுத்த முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


BLANK_HEADING = heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்.")
READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following statement.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("[2~3] 빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "[2–3] Choose the most suitable word for each blank.", "[2–3] ஒவ்வொரு வெற்றிடத்திற்கும் மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the passage and choose the statement that matches it.", "பின்வரும் உரையைப் படித்து, அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("시트를 교체하고 있습니다.", learnerEnglish="She is changing the sheets.", learnerTamil="படுக்கை விரிப்பை மாற்றிக்கொண்டிருக்கிறார்.")],
        options=[
            option("reading-question-1-option-1", english="① A person pointing a small device at a wall panel that shows 24.", tamil="① ஒருவர் சிறிய சாதனம் ஒன்றை, 24 என்று காட்டும் சுவர்ப் பலகையை நோக்கிப் பிடித்திருக்கிறார்."),
            option("reading-question-1-option-2", english="② A finger pressing a dark wall switch beside a lit lamp.", tamil="② எரியும் விளக்கின் அருகே, சுவரில் உள்ள கருமையான சுவிட்சை ஒரு விரல் அழுத்துகிறது."),
            option("reading-question-1-option-3", english="③ A person leaning over a bed with blue marks on the white cloth.", tamil="③ ஒருவர் நீல நிற அடையாளங்கள் உள்ள வெள்ளைத் துணி விரித்த படுக்கையின் மேல் குனிந்திருக்கிறார்."),
            option("reading-question-1-option-4", english="④ A person with a loaded cart holding a card at door 401.", tamil="④ பொருட்கள் ஏற்றிய தள்ளுவண்டியுடன் ஒருவர் 401-ஆம் எண் கதவின் அருகே அட்டையைப் பிடித்திருக்கிறார்."),
        ]),
    question("reading-question-2", BLANK_HEADING,
        stimulus=[text(f"욕조나 세면대에 있는 {BLANK}이/가 지워지지 않을 때는 세제를 뿌립니다. 그리고 조금 후에 마른걸레로 닦으면 깨끗하게 지울 수 있습니다.", learnerEnglish=f"When {BLANK} on the bathtub or washbasin does not come off, spray detergent on it. Then, if you wipe it with a dry cloth a little later, you can remove it cleanly.", learnerTamil=f"குளியல் தொட்டியிலோ கை கழுவும் தொட்டியிலோ உள்ள {BLANK} போகாதபோது, சுத்தம் செய்யும் திரவத்தைத் தெளிக்கவும். சிறிது நேரத்திற்குப் பிறகு உலர்ந்த துணியால் துடைத்தால் சுத்தமாக நீக்கலாம்.")],
        options=[
            option("reading-question-2-option-1", "① 냄새", "① smell", "① வாசனை"),
            option("reading-question-2-option-2", "② 얼룩", "② stain", "② கறை"),
            option("reading-question-2-option-3", "③ 물건", "③ object", "③ பொருள்"),
            option("reading-question-2-option-4", "④ 칫솔", "④ toothbrush", "④ பல் துலக்கி"),
        ]),
    question("reading-question-3", BLANK_HEADING,
        stimulus=[text(f"청소를 하기 전에 먼저 객실에 손님이 있는지 확인해야 합니다. 객실 문이 닫혀 있거나 DND 카드가 없으면 먼저 벨을 {BLANK}.", learnerEnglish=f"Before cleaning, you must first check whether there is a guest in the room. If the door is closed or there is no do not disturb card, first you {BLANK} the bell.", learnerTamil=f"சுத்தம் செய்யும் முன், அறையில் விருந்தினர் இருக்கிறாரா என்று முதலில் சரிபார்க்க வேண்டும். அறைக் கதவு மூடியிருந்தாலோ ‘தொந்தரவு செய்ய வேண்டாம்’ அட்டை இல்லாவிட்டாலோ, முதலில் அழைப்பு மணியை {BLANK}.")],
        options=[
            option("reading-question-3-option-1", "① 세워야 합니다", "① must stop (or: stand up)", "① நிறுத்த வேண்டும்"),
            option("reading-question-3-option-2", "② 눌러야 합니다", "② must press", "② அழுத்த வேண்டும்"),
            option("reading-question-3-option-3", "③ 요청해야 합니다", "③ must request", "③ கோர வேண்டும்"),
            option("reading-question-3-option-4", "④ 확인해야 합니다", "④ must check", "④ சரிபார்க்க வேண்டும்"),
        ]),
    question("reading-question-4", READING_HEADINGS[2],
        stimulus=[text("객실 청소에 필요한 청소용품과 리넨류 등을 싣고 이동할 수 있는 작업 도구입니다.", learnerEnglish="It is a work tool that can carry and move the cleaning supplies, linens, and other things needed for cleaning guest rooms.", learnerTamil="விருந்தினர் அறையைச் சுத்தம் செய்யத் தேவையான பொருட்கள், துணி வகைகள் போன்றவற்றை ஏற்றிக்கொண்டு நகர்த்தக்கூடிய வேலைக் கருவி இது.")],
        options=[
            option("reading-question-4-option-1", "① 수레", "① handcart", "① தள்ளுவண்டி"),
            option("reading-question-4-option-2", "② 경운기", "② rotary tiller", "② கை உழவு இயந்திரம்"),
            option("reading-question-4-option-3", "③ 컨베이어 벨트", "③ conveyor belt", "③ கன்வேயர் பட்டை"),
            option("reading-question-4-option-4", "④ 하우스키핑 카트", "④ housekeeping cart", "④ ஹவுஸ்கீப்பிங் தள்ளுவண்டி"),
        ]),
    question("reading-question-5", READING_HEADINGS[3],
        stimulus=[text("한국의 대도시는 도시마다 다른 특색을 지니고 있습니다. 서울은 한국의 과거와 현대가 공존하는 곳이며 밤늦게까지 쇼핑을 즐길 수 있어 여행객이 가장 많이 찾는 도시입니다. 부산은 바다가 아름답고 맛집들이 많아 인기가 많습니다. 그리고 근대사의 흔적이 남아 있는 대구는 골목길을 따라 걷는 근대골목 투어가 관광객들의 발길을 끌고 있습니다.",
            learnerEnglish="Each of Korea's big cities has its own character. Seoul is a place where Korea's past and present coexist, and because you can enjoy shopping until late at night, it is the city that travelers visit most. Busan is popular because its sea is beautiful and it has many good restaurants. And in Daegu, where traces of modern history remain, the modern history alley tour, a walk along the alleys, is attracting tourists.",
            learnerTamil="கொரியாவின் பெரிய நகரங்கள் ஒவ்வொன்றும் வெவ்வேறு சிறப்பைக் கொண்டுள்ளன. சியோல் கொரியாவின் பழமையும் நவீனமும் இணைந்திருக்கும் இடம்; இரவு வெகுநேரம் வரை பொருட்கள் வாங்கி மகிழ முடிவதால், பயணிகள் அதிகமாகச் செல்லும் நகரம் அது. பூசான் அழகான கடலும் நல்ல உணவகங்கள் பலவும் இருப்பதால் பிரபலமாக உள்ளது. நவீன கால வரலாற்றின் சுவடுகள் எஞ்சியுள்ள டேகுவில், சந்துகளின் வழியே நடந்து செல்லும் நவீன வரலாற்றுச் சந்துச் சுற்றுலா பயணிகளை ஈர்க்கிறது.")],
        options=[
            option("reading-question-5-option-1", "① 한국의 대도시는 보통 분위기가 비슷합니다.", "① Korea's big cities usually have a similar atmosphere.", "① கொரியாவின் பெரிய நகரங்களின் சூழல் பொதுவாக ஒரே மாதிரி இருக்கும்."),
            option("reading-question-5-option-2", "② 서울에서는 근대골목투어를 즐길 수 있습니다.", "② In Seoul, you can enjoy the modern history alley tour.", "② சியோலில் நவீன வரலாற்றுச் சந்துச் சுற்றுலாவை அனுபவிக்கலாம்."),
            option("reading-question-5-option-3", "③ 부산은 바다가 아름다워 여행객이 좋아합니다.", "③ Travelers like Busan because its sea is beautiful.", "③ பூசானின் கடல் அழகாக இருப்பதால் பயணிகளுக்குப் பிடிக்கும்."),
            option("reading-question-5-option-4", "④ 맛집 여행을 하고 싶을 때는 대구에 가면 됩니다.", "④ When you want to go on a food tour, you can go to Daegu.", "④ உணவுச் சுற்றுலா செல்ல விரும்பினால் டேகுவுக்குப் போகலாம்."),
        ]),
]
pages.append(page(9, 224,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 224,
            source_note="The passage in question 5 prints 근대골목 투어 with a space, while its option ② prints 근대골목투어 without one; both are kept.",
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 224 EPS-TOPIK reading section with five questions about guest room cleaning and Korea's big cities, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றில் கேட்ட தகவலுடன் பொருந்துவது எது?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① Two plastic water bottles.", tamil="① இரண்டு பிளாஸ்டிக் தண்ணீர்ப் பாட்டில்கள்."),
            option("listening-question-1-option-2", english="② Three plastic water bottles.", tamil="② மூன்று பிளாஸ்டிக் தண்ணீர்ப் பாட்டில்கள்."),
            option("listening-question-1-option-3", english="③ Two folded white towels.", tamil="③ மடித்த இரண்டு வெள்ளைத் துண்டுகள்."),
            option("listening-question-1-option-4", english="④ Three folded white towels.", tamil="④ மடித்த மூன்று வெள்ளைத் துண்டுகள்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 네, 뺐어요.", "① Yes, I unplugged it.", "① ஆம், பிடுங்கினேன்."),
            option("listening-question-2-option-2", "② 네, 꽂았어요.", "② Yes, I plugged it in.", "② ஆம், செருகினேன்."),
            option("listening-question-2-option-3", "③ 아니요, 없어요.", "③ No, there isn't one.", "③ இல்லை, அது இல்லை."),
            option("listening-question-2-option-4", "④ 아니요, 길었어요.", "④ No, it was long.", "④ இல்லை, அது நீளமாக இருந்தது."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-3-option-1", "① 청소 도구", "① cleaning tools", "① சுத்தம் செய்யும் கருவிகள்"),
            option("listening-question-3-option-2", "② 청소 시간", "② cleaning time", "② சுத்தம் செய்யும் நேரம்"),
            option("listening-question-3-option-3", "③ 청소 태도", "③ cleaning attitude", "③ சுத்தம் செய்யும் மனப்பான்மை"),
            option("listening-question-3-option-4", "④ 청소 순서", "④ cleaning order", "④ சுத்தம் செய்யும் வரிசை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-4-option-1", "① 제가 도와줄게요.", "① I'll help you.", "① நான் உதவுகிறேன்."),
            option("listening-question-4-option-2", "② 앞으로는 조심할게요.", "② I'll be careful from now on.", "② இனிமேல் கவனமாக இருப்பேன்."),
            option("listening-question-4-option-3", "③ 쓰레기통을 찾으세요.", "③ Please look for the trash can.", "③ குப்பைத் தொட்டியைத் தேடுங்கள்."),
            option("listening-question-4-option-4", "④ 힘드니까 내일 하세요.", "④ It's hard, so do it tomorrow.", "④ கடினமாக இருப்பதால் நாளைக்குச் செய்யுங்கள்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[4],
        options=[
            option("listening-question-5-option-1", "① 여자는 카트 정리를 마쳤습니다.", "① The woman finished organizing the cart.", "① பெண் தள்ளுவண்டியை ஒழுங்குபடுத்தி முடித்துவிட்டார்."),
            option("listening-question-5-option-2", "② 여자는 5층 객실을 청소해야 됩니다.", "② The woman has to clean the guest rooms on the fifth floor.", "② பெண் ஐந்தாம் தளத்தின் விருந்தினர் அறைகளைச் சுத்தம் செய்ய வேண்டும்."),
            option("listening-question-5-option-3", "③ 여자는 남자에게 열쇠를 받았습니다.", "③ The woman received the key from the man.", "③ பெண் ஆணிடமிருந்து சாவியைப் பெற்றார்."),
            option("listening-question-5-option-4", "④ 여자는 유니폼으로 갈아입으려고 합니다.", "④ The woman is going to change into her uniform.", "④ பெண் சீருடைக்கு மாறப் போகிறார்."),
        ]),
]

listening_script = [
    text("1. 여: 객실에 생수를 몇 병씩 두면 돼요?\n남: 삼 층 객실은 두 병씩이에요.", learnerEnglish="1. Woman: How many bottles of water should I put in each guest room?\nMan: Two bottles each for the third-floor rooms.", learnerTamil="1. பெண்: ஒவ்வொரு விருந்தினர் அறையிலும் எத்தனை பாட்டில் குடிநீர் வைக்க வேண்டும்?\nஆண்: மூன்றாம் தளத்தின் அறைகளுக்கு இரண்டு பாட்டில்கள் வீதம்."),
    text("2. 남: 청소기 플러그를 꽂았어요?", learnerEnglish="2. Man: Did you plug in the vacuum cleaner?", learnerTamil="2. ஆண்: தூசி உறிஞ்சியின் மின்செருகியைச் செருகினீர்களா?"),
    text("3. 여: 객실에 올라가면 욕실부터 청소하면 되지요?\n남: 아니요, 창문을 열어 환기를 시키고 객실 청소부터 하세요. 욕실 청소는 마지막에 하세요.", learnerEnglish="3. Woman: When I go up to the guest room, I should clean the bathroom first, right?\nMan: No, open the window to air it out and clean the guest room first. Clean the bathroom last.", learnerTamil="3. பெண்: விருந்தினர் அறைக்கு மேலே போனதும் முதலில் குளியலறையைச் சுத்தம் செய்தால் போதுமல்லவா?\nஆண்: இல்லை, ஜன்னலைத் திறந்து காற்றோட்டம் செய்துவிட்டு, முதலில் அறையைச் சுத்தம் செய்யுங்கள். குளியலறையைக் கடைசியில் சுத்தம் செய்யுங்கள்."),
    text("4. 남: 곧 객실 점검인데 쓰레기통을 못 비웠어요.", learnerEnglish="4. Man: The room inspection is soon, but I haven't been able to empty the trash can.", learnerTamil="4. ஆண்: விரைவில் அறை ஆய்வு நடக்கும்; ஆனால் குப்பைத் தொட்டியைக் காலி செய்ய முடியவில்லை."),
    text("5. 남: 유니폼이 잘 어울리네요. 오늘이 청소하는 첫날이지요?\n여: 네. 그런데 제가 청소할 오 층 객실 출입 열쇠는 누구에게서 받아요?\n남: 이따가 실장님이 주실 거예요. 그전에 하우스키핑 카트 정리부터 하세요.", learnerEnglish="5. Man: The uniform suits you. Today is your first day of cleaning, isn't it?\nWoman: Yes. By the way, who gives me the key to the fifth-floor guest rooms I am going to clean?\nMan: The manager will give it to you later. Before that, organize the housekeeping cart first.", learnerTamil="5. ஆண்: சீருடை உங்களுக்கு நன்றாகப் பொருந்துகிறது. இன்று சுத்தம் செய்யும் வேலையின் முதல் நாள்தானே?\nபெண்: ஆம். ஆனால் நான் சுத்தம் செய்யப் போகும் ஐந்தாம் தள விருந்தினர் அறைகளின் சாவியை யாரிடமிருந்து பெற வேண்டும்?\nஆண்: சிறிது நேரம் கழித்து மேலாளர் கொடுப்பார். அதற்கு முன் ஹவுஸ்கீப்பிங் தள்ளுவண்டியை முதலில் ஒழுங்குபடுத்துங்கள்."),
]
pages.append(page(10, 225,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 225,
            source_note="Printed audio track 282; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 225 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(282),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 225,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 225 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 51,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 216–225. The sidecar preserves the opener and objectives, all 45 vocabulary entries from pages 217 and 220, the unanswered fill-in and matching exercises, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the tourist attractions article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 278–282 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-51.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-51-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-51.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-51-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
