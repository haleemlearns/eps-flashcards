"""Generate Chapter 45 learner data and its verified source-book sidecar.

Run generate-chapter-45-assets.py against the supplied 45.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-45/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-45"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "45.pdf (user-provided source)"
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
            "src": "/images/chapter-45/" + rel,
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
    image_path = f"/images/chapter-45/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 157 and 160.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
FIELD = "Field Crops"
HARVEST = "Crops and Harvesting"
FIELD_RELATED = "Field Crops Related Words"
ORCHARD = "Orchard Cultivation"
FRUIT = "Fruit"
ORCHARD_RELATED = "Orchard Cultivation Related Words"
vocabulary_source = [
    # Page 157: seventeen labels in the farm scene, paddy side first and then the field side.
    vocab("논", "non", "நெல் வயல்.", "paddy", FIELD, 157,
          "논에 물이 많아요.", "None muri manayo.", "நெல் வயலில் தண்ணீர் அதிகமாக உள்ளது.", "There is a lot of water in the paddy."),
    vocab("비닐하우스", "binilhauseu", "பசுமைக்குடில்.", "greenhouse", FIELD, 157,
          "비닐하우스에서 딸기를 키워요.", "Binilhauseueseo ttalgireul kiwoyo.", "பசுமைக்குடிலில் ஸ்ட்ராபெர்ரி வளர்க்கிறேன்.", "I grow strawberries in a greenhouse."),
    vocab("모판", "mopan", "நாற்றங்கால்.", "seedbed", FIELD, 157,
          "모판을 논으로 옮겨요.", "Mopaneul noneuro omgyeoyo.", "நாற்றங்காலை நெல் வயலுக்கு எடுத்துச் செல்கிறேன்.", "I move the seedbed to the paddy.", "medium"),
    vocab("파종 상자/육모 상자", "pajong sangja/yungmo sangja", "விதை / நாற்றுத் தட்டு.", "sowing tray/seedling tray", FIELD, 157,
          "파종 상자에 흙을 담아요.", "Pajong sangjae heulgeul damayo.", "விதைத் தட்டில் மண்ணை நிரப்புகிறேன்.", "I put soil in the sowing tray.", "medium"),
    vocab("모내기를 하다", "monaegireul hada", "நெல் நாற்று நடுதல்.", "to plant rice seedlings", FIELD, 157,
          "5월에 모내기를 해요.", "Owore monaegireul haeyo.", "மே மாதத்தில் நெல் நாற்று நடுகிறோம்.", "We plant rice seedlings in May.", "medium"),
    vocab("호스로 물을 대다", "hoseuro mureul daeda", "ஹோஸால் நீர் பாய்ச்சுதல்.", "to water with a hose", FIELD, 157,
          "아침에 호스로 물을 대요.", "Achime hoseuro mureul daeyo.", "காலையில் ஹோஸ் குழாயால் நீர் பாய்ச்சுகிறேன்.", "I water with a hose in the morning.", "medium"),
    vocab("밭", "bat", "தோட்டம்; பயிர் நிலம்.", "field", FIELD, 157,
          "밭에서 배추를 키워요.", "Bateseo baechureul kiwoyo.", "தோட்டத்தில் சீன முட்டைக்கோஸ் வளர்க்கிறேன்.", "I grow cabbage in the field."),
    vocab("지주대", "jijudae", "தாங்கு கம்பு.", "support post", FIELD, 157,
          "고추 모종 옆에 지주대를 세워요.", "Gochu mojong yeope jijudaereul sewoyo.", "மிளகாய் நாற்றுகளுக்கு அருகில் தாங்கு கம்புகளை நடுகிறேன்.", "I put up support posts next to the pepper seedlings.", "medium"),
    vocab("울타리망을 설치하다/치다", "ultarimangeul seolchihada/chida", "வலை வேலி அமைத்தல்.", "to set up/erect a net fence", FIELD, 157,
          "고라니 때문에 울타리망을 설치했어요.", "Gorani ttaemune ultarimangeul seolchihaesseoyo.", "நீர் மான்கள் வருவதால் வலை வேலி அமைத்தோம்.", "We set up a net fence because of the water deer.", "medium"),
    vocab("씨앗을 뿌리다", "ssiaseul ppurida", "விதை தூவுதல்.", "to sow seeds", FIELD, 157,
          "봄에 씨앗을 뿌려요.", "Bome ssiaseul ppuryeoyo.", "வசந்த காலத்தில் விதை தூவுகிறோம்.", "We sow seeds in spring."),
    vocab("모종을 심다", "mojongeul simda", "நாற்று நடுதல்.", "to plant seedlings", FIELD, 157,
          "어제 고추 모종을 심었어요.", "Eoje gochu mojongeul simeosseoyo.", "நேற்று மிளகாய் நாற்றுகளை நட்டேன்.", "I planted pepper seedlings yesterday."),
    vocab("비료", "biryo", "உரம்.", "fertilizer", FIELD, 157,
          "창고에 비료가 있어요.", "Changgoe biryoga isseoyo.", "கிடங்கில் உரம் உள்ளது.", "There is fertilizer in the warehouse."),
    vocab("거름을 주다", "georeumeul juda", "எரு இடுதல்.", "to apply fertilizer", FIELD, 157,
          "배추밭에 거름을 줘요.", "Baechubate georeumeul jwoyo.", "சீன முட்டைக்கோஸ் தோட்டத்திற்கு எரு இடுகிறேன்.", "I apply fertilizer to the cabbage field.", "medium"),
    vocab("삽", "sap", "மண்வாரி.", "shovel", FIELD, 157,
          "삽으로 흙을 옮겨요.", "Sabeuro heulgeul omgyeoyo.", "மண்வாரியால் மண்ணை அள்ளி இடம் மாற்றுகிறேன்.", "I move the soil with a shovel."),
    vocab("호미", "homi", "களைக்கொத்து.", "hoe", FIELD, 157,
          "호미를 깨끗하게 씻어요.", "Homireul kkaekkeuthage ssiseoyo.", "களைக்கொத்தைச் சுத்தமாகக் கழுவுகிறேன்.", "I wash the hoe clean."),
    vocab("곡괭이", "gokgwaengi", "குந்தாலி.", "pickaxe", FIELD, 157,
          "곡괭이는 무거워요.", "Gokgwaengineun mugeowoyo.", "குந்தாலி கனமாக உள்ளது.", "The pickaxe is heavy."),
    vocab("경운기", "gyeongungi", "கை உழவு இயந்திரம்.", "rotary tiller", FIELD, 157,
          "경운기로 밭을 갈아요.", "Gyeongungiro bateul garayo.", "கை உழவு இயந்திரத்தால் நிலத்தை உழுகிறேன்.", "I plow the field with a rotary tiller.", "medium"),
    # Page 157: the crop heading, three harvesting verbs, and the seven crops grouped under them.
    vocab("농작물", "nongjangmul", "பயிர்; விளைபொருள்.", "crop", HARVEST, 157,
          "비가 와서 농작물이 잘 자라요.", "Biga waseo nongjangmuri jal jarayo.", "மழை பெய்ததால் பயிர்கள் நன்றாக வளர்கின்றன.", "It rained, so the crops are growing well."),
    vocab("따다", "ttada", "பறித்தல்.", "to pick", HARVEST, 157,
          "빨간 고추만 따요.", "Ppalgan gochuman ttayo.", "சிவப்பு மிளகாயை மட்டும் பறிக்கிறேன்.", "I pick only the red peppers."),
    vocab("고추", "gochu", "மிளகாய்.", "pepper", HARVEST, 157,
          "이 고추는 매워요.", "I gochuneun maewoyo.", "இந்த மிளகாய் காரமாக உள்ளது.", "This pepper is spicy."),
    vocab("오이", "oi", "வெள்ளரிக்காய்.", "cucumber", HARVEST, 157,
          "오이가 아주 커요.", "Oiga aju keoyo.", "வெள்ளரிக்காய் மிகவும் பெரியதாக உள்ளது.", "The cucumber is very big."),
    vocab("호박", "hobak", "பூசணிக்காய்.", "pumpkin", HARVEST, 157,
          "호박으로 국을 끓여요.", "Hobageuro gugeul kkeuryeoyo.", "பூசணிக்காயால் சூப் செய்கிறேன்.", "I make soup with pumpkin."),
    vocab("뽑다", "ppopda", "பிடுங்குதல்.", "to pull out", HARVEST, 157,
          "밭에서 무를 뽑아요.", "Bateseo mureul ppobayo.", "தோட்டத்தில் முள்ளங்கியைப் பிடுங்குகிறேன்.", "I pull out radishes in the field."),
    vocab("배추", "baechu", "சீன முட்டைக்கோஸ்.", "cabbage", HARVEST, 157,
          "배추로 김치를 만들어요.", "Baechuro gimchireul mandeureoyo.", "சீன முட்டைக்கோஸால் கிம்ச்சி செய்கிறேன்.", "I make kimchi with cabbage."),
    vocab("무", "mu", "முள்ளங்கி.", "radish", HARVEST, 157,
          "무가 크고 무거워요.", "Muga keugo mugeowoyo.", "முள்ளங்கி பெரியதாகவும் கனமாகவும் உள்ளது.", "The radish is big and heavy."),
    vocab("캐다", "kaeda", "தோண்டி எடுத்தல்.", "to dig", HARVEST, 157,
          "할머니와 고구마를 캤어요.", "Halmeoniwa gogumareul kaesseoyo.", "பாட்டியுடன் சர்க்கரைவள்ளிக்கிழங்கைத் தோண்டி எடுத்தேன்.", "I dug up sweet potatoes with my grandmother."),
    vocab("고구마", "goguma", "சர்க்கரைவள்ளிக் கிழங்கு.", "sweet potato", HARVEST, 157,
          "고구마를 구워서 먹어요.", "Gogumareul guwoseo meogeoyo.", "சர்க்கரைவள்ளிக்கிழங்கைச் சுட்டுச் சாப்பிடுகிறேன்.", "I roast sweet potatoes and eat them."),
    vocab("감자", "gamja", "உருளைக்கிழங்கு.", "potato", HARVEST, 157,
          "시장에서 감자를 샀어요.", "Sijangeseo gamjareul sasseoyo.", "சந்தையில் உருளைக்கிழங்கு வாங்கினேன்.", "I bought potatoes at the market."),
    # Page 157: ten related words in the blue strip.
    vocab("낫", "nat", "அரிவாள்.", "sickle", FIELD_RELATED, 157,
          "낫이 날카로우니까 조심하세요.", "Nasi nalkarounikka josimhaseyo.", "அரிவாள் கூர்மையானது; கவனமாக இருங்கள்.", "The sickle is sharp, so be careful."),
    vocab("고라니", "gorani", "நீர் மான்.", "water deer", FIELD_RELATED, 157,
          "산에서 고라니를 봤어요.", "Saneseo goranireul bwasseoyo.", "மலையில் நீர் மானைப் பார்த்தேன்.", "I saw a water deer on the mountain.", "medium"),
    vocab("잎사귀", "ipsagwi", "இலை.", "leaf", FIELD_RELATED, 157,
          "가을에 잎사귀가 떨어져요.", "Gaeure ipsagwiga tteoreojyeoyo.", "இலையுதிர் காலத்தில் இலைகள் உதிர்கின்றன.", "The leaves fall in autumn.", "medium"),
    vocab("나뭇가지", "namutgaji", "மரக்கிளை.", "tree branch", FIELD_RELATED, 157,
          "바람에 나뭇가지가 부러졌어요.", "Barame namutgajiga bureojyeosseoyo.", "காற்றில் மரக்கிளை முறிந்தது.", "The tree branch broke in the wind."),
    vocab("트랙터", "teuraekteo", "டிராக்டர்.", "tractor", FIELD_RELATED, 157,
          "저는 트랙터를 운전할 수 있어요.", "Jeoneun teuraekteoreul unjeonhal su isseoyo.", "என்னால் டிராக்டர் ஓட்ட முடியும்.", "I can drive a tractor."),
    vocab("케이블타이", "keibeultai", "கேபிள் டை.", "cable tie", FIELD_RELATED, 157,
          "케이블타이로 전선을 묶어요.", "Keibeultairo jeonseoneul mukkeoyo.", "கேபிள் டையால் மின்கம்பிகளைக் கட்டுகிறேன்.", "I tie the wires with a cable tie."),
    vocab("파이다", "paida", "தோண்டப்படுதல்.", "to be dug", FIELD_RELATED, 157,
          "비가 많이 와서 길이 파였어요.", "Biga mani waseo giri payeosseoyo.", "மழை அதிகமாகப் பெய்ததால் பாதையில் பள்ளம் விழுந்தது.", "It rained a lot, so holes were dug in the road.", "medium"),
    vocab("따 먹다", "tta meokda", "பறித்துச் சாப்பிடுதல்.", "to pick and eat", FIELD_RELATED, 157,
          "친구와 딸기를 따 먹었어요.", "Chinguwa ttalgireul tta meogeosseoyo.", "நண்பருடன் ஸ்ட்ராபெர்ரி பறித்துச் சாப்பிட்டேன்.", "I picked and ate strawberries with a friend."),
    vocab("벼를 베다", "byeoreul beda", "நெல் அறுத்தல்.", "to cut rice stalks", FIELD_RELATED, 157,
          "10월에 벼를 베요.", "Siwore byeoreul beyo.", "அக்டோபர் மாதத்தில் நெல் அறுக்கிறோம்.", "We cut the rice stalks in October.", "medium"),
    vocab("넘어지다", "neomeojida", "விழுதல்; சாய்தல்.", "to fall over", FIELD_RELATED, 157,
          "바람이 불어서 나무가 넘어졌어요.", "Barami bureoseo namuga neomeojyeosseoyo.", "காற்று வீசியதால் மரம் சாய்ந்தது.", "The wind blew, so the tree fell over."),
    # Page 160: thirteen labels in the orchard scene.
    vocab("과수원", "gwasuwon", "பழத்தோட்டம்.", "orchard", ORCHARD, 160,
          "과수원에 사과나무가 많아요.", "Gwasuwone sagwanamuga manayo.", "பழத்தோட்டத்தில் ஆப்பிள் மரங்கள் அதிகமாக உள்ளன.", "There are many apple trees in the orchard."),
    vocab("봉지를 씌우다", "bongjireul ssuiuda", "பையால் மூடுதல்.", "to cover with a bag", ORCHARD, 160,
          "배에 종이 봉지를 씌워요.", "Baee jongi bongjireul ssuiwoyo.", "பேரிக்காய்களைக் காகிதப் பையால் மூடுகிறேன்.", "I cover the pears with paper bags.", "medium"),
    vocab("수확하다", "suhwakhada", "அறுவடை செய்தல்.", "to harvest", ORCHARD, 160,
          "가을에 사과를 수확해요.", "Gaeure sagwareul suhwakhaeyo.", "இலையுதிர் காலத்தில் ஆப்பிள் அறுவடை செய்கிறோம்.", "We harvest apples in autumn."),
    vocab("사다리", "sadari", "ஏணி.", "ladder", ORCHARD, 160,
          "사다리가 높아서 무서워요.", "Sadariga nopaseo museowoyo.", "ஏணி உயரமாக இருப்பதால் பயமாக உள்ளது.", "The ladder is high, so I am scared."),
    vocab("마스크를 쓰다", "maseukeureul sseuda", "முகக்கவசம் அணிதல்.", "to wear a mask", ORCHARD, 160,
          "먼지가 많아서 마스크를 써요.", "Meonjiga manaseo maseukeureul sseoyo.", "தூசி அதிகமாக இருப்பதால் முகக்கவசம் அணிகிறேன்.", "It is dusty, so I wear a mask."),
    vocab("농약을 뿌리다", "nongyageul ppurida", "பூச்சிக்கொல்லி தெளித்தல்.", "to spray pesticides", ORCHARD, 160,
          "바람이 불 때 농약을 뿌리지 마세요.", "Barami bul ttae nongyageul ppuriji maseyo.", "காற்று வீசும்போது பூச்சிக்கொல்லி தெளிக்காதீர்கள்.", "Do not spray pesticides when the wind is blowing.", "medium"),
    vocab("장갑을 끼다", "janggabeul kkida", "கையுறை அணிதல்.", "to wear gloves", ORCHARD, 160,
          "작업하기 전에 장갑을 끼세요.", "Jageophagi jeone janggabeul kkiseyo.", "வேலை செய்வதற்கு முன் கையுறை அணியுங்கள்.", "Put on gloves before you work."),
    vocab("예초기", "yechogi", "புல்வெட்டும் இயந்திரம்.", "weed cutter", ORCHARD, 160,
          "예초기 소리가 커요.", "Yechogi soriga keoyo.", "புல்வெட்டும் இயந்திரத்தின் சத்தம் அதிகமாக உள்ளது.", "The weed cutter is loud.", "medium"),
    vocab("잡초를 제거하다", "japchoreul jegeohada", "களை அகற்றுதல்.", "to remove weeds", ORCHARD, 160,
          "비가 온 후에 잡초를 제거해요.", "Biga on hue japchoreul jegeohaeyo.", "மழை பெய்த பிறகு களைகளை அகற்றுகிறேன்.", "I remove the weeds after it rains.", "medium"),
    vocab("나르다", "nareuda", "சுமந்து செல்லுதல்.", "to carry", ORCHARD, 160,
          "두 사람이 상자를 날라요.", "Du sarami sangjareul nallayo.", "இருவர் பெட்டிகளைச் சுமந்து செல்கிறார்கள்.", "Two people carry the boxes."),
    vocab("모으다", "moeuda", "சேகரித்தல்.", "to gather", ORCHARD, 160,
          "딴 과일을 한곳에 모아요.", "Ttan gwaireul hangose moayo.", "பறித்த பழங்களை ஒரே இடத்தில் சேகரிக்கிறேன்.", "I gather the picked fruit in one place."),
    vocab("상자에 담다", "sangjae damda", "பெட்டியில் இடுதல்.", "to put into a box", ORCHARD, 160,
          "포도를 상자에 담아요.", "Podoreul sangjae damayo.", "திராட்சையைப் பெட்டியில் இடுகிறேன்.", "I put the grapes into a box."),
    vocab("트럭에 싣다", "teureoge sitda", "லாரியில் ஏற்றுதல்.", "to load onto a truck", ORCHARD, 160,
          "배추를 트럭에 실어요.", "Baechureul teureoge sireoyo.", "சீன முட்டைக்கோஸை லாரியில் ஏற்றுகிறேன்.", "I load the cabbages onto a truck."),
    # Page 160: the fruit heading and seven pictured fruits.
    vocab("과일", "gwail", "பழம்.", "fruit", FRUIT, 160,
          "저는 과일을 좋아해요.", "Jeoneun gwaireul joahaeyo.", "எனக்குப் பழங்கள் பிடிக்கும்.", "I like fruit."),
    vocab("복숭아", "boksunga", "பீச் பழம்.", "peach", FRUIT, 160,
          "복숭아가 달고 맛있어요.", "Boksungaga dalgo masisseoyo.", "பீச் பழம் இனிப்பாகவும் சுவையாகவும் உள்ளது.", "The peach is sweet and delicious."),
    vocab("참외", "chamoe", "கொரிய முலாம்பழம்.", "oriental melon", FRUIT, 160,
          "여름에 참외를 많이 먹어요.", "Yeoreume chamoereul mani meogeoyo.", "கோடைக்காலத்தில் கொரிய முலாம்பழத்தை அதிகம் சாப்பிடுகிறேன்.", "I eat a lot of oriental melons in summer."),
    vocab("배", "bae", "பேரிக்காய்.", "pear", FRUIT, 160,
          "배를 깎아서 먹어요.", "Baereul kkakkaseo meogeoyo.", "பேரிக்காயைத் தோல் சீவிச் சாப்பிடுகிறேன்.", "I peel the pear and eat it."),
    vocab("감", "gam", "பெர்சிமன் பழம்.", "persimmon", FRUIT, 160,
          "감나무에 감이 많아요.", "Gamnamue gami manayo.", "பெர்சிமன் மரத்தில் பழங்கள் அதிகமாக உள்ளன.", "There are many persimmons on the persimmon tree."),
    vocab("귤", "gyul", "மாண்டரின் ஆரஞ்சு.", "tangerine", FRUIT, 160,
          "귤을 한 상자 샀어요.", "Gyureul han sangja sasseoyo.", "ஒரு பெட்டி மாண்டரின் ஆரஞ்சு வாங்கினேன்.", "I bought a box of tangerines."),
    vocab("블루베리", "beulluberi", "புளூபெர்ரி.", "blueberry", FRUIT, 160,
          "블루베리는 작고 동그래요.", "Beulluberineun jakgo donggeuraeyo.", "புளூபெர்ரி சிறியதாகவும் உருண்டையாகவும் இருக்கும்.", "Blueberries are small and round."),
    vocab("포도", "podo", "திராட்சை.", "grape", FRUIT, 160,
          "포도를 씻어서 드세요.", "Podoreul ssiseoseo deuseyo.", "திராட்சையைக் கழுவிச் சாப்பிடுங்கள்.", "Wash the grapes before you eat them."),
    # Page 160: five related words in the blue strip.
    vocab("살짝", "saljjak", "லேசாக; மெதுவாக.", "lightly", ORCHARD_RELATED, 160,
          "문을 살짝 닫아 주세요.", "Muneul saljjak dada juseyo.", "கதவை மெதுவாக மூடுங்கள்.", "Please close the door lightly."),
    vocab("익다", "ikda", "பழுத்தல்.", "to ripen", ORCHARD_RELATED, 160,
          "감이 아직 안 익었어요.", "Gami ajik an igeosseoyo.", "பெர்சிமன் பழம் இன்னும் பழுக்கவில்லை.", "The persimmons have not ripened yet."),
    vocab("붉다", "bukda", "சிவப்பாக இருத்தல்.", "to be red", ORCHARD_RELATED, 160,
          "이 사과는 색이 붉어요.", "I sagwaneun saegi bulgeoyo.", "இந்த ஆப்பிள் சிவப்பு நிறத்தில் உள்ளது.", "This apple is red.", "medium"),
    vocab("변하다", "byeonhada", "மாறுதல்.", "to change", ORCHARD_RELATED, 160,
          "가을에 나뭇잎 색이 변해요.", "Gaeure namunnip saegi byeonhaeyo.", "இலையுதிர் காலத்தில் இலைகளின் நிறம் மாறுகிறது.", "The color of the leaves changes in autumn."),
    vocab("손자국이 남다", "sonjagugi namda", "கைத்தடம் பதிதல்.", "to have handprints", ORCHARD_RELATED, 160,
          "유리에 손자국이 남았어요.", "Yurie sonjagugi namasseoyo.", "கண்ணாடியில் கைத்தடம் பதிந்துள்ளது.", "There are handprints on the glass.", "medium"),
]

category_descriptions = {
    FIELD: "Seventeen places, tools, and tasks labeled in the paddy and field scene on page 157.",
    HARVEST: "The word for crop, three harvesting verbs, and seven crops grouped by how they are harvested on page 157.",
    FIELD_RELATED: "Ten useful words printed in the page 157 related-word strip.",
    ORCHARD: "Thirteen tasks and tools labeled in the orchard scene on page 160.",
    FRUIT: "The word for fruit and seven pictured fruits on page 160.",
    ORCHARD_RELATED: "Five useful words printed in the page 160 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    FIELD: "field-crops",
    HARVEST: "crops-and-harvesting",
    FIELD_RELATED: "field-crops-related-words",
    ORCHARD: "orchard-cultivation",
    FRUIT: "fruit",
    ORCHARD_RELATED: "orchard-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch45-v{item_index:03d}",
        "chapter": 45,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-45/vocabulary/items/ch45-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-45", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "tentative-plan-eulkka-hada",
        "koreanPattern": "-(으)ㄹ까 하다",
        "tamilTitle": "‘செய்யலாமா என்று நினைக்கிறேன்’ என்ற உறுதியாகாத திட்டம்",
        "beginnerSummaryTamil": "இன்னும் உறுதியாக முடிவு செய்யவில்லை, ஆனால் ஒன்றைச் செய்யும் எண்ணம் இருக்கிறது என்று சொல்ல வினைச்சொல்லுடன் -(으)ㄹ까 하다 சேர்க்கப்படுகிறது. எழுவாய் எப்போதும் ‘நான்’ அல்லது ‘நாங்கள்’ (தன்மை) ஆக இருக்கும்.",
        "rules": [
            {
                "titleTamil": "இறுதி மெய் இருந்தால்",
                "formula": "받침 ○ + -을까 하다 · 읽다 → 읽을까 하다",
                "explanationTamil": "வினைச்சொல்லின் வேரில் இறுதி மெய் இருந்தால் -을까 하다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறுதி மெய் இல்லாவிட்டால்",
                "formula": "받침 × + -ㄹ까 하다 · 자다 → 잘까 하다",
                "explanationTamil": "வேரில் இறுதி மெய் இல்லாவிட்டால் -ㄹ까 하다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறுதி மெய் ㄹ என்றால்",
                "formula": "받침 ‘ㄹ’ → -ㄹ까 하다 · 열다 → 열까 하다",
                "explanationTamil": "வேர் ㄹ இல் முடிந்தால் கூடுதல் ㄹ வராது; நேரடியாக 까 하다 சேரும்.",
            },
        ],
        "examples": [
            {
                "korean": "날씨가 추우니까 오늘은 따뜻한 음식을 먹을까 해요.",
                "romanization": "Nalssiga chuunikka oneureun ttatteuthan eumsigeul meogeulkka haeyo.",
                "tamilMeaning": "குளிராக இருப்பதால் இன்று சூடான உணவு சாப்பிடலாமா என்று நினைக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 158,
            },
            {
                "korean": "내일은 밭에 씨앗을 뿌릴까 해요.",
                "romanization": "Naeireun bate ssiaseul ppurilkka haeyo.",
                "tamilMeaning": "நாளை தோட்டத்தில் விதை தூவலாமா என்று நினைக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 158,
            },
            {
                "korean": "가: 닛차난 씨, 점심 먹고 뭘 할 거예요? · 나: 저는 작업장 청소를 할까 해요.",
                "romanization": "Ga: Nitchanan ssi, jeomsim meokgo mwol hal geoyeyo? · Na: Jeoneun jageopjang cheongsoreul halkka haeyo.",
                "tamilMeaning": "அ: நிட்சனன், மதிய உணவு சாப்பிட்ட பிறகு என்ன செய்யப் போகிறீர்கள்? · ஆ: நான் வேலை இடத்தைச் சுத்தம் செய்யலாமா என்று நினைக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 158,
            },
        ],
        "tipTamil": "-(으)ㄹ 거예요 முடிவான திட்டத்தைச் சொல்லும்; -(으)ㄹ까 해요 இன்னும் மாறக்கூடிய திட்டத்தைச் சொல்லும். மற்றவரின் திட்டத்தைப் பற்றிச் சொல்ல இதைப் பயன்படுத்த வேண்டாம்.",
        "sourcePages": [158],
    },
    {
        "id": "not-this-but-that-ji-malgo",
        "koreanPattern": "-지 말고",
        "tamilTitle": "‘இதைச் செய்யாமல் அதைச் செய்யுங்கள்’ என்று சொல்லுதல்",
        "beginnerSummaryTamil": "முதல் செயலைச் செய்ய வேண்டாம், அதற்குப் பதிலாக அடுத்த செயலைச் செய்ய வேண்டும் என்று சொல்ல வினைச்சொல்லுடன் -지 말고 சேர்க்கப்படுகிறது. தமிழில் ‘…ஆமல்’ அல்லது ‘…வேண்டாம்; அதற்குப் பதிலாக…’ என்று சொல்லலாம்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -지 말고",
                "formula": "담다 → 담지 말고 · 끄다 → 끄지 말고",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -지 말고 சேர்க்கவும். இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் வடிவம் மாறாது.",
            },
            {
                "titleTamil": "பின் பகுதி: கட்டளை அல்லது அழைப்பு",
                "formula": "A-지 말고 B-(으)세요 / B-(으)ㅂ시다",
                "explanationTamil": "பின்வரும் பகுதி பெரும்பாலும் -(으)세요 (செய்யுங்கள்) அல்லது -(으)ㅂ시다 (செய்வோம்) என்று முடியும்.",
            },
        ],
        "examples": [
            {
                "korean": "사과를 상자에 담지 말고 분류 작업부터 하세요.",
                "romanization": "Sagwareul sangjae damji malgo bullyu jageopbuteo haseyo.",
                "tamilMeaning": "ஆப்பிள்களைப் பெட்டியில் இடாமல் முதலில் வகைப்படுத்தும் வேலையைச் செய்யுங்கள்.",
                "source": "textbook",
                "sourcePage": 161,
            },
            {
                "korean": "오늘은 너무 추우니까 작업을 하지 말고 쉽시다.",
                "romanization": "Oneureun neomu chuunikka jageobeul haji malgo swipsida.",
                "tamilMeaning": "இன்று மிகவும் குளிராக இருப்பதால் வேலை செய்யாமல் ஓய்வெடுப்போம்.",
                "source": "textbook",
                "sourcePage": 161,
            },
            {
                "korean": "더우니까 에어컨을 끄지 말고 켜 두세요.",
                "romanization": "Deounikka eeokeoneul kkeuji malgo kyeo duseyo.",
                "tamilMeaning": "வெப்பமாக இருப்பதால் ஏர் கண்டிஷனரை அணைக்காமல் இயங்க விட்டுவிடுங்கள்.",
                "source": "textbook",
                "sourcePage": 161,
            },
        ],
        "tipTamil": "-지 마세요 ‘செய்யாதீர்கள்’ என்று மட்டும் சொல்லி முடியும்; -지 말고 அதற்குப் பதிலாக என்ன செய்ய வேண்டும் என்பதையும் சேர்த்துச் சொல்லும்.",
        "sourcePages": [161],
    },
]

source_limitations = [
    "Tracks 248, 249, 250, 251, and 252 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Sentence and conversation completion, picture conversations, grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "In the page 162 conversation, the fifth turn is labeled 사장님 although the other matching turns are labeled 반장님. The printed label is kept and noted beside the dialogue. Printed English wording such as “water deers” on page 159 is also kept as printed.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 45,
    "slug": "chapter-45",
    "title": "농작물 재배",
    "englishTitle": "Crop Cultivation",
    "description": "Learn vocabulary for paddy, field, and orchard work, talk about tentative plans with -(으)ㄹ까 하다, say what to do instead with -지 말고, and read about smart farms in Korea.",
    "heroImage": "/images/chapter-45/hero-crop-cultivation.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "작은 것은 따지 말고 큰 것만 따세요.",
        "romanization": "Jageun geoseun ttaji malgo keun geonman ttaseyo.",
        "tamilMeaning": "சிறியவற்றைப் பறிக்காமல் பெரியவற்றை மட்டும் பறியுங்கள்.",
        "englishMeaning": "Don't pick the small ones; pick only the big ones.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble after 아니요. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 156–165",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 156–165. The source-book sidecar preserves the opener and objectives, the page 157 field-crop vocabulary and unanswered picture sentences, the page 160 orchard vocabulary and unanswered picture conversations, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the smart farm article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(156, 166)),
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
SENTENCE_INSTRUCTIONS = text(
    "알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.",
    "Complete the sentences with the correct options as shown in the example.",
    learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.",
)
SPEAK_INSTRUCTIONS = text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL)


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch45-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 156,
    text("농작물 재배", "Crop Cultivation", learnerTamil="பயிர்ச் சாகுபடி"),
    [
        block("chapter-opening", "chapter-intro", text("농작물 재배", "Crop Cultivation", learnerTamil="பயிர்ச் சாகுபடி"), 1, 156,
            illustration=illustration("hero-crop-cultivation.webp", "Printed page 156 Chapter 45 opener showing a worker in a cap and gloves picking oranges into a blue crate, plus two speech bubbles about which fruit to pick."),
            paragraphs=[
                text("문법: -(으)ㄹ까 하다 · -지 말고", learnerEnglish="Grammar: -(으)ㄹ까 하다 · -지 말고"),
                text("전작 관련 어휘", "Vocabulary Related to Field Crops", learnerTamil="வயல் பயிர்கள் தொடர்பான சொற்கள்"),
                text("과수 재배 관련 어휘", "Vocabulary Related to Orchard Cultivation", learnerTamil="பழமரச் சாகுபடி தொடர்பான சொற்கள்"),
                text("문화와 정보: 스마트팜", "Culture & Information: Smart Farms", learnerTamil="கலாச்சாரமும் தகவலும்: ஸ்மார்ட் பண்ணைகள்"),
            ],
            examples=[
                text("이것도 딸까요?", learnerEnglish="Shall I pick this one too?", learnerTamil="இதையும் பறிக்கட்டுமா?"),
                text("아니요. 작은 것은 따지 말고 큰 것만 따세요.", learnerEnglish="No. Don't pick the small ones; pick only the big ones.", learnerTamil="வேண்டாம். சிறியவற்றைப் பறிக்காமல் பெரியவற்றை மட்டும் பறியுங்கள்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 156,
            paragraphs=[
                text("농작물 재배에 필요한 어휘와 표현을 사용할 수 있다.", "Can use the vocabulary and expressions needed for farm work.", learnerTamil="பயிர்ச் சாகுபடிக்குத் தேவையான சொற்களையும் சொற்றொடர்களையும் பயன்படுத்த முடியும்."),
                text("작업 중 금지 사항에 대해 말할 수 있다.", "Can talk about prohibited actions during work.", learnerTamil="வேலையின்போது செய்யக் கூடாதவற்றைப் பற்றிப் பேச முடியும்."),
            ]),
    ]))

pages.append(page(2, 157,
    text("어휘 1 · 전작", "VOCABULARY 1 · Field Crops", learnerTamil="சொற்கள் 1 · வயல் பயிர்கள்"),
    [
        block("field-crops-vocabulary", "vocabulary", text("전작 관련 어휘", "Field Crops", learnerTamil="வயல் பயிர்கள் தொடர்பான சொற்கள்"), 2, 157,
            illustration=illustration("vocabulary/field-crops.webp", "Printed page 157 farm scene with seventeen labels across a paddy and a field, above photos of seven crops grouped under picking, pulling out, and digging."),
            vocabularyIds=vocabulary_ids(1, 17)),
        block("crops-and-harvesting-vocabulary", "vocabulary", text("농작물", "crop", learnerTamil="பயிர்கள்"), 2, 157,
            source_note="Below the scene, the page groups seven crops by harvesting verb: 따다 (고추, 오이, 호박), 뽑다 (배추, 무), and 캐다 (고구마, 감자).",
            vocabularyIds=vocabulary_ids(18, 28)),
        block("field-crops-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 157,
            source_note="The blue strip below the page 157 vocabulary contains ten related words.",
            vocabularyIds=vocabulary_ids(29, 38)),
        block("field-work-sentence-practice", "activity", SENTENCE_INSTRUCTIONS, 2, 157,
            illustration=illustration("practice/field-work-sentences.webp", "Printed page 157 four-item word bank, one completed example, and three pictures of field work beside unanswered sentences."),
            examples=[text("감자를 캐고 있어요.", learnerEnglish="I am digging up potatoes.", learnerTamil="உருளைக்கிழங்கைத் தோண்டி எடுத்துக்கொண்டிருக்கிறேன்.")],
            activities=[activity("field-work-sentence-completion", "open-response", SENTENCE_INSTRUCTIONS,
                prompt_items=[
                    text("주다", learnerEnglish="to give; to apply", learnerTamil="கொடுத்தல்; இடுதல்"),
                    text("뽑다", learnerEnglish="to pull out", learnerTamil="பிடுங்குதல்"),
                    text("캐다", learnerEnglish="to dig up", learnerTamil="தோண்டி எடுத்தல்"),
                    text("파다", learnerEnglish="to dig", learnerTamil="தோண்டுதல்"),
                ],
                questions=[
                    question("field-work-sentence-1", text(f"(1) 배추를 {BLANK}.", learnerEnglish=f"(1) {BLANK} the cabbage.", learnerTamil=f"(1) சீன முட்டைக்கோஸை {BLANK}.")),
                    question("field-work-sentence-2", text(f"(2) 거름을 {BLANK}.", learnerEnglish=f"(2) {BLANK} the fertilizer.", learnerTamil=f"(2) எருவை {BLANK}.")),
                    question("field-work-sentence-3", text(f"(3) 땅을 {BLANK}.", learnerEnglish=f"(3) {BLANK} the ground.", learnerTamil=f"(3) நிலத்தை {BLANK}.")),
                ],
                note="Only the printed example is complete; the word bank and three sentence blanks remain unanswered.")]),
    ]))

EULKKA_CONVERSATION = text("그림을 보고 ‘-(으)ㄹ까 하다’를 사용해 대화를 완성하세요.", "Look at the pictures and complete the conversations using ‘-(으)ㄹ까 하다’.", learnerTamil="படங்களைப் பார்த்து ‘-(으)ㄹ까 하다’ பயன்படுத்தி உரையாடல்களை நிறைவு செய்யுங்கள்.")
EULKKA_SPEAKING = text("그림을 보고 [보기]와 같이 대화해 보세요.", "Look at the pictures and practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து உரையாடிப் பயிற்சி செய்யுங்கள்.")
pages.append(page(3, 158,
    text("문법 1 · -(으)ㄹ까 하다", "GRAMMAR 1 · -(으)ㄹ까 하다", learnerTamil="இலக்கணம் 1 · -(으)ㄹ까 하다"),
    [
        block("eulkka-hada-grammar", "grammar", text(korean="-(으)ㄹ까 하다", learnerEnglish="Grammar: -(으)ㄹ까 하다", learnerTamil="உறுதியாகாத திட்டத்தைச் சொல்லும் -(으)ㄹ까 하다"), 3, 158,
            source_note="The printed English explanation does not translate the Korean sentence 주어는 1인칭이 된다 (the subject is the first person).",
            illustration=illustration("grammar/eulkka-hada-pattern.webp", "Printed page 158 explanation, conjugation table, and examples for -(으)ㄹ까 하다."),
            paragraphs=[
                text("‘-(으)ㄹ까 하다’는 동사에 붙어 확실하게 정하지는 않았지만 할 의지가 있음을 나타낸다. 주어는 1인칭이 된다.", "‘-(으)ㄹ까 하다’ attaches to a verb to express that an intention to do something has not yet been decided for certain.", learnerEnglish="The subject is the first person (I or we).", learnerTamil="‘-(으)ㄹ까 하다’ வினைச்சொல்லுடன் சேர்ந்து, உறுதியாக முடிவு செய்யாவிட்டாலும் ஒன்றைச் செய்யும் எண்ணம் இருப்பதைக் காட்டுகிறது. எழுவாய் தன்மை (நான் / நாங்கள்) ஆக இருக்கும்."),
                text("받침 ○: -을까 하다 (읽다 → 읽을까 하다)\n받침 ×, 받침 ‘ㄹ’: -ㄹ까 하다 (자다 → 잘까 하다, 열다 → 열까 하다)", learnerEnglish="After a final consonant use -을까 하다; after a vowel or a final ㄹ use -ㄹ까 하다.", learnerTamil="இறுதி மெய் இருந்தால் -을까 하다; இறுதி மெய் இல்லாவிட்டால் அல்லது ㄹ இருந்தால் -ㄹ까 하다."),
            ],
            examples=[
                text("날씨가 추우니까 오늘은 따뜻한 음식을 먹을까 해요.", learnerEnglish="It is cold, so I am thinking of eating something warm today.", learnerTamil="குளிராக இருப்பதால் இன்று சூடான உணவு சாப்பிடலாமா என்று நினைக்கிறேன்."),
                text("내일은 밭에 씨앗을 뿌릴까 해요.", learnerEnglish="I am thinking of sowing seeds in the field tomorrow.", learnerTamil="நாளை தோட்டத்தில் விதை தூவலாமா என்று நினைக்கிறேன்."),
                text("가: 닛차난 씨, 점심 먹고 뭘 할 거예요?\n나: 저는 작업장 청소를 할까 해요.", learnerEnglish="A: Nitchanan, what will you do after lunch?\nB: I am thinking of cleaning the workplace.", learnerTamil="அ: நிட்சனன், மதிய உணவு சாப்பிட்ட பிறகு என்ன செய்யப் போகிறீர்கள்?\nஆ: நான் வேலை இடத்தைச் சுத்தம் செய்யலாமா என்று நினைக்கிறேன்."),
            ]),
        block("eulkka-hada-conversation-practice", "activity", EULKKA_CONVERSATION, 3, 158,
            illustration=illustration("practice/eulkka-hada-conversations.webp", "Printed page 158 four pictures with verb labels beside unanswered conversations about plans on a farm."),
            activities=[activity("eulkka-hada-conversation-completion", "open-response", EULKKA_CONVERSATION,
                questions=[
                    question("eulkka-hada-conversation-1", text(f"(1) [따다] 가: 오후에 뭘 할 거예요?\n나: 오이를 {BLANK}.", learnerEnglish=f"(1) [to pick] A: What will you do in the afternoon?\nB: {BLANK} the cucumbers.", learnerTamil=f"(1) [பறித்தல்] அ: பிற்பகலில் என்ன செய்யப் போகிறீர்கள்?\nஆ: வெள்ளரிக்காயை {BLANK}.")),
                    question("eulkka-hada-conversation-2", text(f"(2) [심다] 가: 내일은 뭘 할 거예요?\n나: 밭에 모종을 {BLANK}.", learnerEnglish=f"(2) [to plant] A: What will you do tomorrow?\nB: {BLANK} the seedlings in the field.", learnerTamil=f"(2) [நடுதல்] அ: நாளை என்ன செய்யப் போகிறீர்கள்?\nஆ: தோட்டத்தில் நாற்றுகளை {BLANK}.")),
                    question("eulkka-hada-conversation-3", text(f"(3) [사다] 가: 뭘 사실 거예요?\n나: 파종 상자를 {BLANK}.", learnerEnglish=f"(3) [to buy] A: What will you buy?\nB: {BLANK} sowing trays.", learnerTamil=f"(3) [வாங்குதல்] அ: என்ன வாங்கப் போகிறீர்கள்?\nஆ: விதைத் தட்டுகளை {BLANK}.")),
                    question("eulkka-hada-conversation-4", text(f"(4) [설치하다] 가: 주말에 뭘 하실 거예요?\n나: 비닐하우스를 {BLANK}.", learnerEnglish=f"(4) [to set up] A: What will you do on the weekend?\nB: {BLANK} the greenhouse.", learnerTamil=f"(4) [அமைத்தல்] அ: வார இறுதியில் என்ன செய்யப் போகிறீர்கள்?\nஆ: பசுமைக்குடிலை {BLANK}.")),
                ],
                note="The verb in square brackets is the label printed under each picture. All four blanks remain unanswered.")]),
        block("eulkka-hada-speaking-practice", "activity", EULKKA_SPEAKING, 3, 158,
            illustration=illustration("practice/eulkka-hada-speaking.webp", "Printed page 158 completed example about moving fertilizer with a cart and four picture pairs that match a farm task with a tool."),
            examples=[text("가: 어떻게 비료를 옮길 거예요?\n나: 수레로 옮길까 해요.", learnerEnglish="A: How will you move the fertilizer?\nB: I am thinking of moving it with a cart.", learnerTamil="அ: உரத்தை எப்படி எடுத்துச் செல்லப் போகிறீர்கள்?\nஆ: தள்ளுவண்டியில் எடுத்துச் செல்லலாமா என்று நினைக்கிறேன்.")],
            activities=[activity("eulkka-hada-speaking-cues", "speaking", EULKKA_SPEAKING,
                prompt_items=[
                    text("(1) 모판을 옮기다 → 트랙터", learnerEnglish="(1) move the seedbed → tractor", learnerTamil="(1) நாற்றங்காலை எடுத்துச் செல்லுதல் → டிராக்டர்"),
                    text("(2) 감자를 캐다 → 호미", learnerEnglish="(2) dig up potatoes → hoe", learnerTamil="(2) உருளைக்கிழங்கைத் தோண்டி எடுத்தல் → களைக்கொத்து"),
                    text("(3) 벼를 베다 → 낫", learnerEnglish="(3) cut rice stalks → sickle", learnerTamil="(3) நெல் அறுத்தல் → அரிவாள்"),
                    text("(4) 밭에 물을 주다 → 호스", learnerEnglish="(4) water the field → hose", learnerTamil="(4) தோட்டத்திற்கு நீர் விடுதல் → ஹோஸ் குழாய்"),
                ],
                note="Only the printed example is complete; the four picture pairs remain speaking prompts.")]),
    ]))

pages.append(page(4, 159,
    text("대화 1 · 전작", "CONVERSATION 1 · Field Crops", learnerTamil="உரையாடல் 1 · வயல் பயிர்கள்"),
    [
        block("damaged-field-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 159,
            source_note="Printed audio track 248; no playable recording was supplied or found. The printed English “the field is a mess. the ground is dug up” and “water deers” is kept as printed.",
            illustration=illustration("conversation/damaged-field-dialogue.webp", "Printed page 159 conversation between Thalindu and the farm owner about a field damaged by water deer, with a photo of a worker holding wire netting."),
            audio=unavailable_audio(248),
            dialogue=[
                turn("다린두", "Thalindu", "사장님, 밭이 엉망이에요. 땅도 파이고 나뭇가지들도 다 부러졌어요.", "Sajangnim, the field is a mess. the ground is dug up and the tree branches are all broken.", "முதலாளி, தோட்டம் அலங்கோலமாக இருக்கிறது. நிலமும் தோண்டப்பட்டு, மரக்கிளைகளும் எல்லாம் முறிந்துவிட்டன."),
                turn("사장님", "Sajangnim", "이런, 밤에 고라니가 내려와서 열매와 잎사귀를 따 먹은 것 같네요.", "Oh no, it seems like the water deers came down at night and ate the fruits and leaves.", "அடடா, இரவில் நீர் மான்கள் இறங்கி வந்து காய்களையும் இலைகளையும் பறித்துத் தின்றுவிட்டன போலிருக்கிறது."),
                turn("다린두", "Thalindu", "여기 보니까 울타리망 밑으로 들어온 것 같아요.", "It looks like they got in under the net fence here.", "இங்கே பார்த்தால், வலை வேலிக்கு அடியில் நுழைந்து வந்தது போலிருக்கிறது."),
                turn("사장님", "Sajangnim", "그러네요. 울타리망을 튼튼한 것으로 다시 쳐야겠어요. 창고에 울타리망이 있는데 좀 갖다주세요.", "Right, we should put up a sturdier net fence. There is one in the warehouse, could you go get it please?", "ஆமாம். உறுதியான வலை வேலியை மீண்டும் அமைக்க வேண்டும். கிடங்கில் வலை வேலி இருக்கிறது; கொஞ்சம் கொண்டு வாருங்கள்."),
                turn("다린두", "Thalindu", "네. 여기 지주대도 넘어져서 다시 박아야겠어요.", "Sure. Also, the support posts have fallen over, so we’ll have to put them back in place.", "சரி. இங்கே தாங்கு கம்புகளும் சாய்ந்துவிட்டதால் மீண்டும் அடித்து நட வேண்டும்."),
                turn("사장님", "Sajangnim", "그럼 망치하고 케이블타이도 같이 가져오세요.", "Then bring the hammer and cable ties as well.", "அப்படியானால் சுத்தியலையும் கேபிள் டைகளையும் சேர்த்துக் கொண்டு வாருங்கள்."),
            ]),
        block("damaged-field-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 159,
            illustration=illustration("practice/damaged-field-answer-me.webp", "Printed page 159 two unanswered comprehension questions about the problem in the field and what to bring from the warehouse."),
            activities=[activity("damaged-field-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("damaged-field-question-1", text("밭에 무슨 문제가 있어요?", "What problem is there in the field?", learnerTamil="தோட்டத்தில் என்ன பிரச்சினை?")),
                    question("damaged-field-question-2", text("다린두 씨는 창고에서 뭘 가져와야 돼요?", "What should Thalindu bring from the warehouse?", learnerTamil="தரிந்து கிடங்கிலிருந்து என்ன கொண்டு வர வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("field-work-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 159,
            illustration=illustration("practice/field-work-speaking.webp", "Printed page 159 completed sample dialogue and two speaking cue sets about field work, beside a drawing of a worker filling a paddy with water."),
            examples=[text("가: 오늘은 뭘 할 거예요?\n나: 논에 물을 댈까 해요. 곧 모내기를 한다고 해서요.\n가: 그래요? 그럼 같이 합시다. 호스를 가져올게요.", learnerEnglish="A: What will you do today?\nB: I am thinking of watering the paddy. They say we will plant the rice seedlings soon.\nA: Really? Then let’s do it together. I’ll bring the hose.", learnerTamil="அ: இன்று என்ன செய்யப் போகிறீர்கள்?\nஆ: நெல் வயலுக்கு நீர் பாய்ச்சலாமா என்று நினைக்கிறேன். விரைவில் நெல் நாற்று நடுவார்கள் என்று சொன்னார்கள்.\nஅ: அப்படியா? அப்படியானால் சேர்ந்து செய்வோம். நான் ஹோஸ் குழாயைக் கொண்டு வருகிறேன்.")],
            activities=[activity("field-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("논에 물을 대다 · 모내기를 하다 · 호스", learnerEnglish="water the paddy · plant rice seedlings · hose", learnerTamil="நெல் வயலுக்கு நீர் பாய்ச்சுதல் · நெல் நாற்று நடுதல் · ஹோஸ் குழாய்"),
                    text("밭에 거름을 주다 · 모종을 심다 · 거름", learnerEnglish="apply fertilizer to the field · plant seedlings · fertilizer", learnerTamil="தோட்டத்திற்கு எரு இடுதல் · நாற்று நடுதல் · எரு"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("nh-lh-hieut-dropping-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 159,
            source_note="Printed audio track 249; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/nh-lh-hieut-dropping.webp", "Printed page 159 pronunciation rule for silent ㅎ after ㄶ or ㅀ before a vowel, with four examples."),
            audio=unavailable_audio(249),
            paragraphs=[text("‘ㄶ, ㅀ’ 뒤에 모음으로 시작된 어미나 접미사가 결합되는 경우에는 ‘ㅎ’를 발음하지 않는다.", "When an ending or a suffix starting with a vowel is attached after ‘ㄶ’ or ‘ㅀ’, the ‘ㅎ’ is not pronounced.", learnerTamil="‘ㄶ, ㅀ’-க்குப் பின் உயிரெழுத்தில் தொடங்கும் விகுதி அல்லது பின்னொட்டு சேரும்போது ‘ㅎ’ உச்சரிக்கப்படாது.")],
            examples=[
                text("(1) 않아요[아나요] · 않을까요?[아늘까요]", learnerEnglish="do not · might it not?", learnerTamil="செய்வதில்லை · அப்படி இருக்காதா?"),
                text("(2) 싫어요[시러요] · 닳았어[다라써]", learnerEnglish="I dislike it · it wore out", learnerTamil="பிடிக்கவில்லை · தேய்ந்துவிட்டது"),
            ]),
    ]))

ORCHARD_PRACTICE = text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(5, 160,
    text("어휘 2 · 과수 재배", "VOCABULARY 2 · Orchard Cultivation", learnerTamil="சொற்கள் 2 · பழமரச் சாகுபடி"),
    [
        block("orchard-cultivation-vocabulary", "vocabulary", text("과수 재배 관련 어휘", "Orchard Cultivation", learnerTamil="பழமரச் சாகுபடி தொடர்பான சொற்கள்"), 5, 160,
            illustration=illustration("vocabulary/orchard-cultivation.webp", "Printed page 160 orchard scene with thirteen labels for tasks and tools, above photos of seven fruits."),
            vocabularyIds=vocabulary_ids(39, 51)),
        block("fruit-vocabulary", "vocabulary", text("과일", "fruit", learnerTamil="பழங்கள்"), 5, 160,
            vocabularyIds=vocabulary_ids(52, 59)),
        block("orchard-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 160,
            source_note="The blue strip below the page 160 vocabulary contains five related words.",
            vocabularyIds=vocabulary_ids(60, 64)),
        block("orchard-conversation-practice", "activity", ORCHARD_PRACTICE, 5, 160,
            illustration=illustration("practice/orchard-conversations.webp", "Printed page 160 four-item word bank and four pictures beside unanswered conversations about fruit work and weeding."),
            activities=[activity("orchard-conversation-completion", "open-response", ORCHARD_PRACTICE,
                prompt_items=[
                    text("담다", learnerEnglish="to put into", learnerTamil="இடுதல்; நிரப்புதல்"),
                    text("따다", learnerEnglish="to pick", learnerTamil="பறித்தல்"),
                    text("씌우다", learnerEnglish="to cover", learnerTamil="மூடுதல்"),
                    text("제거하다", learnerEnglish="to remove", learnerTamil="அகற்றுதல்"),
                ],
                questions=[
                    question("orchard-conversation-1", text(f"(1) 가: 뭘 할까요?\n나: 비닐하우스에 가서 딸기를 {BLANK}.", learnerEnglish=f"(1) A: What shall I do?\nB: Go to the greenhouse and {BLANK} the strawberries.", learnerTamil=f"(1) அ: நான் என்ன செய்யட்டும்?\nஆ: பசுமைக்குடிலுக்குச் சென்று ஸ்ட்ராபெர்ரியை {BLANK}.")),
                    question("orchard-conversation-2", text(f"(2) 가: 뭘 했어요?\n나: 귤을 상자에 {BLANK}.", learnerEnglish=f"(2) A: What did you do?\nB: {BLANK} the tangerines in a box.", learnerTamil=f"(2) அ: என்ன செய்தீர்கள்?\nஆ: மாண்டரின் ஆரஞ்சுகளைப் பெட்டியில் {BLANK}.")),
                    question("orchard-conversation-3", text(f"(3) 가: 뭘 해야 돼요?\n나: 예초기로 잡초를 {BLANK}.", learnerEnglish=f"(3) A: What do I have to do?\nB: {BLANK} the weeds with a weed cutter.", learnerTamil=f"(3) அ: என்ன செய்ய வேண்டும்?\nஆ: புல்வெட்டும் இயந்திரத்தால் களைகளை {BLANK}.")),
                    question("orchard-conversation-4", text(f"(4) 가: 뭘 하고 있어요?\n나: 복숭아에 봉지를 {BLANK}.", learnerEnglish=f"(4) A: What are you doing?\nB: {BLANK} bags on the peaches.", learnerTamil=f"(4) அ: என்ன செய்துகொண்டிருக்கிறீர்கள்?\nஆ: பீச் பழங்களுக்குப் பை {BLANK}.")),
                ],
                note="No example is completed on the page; the word bank and all four conversation blanks remain unanswered.")]),
    ]))

MALGO_PICTURES = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(6, 161,
    text("문법 2 · -지 말고", "GRAMMAR 2 · -지 말고", learnerTamil="இலக்கணம் 2 · -지 말고"),
    [
        block("ji-malgo-grammar", "grammar", text(korean="-지 말고", learnerEnglish="Grammar: -지 말고", learnerTamil="‘இதைச் செய்யாமல் அதைச் செய்’ என்று சொல்லும் -지 말고"), 6, 161,
            illustration=illustration("grammar/ji-malgo-pattern.webp", "Printed page 161 explanation of -지 말고 with three examples about sorting apples, resting on a cold day, and an air conditioner."),
            paragraphs=[
                text("‘-지 말고’는 동사에 붙어 앞 절의 행위 대신에 뒤 절의 행위를 해야 함을 나타낸다.", "‘-지 말고’ is attached to a verb to indicate that the action in the following clause should be done instead of the action in the preceding clause.", learnerTamil="‘-지 말고’ வினைச்சொல்லுடன் சேர்ந்து, முன்பகுதியில் உள்ள செயலுக்குப் பதிலாகப் பின்பகுதியில் உள்ள செயலைச் செய்ய வேண்டும் என்பதைக் காட்டுகிறது."),
            ],
            examples=[
                text("사과를 상자에 담지 말고 분류 작업부터 하세요.", learnerEnglish="Don’t put the apples in the box; do the sorting first.", learnerTamil="ஆப்பிள்களைப் பெட்டியில் இடாமல் முதலில் வகைப்படுத்தும் வேலையைச் செய்யுங்கள்."),
                text("오늘은 너무 추우니까 작업을 하지 말고 쉽시다.", learnerEnglish="It is too cold today, so let’s rest instead of working.", learnerTamil="இன்று மிகவும் குளிராக இருப்பதால் வேலை செய்யாமல் ஓய்வெடுப்போம்."),
                text("더우니까 에어컨을 끄지 말고 켜 두세요.", learnerEnglish="It is hot, so don’t turn off the air conditioner; leave it on.", learnerTamil="வெப்பமாக இருப்பதால் ஏர் கண்டிஷனரை அணைக்காமல் இயங்க விட்டுவிடுங்கள்."),
            ]),
        block("ji-malgo-sentence-practice", "activity", SENTENCE_INSTRUCTIONS, 6, 161,
            illustration=illustration("practice/ji-malgo-sentences.webp", "Printed page 161 four-item word bank, one completed example, and three unanswered sentences using -지 말고."),
            examples=[text("마스크를 벗지 말고 쓰고 하세요.", learnerEnglish="Don’t take off your mask; do it with the mask on.", learnerTamil="முகக்கவசத்தைக் கழற்றாமல் அணிந்துகொண்டே செய்யுங்கள்.")],
            activities=[activity("ji-malgo-sentence-completion", "open-response", SENTENCE_INSTRUCTIONS,
                prompt_items=[
                    text("벗다", learnerEnglish="to take off", learnerTamil="கழற்றுதல்"),
                    text("두다", learnerEnglish="to put; to leave", learnerTamil="வைத்தல்"),
                    text("뿌리다", learnerEnglish="to scatter; to spray", learnerTamil="தூவுதல்; தெளித்தல்"),
                    text("올라가다", learnerEnglish="to go up", learnerTamil="ஏறுதல்"),
                ],
                questions=[
                    question("ji-malgo-sentence-1", text(f"(1) 참외를 거기에 {BLANK} 저쪽으로 옮기세요.", learnerEnglish=f"(1) {BLANK} the oriental melons there; move them over there.", learnerTamil=f"(1) கொரிய முலாம்பழங்களை அங்கே {BLANK} அந்தப் பக்கம் எடுத்துச் செல்லுங்கள்.")),
                    question("ji-malgo-sentence-2", text(f"(2) 아직 비료를 {BLANK} 기다리세요.", learnerEnglish=f"(2) {BLANK} the fertilizer yet; wait.", learnerTamil=f"(2) இப்போதைக்கு உரத்தை {BLANK} காத்திருங்கள்.")),
                    question("ji-malgo-sentence-3", text(f"(3) 사다리에 {BLANK} 아래에서 따세요.", learnerEnglish=f"(3) {BLANK} the ladder; pick them from below.", learnerTamil=f"(3) ஏணியில் {BLANK} கீழிருந்து பறியுங்கள்.")),
                ],
                note="Only the printed example is complete; the word bank and three sentence blanks remain unanswered.")]),
        block("ji-malgo-picture-practice", "activity", MALGO_PICTURES, 6, 161,
            illustration=illustration("practice/ji-malgo-picture-conversations.webp", "Printed page 161 four picture pairs marked with a red cross and a red circle, beside unanswered conversations."),
            activities=[activity("ji-malgo-picture-conversation-completion", "open-response", MALGO_PICTURES,
                questions=[
                    question("ji-malgo-picture-1", text(f"(1) 가: 잡초를 뽑을까요?\n나: 네. 그런데 뿌리가 깊으니까 손으로 {BLANK} 호미를 사용하세요.", learnerEnglish=f"(1) A: Shall I pull out the weeds?\nB: Yes. But the roots are deep, so {BLANK} by hand; use a hoe.", learnerTamil=f"(1) அ: களைகளைப் பிடுங்கட்டுமா?\nஆ: ஆம். ஆனால் வேர்கள் ஆழமாக இருப்பதால் கையால் {BLANK} களைக்கொத்தைப் பயன்படுத்துங்கள்.")),
                    question("ji-malgo-picture-2", text(f"(2) 가: 상자를 옮길까요?\n나: 네. 그런데 무거우니까 손으로 {BLANK} 수레로 옮기세요.", learnerEnglish=f"(2) A: Shall I move the boxes?\nB: Yes. But they are heavy, so {BLANK} by hand; move them with a cart.", learnerTamil=f"(2) அ: பெட்டிகளை எடுத்துச் செல்லட்டுமா?\nஆ: ஆம். ஆனால் கனமாக இருப்பதால் கையால் {BLANK} தள்ளுவண்டியில் எடுத்துச் செல்லுங்கள்.")),
                    question("ji-malgo-picture-3", text(f"(3) 가: 사과를 더 딸까요?\n나: 아니요. 사과를 {BLANK} 분류해서 상자에 담으세요.", learnerEnglish=f"(3) A: Shall I pick more apples?\nB: No. {BLANK} the apples; sort them and put them in boxes.", learnerTamil=f"(3) அ: இன்னும் ஆப்பிள்களைப் பறிக்கட்டுமா?\nஆ: வேண்டாம். ஆப்பிள்களை {BLANK} வகைப்படுத்திப் பெட்டியில் இடுங்கள்.")),
                    question("ji-malgo-picture-4", text(f"(4) 가: 복숭아 나무에 농약을 칠까요?\n나: 아니요. 지금 농약을 {BLANK} 봉지부터 씌우세요.", learnerEnglish=f"(4) A: Shall I spray pesticide on the peach trees?\nB: No. {BLANK} the pesticide now; cover them with bags first.", learnerTamil=f"(4) அ: பீச் மரங்களுக்குப் பூச்சிக்கொல்லி தெளிக்கட்டுமா?\nஆ: வேண்டாம். இப்போது பூச்சிக்கொல்லியை {BLANK} முதலில் பைகளால் மூடுங்கள்.")),
                ],
                note="In each printed pair, the red cross marks what not to do and the red circle marks what to do. All four blanks remain unanswered.")]),
    ]))

pages.append(page(7, 162,
    text("대화 2 · 과수 재배", "CONVERSATION 2 · Orchard Cultivation", learnerTamil="உரையாடல் 2 · பழமரச் சாகுபடி"),
    [
        block("peach-picking-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 162,
            source_note="Printed audio track 250; no playable recording was supplied or found. The fifth turn is labeled 사장님 in print although the other matching turns are labeled 반장님; the printed label is kept.",
            illustration=illustration("conversation/peach-picking-dialogue.webp", "Printed page 162 conversation between a foreman and Aziza about how to pick peaches, with a photo of a worker picking peaches into a blue bucket."),
            audio=unavailable_audio(250),
            dialogue=[
                turn("반장님", "Foreman", "주말에 비가 온다고 하니까 오늘은 복숭아부터 땁시다.", "Let's pick the peaches today since it's supposed to rain on the weekend.", "வார இறுதியில் மழை பெய்யும் என்று சொல்வதால் இன்று முதலில் பீச் பழங்களைப் பறிப்போம்."),
                turn("아지자", "Aziza", "복숭아를 처음 따 보는데 어떻게 하면 돼요?", "This is my first time picking peaches, how do I do it?", "நான் முதல் முறையாகப் பீச் பறிக்கிறேன்; எப்படிச் செய்ய வேண்டும்?"),
                turn("반장님", "Foreman", "먼저 복숭아 나뭇가지를 위로 올리세요. 그리고 초록색 복숭아는 따지 말고 붉은 복숭아만 따면 돼요.", "First, lift the peach branch upward. Don’t pick the green peaches, just pick the red ones.", "முதலில் பீச் மரக்கிளையை மேலே உயர்த்துங்கள். பச்சை நிறப் பீச்களைப் பறிக்காமல் சிவந்த பீச்களை மட்டும் பறித்தால் போதும்."),
                turn("아지자", "Aziza", "그런데 복숭아를 손으로 따요?", "Oh, peaches are picked by hand?", "ஆனால் பீச் பழங்களைக் கையால் பறிக்க வேண்டுமா?"),
                turn("사장님", "Sajangnim", "네. 익은 복숭아는 옆으로 살짝 돌리면 쉽게 딸 수 있어요. 복숭아에 털이 있으니까 장갑을 벗지 말고 꼭 끼고 따세요.", "Yes. You can easily pick ripe peaches by gently turning them sideways. Since peaches have fuzz, don't take your gloves off, keep them on and pick the peaches.", "ஆம். பழுத்த பீச்சைப் பக்கவாட்டில் லேசாகத் திருப்பினால் எளிதாகப் பறிக்கலாம். பீச்சில் மெல்லிய முடிகள் இருப்பதால் கையுறையைக் கழற்றாமல் கண்டிப்பாக அணிந்து பறியுங்கள்."),
                turn("아지자", "Aziza", "이렇게 따면 돼요?", "Is this the right way to pick them?", "இப்படிப் பறித்தால் சரியா?"),
                turn("반장님", "Foreman", "맞아요. 그런데 복숭아를 손으로 세게 누르면 손자국이 남고 검은색으로 변하니까 조심해야 돼요.", "That's right. But if you press the peaches too hard with your hand, it will leave handprints and turn black, so be careful.", "சரிதான். ஆனால் பீச்சைக் கையால் பலமாக அழுத்தினால் கைத்தடம் பதிந்து கறுப்பு நிறமாக மாறிவிடும்; அதனால் கவனமாக இருக்க வேண்டும்."),
            ]),
        block("peach-picking-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 162,
            illustration=illustration("practice/peach-picking-answer-me.webp", "Printed page 162 two unanswered comprehension questions about Aziza's work today and how to pick peaches."),
            activities=[activity("peach-picking-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("peach-picking-question-1", text("아지자 씨는 오늘 무슨 일을 할 거예요?", "What will Aziza do today?", learnerTamil="அசிசா இன்று என்ன வேலை செய்யப் போகிறார்?")),
                    question("peach-picking-question-2", text("복숭아는 어떻게 따요?", "How do they pick the peaches?", learnerTamil="பீச் பழங்களை எப்படிப் பறிக்கிறார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("orchard-work-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 162,
            illustration=illustration("practice/orchard-work-speaking.webp", "Printed page 162 completed sample dialogue and two speaking cue sets about apples, beside a drawing of a worker putting apples into a box."),
            examples=[text("가: 사과를 상자에 담아서 트럭에 실어 주세요.\n나: 이 사과를 다 상자에 담으면 돼요?\n가: 아니요. 작은 사과는 상자에 담지 말고 큰 사과만 담으세요.", learnerEnglish="A: Please put the apples in boxes and load them onto the truck.\nB: Shall I put all these apples in the boxes?\nA: No. Don’t put the small apples in the boxes; put in only the big ones.", learnerTamil="அ: ஆப்பிள்களைப் பெட்டியில் இட்டு லாரியில் ஏற்றுங்கள்.\nஆ: இந்த ஆப்பிள்கள் எல்லாவற்றையும் பெட்டியில் இட வேண்டுமா?\nஅ: வேண்டாம். சிறிய ஆப்பிள்களைப் பெட்டியில் இடாமல் பெரிய ஆப்பிள்களை மட்டும் இடுங்கள்.")],
            activities=[activity("orchard-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("상자에 담다 · 트럭에 싣다", learnerEnglish="put into a box · load onto a truck", learnerTamil="பெட்டியில் இடுதல் · லாரியில் ஏற்றுதல்"),
                    text("따다 · 나무 밑으로 옮기다", learnerEnglish="pick · move under the tree", learnerTamil="பறித்தல் · மரத்தடிக்கு எடுத்துச் செல்லுதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-i-almost-died", "useful-expression", text("죽을 뻔했어요.", "I almost died.", learnerTamil="சாகப் போனேன் போலிருந்தது (மிகவும் கஷ்டப்பட்டேன்)."), 7, 162,
            source_note="Printed audio track 251; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/i-almost-died.webp", "Printed page 162 useful expression 죽을 뻔했어요, meaning ‘I almost died,’ with a short exchange about moving many boxes alone."),
            audio=unavailable_audio(251),
            examples=[
                text("가: 이 많은 상자를 혼자 다 옮겼어요?", "Did you move all these boxes by yourself?", learnerTamil="அ: இவ்வளவு பெட்டிகளையும் தனியாகவே எடுத்துச் சென்றீர்களா?"),
                text("나: 네, 힘들어서 죽을 뻔했어요.", "Yes, it was so hard, I almost died.", learnerTamil="ஆ: ஆம், மிகவும் கஷ்டமாக இருந்தது; உயிரே போய்விடும் போலிருந்தது."),
            ]),
    ]))

pages.append(page(8, 163,
    text("문화와 정보 · 스마트팜", "CULTURE & INFORMATION · Smart Farms", learnerTamil="கலாச்சாரமும் தகவலும் · ஸ்மார்ட் பண்ணைகள்"),
    [
        block("smart-farms-culture", "culture", text("스마트팜", "Smart Farms", learnerTamil="ஸ்மார்ட் பண்ணைகள்"), 8, 163,
            illustration=illustration("culture/smart-farms.webp", "Printed page 163 article on smart farms, with a photo of strawberries growing in a greenhouse and a photo of a wheeled robot arm among rows of leafy vegetables."),
            paragraphs=[
                text(
                    "스마트팜은 농업에 정보통신기술(ICT)을 접목하여 농작물을 효율적으로 관리하는 농업 시스템입니다. 스마트팜은 농작물의 생산성을 향상시키고 노동력을 절감하게 해 주며 친환경 농업을 실현하는 데 도움을 줍니다. 스마트팜은 딸기, 수박 등의 과일류부터 상추, 청경채 등의 채소류와 바질, 로즈마리 등의 허브류에 이르기까지 다양한 농작물을 재배하는 데 활용되고 있으며 미래 농업의 중요한 요소로 더욱 주목받고 있습니다.",
                    "Smart farms leverage Information and Communication Technology (ICT) to efficiently manage crops. They enhance productivity, reduce labor requirements, and promote eco-friendly farming practices. From strawberries, watermelons, and other fruits to vegetables like lettuce and bokchoy, and even herbs like basil and rosemary, smart farms are used to grow a wide range of crops. They are increasingly recognized as a key component of future agriculture.",
                    learnerTamil="ஸ்மார்ட் பண்ணை என்பது விவசாயத்துடன் தகவல் தொடர்புத் தொழில்நுட்பத்தை (ICT) இணைத்துப் பயிர்களைத் திறம்பட நிர்வகிக்கும் விவசாய அமைப்பு. இது பயிர்களின் உற்பத்தித்திறனை உயர்த்தி, தேவைப்படும் உழைப்பைக் குறைத்து, சுற்றுச்சூழலுக்கு உகந்த விவசாயத்தை நடைமுறைப்படுத்த உதவுகிறது. ஸ்ட்ராபெர்ரி, தர்பூசணி போன்ற பழங்கள் முதல் லெட்யூஸ், பொக்சோய் போன்ற காய்கறிகள், துளசி வகை, ரோஸ்மேரி போன்ற மூலிகைகள் வரை பலவகைப் பயிர்களை வளர்க்க இது பயன்படுத்தப்படுகிறது; எதிர்கால விவசாயத்தின் முக்கியக் கூறாக மேலும் கவனம் பெற்று வருகிறது.",
                ),
                text(
                    "스마트팜은 농작물의 성장 환경을 관리하기 위하여 센서와 네트워크 기술을 활용하고, 성장 조건을 최적화하기 위하여 빅데이터와 인공지능 기술을 활용합니다. 이와 같은 스마트팜 기술은 농작물의 수확량과 품질을 향상시키고 자원을 효율적으로 관리할 수 있도록 해 줍니다.",
                    "Smart farms use sensors and network technology to manage crop growth environments and leverage big data and artificial intelligence to optimize growing conditions. These technologies improve crop yields and quality, and allow for efficient resource management.",
                    learnerTamil="ஸ்மார்ட் பண்ணைகள் பயிர்களின் வளர்ச்சிச் சூழலை நிர்வகிக்க உணரிகளையும் (சென்சார்) வலையமைப்புத் தொழில்நுட்பத்தையும் பயன்படுத்துகின்றன; வளர்ச்சி நிலைமைகளை மிகவும் உகந்ததாக்கப் பெருந்தரவையும் (big data) செயற்கை நுண்ணறிவையும் பயன்படுத்துகின்றன. இத்தகைய தொழில்நுட்பம் பயிர்களின் விளைச்சலையும் தரத்தையும் உயர்த்தி, வளங்களைத் திறம்பட நிர்வகிக்க உதவுகிறது.",
                ),
                text(
                    "한국은 스마트팜 분야에서 빠르게 성장하고 있는 국가 중 하나입니다. 한국 정부는 스마트팜을 미래 농업의 핵심 분야로 인식하고, 다양한 정책으로 스마트팜의 보급과 발전을 지원하고 있습니다. 그 결과 스마트팜 기술이 빠르게 보급되고 있으며, 스마트팜 농업의 시장 규모도 2021년 이후 연평균 약 15% 정도의 성장률을 보일 정도로 크게 확대되었습니다.",
                    "South Korea has been rapidly advancing in the smart farming sector. The government recognizes smart farming as a key area for future agriculture and supports its expansion and development through various policies. As a result, smart farming technology is spreading quickly, and the market for smart farming has seen significant growth, with an annual growth rate of about 15% since 2021.",
                    learnerTamil="ஸ்மார்ட் பண்ணைத் துறையில் வேகமாக வளர்ந்து வரும் நாடுகளில் கொரியாவும் ஒன்று. கொரிய அரசாங்கம் ஸ்மார்ட் பண்ணைகளை எதிர்கால விவசாயத்தின் மையத் துறையாகக் கருதி, பல்வேறு கொள்கைகள் மூலம் அவற்றின் பரவலுக்கும் வளர்ச்சிக்கும் ஆதரவு அளிக்கிறது. இதன் விளைவாக ஸ்மார்ட் பண்ணைத் தொழில்நுட்பம் வேகமாகப் பரவி வருகிறது; அதன் சந்தை அளவும் 2021 முதல் ஆண்டுக்குச் சராசரியாக ஏறக்குறைய 15% வளர்ச்சி விகிதத்தைக் காட்டும் அளவுக்குப் பெரிதாக விரிவடைந்துள்ளது.",
                ),
            ]),
        block("crop-cultivation-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 163,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 163 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["farm-work-vocabulary", "crop-and-orchard-methods", "prohibited-actions-at-work"],
            paragraphs=[
                text("농작물 재배에 필요한 어휘와 표현을 사용할 수 있다.", "I can use vocabulary and expressions needed for farm work.", learnerTamil="பயிர்ச் சாகுபடிக்குத் தேவையான சொற்களையும் சொற்றொடர்களையும் என்னால் பயன்படுத்த முடியும்."),
                text("작물 재배와 과수 재배 방법에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about crop cultivation and orchard cultivation methods.", learnerTamil="பயிர்ச் சாகுபடி, பழமரச் சாகுபடி முறைகளைப் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("작업 중 금지 사항에 대해 말할 수 있다.", "I can talk about prohibited actions during work.", learnerTamil="வேலையின்போது செய்யக் கூடாதவற்றைப் பற்றி என்னால் பேச முடியும்."),
            ]),
    ]))

READING_BLANKS = "빈칸에 들어갈 알맞은 것을 고르십시오."
reading_questions = [
    question("reading-question-1",
        text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("고추를 따고 있습니다.", learnerEnglish="Someone is picking peppers.", learnerTamil="மிளகாய் பறித்துக்கொண்டிருக்கிறார்.")],
        options=[
            option("reading-question-1-option-1", english="① A person rolling out black plastic sheeting over a ridge of soil.", tamil="① ஒருவர் மண் பாத்தியின் மீது கருப்பு பிளாஸ்டிக் விரிப்பை விரிக்கிறார்."),
            option("reading-question-1-option-2", english="② A person sitting beside a plant with red pods, with a yellow bucket nearby.", tamil="② ஒருவர் சிவப்புக் காய்கள் உள்ள செடிக்கு அருகில் அமர்ந்திருக்கிறார்; பக்கத்தில் மஞ்சள் வாளி உள்ளது."),
            option("reading-question-1-option-3", english="③ A person carrying a tray of green seedlings.", tamil="③ ஒருவர் பச்சை நாற்றுத் தட்டை எடுத்துச் செல்கிறார்."),
            option("reading-question-1-option-4", english="④ A masked person spraying a grassy field.", tamil="④ முகக்கவசம் அணிந்த ஒருவர் புல் நிறைந்த நிலத்தில் மருந்து தெளிக்கிறார்."),
        ]),
    question("reading-question-2",
        text(READING_BLANKS, learnerEnglish="Choose the most suitable word for the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text(f"모종을 심기 전에 {BLANK}을 뿌립니다. 그러면 땅에 영양분이 많아져서 작물이 튼튼하게 자랄 수 있습니다.", learnerEnglish=f"Before planting the seedlings, we spread {BLANK}. Then the soil gains more nutrients, and the crops can grow strong.", learnerTamil=f"நாற்று நடுவதற்கு முன் {BLANK} தூவுகிறோம். அப்போது மண்ணில் சத்துகள் அதிகரித்துப் பயிர்கள் வலுவாக வளர முடியும்.")],
        options=[
            option("reading-question-2-option-1", "① 씨앗", "① seeds", "① விதை"),
            option("reading-question-2-option-2", "② 농약", "② pesticide", "② பூச்சிக்கொல்லி"),
            option("reading-question-2-option-3", "③ 거름", "③ fertilizer", "③ எரு"),
            option("reading-question-2-option-4", "④ 낙엽", "④ fallen leaves", "④ உதிர்ந்த இலைகள்"),
        ]),
    question("reading-question-3",
        text(READING_BLANKS, learnerEnglish="Choose the most suitable word for the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text(f"포도에 봉지를 {BLANK} 농약이 포도에 닿지 않습니다. 그리고 비에 맞지 않고 새가 먹는 것도 방지할 수 있어서 좋습니다.", learnerEnglish=f"{BLANK} bags on the grapes, the pesticide does not touch them. It is also good because they do not get rained on and birds are kept from eating them.", learnerTamil=f"திராட்சைக்குப் பை {BLANK} பூச்சிக்கொல்லி திராட்சையில் படாது. மேலும் மழையில் நனையாது, பறவைகள் தின்பதையும் தடுக்க முடிவதால் நல்லது.")],
        options=[
            option("reading-question-3-option-1", "① 옮기면", "① if you move", "① எடுத்துச் சென்றால்"),
            option("reading-question-3-option-2", "② 뽑으면", "② if you pull out", "② பிடுங்கினால்"),
            option("reading-question-3-option-3", "③ 씌우면", "③ if you cover", "③ மூடினால்"),
            option("reading-question-3-option-4", "④ 박으면", "④ if you hammer in", "④ அடித்து நட்டால்"),
        ]),
    question("reading-question-4",
        text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What does the following describe?", learnerTamil="பின்வருவது எதைப் பற்றிய விளக்கம்?"),
        stimulus=[text("밭에서 고구마를 캐거나 잡초의 뿌리를 제거할 때 손에 들고 사용하는 작업 도구입니다.", learnerEnglish="It is a work tool that you hold in your hand when digging up sweet potatoes or removing the roots of weeds in the field.", learnerTamil="தோட்டத்தில் சர்க்கரைவள்ளிக்கிழங்கைத் தோண்டி எடுக்கும்போதும் களைகளின் வேர்களை அகற்றும்போதும் கையில் பிடித்துப் பயன்படுத்தும் வேலைக் கருவி.")],
        options=[
            option("reading-question-4-option-1", "① 삽", "① shovel", "① மண்வாரி"),
            option("reading-question-4-option-2", "② 호미", "② hoe", "② களைக்கொத்து"),
            option("reading-question-4-option-3", "③ 곡괭이", "③ pickaxe", "③ குந்தாலி"),
            option("reading-question-4-option-4", "④ 모종삽", "④ garden trowel", "④ சிறிய கைக்கரண்டி (நாற்று நடும் கருவி)"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பின்வரும் பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("스마트팜은 생산성을 향상시키기 위하여 정보통신기술을 활용하는 농업 방식입니다. 빅데이터와 인공지능 기술을 활용하여 농작물의 성장 조건을 최적화하기 때문에 노동력을 줄이는 데도 도움을 줍니다. 한국에서는 스마트팜을 활용하여 과일, 쌈채소뿐만 아니라 허브류 재배도 하고 있습니다. 그리고 정부에서는 스마트팜 보급과 발전을 위해 다양한 정책으로 지원하고 있습니다.",
            learnerEnglish="A smart farm is a way of farming that uses information and communication technology to raise productivity. Because it uses big data and artificial intelligence to optimize the growing conditions of crops, it also helps to reduce labor. In Korea, smart farms are used to grow not only fruit and leafy wrap vegetables but also herbs. The government also supports the spread and development of smart farms with various policies.",
            learnerTamil="ஸ்மார்ட் பண்ணை என்பது உற்பத்தித்திறனை உயர்த்தத் தகவல் தொடர்புத் தொழில்நுட்பத்தைப் பயன்படுத்தும் விவசாய முறை. பெருந்தரவையும் செயற்கை நுண்ணறிவையும் பயன்படுத்திப் பயிர்களின் வளர்ச்சி நிலைமைகளை உகந்ததாக்குவதால் உழைப்பைக் குறைக்கவும் உதவுகிறது. கொரியாவில் ஸ்மார்ட் பண்ணைகளில் பழங்கள், இலைக் காய்கறிகள் மட்டுமல்லாமல் மூலிகைகளும் வளர்க்கப்படுகின்றன. மேலும், ஸ்மார்ட் பண்ணைகளின் பரவலுக்கும் வளர்ச்சிக்கும் அரசாங்கம் பல்வேறு கொள்கைகள் மூலம் ஆதரவு அளிக்கிறது.")],
        options=[
            option("reading-question-5-option-1", "① 스마트팜은 정부의 지원 없이 운영되고 있습니다.", "① Smart farms are run without government support.", "① ஸ்மார்ட் பண்ணைகள் அரசாங்க ஆதரவு இல்லாமல் நடத்தப்படுகின்றன."),
            option("reading-question-5-option-2", "② 스마트팜 방식을 이용하면 사람이 해야 할 일이 많아집니다.", "② Using the smart farm method increases the work people have to do.", "② ஸ்மார்ட் பண்ணை முறையைப் பயன்படுத்தினால் மனிதர்கள் செய்ய வேண்டிய வேலை அதிகரிக்கிறது."),
            option("reading-question-5-option-3", "③ 한국에서는 스마트팜 방식으로 쌈채소를 재배하지 않습니다.", "③ In Korea, leafy wrap vegetables are not grown with the smart farm method.", "③ கொரியாவில் ஸ்மார்ட் பண்ணை முறையில் இலைக் காய்கறிகள் வளர்க்கப்படுவதில்லை."),
            option("reading-question-5-option-4", "④ 스마트팜은 농작물의 성장을 위해 인공지능 기술을 활용합니다.", "④ Smart farms use artificial intelligence technology for crop growth.", "④ ஸ்மார்ட் பண்ணைகள் பயிர்களின் வளர்ச்சிக்காகச் செயற்கை நுண்ணறிவுத் தொழில்நுட்பத்தைப் பயன்படுத்துகின்றன."),
        ]),
]
pages.append(page(9, 164,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 164,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 164 EPS-TOPIK reading section with five questions about farm work and smart farms, and no marked answers."),
            paragraphs=[
                text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 빈칸에 들어갈 알맞은 것을 고르십시오.", learnerEnglish="[2–3] Choose the most suitable word for each blank.", learnerTamil="[2–3] ஒவ்வொரு வெற்றிடத்திற்கும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
                text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What does the following describe?", learnerTamil="பின்வருவது எதைப் பற்றிய விளக்கம்?"),
                text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பின்வரும் பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected.")]),
    ]))

LISTENING_ANSWERS = "다음을 듣고 물음에 알맞은 대답을 고르십시오."
listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① A person putting red fruit into a cardboard box.", tamil="① ஒருவர் சிவப்புப் பழங்களை அட்டைப் பெட்டியில் இடுகிறார்."),
            option("listening-question-1-option-2", english="② A person loading a yellow crate onto a small truck.", tamil="② ஒருவர் மஞ்சள் கூடையைச் சிறிய லாரியில் ஏற்றுகிறார்."),
            option("listening-question-1-option-3", english="③ A person spraying trees with a hose.", tamil="③ ஒருவர் ஹோஸ் குழாயால் மரங்களுக்குத் தெளிக்கிறார்."),
            option("listening-question-1-option-4", english="④ A person reaching up to a fruit tree, with a yellow bucket beside them.", tamil="④ ஒருவர் பழ மரத்தை நோக்கிக் கையை நீட்டுகிறார்; பக்கத்தில் மஞ்சள் வாளி உள்ளது."),
        ]),
    question("listening-question-2",
        text(LISTENING_ANSWERS, learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு, வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 네, 배추를 담을게요.", "① Yes, I’ll put the cabbage in.", "① ஆம், சீன முட்டைக்கோஸை இடுகிறேன்."),
            option("listening-question-2-option-2", "② 아니요, 배추가 있어요.", "② No, there is cabbage.", "② இல்லை, சீன முட்டைக்கோஸ் இருக்கிறது."),
            option("listening-question-2-option-3", "③ 네, 배추를 뽑아 주세요.", "③ Yes, please pull out the cabbage.", "③ ஆம், சீன முட்டைக்கோஸைப் பிடுங்குங்கள்."),
            option("listening-question-2-option-4", "④ 아니요, 배추를 좋아해요.", "④ No, I like cabbage.", "④ இல்லை, எனக்குச் சீன முட்டைக்கோஸ் பிடிக்கும்."),
        ]),
    question("listening-question-3",
        text(LISTENING_ANSWERS, learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு, வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-3-option-1", "① 점심 먹고 칠 거예요.", "① I’ll spray after lunch.", "① மதிய உணவுக்குப் பிறகு தெளிப்பேன்."),
            option("listening-question-3-option-2", "② 과수원에서 칠 거예요.", "② I’ll spray in the orchard.", "② பழத்தோட்டத்தில் தெளிப்பேன்."),
            option("listening-question-3-option-3", "③ 다린두 씨가 칠 거예요.", "③ Thalindu will spray.", "③ தரிந்து தெளிப்பார்."),
            option("listening-question-3-option-4", "④ 세 시간 동안 칠 거예요.", "④ I’ll spray for three hours.", "④ மூன்று மணி நேரம் தெளிப்பேன்."),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 빨리 해서 다행이에요.", "① I’m glad you did it quickly.", "① சீக்கிரம் செய்தது நல்லதாகப் போயிற்று."),
            option("listening-question-4-option-2", "② 야생 동물이 많이 와요.", "② Many wild animals come.", "② காட்டு விலங்குகள் அதிகமாக வருகின்றன."),
            option("listening-question-4-option-3", "③ 힘드니까 저도 같이 해요.", "③ It’s hard work, so I’ll do it with you.", "③ கடினமான வேலை என்பதால் நானும் சேர்ந்து செய்கிறேன்."),
            option("listening-question-4-option-4", "④ 울타리망이 무거워서 힘들었어요.", "④ The net fence was heavy, so it was hard.", "④ வலை வேலி கனமாக இருந்ததால் கஷ்டமாக இருந்தது."),
        ]),
    question("listening-question-5",
        text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which of the following matches what you heard?", learnerTamil="பின்வருவனவற்றில் நீங்கள் கேட்டதுடன் பொருந்துவது எது?"),
        options=[
            option("listening-question-5-option-1", "① 남자는 밭이 어디인지 모릅니다.", "① The man does not know where the field is.", "① தோட்டம் எங்கே இருக்கிறது என்று ஆணுக்குத் தெரியாது."),
            option("listening-question-5-option-2", "② 여자는 삽을 가지고 밭에 갈 것입니다.", "② The woman will go to the field with the shovel.", "② பெண் மண்வாரியை எடுத்துக்கொண்டு தோட்டத்திற்குச் செல்வார்."),
            option("listening-question-5-option-3", "③ 남자는 비닐을 밭에 가져다 두었습니다.", "③ The man took the plastic sheeting to the field.", "③ ஆண் பிளாஸ்டிக் விரிப்பைத் தோட்டத்தில் கொண்டுபோய் வைத்தார்."),
            option("listening-question-5-option-4", "④ 여자는 창고에 가서 삽을 찾아왔습니다.", "④ The woman went to the warehouse and brought back the shovel.", "④ பெண் கிடங்கிற்குச் சென்று மண்வாரியை எடுத்து வந்தார்."),
        ]),
]

listening_script = [
    text("1. 여: 사장님, 이제 뭘 할까요?\n남: 저쪽에 있는 사과를 따 주세요.", learnerEnglish="1. Woman: Sajangnim, what shall I do now?\nMan: Please pick the apples over there.", learnerTamil="1. பெண்: முதலாளி, இப்போது என்ன செய்யட்டும்?\nஆண்: அந்தப் பக்கம் உள்ள ஆப்பிள்களைப் பறியுங்கள்."),
    text("2. 남: 배추를 뽑을까요?", learnerEnglish="2. Man: Shall I pull out the cabbage?", learnerTamil="2. ஆண்: சீன முட்டைக்கோஸைப் பிடுங்கட்டுமா?"),
    text("3. 여: 언제 농약을 칠 거예요?", learnerEnglish="3. Woman: When will you spray the pesticide?", learnerTamil="3. பெண்: எப்போது பூச்சிக்கொல்லி தெளிப்பீர்கள்?"),
    text("4. 여: 밤마다 야생 동물이 자꾸 내려와서 울타리망을 설치할까 해요.", learnerEnglish="4. Woman: Wild animals keep coming down every night, so I am thinking of setting up a net fence.", learnerTamil="4. பெண்: ஒவ்வொரு இரவும் காட்டு விலங்குகள் அடிக்கடி இறங்கி வருவதால் வலை வேலி அமைக்கலாமா என்று நினைக்கிறேன்."),
    text("5. 남: 수레 위에 있던 비닐 못 봤어요? 밭에 가져가야 하는데 없네요.\n여: 제가 미리 가져다 두었어요. 창고에서 삽도 꺼내 놓고요.\n남: 고마워요. 그럼 삽 챙겨서 밭에 먼저 가 있을게요.", learnerEnglish="5. Man: Have you seen the plastic sheeting that was on the cart? I have to take it to the field, but it’s not here.\nWoman: I already took it there. I also took the shovel out of the warehouse.\nMan: Thank you. Then I’ll take the shovel and go to the field first.", learnerTamil="5. ஆண்: தள்ளுவண்டியின் மேல் இருந்த பிளாஸ்டிக் விரிப்பைப் பார்த்தீர்களா? தோட்டத்திற்கு எடுத்துச் செல்ல வேண்டும், ஆனால் காணவில்லை.\nபெண்: நான் முன்பே கொண்டுபோய் வைத்துவிட்டேன். கிடங்கிலிருந்து மண்வாரியையும் எடுத்து வைத்திருக்கிறேன்.\nஆண்: நன்றி. அப்படியானால் மண்வாரியை எடுத்துக்கொண்டு நான் முதலில் தோட்டத்திற்குச் சென்றிருக்கிறேன்."),
]
pages.append(page(10, 165,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 165,
            source_note="Printed audio track 252; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 165 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(252),
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="[2–3] Listen and choose the answer that fits each question.", learnerTamil="[2–3] கேட்டு, ஒவ்வொரு வினாவுக்கும் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which of the following matches what you heard?", learnerTamil="பின்வருவனவற்றில் நீங்கள் கேட்டதுடன் பொருந்துவது எது?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 165,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 165 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 45,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 156–165. The sidecar preserves the opener and objectives, all 64 vocabulary entries from pages 157 and 160, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the smart farm article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 248–252 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-45.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-45-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-45.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-45-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
