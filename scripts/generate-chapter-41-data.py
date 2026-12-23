"""Generate Chapter 41 learner data and its verified source-book sidecar.

Run generate-chapter-41-assets.py against the supplied 41.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-41/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-41"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"
AUDIO_NOTE = (
    "No playable recording was supplied or found in the repository or user-upload directory. "
    "No generated speech is presented as textbook audio."
)
SOURCE_FILE = "41.pdf (user-provided source)"


def text(korean=None, sourceEnglish=None, learnerEnglish=None, learnerTamil=None):
    """Keep printed English distinct from supplementary learner support."""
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
            "src": "/images/chapter-41/" + rel,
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
        "image": f"/images/chapter-41/source-pages/page-{printed}.webp",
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
          difficulty="easy"):
    return (
        korean, romanization, tamil, english, category, source_page,
        example_korean, example_romanization, example_tamil, example_english, difficulty,
    )


# Korean terms and printed English glosses are transcribed from pp. 117 and 120.
# Tamil meanings, romanization, and example sentences are supplementary learner support.
vocabulary_source = [
    # Page 117: Yarn Storage and Management (12 illustrated terms).
    vocab("원사", "wonsa", "துணி நெய்யப் பயன்படும் நூல்.", "yarn", "Yarn Storage and Management", 117,
          "원사는 온도와 습도에 민감해요.", "Wonsaneun ondo-wa seupdo-e mingamhaeyo.", "நூல் வெப்பநிலை மற்றும் ஈரப்பதத்திற்கு உணர்திறன் கொண்டது.", "Yarn is sensitive to temperature and humidity."),
    vocab("습도", "seupdo", "ஈரப்பதம்.", "humidity", "Yarn Storage and Management", 117,
          "창고의 습도를 매일 확인해요.", "Changgo-ui seupdoreul maeil hwaginhaeyo.", "கிடங்கின் ஈரப்பதத்தை தினமும் சரிபார்க்கிறோம்.", "We check the warehouse humidity every day."),
    vocab("습하다", "seuphada", "ஈரமாக இருத்தல்.", "to be humid", "Yarn Storage and Management", 117,
          "장마철에는 창고가 습해요.", "Jangmacheoreneun changgoga seuphaeyo.", "மழைக்காலத்தில் கிடங்கு ஈரமாக இருக்கும்.", "The warehouse is humid during the rainy season."),
    vocab("건조하다", "geonjohada", "உலர்ந்திருத்தல்.", "to be dry", "Yarn Storage and Management", 117,
          "이곳은 너무 건조해요.", "Igos-eun neomu geonjohaeyo.", "இந்த இடம் மிகவும் உலர்ந்துள்ளது.", "This place is too dry."),
    vocab("조절하다", "jojeolhada", "சரிசெய்தல்.", "to adjust", "Yarn Storage and Management", 117,
          "온도를 적절하게 조절하세요.", "Ondoreul jeokjeolhage jojeolhaseyo.", "வெப்பநிலையைப் பொருத்தமாகச் சரிசெய்யுங்கள்.", "Adjust the temperature appropriately."),
    vocab("측정하다", "cheukjeonghada", "அளவிடுதல்.", "to measure", "Yarn Storage and Management", 117,
          "온습도계로 습도를 측정해요.", "Onseupdogyero seupdoreul cheukjeonghaeyo.", "வெப்பநிலை-ஈரப்பத அளவுகோலால் ஈரப்பதத்தை அளக்கிறோம்.", "We measure humidity with a thermo-hygrometer."),
    vocab("유지하다", "yujihada", "பராமரித்தல்; நிலையாக வைத்திருத்தல்.", "to maintain", "Yarn Storage and Management", 117,
          "적정한 습도를 유지해야 해요.", "Jeokjeonghan seupdoreul yujihaya haeyo.", "சரியான ஈரப்பதத்தைப் பராமரிக்க வேண்டும்.", "You need to maintain the appropriate humidity.", "medium"),
    vocab("일정하다", "iljeonghada", "ஒரே சீராக இருத்தல்.", "to be consistent", "Yarn Storage and Management", 117,
          "창고 온도를 일정하게 유지하세요.", "Changgo ondoreul iljeonghage yujihaseyo.", "கிடங்கின் வெப்பநிலையை ஒரே சீராக வைத்திருங்கள்.", "Keep the warehouse temperature consistent.", "medium"),
    vocab("직사광선을 피하다", "jiksagwangseoneul pihada", "நேரடி சூரிய ஒளியைத் தவிர்த்தல்.", "to avoid direct sunlight", "Yarn Storage and Management", 117,
          "원사는 직사광선을 피해 보관하세요.", "Wonsaneun jiksagwangseoneul pihae bogwanhaseyo.", "நூலை நேரடி சூரிய ஒளி படாமல் சேமியுங்கள்.", "Store the yarn away from direct sunlight."),
    vocab("통풍이 잘되다", "tongpungi jaldoeda", "நல்ல காற்றோட்டம் இருக்குதல்.", "to be well-ventilated", "Yarn Storage and Management", 117,
          "통풍이 잘되는 곳에 원사를 보관해요.", "Tongpungi jaldoeneun gose wonsareul bogwanhaeyo.", "நல்ல காற்றோட்டமுள்ள இடத்தில் நூலைச் சேமிக்கிறோம்.", "We store the yarn in a well-ventilated place."),
    vocab("변색되다", "byeonsaekdoeda", "நிறம் மாறுதல்.", "to discolor", "Yarn Storage and Management", 117,
          "온도가 너무 높으면 원사가 변색돼요.", "Ondoga neomu nopeumyeon wonsaga byeonsaekdwaeyo.", "வெப்பநிலை மிக அதிகமாக இருந்தால் நூலின் நிறம் மாறும்.", "The yarn discolors if the temperature is too high.", "medium"),
    vocab("오염되다", "oyeomdoeda", "மாசுபடுதல்.", "to be contaminated", "Yarn Storage and Management", 117,
          "원사가 오염되지 않도록 조심하세요.", "Wonsaga oyeomdoeji antorok josimhaseyo.", "நூல் மாசுபடாமல் கவனமாக இருங்கள்.", "Be careful not to contaminate the yarn.", "medium"),
    # Page 117: related words (8 terms).
    vocab("약해지다", "yakhajida", "பலவீனமடைதல்.", "to weaken", "Yarn Storage and Management Related Words", 117,
          "열에 오래 노출되면 원사가 약해질 수 있어요.", "Yeore orae nochuldoemyeon wonsaga yakhaejil su isseoyo.", "வெப்பத்தில் நீண்ட நேரம் இருந்தால் நூல் பலவீனமடையலாம்.", "Yarn can weaken if it is exposed to heat for a long time.", "medium"),
    vocab("장마철", "jangmacheol", "மழைக்காலம்.", "rainy season", "Yarn Storage and Management Related Words", 117,
          "장마철에는 습도 관리가 중요해요.", "Jangmacheoreneun seupdo gwalliga jungyohaeyo.", "மழைக்காலத்தில் ஈரப்பதத்தைப் பராமரிப்பது முக்கியம்.", "Humidity management is important during the rainy season."),
    vocab("민감하다", "mingamhada", "உணர்திறன் கொண்டிருத்தல்.", "to be sensitive", "Yarn Storage and Management Related Words", 117,
          "원사는 온도 변화에 민감해요.", "Wonsaneun ondo byeonhwa-e mingamhaeyo.", "நூல் வெப்பநிலை மாற்றத்திற்கு உணர்திறன் கொண்டது.", "Yarn is sensitive to changes in temperature."),
    vocab("주기적", "jugijeok", "காலமுறை சார்ந்த.", "periodic", "Yarn Storage and Management Related Words", 117,
          "온도와 습도를 주기적으로 확인해요.", "Ondo-wa seupdoreul jugijeogeuro hwaginhaeyo.", "வெப்பநிலையையும் ஈரப்பதத்தையும் காலமுறைப்படி சரிபார்க்கிறோம்.", "We check the temperature and humidity periodically."),
    vocab("관리 대장", "gwalli daejang", "பராமரிப்புப் பதிவேடு.", "control log", "Yarn Storage and Management Related Words", 117,
          "측정한 값을 관리 대장에 기록하세요.", "Cheukjeonghan gapseul gwalli daejang-e girokhaseyo.", "அளவிட்ட மதிப்புகளைப் பராமரிப்புப் பதிவேட்டில் பதிவு செய்யுங்கள்.", "Record the measured values in the control log."),
    vocab("온습도계", "onseupdogye", "வெப்பநிலை-ஈரப்பத அளவுகோல்.", "hygrothermograph", "Yarn Storage and Management Related Words", 117,
          "온습도계로 온도와 습도를 확인해요.", "Onseupdogyero ondo-wa seupdoreul hwaginhaeyo.", "வெப்பநிலை-ஈரப்பத அளவுகோலால் இரண்டையும் சரிபார்க்கிறோம்.", "We check both temperature and humidity with a hygrothermograph."),
    vocab("적정", "jeokjeong", "பொருத்தமான; சரியான.", "appropriate", "Yarn Storage and Management Related Words", 117,
          "적정 습도를 유지하는 게 중요해요.", "Jeokjeong seupdoreul yujihaneun ge jungyohaeyo.", "பொருத்தமான ஈரப்பதத்தைப் பராமரிப்பது முக்கியம்.", "It is important to maintain appropriate humidity."),
    vocab("벌레", "beolle", "பூச்சி.", "bug", "Yarn Storage and Management Related Words", 117,
          "벌레가 생기지 않도록 창고를 청소해요.", "Beollega saenggiji antorok changgoreul cheongsohaeyo.", "பூச்சிகள் வராதபடி கிடங்கைச் சுத்தம் செய்கிறோம்.", "We clean the warehouse so that bugs do not appear."),
    # Page 120: the six fiber names under the printed natural/synthetic headings.
    vocab("면", "myeon", "பருத்தி.", "cotton", "Fiber Types", 120,
          "면은 천연 섬유예요.", "Myeoneun cheonyeon seom-yuyeyo.", "பருத்தி ஒரு இயற்கை நார்.", "Cotton is a natural fiber."),
    vocab("모", "mo", "கம்பளி நார்.", "wool", "Fiber Types", 120,
          "모는 따뜻한 천연 섬유예요.", "Moneun ttatteuthan cheonyeon seom-yeyo.", "கம்பளி ஒரு வெப்பமான இயற்கை நார்.", "Wool is a warm natural fiber."),
    vocab("견", "gyeon", "பட்டு.", "silk", "Fiber Types", 120,
          "견은 부드러운 천연 섬유예요.", "Gyeoneun budeureoun cheonyeon seom-yeyo.", "பட்டு ஒரு மென்மையான இயற்கை நார்.", "Silk is a soft natural fiber."),
    vocab("나일론", "naillon", "நைலான்.", "nylon", "Fiber Types", 120,
          "나일론은 합성 섬유예요.", "Nailloneun hapseong seom-yuyeyo.", "நைலான் ஒரு செயற்கை நார்.", "Nylon is a synthetic fiber."),
    vocab("아크릴", "akeuril", "அக்ரிலிக்.", "acrylic", "Fiber Types", 120,
          "아크릴 섬유는 가벼워요.", "Akeuril seomyuneun gabyeowoyo.", "அக்ரிலிக் நார் எடை குறைவானது.", "Acrylic fiber is lightweight."),
    vocab("폴리에스터", "pollieseuteo", "பாலியஸ்டர்.", "polyester", "Fiber Types", 120,
          "폴리에스터는 합성 섬유입니다.", "Pollieseuteoneun hapseong seomyu-imnida.", "பாலியஸ்டர் ஒரு செயற்கை நார்.", "Polyester is a synthetic fiber."),
    # Page 120: illustrated dyeing-process terms (8 entries).
    vocab("원단을 넣다", "wondaneul neohda", "துணியை உள்ளே இடுதல்.", "to put in the fabric", "Dyeing Process", 120,
          "염색기에 원단을 넣어요.", "Yeomsaekgie wondaneul neoeoyo.", "துணியைச் சாயமிடும் இயந்திரத்தில் இடுகிறோம்.", "We put the fabric into the dyeing machine."),
    vocab("약품을 넣다", "yakpumeul neohda", "இரசாயனப் பொருட்களைச் சேர்த்தல்.", "to add chemicals", "Dyeing Process", 120,
          "염색할 때 약품을 넣어요.", "Yeomsaekhal ttae yakpumeul neoeoyo.", "சாயமிடும்போது இரசாயனப் பொருட்களைச் சேர்க்கிறோம்.", "We add chemicals during dyeing."),
    vocab("표백하다", "pyobaekhada", "வெளுப்பாக்குதல்.", "to bleach", "Dyeing Process", 120,
          "원단을 표백해서 하얗게 만들어요.", "Wondaneul pyobaekhaeseo hayake mandeureoyo.", "துணியை வெளுப்பாக்கி வெள்ளையாக மாற்றுகிறோம்.", "We bleach the fabric to make it white."),
    vocab("원단을 펴다", "wondaneul pyeoda", "துணியை விரித்தல்.", "to spread the fabric", "Dyeing Process", 120,
          "염색하기 전에 원단을 펴요.", "Yeomsaekhagi jeone wondaneul pyeoyo.", "சாயமிடுவதற்கு முன் துணியை விரிக்கிறோம்.", "We spread the fabric before dyeing."),
    vocab("염료를 섞다", "yeomnyoreul seokda", "சாயங்களை கலத்தல்.", "to mix dyes", "Dyeing Process", 120,
          "원하는 색이 나오도록 염료를 섞어요.", "Wonhaneun saegi naodorok yeomnyoreul seogeoyo.", "விரும்பிய நிறம் கிடைக்க சாயங்களைக் கலக்கிறோம்.", "We mix dyes to get the color we want."),
    vocab("염색하다", "yeomsaekhada", "சாயமிடுதல்.", "to dye", "Dyeing Process", 120,
          "원사를 파란색으로 염색해요.", "Wonsareul paransaekeuro yeomsaekhaeyo.", "நூலுக்கு நீல நிறத்தில் சாயமிடுகிறோம்.", "We dye the yarn blue."),
    vocab("세척하다", "secheokhada", "கழுவுதல்.", "to wash", "Dyeing Process", 120,
          "염색이 끝난 후 원단을 세척해요.", "Yeomsaegi kkeunnan hu wondaneul secheokhaeyo.", "சாயமிடுதல் முடிந்ததும் துணியைக் கழுவுகிறோம்.", "We wash the fabric after dyeing."),
    vocab("건조하다/말리다", "geonjohada/mallida", "உலர்த்துதல்.", "to dry", "Dyeing Process", 120,
          "세척한 원단을 건조해요.", "Secheokhan wondaneul geonjohaeyo.", "கழுவிய துணியை உலர்த்துகிறோம்.", "We dry the washed fabric."),
    # Page 120: related dyeing-process words (9 entries).
    vocab("하얗다", "hayata", "வெள்ளையாக இருத்தல்.", "to be white", "Dyeing Process Related Words", 120,
          "이 원단은 하얘요.", "I wondaneun hayaeyo.", "இந்தத் துணி வெள்ளையாக உள்ளது.", "This fabric is white."),
    vocab("불순물", "bulsunmul", "அசுத்தங்கள்; மாசுக்கள்.", "impurities", "Dyeing Process Related Words", 120,
          "원단에 불순물이 있어요.", "Wondane bulsunmuri isseoyo.", "துணியில் அசுத்தங்கள் உள்ளன.", "There are impurities in the fabric."),
    vocab("제거하다", "jegeohada", "நீக்குதல்.", "to remove", "Dyeing Process Related Words", 120,
          "염색 전에 불순물을 제거해야 해요.", "Yeomsaek jeone bulsunmureul jegeohaeya haeyo.", "சாயமிடுவதற்கு முன் அசுத்தங்களை நீக்க வேண்டும்.", "You need to remove impurities before dyeing."),
    vocab("탈수", "talsu", "நீரை நீக்கும் செயல்முறை.", "water removal", "Dyeing Process Related Words", 120,
          "탈수가 끝난 원단을 말려요.", "Talsuga kkeunnan wondaneul mallyeoyo.", "நீரை நீக்கும் செயல் முடிந்த துணியை உலர்த்துகிறோம்.", "We dry the fabric after water removal."),
    vocab("서두르다", "seodureuda", "அவசரப்படுதல்.", "to hurry", "Dyeing Process Related Words", 120,
          "시간이 있으니 서두르지 마세요.", "Sigani isseuni seodureuji maseyo.", "நேரம் இருப்பதால் அவசரப்பட வேண்டாம்.", "There is time, so do not hurry."),
    vocab("고르다", "goreuda", "சீராக; மென்மையாக இருத்தல்.", "to be smooth", "Dyeing Process Related Words", 120,
          "원단을 고르게 펴 주세요.", "Wondaneul goreuge pyeo juseyo.", "துணியைச் சீராக விரியுங்கள்.", "Please spread the fabric evenly."),
    vocab("엉키다", "eongkida", "சிக்கிக்கொள்ளுதல்.", "to tangle", "Dyeing Process Related Words", 120,
          "원단이 자꾸 엉켜요.", "Wondani jakku eongkyeoyo.", "துணி அடிக்கடி சிக்கிக்கொள்கிறது.", "The fabric keeps getting tangled."),
    vocab("막대기", "makdaegi", "குச்சி.", "stick", "Dyeing Process Related Words", 120,
          "막대기로 원단을 저어요.", "Makdaegiro wondaneul jeoeoyo.", "குச்சியால் துணியை கிளறுகிறோம்.", "We stir the fabric with a stick."),
    vocab("젓다", "jeotda", "கிளறுதல்.", "to stir", "Dyeing Process Related Words", 120,
          "막대기로 염료를 저어요.", "Makdaegiro yeomnyoreul jeoeoyo.", "குச்சியால் சாயத்தைக் கிளறுகிறோம்.", "We stir the dye with a stick."),
]

category_descriptions = {
    "Yarn Storage and Management": "Twelve illustrated expressions about storing and managing yarn, printed on page 117.",
    "Yarn Storage and Management Related Words": "Eight related words printed in the page 117 vocabulary panel.",
    "Fiber Types": "Six natural and synthetic fiber names shown in the page 120 diagram.",
    "Dyeing Process": "Eight illustrated actions from the dyeing process, printed on page 120.",
    "Dyeing Process Related Words": "Nine related dyeing-process words printed in the page 120 vocabulary panel.",
}
categories = list(category_descriptions)
category_tags = {
    "Yarn Storage and Management": "yarn-storage-management",
    "Yarn Storage and Management Related Words": "yarn-storage-related-words",
    "Fiber Types": "fiber-types",
    "Dyeing Process": "dyeing-process",
    "Dyeing Process Related Words": "dyeing-process-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, source_english, category, source_page,
        example_korean, example_romanization, example_tamil, example_english, difficulty,
    ) = record
    vocabulary.append({
        "id": f"ch41-v{item_index:03d}",
        "chapter": 41,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": source_english,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-41/vocabulary/items/ch41-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-41", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "choice-or-alternative-geona",
        "koreanPattern": "-거나",
        "tamilTitle": "இரண்டு அல்லது அதற்கு மேற்பட்ட செயல்கள் அல்லது நிலைகளில் ஒன்றைக் குறிக்கும் -거나",
        "beginnerSummaryTamil": "இரண்டு அல்லது அதற்கு மேற்பட்ட செயல்கள் அல்லது நிலைகளைச் சொல்லி, அவற்றில் ஒன்றைத் தேர்வு செய்யும்போது வினைச்சொல் அல்லது பெயரடையுடன் -거나 பயன்படுத்தப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் அல்லது பெயரடையுடன் -거나",
                "formula": "동사·형용사 어간 + -거나 · 덥다 → 덥거나 · 지르다 → 지르거나",
                "explanationTamil": "இரண்டு அல்லது அதற்கு மேற்பட்ட செயல்கள் அல்லது நிலைகளில் ஒன்றைத் தேர்வு செய்வதைக் காட்ட, வினைச்சொல் அல்லது பெயரடை வேருடன் -거나 சேர்க்கவும்.",
            }
        ],
        "examples": [
            {
                "korean": "작업장에서 소리를 지르거나 짜증을 내면 안 돼요.",
                "romanization": "Jageopjangeseo sorireul jireugeona jjajeungeul naemyeon an dwaeyo.",
                "tamilMeaning": "வேலை இடத்தில் சத்தமிடவோ எரிச்சல் அடையவோ கூடாது.",
                "source": "textbook",
                "sourcePage": 118,
            },
            {
                "korean": "날씨가 너무 덥거나 추우면 밖에서 작업할 수 없어요.",
                "romanization": "Nalssiga neomu deopgeona chuumyeon bakkeseo jageophal su eopseoyo.",
                "tamilMeaning": "வானிலை மிகவும் சூடாகவோ குளிராகவோ இருந்தால் வெளியே வேலை செய்ய முடியாது.",
                "source": "textbook",
                "sourcePage": 118,
            },
            {
                "korean": "트럭에 물건을 실을 때 너무 높이 쌓거나 적재 중량을 지키지 않으면 안 돼요.",
                "romanization": "Teureoge mulgeoneul sireul ttae neomu nopi ssageona jeokjae jungnyangeul jikiji aneumyeon an dwaeyo.",
                "tamilMeaning": "லாரியில் பொருட்களை ஏற்றும்போது மிக உயரமாக அடுக்கவோ ஏற்றச் சுமை வரம்பை மீறவோ கூடாது.",
                "source": "textbook",
                "sourcePage": 118,
            },
            {
                "korean": "작업대가 정리되어 있지 않으면 공구에 손이나 발을 다칠 수 있어요.",
                "romanization": "Jageopdaega jeongridoeeo itji aneumyeon gonggue sonina bareul dachil su isseoyo.",
                "tamilMeaning": "வேலை மேசை ஒழுங்காக இல்லாவிட்டால் கருவியால் கை அல்லது காலில் காயம் ஏற்படலாம்.",
                "source": "textbook",
                "sourcePage": 118,
            },
            {
                "korean": "비가 오니까 실내에서 탁구나 치자.",
                "romanization": "Biga onikka silnaeeseo takguna chija.",
                "tamilMeaning": "மழை பெய்வதால் உள்ளே மேசைப் பந்தாட்டம் விளையாடலாம்.",
                "source": "textbook",
                "sourcePage": 118,
            },
        ],
        "tipTamil": "பெயர்ச்சொற்களுடன் -거나-க்கு இணையான தேர்வைக் காட்ட ‘(이)나’ பயன்படுத்தப்படுகிறது; சில நேரங்களில் அடுத்த சிறந்த தேர்வையும் குறிக்கும்.",
        "sourcePages": [118],
    },
    {
        "id": "necessary-condition-aya-eoya",
        "koreanPattern": "-아야/어야",
        "tamilTitle": "ஒரு செயலை நிறைவேற்றத் தேவையான நிபந்தனையைக் குறிக்கும் -아야/어야",
        "beginnerSummaryTamil": "பின்னர் சொல்லப்படும் செயல் அல்லது முடிவு நடைபெற, முன் கூறிய செயல் அவசியம் என்பதை -아야/어야 காட்டுகிறது.",
        "rules": [
            {
                "titleTamil": "ㅏ அல்லது ㅗ உயிரொலி",
                "formula": "ㅏ·ㅗ → -아야 · 담다 → 담아야",
                "explanationTamil": "வினைச்சொல் அல்லது பெயரடை வேரின் கடைசி உயிரொலி ㅏ அல்லது ㅗ ஆக இருந்தால் -아야 சேர்க்கவும்.",
            },
            {
                "titleTamil": "மற்ற உயிரொலிகள்",
                "formula": "மற்ற உயிரொலிகள் → -어야 · 만들다 → 만들어야",
                "explanationTamil": "வேரின் கடைசி உயிரொலி ㅏ அல்லது ㅗ அல்லாவிட்டால் -어야 சேர்க்கவும்.",
            },
            {
                "titleTamil": "하다 வினைச்சொற்கள்",
                "formula": "하다 → -해야 · 검사하다 → 검사해야",
                "explanationTamil": "하다-இல் முடியும் வினைச்சொற்கள் -해야 என்ற வடிவத்தைப் பெறுகின்றன.",
            },
        ],
        "examples": [
            {
                "korean": "동료들과 사이가 좋아야 회사 생활을 즐겁게 할 수 있어요.",
                "romanization": "Dongnyodeulgwa saiga joaya hoesa saenghwareul jeulgeopge hal su isseoyo.",
                "tamilMeaning": "சக ஊழியர்களுடன் நல்ல உறவு இருந்தால்தான் நிறுவன வாழ்க்கையை மகிழ்ச்சியாகக் கழிக்க முடியும்.",
                "source": "textbook",
                "sourcePage": 121,
            },
            {
                "korean": "작업을 서둘러야 출하 시간 전까지 끝낼 수 있어요.",
                "romanization": "Jageobeul seodulleoya chulha sigan jeonkkaji kkeutnael su isseoyo.",
                "tamilMeaning": "வேலையை விரைவுபடுத்தினால்தான் அனுப்பும் நேரத்திற்கு முன் முடிக்க முடியும்.",
                "source": "textbook",
                "sourcePage": 121,
            },
            {
                "korean": "지금 출발해야 회사에 늦지 않을 거예요.",
                "romanization": "Jigeum chulbalhaeya hoesae neutji aneul geoyeyo.",
                "tamilMeaning": "இப்போது புறப்பட்டால்தான் நிறுவனத்திற்கு தாமதமாகச் செல்லாமல் இருக்க முடியும்.",
                "source": "textbook",
                "sourcePage": 121,
            },
        ],
        "tipTamil": "முன் வரும் செயல் அவசியமான நிபந்தனை; அதன் பிறகான பகுதியில் கிடைக்கும் முடிவைக் கூறுங்கள்.",
        "sourcePages": [121],
    },
]

source_limitations = [
    "Tracks 228, 229, 230, 231, and 232 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Grammar and vocabulary exercises, matching tasks, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 41,
    "slug": "chapter-41",
    "title": "섬유 제조",
    "englishTitle": "Textile Manufacturing",
    "description": "Learn vocabulary for yarn storage and the dyeing process, use -거나 and -아야/어야, and explore Korea’s textile and fashion industry.",
    "heroImage": "/images/chapter-41/hero-textile-manufacturing.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "원사는 온도와 습도에 민감해서 변색되거나 오염되기 쉬워요.",
        "romanization": "Wonsaneun ondo-wa seupdoye mingamhaeseo byeonsaekdoegeona oyeomdoegi swiweoyo.",
        "tamilMeaning": "நூல் வெப்பநிலை மற்றும் ஈரப்பதத்திற்கு உணர்திறன் கொண்டதால், அதன் நிறம் மாறவோ மாசுபடவோ எளிது.",
        "englishMeaning": "Yarn is sensitive to temperature and humidity, so it is easily discolored or contaminated.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 116–125",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 116–125. The source-book sidecar preserves the opener and objectives, all 43 vocabulary entries from pages 117 and 120, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the Korea textile and fashion article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(116, 126)),
        "limitations": source_limitations,
    },
    "categories": categories,
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 116,
    text("섬유 제조", "Textile Manufacturing", learnerTamil="ஜவுளி உற்பத்தி"),
    [
        block("chapter-opening", "chapter-intro", text("섬유 제조", "Textile Manufacturing", learnerTamil="ஜவுளி உற்பத்தி"), 1, 116,
            illustration=illustration("hero-textile-manufacturing.webp", "Printed page 116 Chapter 41 opener showing textile yarn in storage, two speech bubbles, grammar patterns, vocabulary topics, culture topic, and learning objectives."),
            paragraphs=[
                text("문법: -거나 · -아야/어야", learnerEnglish="Grammar: -거나 · -아야/어야"),
                text("원사 보관 및 관리 관련 어휘", "Vocabulary Related to Yarn Storage and Management"),
                text("염색 가공 관련 어휘", "Vocabulary Related to the Dyeing Process"),
                text("문화와 정보: 한국의 섬유와 패션 산업", "Culture & Information: Korea’s Textile and Fashion Industry"),
            ],
            examples=[
                text("원사는 온도와 습도에 민감해서 변색되거나 오염되기 쉬워요.", learnerEnglish="Yarn is sensitive to temperature and humidity, so it is easily discolored or contaminated.", learnerTamil="நூல் வெப்பநிலை மற்றும் ஈரப்பதத்திற்கு உணர்திறன் கொண்டதால், அதன் நிறம் மாறவோ மாசுபடவோ எளிது."),
                text("네, 조심해서 관리하겠습니다.", learnerEnglish="Yes, I will manage it carefully.", learnerTamil="ஆம், கவனமாகப் பராமரிப்பேன்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 116,
            paragraphs=[
                text("원사 보관 및 관리 시 주의해야 할 점에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about precautions for storing and managing yarn.", learnerTamil="நூலைச் சேமித்து பராமரிக்கும்போது கவனிக்க வேண்டியவை குறித்து கேட்டு பதிலளிக்க முடியும்."),
                text("염색 가공 공정 관련 어휘를 익혀 활용할 수 있다.", "Can proficiently use vocabulary related to the dyeing process.", learnerTamil="சாயமிடும் செயல்முறை தொடர்பான சொற்களைக் கற்று பயன்படுத்த முடியும்."),
            ]),
    ]))

pages.append(page(2, 117,
    text("어휘 1 · 원사 보관 및 관리", "VOCABULARY 1 · Yarn Storage and Management", learnerTamil="சொற்கள் 1 · நூல் சேமிப்பும் பராமரிப்பும்"),
    [
        block("yarn-storage-vocabulary", "vocabulary", text("원사 보관 및 관리 관련 어휘", "Yarn Storage and Management", learnerTamil="நூல் சேமிப்பும் பராமரிப்பும்"), 2, 117,
            illustration=illustration("vocabulary/yarn-storage-and-management.webp", "Printed page 117 vocabulary panel with twelve illustrated yarn-storage and management expressions and related-word strips."),
            vocabularyIds=[f"ch41-v{i:03d}" for i in range(1, 13)]),
        block("yarn-storage-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 117,
            source_note="Eight related words appear in two printed strips below the illustrated vocabulary.",
            illustration=illustration("vocabulary/yarn-storage-and-management.webp", "Printed page 117 related-word panel listing eight terms for yarn management."),
            vocabularyIds=[f"ch41-v{i:03d}" for i in range(13, 21)]),
        block("yarn-storage-picture-practice", "activity", text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 2, 117,
            illustration=illustration("practice/yarn-storage-sentences.webp", "Printed page 117 four unanswered picture-based sentences about ventilating, protecting, and measuring conditions for yarn storage."),
            activities=[activity("yarn-storage-picture-sentences", "open-response",
                text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("yarn-storage-sentence-1", text("(1) 원사는 ____________________는 곳에 보관해야 돼요.", learnerEnglish="(1) Yarn should be stored in a ____________________ place.", learnerTamil="(1) நூலை ____________________ இடத்தில் சேமிக்க வேண்டும்.")),
                    question("yarn-storage-sentence-2", text("(2) 원사는 ____________________아서/어서 보관하세요.", learnerEnglish="(2) Store the yarn ____________________.", learnerTamil="(2) நூலை ____________________ சேமியுங்கள்.")),
                    question("yarn-storage-sentence-3", text("(3) 온도가 높으면 원사가 ____________________(으)ㄹ 수 있어요.", learnerEnglish="(3) If the temperature is high, the yarn may ____________________.", learnerTamil="(3) வெப்பநிலை அதிகமாக இருந்தால் நூல் ____________________லாம்.")),
                    question("yarn-storage-sentence-4", text("(4) 원사 보관 장소의 온도와 습도를 자주 ____________________아야/어야 돼요.", learnerEnglish="(4) You should often ____________________ the temperature and humidity where yarn is stored.", learnerTamil="(4) நூல் சேமிக்கும் இடத்தின் வெப்பநிலையையும் ஈரப்பதத்தையும் அடிக்கடி ____________________ வேண்டும்.")),
                ],
                note="All four printed picture-based sentences remain unanswered; the page image preserves the illustrations and blanks." )]),
    ]))

geona_examples = [
    text("작업장에서 소리를 지르거나 짜증을 내면 안 돼요.", learnerEnglish="You must not shout or get irritated at the workplace.", learnerTamil="வேலை இடத்தில் சத்தமிடவோ எரிச்சல் அடையவோ கூடாது."),
    text("날씨가 너무 덥거나 추우면 밖에서 작업할 수 없어요.", learnerEnglish="If the weather is too hot or cold, we cannot work outside.", learnerTamil="வானிலை மிகவும் சூடாகவோ குளிராகவோ இருந்தால் வெளியே வேலை செய்ய முடியாது."),
    text("트럭에 물건을 실을 때 너무 높이 쌓거나 적재 중량을 지키지 않으면 안 돼요.", learnerEnglish="When loading a truck, do not stack goods too high or exceed the load limit.", learnerTamil="லாரியில் பொருட்களை ஏற்றும்போது மிக உயரமாக அடுக்கவோ ஏற்றச் சுமை வரம்பை மீறவோ கூடாது."),
    text("작업대가 정리되어 있지 않으면 공구에 손이나 발을 다칠 수 있어요.", learnerEnglish="If the workbench is not organized, you may injure your hand or foot on a tool.", learnerTamil="வேலை மேசை ஒழுங்காக இல்லாவிட்டால் கருவியால் கை அல்லது காலில் காயம் ஏற்படலாம்."),
    text("비가 오니까 실내에서 탁구나 치자.", learnerEnglish="Since it is raining, let’s play table tennis indoors.", learnerTamil="மழை பெய்வதால் உள்ளே மேசைப் பந்தாட்டம் விளையாடலாம்."),
]

pages.append(page(3, 118,
    text("문법 1 · -거나", "GRAMMAR 1 · -거나", learnerTamil="இலக்கணம் 1 · -거나"),
    [
        block("geona-grammar", "grammar", text(korean="-거나", learnerTamil="இரண்டு அல்லது அதற்கு மேற்பட்ட செயல்கள் அல்லது நிலைகளில் ஒன்றைக் குறிக்கும் -거나"), 3, 118,
            illustration=illustration("grammar/-(eu)geona-pattern.webp", "Printed page 118 explanation of -거나 for choosing between actions or states, a noun particle tip for (이)나, and source examples."),
            paragraphs=[
                text("'-거나'는 동사, 형용사에 붙어 나열된 두 가지 이상의 행위나 상태 중에서 하나가 선택됨을 나타내거나 둘 중 어느 것이든지 선택될 수 있음을 나타낸다.", learnerEnglish="‘-거나’ is attached to verbs and adjectives to indicate that one of two or more listed actions or states is chosen, or that either one may be chosen.", learnerTamil="இரண்டு அல்லது அதற்கு மேற்பட்ட செயல்கள் அல்லது நிலைகளில் ஒன்றைத் தேர்வு செய்வதைக் குறிக்க, வினைச்சொல் அல்லது பெயரடையுடன் ‘-거나’ சேர்க்கப்படுகிறது."),
                text("'(이)나'는 명사와 결합하여 나열된 두 가지 이상의 것 중 하나가 선택됨을 나타내거나 만족스럽지 않지만 차선의 선택임을 나타낸다.", learnerEnglish="‘(이)나’ combines with nouns to show that one of two or more listed things is chosen; it can also mark a next-best choice when the preferred option is unavailable.", learnerTamil="பெயர்ச்சொற்களுடன் ‘(이)나’ சேர்ந்து, பட்டியலிடப்பட்ட பொருட்களில் ஒன்றை அல்லது விருப்பமானது இல்லாதபோது அடுத்த சிறந்த தேர்வைக் குறிக்கிறது."),
            ],
            examples=geona_examples),
        block("geona-sentence-practice", "activity", text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 118,
            illustration=illustration("practice/-(eu)geona-sentences.webp", "Printed page 118 example and four unanswered sentence-completion prompts using -거나."),
            examples=[text("날씨가 덥다, 습하다 → 날씨가 덥거나 습하면 원사가 약해질 수 있어요.", learnerEnglish="The weather is hot or humid → If the weather is hot or humid, the yarn may weaken.", learnerTamil="வானிலை சூடாக அல்லது ஈரமாக இருந்தால் நூல் பலவீனமடையலாம்.")],
            activities=[activity("geona-sentence-rewrite", "open-response",
                text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("geona-sentence-1", text("(1) 상자가 너무 크다, 무겁다 → ______________________________ 혼자 들지 마세요.", learnerEnglish="(1) The box is too large or heavy → ______________________________ Do not lift it alone.", learnerTamil="(1) பெட்டி மிகப் பெரியதாக அல்லது கனமாக உள்ளது → ______________________________ தனியாகத் தூக்காதீர்கள்.")),
                    question("geona-sentence-2", text("(2) 원사가 변색되다, 오염되다 → ______________________________ 사용할 수 없어요.", learnerEnglish="(2) The yarn is discolored or contaminated → ______________________________ It cannot be used.", learnerTamil="(2) நூலின் நிறம் மாறியிருந்தாலோ மாசுபட்டிருந்தாலோ → ______________________________ பயன்படுத்த முடியாது.")),
                    question("geona-sentence-3", text("(3) 작업복 단추를 풀다, 지퍼를 내리다 → ______________________________ 단정해 보이지 않아요.", learnerEnglish="(3) Unbutton the work clothes or lower the zipper → ______________________________ You do not look neat.", learnerTamil="(3) வேலை உடையின் பொத்தானைத் திறந்தாலோ ஜிப்பை இறக்கினாலோ → ______________________________ நேர்த்தியாகத் தெரியாது.")),
                    question("geona-sentence-4", text("(4) 첨가제의 비율이 안 맞다, 혼합기가 더럽다 → ______________________________ 원하는 색이 안 나와요.", learnerEnglish="(4) The additive ratio is wrong or the mixer is dirty → ______________________________ The desired color does not come out.", learnerTamil="(4) சேர்ப்புப் பொருளின் விகிதம் சரியில்லாவிட்டாலோ கலக்கும் இயந்திரம் அழுக்காக இருந்தாலோ → ______________________________ விரும்பிய நிறம் கிடைக்காது.")),
                ],
                note="The printed example is complete; all four remaining sentence rewrites are unanswered." )]),
        block("geona-conversation-practice", "activity", text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 118,
            illustration=illustration("practice/-(eu)geona-conversations.webp", "Printed page 118 six-item word bank and three unanswered conversation-completion prompts."),
            activities=[activity("geona-conversation-completion", "open-response",
                text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("온도가 높다", learnerEnglish="the temperature is high", learnerTamil="வெப்பநிலை அதிகமாக உள்ளது"),
                    text("성형이 덜 되었다", learnerEnglish="the molding is incomplete", learnerTamil="வடிவமைப்பு முழுமையடையவில்லை"),
                    text("철사를 구부리다", learnerEnglish="to bend wire", learnerTamil="கம்பியை வளைத்தல்"),
                    text("검은 줄이 생겼다", learnerEnglish="a black line appeared", learnerTamil="கருப்புக் கோடு தோன்றியது"),
                    text("통풍이 잘 안되다", learnerEnglish="to have poor ventilation", learnerTamil="காற்றோட்டம் சரியாக இல்லை"),
                    text("작은 부품을 잡다", learnerEnglish="to hold a small part", learnerTamil="சிறிய பாகத்தைப் பிடித்தல்"),
                ],
                questions=[
                    question("geona-conversation-1", text("(1) 가: 언제 롱 노즈 플라이어를 사용해요?\n나: ______________________________(으)ㄹ 때 사용해요.", learnerEnglish="(1) A: When do you use long-nose pliers?\nB: I use them when ______________________________.", learnerTamil="(1) அ: நீளமூக்கு இடுக்கியை எப்போது பயன்படுத்துகிறீர்கள்?\nஆ: ______________________________போது பயன்படுத்துகிறேன்.")),
                    question("geona-conversation-2", text("(2) 가: 이제 제품 검사를 하려고 해요.\n나: ______________________________(으)ㄴ/는 것이 있으면 알려 주세요.", learnerEnglish="(2) A: I am going to inspect the product now.\nB: Please let me know if ______________________________.", learnerTamil="(2) அ: இப்போது தயாரிப்பைச் சோதிக்கப் போகிறேன்.\nஆ: ______________________________ இருந்தால் சொல்லுங்கள்.")),
                    question("geona-conversation-3", text("(3) 가: 원사는 어떻게 보관하면 변색돼요?\n나: 보관 창고의 ______________________________(으)면 변색될 수 있어요.", learnerEnglish="(3) A: How can yarn be stored so that it discolors?\nB: It may discolor if ______________________________ in the storage warehouse.", learnerTamil="(3) அ: நூலை எப்படிச் சேமித்தால் அதன் நிறம் மாறும்?\nஆ: சேமிப்புக் கிடங்கின் ______________________________ நூலின் நிறம் மாறலாம்.")),
                ],
                note="The six printed word-bank items and three conversation blanks are preserved; no options are matched to blanks." )]),
    ]))

pages.append(page(4, 119,
    text("대화 1 · 원사 보관 및 관리", "CONVERSATION 1 · Yarn Storage and Management", learnerTamil="உரையாடல் 1 · நூல் சேமிப்பும் பராமரிப்பும்"),
    [
        block("yarn-storage-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 119,
            source_note="Printed audio track 228; no playable recording was supplied or found.",
            illustration=illustration("conversation/yarn-storage-dialogue.webp", "Printed page 119 conversation between Nitchanan and the foreman about humidity, yarn storage, and recording temperature and humidity."),
            audio={"track": 228, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "닛차난", "speakerEnglish": "Nitchanan", "lines": [text("오늘도 비가 오네요. 장마철이라서 정말 습하고 더워요.", "It’s raining again today. It’s so humid and hot because of the rainy season.", learnerTamil="இன்றும் மழை பெய்கிறது. மழைக்காலம் என்பதால் மிகவும் ஈரமாகவும் சூடாகவும் இருக்கிறது.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("이렇게 덥고 습한 날씨에는 원사 관리에 더 신경을 써 주세요. 잘하고 있지요?", "In such hot and humid weather, please pay extra attention to managing the yarn. Are you doing well?", learnerTamil="இத்தகைய வெப்பமும் ஈரப்பதமும் உள்ள வானிலையில் நூல் பராமரிப்பில் கூடுதல் கவனம் செலுத்துங்கள். நன்றாகச் செய்கிறீர்களா?")]},
                {"speaker": "닛차난", "speakerEnglish": "Nitchanan", "lines": [text("네, 그럼요. 원사는 온도와 습도에 민감해서 변색되거나 오염되기 쉽잖아요.", "Yes, of course. Yarn is sensitive to temperature and humidity, so it’s easily discolored or contaminated.", learnerTamil="ஆம், நிச்சயமாக. நூல் வெப்பநிலை மற்றும் ஈரப்பதத்திற்கு உணர்திறன் கொண்டதால் அதன் நிறம் மாறவோ மாசுபடவோ எளிது.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("맞아요. 창고의 온도와 습도를 일정하게 유지하는 게 중요한데 주기적으로 확인하고 있지요?", "That’s right. It’s important to keep the temperature and humidity in the storage consistent. You’re checking it periodically, right?", learnerTamil="சரி. கிடங்கின் வெப்பநிலையையும் ஈரப்பதத்தையும் ஒரே சீராக வைத்திருப்பது முக்கியம்; அவற்றை காலமுறைப்படி சரிபார்க்கிறீர்களா?")]},
                {"speaker": "닛차난", "speakerEnglish": "Nitchanan", "lines": [text("네, 한 시간마다 온도와 습도를 측정해서 관리 대장에 써 놓고 있어요.", "Yes, I’m measuring the temperature and humidity every hour and recording it in the control log.", learnerTamil="ஆம், ஒவ்வொரு மணி நேரமும் வெப்பநிலையையும் ஈரப்பதத்தையும் அளந்து பராமரிப்புப் பதிவேட்டில் எழுதுகிறேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("좋아요. 원사의 종류마다 보관 방법이 다르니까 종류별로 분류해서 관리해 주세요.", "Good. Each type of yarn has a different storage method, so please classify and manage them accordingly.", learnerTamil="நல்லது. ஒவ்வொரு வகை நூலுக்கும் சேமிப்பு முறை வேறுபடும்; ஆகவே வகைப்படுத்திப் பராமரியுங்கள்.")]},
            ]),
        block("yarn-storage-comprehension", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 119,
            illustration=illustration("practice/yarn-storage-answer-me.webp", "Printed page 119 two unanswered comprehension questions about yarn storage and Nitchanan’s routine."),
            activities=[activity("yarn-storage-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", "Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("yarn-storage-question-1", text("원사를 보관할 때 무엇이 중요해요?", "What’s important when storing yarn?", learnerTamil="நூலைச் சேமிக்கும்போது எது முக்கியம்?")),
                    question("yarn-storage-question-2", text("닛차난은 어떻게 원사를 관리하고 있어요?", "How is Nitchanan managing the yarn?", learnerTamil="நூலை நிட்சனன் எவ்வாறு பராமரிக்கிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered." )]),
        block("yarn-storage-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 119,
            illustration=illustration("practice/yarn-storage-speaking.webp", "Printed page 119 speaking cues about humidity, dryness, pests, and keeping the yarn storage area clean; completed sample dialogue included."),
            examples=[
                text("가: 원사를 보관할 때 무엇을 주의해야 돼요?\n나: 너무 습하거나 건조한 곳에 보관하면 안 돼요. 적정 습도를 유지하는 게 중요해요.\n가: 그렇군요. 잘 관리할게요.", learnerEnglish="A: What should I be careful about when storing yarn?\nB: Do not store it somewhere too humid or dry. It is important to maintain appropriate humidity.\nA: I see. I will manage it well.", learnerTamil="அ: நூலைச் சேமிக்கும்போது எதில் கவனமாக இருக்க வேண்டும்?\nஆ: மிகவும் ஈரமான அல்லது உலர்ந்த இடத்தில் சேமிக்கக் கூடாது. பொருத்தமான ஈரப்பதத்தைப் பராமரிப்பது முக்கியம்.\nஅ: புரிகிறது. நன்றாகப் பராமரிப்பேன்."),
            ],
            activities=[activity("yarn-storage-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("너무 습하다, 건조하다, 적정 습도를 유지하다", learnerEnglish="to be too humid; to be dry; to maintain appropriate humidity", learnerTamil="மிகவும் ஈரமாக இருத்தல்; உலர்ந்திருத்தல்; பொருத்தமான ஈரப்பதத்தைப் பராமரித்தல்"),
                    text("더럽다, 벌레가 많다, 보관 장소를 깨끗하게 유지하다", learnerEnglish="to be dirty; to have many bugs; to keep the storage area clean", learnerTamil="அழுக்காக இருத்தல்; நிறையப் பூச்சிகள் இருத்தல்; சேமிப்பு இடத்தைச் சுத்தமாக வைத்திருத்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts." )]),
        block("eulge-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 119,
            source_note="Printed audio track 229; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/eulge-tensing.webp", "Printed page 119 pronunciation note and four examples of tense-consonant pronunciation after -(으)ㄹ endings."),
            audio={"track": 229, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[text("‘-(으)ㄹ게, -(으)ㄹ걸’과 같이 ‘-(으)ㄹ’로 시작되는 어미 뒤에 오는 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’는 된소리로 발음한다.", "After verb endings that begin with ‘-(으)ㄹ’, such as ‘-(으)ㄹ게’ or ‘-(으)ㄹ걸’, the consonants ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ are pronounced as tense consonants.", learnerTamil="‘-(으)ㄹ게’, ‘-(으)ㄹ걸’ போன்ற -(으)ㄹ-இல் தொடங்கும் வினைமுற்றுகளுக்குப் பின் வரும் ㄱ, ㄷ, ㅂ, ㅅ, ㅈ ஆகியவை வலிய ஒலிகளாக உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("전화할게[할께] · 연락할걸[할껄]", learnerEnglish="I’ll call [kke] · I thought I would contact [kkeol]", learnerTamil="தொலைபேசியில் அழைக்கிறேன் [க்கே] · தொடர்புகொள்வேன் என நினைத்தேன் [க்கொல்]"),
                text("공부할수록[할쑤록] · 일할지라도[할찌라도]", learnerEnglish="the more I study [ssu] · even if I work [jji]", learnerTamil="மேலும் படிக்கப் படிக்க [ச்சு] · வேலை செய்தாலும் [ச்சி]"),
            ]),
    ]))

pages.append(page(5, 120,
    text("어휘 2 · 염색 가공", "VOCABULARY 2 · Dyeing Process", learnerTamil="சொற்கள் 2 · சாயமிடும் செயல்முறை"),
    [
        block("fiber-types-vocabulary", "vocabulary", text("섬유의 종류", learnerEnglish="Fiber Types", learnerTamil="நார் வகைகள்"), 5, 120,
            source_note="The diagram labels the two groups natural fibers and synthetic fibers, with six named examples; the six fiber names are the vocabulary entries.",
            illustration=illustration("vocabulary/dyeing-process.webp", "Printed page 120 natural-fiber and synthetic-fiber diagram showing cotton, wool, silk, nylon, acrylic, and polyester."),
            paragraphs=[text("천연 섬유", "natural fibers", learnerTamil="இயற்கை நார்கள்"), text("합성 섬유", "synthetic fibers", learnerTamil="செயற்கை நார்கள்")],
            vocabularyIds=[f"ch41-v{i:03d}" for i in range(21, 27)]),
        block("dyeing-process-vocabulary", "vocabulary", text("염색 가공 관련 어휘", "Dyeing Process", learnerTamil="சாயமிடும் செயல்முறை"), 5, 120,
            illustration=illustration("vocabulary/dyeing-process.webp", "Printed page 120 eight illustrated actions used in the textile dyeing process."),
            vocabularyIds=[f"ch41-v{i:03d}" for i in range(27, 35)]),
        block("dyeing-process-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 120,
            source_note="Nine related words appear in the printed strip below the dyeing-process pictures.",
            illustration=illustration("vocabulary/dyeing-process.webp", "Printed page 120 related-word strip for dyeing, including impurities, water removal, and stirring."),
            vocabularyIds=[f"ch41-v{i:03d}" for i in range(35, 44)]),
        block("dyeing-process-matching-practice", "activity", text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்."), 5, 120,
            illustration=illustration("practice/dyeing-process-matching.webp", "Printed page 120 four dyeing-process terms to match with four descriptions; none is connected."),
            activities=[activity("dyeing-process-matching", "matching",
                text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்."),
                prompt_items=[
                    text("(1) 염색하다", learnerEnglish="(1) to dye", learnerTamil="(1) சாயமிடுதல்"),
                    text("(2) 건조하다", learnerEnglish="(2) to dry", learnerTamil="(2) உலர்த்துதல்"),
                    text("(3) 표백하다", learnerEnglish="(3) to bleach", learnerTamil="(3) வெளுப்பாக்குதல்"),
                    text("(4) 세척하다", learnerEnglish="(4) to wash", learnerTamil="(4) கழுவுதல்"),
                    text("원단을 하얗게 만들어요.", learnerEnglish="Make the fabric white.", learnerTamil="துணியை வெள்ளையாக்குகிறது."),
                    text("원단을 깨끗하게 씻어요.", learnerEnglish="Wash the fabric clean.", learnerTamil="துணியைச் சுத்தமாகக் கழுவுகிறது."),
                    text("탈수가 끝난 원단을 말려요.", learnerEnglish="Dry the fabric after water removal.", learnerTamil="நீரை நீக்கிய பிறகு துணியை உலர்த்துகிறது."),
                    text("원단의 색깔을 바꿔요.", learnerEnglish="Change the color of the fabric.", learnerTamil="துணியின் நிறத்தை மாற்றுகிறது."),
                ],
                note="The four terms and four descriptions are printed in source order; no matching lines are drawn and no matches are assigned." )]),
    ]))

pages.append(page(6, 121,
    text("문법 2 · -아야/어야", "GRAMMAR 2 · -아야/어야", learnerTamil="இலக்கணம் 2 · -아야/어야"),
    [
        block("aya-eoya-grammar", "grammar", text(korean="-아야/어야", learnerTamil="ஒரு செயலை நிறைவேற்றத் தேவையான நிபந்தனையைக் குறிக்கும் -아야/어야"), 6, 121,
            illustration=illustration("grammar/aya-eoya-pattern.webp", "Printed page 121 rule table and examples explaining -아야/어야 as a necessary condition."),
            paragraphs=[text("‘-아야/어야’는 동사, 형용사에 붙어 뒤의 내용을 이루기 위해서는 앞의 내용이 꼭 필요함을 나타낸다.", "‘-아야/어야’ is attached to verbs and adjectives to indicate that the content in the preceding clause is necessary to achieve the content in the following clause.", learnerTamil="பின்னர் வரும் பகுதியை நிறைவேற்ற, முன் வரும் செயல் அவசியம் என்பதை வினைச்சொல் அல்லது பெயரடையுடன் சேரும் ‘-아야/어야’ குறிக்கிறது.")],
            examples=[
                text("동료들과 사이가 좋아야 회사 생활을 즐겁게 할 수 있어요.", learnerEnglish="You need to get along well with your colleagues to enjoy company life.", learnerTamil="சக ஊழியர்களுடன் நல்ல உறவு இருந்தால்தான் நிறுவன வாழ்க்கையை மகிழ்ச்சியாகக் கழிக்க முடியும்."),
                text("작업을 서둘러야 출하 시간 전까지 끝낼 수 있어요.", learnerEnglish="You must hurry with the work to finish before the shipping time.", learnerTamil="வேலையை விரைவுபடுத்தினால்தான் அனுப்பும் நேரத்திற்கு முன் முடிக்க முடியும்."),
                text("지금 출발해야 회사에 늦지 않을 거예요.", learnerEnglish="You have to leave now to avoid being late for work.", learnerTamil="இப்போது புறப்பட்டால்தான் நிறுவனத்திற்கு தாமதமாகச் செல்லாமல் இருக்க முடியும்."),
            ]),
        block("necessary-condition-sentence-rewrite-practice", "activity", text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."), 6, 121,
            illustration=illustration("practice/aya-eoya-sentence-rewrite.webp", "Printed page 121 completed example and four unanswered sentence-rewrite prompts using -아야/어야."),
            examples=[text("원단을 펴 주지 않으면 원단이 고르게 염색되지 않아요. → 원단을 펴 줘야 원단이 고르게 염색돼요.", learnerEnglish="If you do not spread out the fabric, it will not be dyed evenly. → You need to spread it out so it is dyed evenly.", learnerTamil="துணியை விரிக்காவிட்டால் அது சீராகச் சாயமிடப்படாது. → துணியை விரித்தால்தான் அது சீராகச் சாயமிடப்படும்.")],
            activities=[activity("necessary-condition-sentence-rewrite", "open-response",
                text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."),
                questions=[
                    question("necessary-condition-rewrite-1", text("(1) 혼합기가 깨끗하지 않으면 원하는 색이 나오지 않아요.\n→ ______________________________.", learnerEnglish="(1) If the mixer is not clean, the desired color will not come out.\n→ ______________________________.", learnerTamil="(1) கலக்கும் இயந்திரம் சுத்தமாக இல்லாவிட்டால் விரும்பிய நிறம் கிடைக்காது.\n→ ______________________________.")),
                    question("necessary-condition-rewrite-2", text("(2) 작업 준비를 미리 해 놓지 않으면 작업을 바로 시작할 수 없어요.\n→ ______________________________.", learnerEnglish="(2) If you do not prepare for work in advance, you cannot start right away.\n→ ______________________________.", learnerTamil="(2) வேலைக்கான தயாரிப்பை முன்கூட்டியே செய்யாவிட்டால் உடனே வேலையைத் தொடங்க முடியாது.\n→ ______________________________.")),
                    question("necessary-condition-rewrite-3", text("(3) 방청지로 제품을 꼼꼼하게 싸지 않으면 제품이 녹슬 수 있어요.\n→ ______________________________.", learnerEnglish="(3) If you do not wrap the product carefully in anti-rust paper, it may rust.\n→ ______________________________.", learnerTamil="(3) துருப்பிடிக்காத காகிதத்தில் தயாரிப்பை கவனமாகச் சுற்றாவிட்டால் அது துருப்பிடிக்கலாம்.\n→ ______________________________.")),
                    question("necessary-condition-rewrite-4", text("(4) 공구를 제자리에 두지 않으면 다음에 필요할 때 쉽게 찾을 수 없어요.\n→ ______________________________.", learnerEnglish="(4) If you do not put the tool back in its place, you will not be able to find it easily next time.\n→ ______________________________.", learnerTamil="(4) கருவியை அதன் இடத்தில் வைக்காவிட்டால் அடுத்த முறை தேவைப்படும்போது எளிதாகக் கண்டுபிடிக்க முடியாது.\n→ ______________________________.")),
                ],
                note="The printed example is complete; all four sentence rewrites remain unanswered." )]),
        block("necessary-condition-conversation-practice", "activity", text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 121,
            illustration=illustration("practice/aya-eoya-conversations.webp", "Printed page 121 completed example and three unanswered conversation-completion prompts using -아야/어야."),
            examples=[text("가: 자꾸 불량이 나와요. 어떻게 해야 돼요?\n나: 불량의 원인부터 찾아봅시다. 불량의 원인부터 찾아야 문제를 해결할 수 있어요.", learnerEnglish="A: Defective products keep appearing. What should I do?\nB: Let’s find the cause of the defects first. You have to find the cause to solve the problem.", learnerTamil="அ: தொடர்ந்து குறைபாடுள்ள பொருட்கள் வருகின்றன. என்ன செய்வது?\nஆ: முதலில் குறைபாட்டின் காரணத்தைக் கண்டுபிடிப்போம். சிக்கலைத் தீர்க்க காரணத்தைக் கண்டறிய வேண்டும்.")],
            activities=[activity("necessary-condition-conversation-completion", "open-response",
                text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("necessary-condition-conversation-1", text("(1) 가: 원재료의 중량을 접시 저울로 재면 되지요?\n나: 전자 저울로 재세요. ______________________________ 정확하게 측정할 수 있어요.", learnerEnglish="(1) A: Is it okay to weigh the raw material with a pan scale?\nB: Use an electronic scale. ______________________________ you can measure it accurately.", learnerTamil="(1) அ: மூலப்பொருளின் எடையைத் தட்டு தராசால் அளக்கலாமா?\nஆ: மின்னணு தராசால் அளவிடுங்கள். ______________________________ துல்லியமாக அளக்க முடியும்.")),
                    question("necessary-condition-conversation-2", text("(2) 가: 피곤한데 작업장 정리는 내일 합시다.\n나: 지금 정리하고 갑시다. ______________________________ 내일 바로 작업을 시작할 수 있어요.", learnerEnglish="(2) A: I am tired, so let’s clean the workplace tomorrow.\nB: Let’s clean it now before we leave. ______________________________ we can start work right away tomorrow.", learnerTamil="(2) அ: சோர்வாக இருக்கிறது; வேலை இடத்தை நாளை சுத்தம் செய்வோம்.\nஆ: இப்போதே சுத்தம் செய்துவிட்டுச் செல்வோம். ______________________________ நாளை உடனே வேலையைத் தொடங்கலாம்.")),
                    question("necessary-condition-conversation-3", text("(3) 가: 너무 답답해서 작업복 지퍼 좀 내릴래요.\n나: 답답해도 지퍼를 끝까지 올리세요. ______________________________ 안전하게 일할 수 있어요.", learnerEnglish="(3) A: I feel too confined, so I will lower the zipper on my work clothes.\nB: Even if it feels uncomfortable, zip it all the way up. ______________________________ you can work safely.", learnerTamil="(3) அ: மிகவும் இறுக்கமாக இருப்பதால் வேலை உடையின் ஜிப்பைக் கொஞ்சம் இறக்குகிறேன்.\nஆ: சிரமமாக இருந்தாலும் ஜிப்பை முழுவதும் மேலே இழுங்கள். ______________________________ பாதுகாப்பாக வேலை செய்யலாம்.")),
                ],
                note="The printed example is complete; all three conversation blanks remain unanswered." )]),
    ]))

pages.append(page(7, 122,
    text("대화 2 · 염색 가공", "CONVERSATION 2 · Dyeing Process", learnerTamil="உரையாடல் 2 · சாயமிடும் செயல்முறை"),
    [
        block("dyeing-process-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 122,
            source_note="Printed audio track 230; no playable recording was supplied or found.",
            illustration=illustration("conversation/dyeing-process-dialogue.webp", "Printed page 122 conversation between Madhu and Minsu about tangled fabric, dyeing, synthetic fibers, and washing."),
            audio={"track": 230, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("민수 씨, 여기 좀 봐 주세요. 원단이 자꾸 엉키는데 어떡하지요?", "Minsu, please take a look at this. The fabric keeps getting tangled. What should I do?", learnerTamil="மின்சு, இதைக் கொஞ்சம் பாருங்கள். துணி அடிக்கடி சிக்கிக்கொள்கிறது. நான் என்ன செய்ய வேண்டும்?")]},
                {"speaker": "민수", "speakerEnglish": "Minsu", "lines": [text("마두 씨, 기계 속도를 좀 줄여 보세요. 원단을 펴 줘야 고르게 염색돼요. 막대기로 이렇게 한 번씩 저어서 원단을 펴 주세요.", "Madhu, try reducing the machine’s speed. The fabric needs to be spread out to be dyed evenly. Stir it once with a stick like this to spread out the fabric.", learnerTamil="மாது, இயந்திரத்தின் வேகத்தைக் கொஞ்சம் குறைத்துப் பாருங்கள். சீராகச் சாயமிட துணியை விரிக்க வேண்டும். குச்சியால் இவ்வாறு ஒரு முறை கிளறி துணியை விரியுங்கள்.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("그렇게 할게요. 그런데 민수 씨, 오늘 염색 작업이 지난번보다 더 오래 걸리는 것 같아요.", "I’ll do that. By the way, Minsu, it seems like today’s dyeing process is taking longer than last time.", learnerTamil="அப்படியே செய்கிறேன். ஆனால் மின்சு, இன்று சாயமிடும் வேலை கடந்த முறையைவிட அதிக நேரம் எடுப்பது போலிருக்கிறது.")]},
                {"speaker": "민수", "speakerEnglish": "Minsu", "lines": [text("원단이 합성섬유라서 그래요. 그리고 진한 색깔로 염색하면 시간이 더 걸려요.", "It’s because the fabric is a synthetic fiber. And darker colors take longer to dye.", learnerTamil="துணி செயற்கை நாரால் ஆனதால் அப்படியாகிறது. மேலும், அடர்ந்த நிறத்தில் சாயமிட அதிக நேரம் எடுக்கும்.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("그렇군요. 염색이 끝나면 세척 작업을 해야 되지요?", "I see. After dyeing, we need to wash the fabric, right?", learnerTamil="அப்படியா. சாயமிடுதல் முடிந்ததும் துணியைக் கழுவ வேண்டும், இல்லையா?")]},
                {"speaker": "민수", "speakerEnglish": "Minsu", "lines": [text("네. 그럼 저는 가서 세척 작업을 준비하고 있을게요.", "Yes. I’ll go then and prepare for the washing.", learnerTamil="ஆம். அப்படியானால் நான் சென்று கழுவும் வேலையைத் தயாராக வைத்திருக்கிறேன்.")]},
            ]),
        block("dyeing-process-comprehension", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 122,
            illustration=illustration("practice/dyeing-process-answer-me.webp", "Printed page 122 two unanswered comprehension questions about tangled fabric and what happens after dyeing."),
            activities=[activity("dyeing-process-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", "Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("dyeing-process-question-1", text("원단이 엉키면 어떤 문제가 있어요?", "What problem is there when the fabric gets tangled?", learnerTamil="துணி சிக்கிக்கொண்டால் என்ன பிரச்சினை ஏற்படும்?")),
                    question("dyeing-process-question-2", text("염색 작업 후에 무엇을 해야 돼요?", "What needs to be done after the dyeing process?", learnerTamil="சாயமிடும் செயல்முறைக்குப் பிறகு என்ன செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered." )]),
        block("dyeing-process-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 122,
            illustration=illustration("practice/dyeing-process-speaking.webp", "Printed page 122 speaking prompts and completed sample dialogue about removing impurities before dyeing and washing afterward."),
            examples=[text("가: 염색 작업 전에 원단에 있는 불순물을 제거해야 돼요.\n나: 왜 그렇게 해야 돼요?\n가: 불순물을 제거해야 염색이 잘되거든요.", learnerEnglish="A: You have to remove impurities from the fabric before dyeing.\nB: Why do you have to do that?\nA: Removing impurities helps the dyeing go well.", learnerTamil="அ: சாயமிடுவதற்கு முன் துணியில் உள்ள அசுத்தங்களை நீக்க வேண்டும்.\nஆ: ஏன் அப்படிச் செய்ய வேண்டும்?\nஅ: அசுத்தங்களை நீக்கினால்தான் சாயமிடுதல் நன்றாக இருக்கும்." )],
            activities=[activity("dyeing-process-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("염색 작업 전 · 원단에 있는 불순물을 제거하다 · 염색이 잘되다", learnerEnglish="Before dyeing · remove impurities from the fabric · the dyeing goes well", learnerTamil="சாயமிடுவதற்கு முன் · துணியில் உள்ள அசுத்தங்களை நீக்குதல் · சாயமிடுதல் நன்றாக நடைபெறுதல்"),
                    text("염색 작업 후 · 세척을 잘하다 · 색이 잘 나오다", learnerEnglish="After dyeing · wash well · the color comes out well", learnerTamil="சாயமிட்ட பிறகு · நன்றாகக் கழுவுதல் · நிறம் நன்றாக வெளிப்படுதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts." )]),
        block("useful-expression-teach-me", "useful-expression", text("많이 가르쳐 주십시오.", "Please teach me a lot.", learnerTamil="எனக்கு நிறையக் கற்றுக்கொடுங்கள்."), 7, 122,
            source_note="Printed audio track 231; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/please-teach-me-a-lot.webp", "Printed page 122 useful expression 많이 가르쳐 주십시오, with a short greeting dialogue."),
            audio={"track": 231, "status": "unavailable", "note": AUDIO_NOTE},
            examples=[
                text("가: 같이 일하게 돼서 반갑습니다. 잘해 봅시다.", "I’m glad to be working with you. Let’s do our best.", learnerTamil="அ: உங்களுடன் சேர்ந்து வேலை செய்வதில் மகிழ்ச்சி. நன்றாகச் செய்வோம்."),
                text("나: 많이 가르쳐 주십시오.", "Please teach me a lot.", learnerTamil="ஆ: எனக்கு நிறையக் கற்றுக்கொடுங்கள்."),
            ]),
    ]))

culture_paragraphs = [
    text(
        "K-드라마와 K-팝의 세계적인 인기에 힘입어 K-패션이 국제적으로 주목을 받고 있습니다. ‘옷이 날개다’라는 속담이 있을 정도로 한국 사람들은 예로부터 때와 장소에 맞는 옷차림을 중요하게 생각해 왔습니다. 패션에 대한 선조들의 이러한 관심은 한국의 섬유와 패션 산업 발전의 밑거름이 되었습니다.",
        "Thanks to the global popularity of K-dramas and K-pop, K-fashion is gaining international recognition. There is even a Korean proverb that says, “Clothes are wings (Clothes make the man)” reflecting how Koreans have long valued dressing appropriately for different occasions. This interest in fashion from past generations has laid the foundation for the development of Korea’s textile and fashion industry.",
        learnerTamil="கொரியத் தொடர்களும் K-பாப்பும் உலகளவில் பிரபலமானதால் K-ஃபேஷன் சர்வதேச கவனத்தைப் பெறுகிறது. ‘உடை ஒருவருக்கு சிறகுகள்’ என்ற பழமொழி இருப்பதுபோல், கொரியர்கள் காலத்திற்கும் இடத்திற்கும் ஏற்ற உடையை அணிவதை நீண்ட காலமாக முக்கியமாகக் கருதுகின்றனர். ஃபேஷனில் முன்னோர்களின் இந்த ஆர்வம் கொரியாவின் ஜவுளி மற்றும் ஃபேஷன் தொழில் வளர்ச்சிக்கு அடித்தளமிட்டது.",
    ),
    text(
        "원료를 가공하여 섬유를 생산하는 섬유 산업과 섬유를 이용하여 원단을 만드는 방직 산업은 한국전쟁 이후 한국의 경제 재건을 위한 산업화 시기에 시작되었습니다. 특히 대구는 방직업을 중심으로 대규모 섬유 공장이 세워지면서 ‘섬유 도시’로 발전하였습니다. 2000년대에 이르러 한국의 섬유 산업에 첨단 기술이 도입되면서 기능성 섬유와 같은 고품질의 소재를 생산할 수 있게 되었습니다. 이러한 결과로 2022년 한국의 섬유 산업은 화학섬유와 편직물을 중심으로 세계 시장 점유율 6위라는 높은 경쟁력을 갖추게 되었습니다.",
        "The textile industry, which processes raw materials to produce fibers, and the spinning industry, which makes fabrics from these fibers, began during the industrialization period. This was a time period that began with rebuilding Korea’s economy after the Korean War. In particular, Daegu developed into a “textile city” as large-scale textile factories were established to focus on the spinning industry. By the 2000s, advanced technologies were introduced into Korea’s textile industry, enabling the production of high-quality materials such as functional fibers. As a result, in 2022 Korea’s textile industry ranked 6th in the world market share with a focus on synthetic fibers and knitted fabrics, achieving a high level of global competitiveness.",
        learnerTamil="மூலப்பொருட்களைச் செயலாக்கி நார்கள் தயாரிக்கும் ஜவுளித் தொழிலும், அந்த நார்களைப் பயன்படுத்தி துணி தயாரிக்கும் நெசவுத் தொழிலும், கொரியப் போருக்குப் பிறகு பொருளாதாரத்தை மீண்டும் கட்டியெழுப்பிய தொழில்மயமாக்கல் காலத்தில் தொடங்கின. குறிப்பாக, பெரிய அளவிலான நெசவுத் தொழிற்சாலைகள் நிறுவப்பட்டதால் டேகு ‘ஜவுளி நகரமாக’ வளர்ந்தது. 2000-களில் மேம்பட்ட தொழில்நுட்பங்கள் அறிமுகமானதால் செயல்பாட்டு நார்கள் போன்ற உயர்தரப் பொருட்களைத் தயாரிக்க முடிந்தது. இதன் விளைவாக, 2022-இல் செயற்கை நார்கள் மற்றும் பின்னப்பட்ட துணிகளை மையமாகக் கொண்ட கொரிய ஜவுளித் தொழில் உலகச் சந்தைப் பங்கில் ஆறாவது இடத்தைப் பெற்றது.",
    ),
    text(
        "섬유 산업의 발전과 함께 K-패션으로 알려진 한국의 패션 산업도 글로벌 트렌드를 주도하며, 창의적이고 혁신적인 디자인으로 주목받고 있습니다. ‘서울 패션 위크’와 같은 국제 패션 이벤트에서 한국 디자이너들의 작품이 많이 소개되고 있으며, K-드라마의 영향으로 의류뿐만 아니라 모자와 신발, 액세서리 등도 해외에서 큰 인기를 얻고 있습니다.",
        "Along with the development of the textile industry, Korea’s fashion industry, known as K-fashion, is also leading global trends as it gains recognition for its creative and innovative designs. Many works by Korean designers are showcased at international fashion events like Seoul Fashion Week. Additionally, due to the influence of K-dramas, not only clothing but also hats, shoes, and accessories have gained immense popularity abroad.",
        learnerTamil="ஜவுளித் தொழில் வளர்ச்சியுடன், K-ஃபேஷன் என அறியப்படும் கொரிய ஃபேஷன் தொழிலும் உலகப் போக்குகளை முன்னெடுத்து, படைப்பாற்றலும் புதுமையும் கொண்ட வடிவமைப்புகளால் கவனம் பெறுகிறது. சியோல் ஃபேஷன் வீக் போன்ற சர்வதேச நிகழ்வுகளில் கொரிய வடிவமைப்பாளர்களின் படைப்புகள் காட்சிப்படுத்தப்படுகின்றன. கொரியத் தொடர்களின் தாக்கத்தால் ஆடைகள் மட்டுமன்றி தொப்பிகள், காலணிகள், அணிகலன்களும் வெளிநாடுகளில் பெரும் வரவேற்பைப் பெற்றுள்ளன.",
    ),
]

pages.append(page(8, 123,
    text("문화와 정보 · 한국의 섬유와 패션 산업", "CULTURE & INFORMATION · Korea’s Textile and Fashion Industry", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் ஜவுளி மற்றும் ஃபேஷன் தொழில்"),
    [
        block("korea-textile-fashion-industry", "culture", text("한국의 섬유와 패션 산업", "Korea’s Textile and Fashion Industry", learnerTamil="கொரியாவின் ஜவுளி மற்றும் ஃபேஷன் தொழில்"), 8, 123,
            illustration=illustration("culture/koreas-textile-fashion-industry.webp", "Printed page 123 article on Korea’s textile and fashion industry, including its history, Daegu, global position, K-fashion, and Seoul Fashion Week."),
            paragraphs=culture_paragraphs),
        block("textile-manufacturing-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 123,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 123 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["yarn-storage-management", "dyeing-process-vocabulary", "necessary-condition-expression"],
            paragraphs=[
                text("원사 보관 및 관리 시 주의해야 할 점에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about precautions for storing and managing yarn.", learnerTamil="நூலைச் சேமித்து பராமரிக்கும்போது கவனிக்க வேண்டியவை குறித்து கேட்டு பதிலளிக்க முடியும்."),
                text("염색 가공 공정 관련 어휘를 익혀 활용할 수 있다.", "I can proficiently use vocabulary related to the dyeing process.", learnerTamil="சாயமிடும் செயல்முறை தொடர்பான சொற்களைக் கற்று பயன்படுத்த முடியும்."),
                text("어떤 일을 이루기 위해 필요한 조건에 대해 표현할 수 있다.", "I can express the necessary conditions to achieve a certain task.", learnerTamil="ஒரு செயலை நிறைவேற்றத் தேவையான நிபந்தனைகளை வெளிப்படுத்த முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("온도를 측정하고 있어요.", learnerEnglish="Someone is measuring the temperature.", learnerTamil="ஒருவர் வெப்பநிலையை அளவிடுகிறார்."),
        options=[
            option("reading-question-1-option-1", english="① Measuring the length of a fabric with a tape measure.", tamil="① அளவுகோலால் துணியின் நீளத்தை அளவிடுதல்."),
            option("reading-question-1-option-2", english="② Adjusting a climate-control device.", tamil="② காலநிலைக் கட்டுப்பாட்டு கருவியைச் சரிசெய்தல்."),
            option("reading-question-1-option-3", english="③ Measuring humidity among stored yarn.", tamil="③ சேமித்த நூல்களிடையே ஈரப்பதத்தை அளவிடுதல்."),
            option("reading-question-1-option-4", english="④ Weighing a package on a scale.", tamil="④ தராசில் பொதியை எடைபோடுதல்."),
        ]),
    question("reading-question-2",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-2-option-1", "① 원사 창고의 습도를 조절해요.", "① Adjust the humidity in the yarn storage room.", "① நூல் கிடங்கின் ஈரப்பதத்தைச் சரிசெய்யுங்கள்."),
            option("reading-question-2-option-2", "② 근무 중에 자주 짜증을 질러요.", "② I often shout irritation while working.", "② வேலையின்போது அடிக்கடி எரிச்சலைக் கத்துகிறேன்."),
            option("reading-question-2-option-3", "③ 날씨가 더우면 넥타이를 잠가요.", "③ If it is hot, I fasten my tie.", "③ சூடாக இருந்தால் டையைப் பூட்டுகிறேன்."),
            option("reading-question-2-option-4", "④ 작업에 필요한 공구를 데려가요.", "④ I take the tools needed for work along.", "④ வேலைக்குத் தேவையான கருவிகளை அழைத்துச் செல்கிறேன்."),
        ]),
    question("reading-question-3",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate phrase for the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("염색 작업을 할 때 원단이 엉키면 염색이 잘되지 않습니다. 그래서 막대기로 저어서 원단을 ____________________.", learnerEnglish="If the fabric gets tangled during dyeing, it does not dye well. So stir it with a stick and ____________________ the fabric.", learnerTamil="சாயமிடும்போது துணி சிக்கிக்கொண்டால் சாயமிடுதல் நன்றாக நடைபெறாது. ஆகவே குச்சியால் கிளறி துணியை ____________________." )],
        options=[
            option("reading-question-3-option-1", "① 켜 줘야 합니다", "① turn it on", "① இயக்க வேண்டும்"),
            option("reading-question-3-option-2", "② 잘라 줘야 합니다", "② cut it", "② வெட்ட வேண்டும்"),
            option("reading-question-3-option-3", "③ 펴 줘야 합니다", "③ spread it out", "③ விரிக்க வேண்டும்"),
            option("reading-question-3-option-4", "④ 갈아 줘야 합니다", "④ grind it", "④ அரைக்க வேண்டும்"),
        ]),
    question("reading-question-4",
        text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What is the following an explanation of?", learnerTamil="பின்வருவது எதைப் பற்றிய விளக்கம்?"),
        stimulus=[text("염색이 끝난 후에 원단을 물로 헹궈서 남아 있는 염료를 제거하는 작업입니다.", learnerEnglish="This is the process of rinsing fabric with water after dyeing to remove any remaining dye.", learnerTamil="சாயமிடுதல் முடிந்தபின் மீதமுள்ள சாயத்தை நீக்க துணியை நீரால் அலசும் செயல் இது.")],
        options=[
            option("reading-question-4-option-1", "① 표백 작업", "① bleaching", "① வெளுப்பாக்கும் பணி"),
            option("reading-question-4-option-2", "② 세척 작업", "② washing", "② கழுவும் பணி"),
            option("reading-question-4-option-3", "③ 도장 작업", "③ painting", "③ வண்ணம் பூசும் பணி"),
            option("reading-question-4-option-4", "④ 건조 작업", "④ drying", "④ உலர்த்தும் பணி"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the text and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("한국의 섬유 산업과 방직 산업은 한국전쟁 이후 경제 재건을 위한 산업화 시기에 시작되었습니다. 그 후 지속적으로 성장하였으며, 2000년대에 이르러 한국의 섬유 산업에 첨단 기술이 도입되면서 기능성 섬유와 같은 고품질의 소재를 생산할 수 있게 되었습니다. 그 결과, 2022년 한국의 섬유 산업은 화학섬유와 편직물을 중심으로 세계 시장 점유율 6위를 차지하게 되었습니다.", learnerEnglish="Korea’s textile and spinning industries began during the industrialization period after the Korean War, as the country rebuilt its economy. They continued to grow, and advanced technology introduced in the 2000s enabled the production of high-quality materials such as functional fibers. As a result, in 2022 Korea’s textile industry ranked sixth in world market share, focusing on chemical fibers and knitted fabrics.", learnerTamil="கொரியப் போருக்குப் பிறகு பொருளாதார மறுகட்டமைப்புக்கான தொழில்மயமாக்கல் காலத்தில் கொரியாவின் ஜவுளி மற்றும் நெசவுத் தொழில்கள் தொடங்கின. அவை தொடர்ந்து வளர்ந்து, 2000-களில் அறிமுகமான மேம்பட்ட தொழில்நுட்பத்தால் செயல்பாட்டு நார்கள் போன்ற உயர்தரப் பொருட்களைத் தயாரிக்க முடிந்தது. இதன் விளைவாக, 2022-இல் வேதியியல் நார்கள் மற்றும் பின்னப்பட்ட துணிகளை மையமாகக் கொண்ட கொரிய ஜவுளித் தொழில் உலகச் சந்தைப் பங்கில் ஆறாவது இடத்தைப் பெற்றது.")],
        options=[
            option("reading-question-5-option-1", "① 한국의 섬유 산업은 한국의 산업화 시기에 시작됐습니다.", "① Korea’s textile industry began during the industrialization period.", "① கொரியாவின் ஜவுளித் தொழில் தொழில்மயமாக்கல் காலத்தில் தொடங்கியது."),
            option("reading-question-5-option-2", "② 한국은 기능성 섬유 생산에 필요한 기술을 도입할 예정입니다.", "② Korea plans to introduce technology needed to produce functional fibers.", "② செயல்பாட்டு நார்களைத் தயாரிக்கத் தேவையான தொழில்நுட்பத்தை கொரியா அறிமுகப்படுத்தத் திட்டமிட்டுள்ளது."),
            option("reading-question-5-option-3", "③ 한국의 섬유 산업은 2000년대 이전까지 어려움을 겪었습니다.", "③ Korea’s textile industry struggled until before the 2000s.", "③ 2000-களுக்கு முன்பு வரை கொரியாவின் ஜவுளித் தொழில் சிரமங்களை எதிர்கொண்டது."),
            option("reading-question-5-option-4", "④ 한국의 화학 섬유와 편직물은 세계 시장 진출을 앞두고 있습니다.", "④ Korea’s chemical fibers and knitted fabrics are about to enter the global market.", "④ கொரியாவின் வேதியியல் நார்களும் பின்னப்பட்ட துணிகளும் உலகச் சந்தையில் நுழையத் தயாராக உள்ளன."),
        ]),
]
pages.append(page(9, 124,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 124,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 124 EPS-TOPIK reading section with five unanswered questions, the complete text, and all printed choices."),
            paragraphs=[text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following.", learnerTamil="பின்வருவனவற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The underlining in question 2 and all picture choices are preserved in the page illustration; no option is selected." )]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① A yellow spool of yarn.", tamil="① மஞ்சள் நிற நூல் சுருள்."),
            option("listening-question-1-option-2", english="② Folded yellow fabric.", tamil="② மடிக்கப்பட்ட மஞ்சள் துணி."),
            option("listening-question-1-option-3", english="③ A blue spool of yarn.", tamil="③ நீல நிற நூல் சுருள்."),
            option("listening-question-1-option-4", english="④ Folded blue fabric.", tamil="④ மடிக்கப்பட்ட நீலத் துணி."),
        ]),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 네, 염색 과정이 필요해요.", "① Yes, the dyeing process is necessary.", "① ஆம், சாயமிடும் செயல்முறை தேவை."),
            option("listening-question-2-option-2", "② 네, 염색 과정이 재미있어요.", "② Yes, the dyeing process is interesting.", "② ஆம், சாயமிடும் செயல்முறை சுவாரசியமானது."),
            option("listening-question-2-option-3", "③ 아니요, 염색 과정은 쉬워요.", "③ No, the dyeing process is easy.", "③ இல்லை, சாயமிடும் செயல்முறை எளிதானது."),
            option("listening-question-2-option-4", "④ 아니요, 염색 과정은 복잡해요.", "④ No, the dyeing process is complicated.", "④ இல்லை, சாயமிடும் செயல்முறை சிக்கலானது."),
        ]),
    question("listening-question-3",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-3-option-1", "① 조금 전에 넣었어요.", "① I put it in a little while ago.", "① சிறிது நேரத்திற்கு முன் வைத்தேன்."),
            option("listening-question-3-option-2", "② 닛차난 씨가 넣었어요.", "② Nitchanan put it in.", "② நிட்சனன் வைத்தார்."),
            option("listening-question-3-option-3", "③ 보관 창고에서 넣었어요.", "③ I put it in at the storage warehouse.", "③ சேமிப்புக் கிடங்கில் வைத்தேன்."),
            option("listening-question-3-option-4", "④ 작업 지시서대로 넣었어요.", "④ I put it in according to the work instructions.", "④ வேலை வழிமுறைகளின்படி வைத்தேன்."),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 새 원사가 입고됐어요.", "① New yarn has arrived.", "① புதிய நூல் வந்துள்ளது."),
            option("listening-question-4-option-2", "② 온도가 높아서 그럴 거예요.", "② It is probably because the temperature is high.", "② வெப்பநிலை அதிகமாக இருப்பதால் அப்படியிருக்கும்."),
            option("listening-question-4-option-3", "③ 어제 창고 정리를 했어요.", "③ I organized the warehouse yesterday.", "③ நேற்று கிடங்கை ஒழுங்குபடுத்தினேன்."),
            option("listening-question-4-option-4", "④ 종류별로 분류해서 관리할게요.", "④ I will classify and manage it by type.", "④ வகைகளாகப் பிரித்து பராமரிப்பேன்."),
        ]),
    question("listening-question-5",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
        options=[
            option("listening-question-5-option-1", "① 원사 염색", "① dyeing yarn", "① நூலுக்குச் சாயமிடுதல்"),
            option("listening-question-5-option-2", "② 원사 관리", "② yarn management", "② நூல் பராமரிப்பு"),
            option("listening-question-5-option-3", "③ 원사 구입", "③ purchasing yarn", "③ நூல் வாங்குதல்"),
            option("listening-question-5-option-4", "④ 원사 포장", "④ packaging yarn", "④ நூலைப் பொதியிடுதல்"),
        ]),
]

listening_script = [
    text("1. 남: 오늘은 무슨 작업을 해요?\n여: 원사를 파란색으로 염색해야 돼요.", learnerEnglish="1. Man: What work are you doing today?\nWoman: We have to dye the yarn blue.", learnerTamil="1. ஆண்: இன்று என்ன வேலை செய்கிறீர்கள்?\nபெண்: நூலுக்கு நீல நிறத்தில் சாயமிட வேண்டும்."),
    text("2. 남: 염색 과정이 간단해요?", learnerEnglish="2. Man: Is the dyeing process simple?", learnerTamil="2. ஆண்: சாயமிடும் செயல்முறை எளிதானதா?"),
    text("3. 여: 누가 염료를 넣었어요?", learnerEnglish="3. Woman: Who added the dye?", learnerTamil="3. பெண்: சாயத்தை யார் சேர்த்தார்?"),
    text("4. 남: 종류가 다른 원사를 함께 보관하면 안 돼요.", learnerEnglish="4. Man: You must not store different types of yarn together.", learnerTamil="4. ஆண்: வெவ்வேறு வகை நூல்களை ஒன்றாகச் சேமிக்கக் கூடாது."),
    text("5. 여: 날씨가 덥거나 습하면 원사가 변색될 수 있어요.\n남: 주기적으로 보관 창고의 온도와 습도를 확인하겠습니다.\n여: 확인 후 관리 대장에도 꼭 기록해 놓으세요.", learnerEnglish="5. Woman: If the weather is hot or humid, the yarn may discolor.\nMan: I will check the temperature and humidity in the storage warehouse periodically.\nWoman: After checking, be sure to record them in the control log too.", learnerTamil="5. பெண்: வானிலை சூடாகவோ ஈரமாகவோ இருந்தால் நூலின் நிறம் மாறலாம்.\nஆண்: சேமிப்புக் கிடங்கின் வெப்பநிலையையும் ஈரப்பதத்தையும் காலமுறைப்படி சரிபார்க்கிறேன்.\nபெண்: சரிபார்த்த பிறகு அவற்றைப் பராமரிப்புப் பதிவேட்டிலும் கட்டாயம் பதிவு செய்யுங்கள்."),
]
pages.append(page(10, 125,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 125,
            source_note="Printed audio track 232; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 125 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio={"track": 232, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="[2–3] Listen and choose the answer that fits each question.", learnerTamil="[2–3] கேட்டு ஒவ்வொரு வினாவுக்கும் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided." )]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 125,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 125 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 41,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 116–125. The sidecar preserves the opener and objectives, all 43 vocabulary entries from pages 117 and 120, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the Korea textile and fashion article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 228–232 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-41.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-41-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-41.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-41-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
