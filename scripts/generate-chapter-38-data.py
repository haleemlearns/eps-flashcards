"""Regenerate Chapter 38 learner data and its verified source-book sidecar.

Run generate-chapter-38-assets.py against the supplied 38.pdf first. The PDF
itself is not copied into the repository; its reviewed WebP scans and crops are
stored under public/images/chapter-38/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-38"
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
            "src": "/images/chapter-38/" + rel,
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
        "image": f"/images/chapter-38/source-pages/page-{printed}.webp",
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


# Printed Korean headwords and their English glosses are transcribed from
# pp.87 and 90. Tamil meanings, romanization, and example sentences are
# supplementary learner support, not printed textbook content.
vocabulary_source = [
    # Page 87: Assembly Tools and Parts (14 illustrated headwords).
    ("플라이어", "peullaieo", "பிளையர்ஸ்; பிடித்துப் பிடிக்கும் கருவி.", "pliers", "Assembly Tools and Parts", 87,
     "플라이어로 작은 부품을 잡아요.", "Peullaieoro jageun bupumeul jabayo.", "பிளையர்ஸால் சிறிய பாகத்தைப் பிடிக்கிறோம்.", "Hold a small part with pliers.", "easy"),
    ("롱 노즈 플라이어", "rong nojeu peullaieo", "நீள்முனை பிளையர்ஸ்.", "long-nosed pliers", "Assembly Tools and Parts", 87,
     "롱 노즈 플라이어로 좁은 곳의 철사를 잡아요.", "Rong nojeu peullaieoro jobeun gosui cheolsareul jabayo.", "நீள்முனை பிளையர்ஸால் குறுகிய இடத்தில் உள்ள கம்பியைப் பிடிக்கிறோம்.", "Grip a wire in a narrow space with long-nosed pliers.", "medium"),
    ("펜치", "penchi", "பிளையர்ஸ்; பிடிப்புக் கருவி.", "pincers", "Assembly Tools and Parts", 87,
     "펜치로 두꺼운 철사를 잡아요.", "Penchiro dukkeoun cheolsareul jabayo.", "பென்சியால் தடிமனான கம்பியைப் பிடிக்கிறோம்.", "Grip a thick wire with pincers.", "easy"),
    ("니퍼", "nipeo", "கம்பி வெட்டும் கருவி.", "nippers", "Assembly Tools and Parts", 87,
     "니퍼는 가는 철사를 자를 때 편리해요.", "Nipeoneun ganeun cheolsareul jareul ttae pyeollihaeyo.", "மெல்லிய கம்பியை வெட்ட நிப்பர் வசதியானது.", "Nippers are useful for cutting thin wire.", "easy"),
    ("스패너", "seupaeneo", "ஸ்பேனர்.", "wrench", "Assembly Tools and Parts", 87,
     "스패너로 볼트와 너트를 조여요.", "Seupaeneoro bolteuwa neoteureul joyeoyo.", "ஸ்பேனரால் போல்ட்டையும் நட்டையும் இறுக்குகிறோம்.", "Tighten bolts and nuts with a wrench.", "easy"),
    ("몽키 스패너", "mongki seupaeneo", "அனுசரிக்கக்கூடிய ஸ்பேனர்.", "adjustable wrench", "Assembly Tools and Parts", 87,
     "몽키 스패너는 부품 크기에 맞게 조절할 수 있어요.", "Mongki seupaeneoneun bupum keugie matge jojeolhal su isseoyo.", "பாகத்தின் அளவுக்கு ஏற்ப மங்கி ஸ்பேனரைச் சரிசெய்யலாம்.", "An adjustable wrench can be adjusted to fit the part.", "medium"),
    ("토크 렌치", "tokeu renchi", "முறுக்குவிசை ஸ்பேனர்.", "torque wrench", "Assembly Tools and Parts", 87,
     "토크 렌치로 볼트를 알맞은 힘으로 조여요.", "Tokeu renchiro bolteureul almajeun himeuro joyeoyo.", "டார்க் ரெஞ்சால் போல்ட்டைச் சரியான விசையுடன் இறுக்குகிறோம்.", "Tighten a bolt with the correct force using a torque wrench.", "medium"),
    ("육각 렌치", "yukgak renchi", "அறுகோணத் திறவுகோல்.", "hex key", "Assembly Tools and Parts", 87,
     "육각 렌치로 작은 볼트를 조여요.", "Yukgak renchiro jageun bolteureul joyeoyo.", "அறுகோணத் திறவுகோலால் சிறிய போல்ட்டை இறுக்குகிறோம்.", "Tighten a small bolt with a hex key.", "medium"),
    ("파이프 렌치", "paipeu renchi", "குழாய் ஸ்பேனர்.", "pipe wrench", "Assembly Tools and Parts", 87,
     "파이프 렌치로 파이프를 단단히 고정해요.", "Paipeu renchiro paipeureul dandanh-i gojeonghaeyo.", "குழாய் ஸ்பேனரால் குழாயை உறுதியாகப் பிடிக்கிறோம்.", "Secure a pipe firmly with a pipe wrench.", "medium"),
    ("볼트", "bolteu", "போல்ட்.", "bolt", "Assembly Tools and Parts", 87,
     "볼트와 너트로 부품을 연결해요.", "Bolteuwa neoteuro bupumeul yeongyeolhaeyo.", "போல்ட்டாலும் நட்டாலும் பாகங்களை இணைக்கிறோம்.", "Connect parts with a bolt and nut.", "easy"),
    ("너트", "neoteu", "நட்.", "nut", "Assembly Tools and Parts", 87,
     "너트를 돌려 볼트를 고정해요.", "Neoteureul dollyeo bolteureul gojeonghaeyo.", "நட்டைத் திருப்பிப் போல்ட்டை நிலையாகப் பொருத்துகிறோம்.", "Turn the nut to secure the bolt.", "easy"),
    ("나사못", "nasamot", "திருகாணி.", "screw", "Assembly Tools and Parts", 87,
     "나사못을 드라이버로 고정해요.", "Nasamoseul deuraibeoro gojeonghaeyo.", "திருகாணியை ஸ்க்ரூடிரைவரால் பொருத்துகிறோம்.", "Secure the screw with a screwdriver.", "easy"),
    ("조이다", "joida", "இறுக்குதல்.", "to tighten", "Assembly Tools and Parts", 87,
     "볼트를 너무 세게 조이지 마세요.", "Bolteureul neomu sege joiji maseyo.", "போல்ட்டை அளவுக்கு அதிகமாக இறுக்க வேண்டாம்.", "Do not tighten the bolt too much.", "easy"),
    ("풀다", "pulda", "தளர்த்துதல்; கழற்றுதல்.", "to loosen", "Assembly Tools and Parts", 87,
     "수리하기 전에 너트를 풀어요.", "Surihagi jeone neoteureul pureoyo.", "பழுதுபார்ப்பதற்கு முன் நட்டைத் தளர்த்துகிறோம்.", "Loosen the nut before repairing it.", "easy"),
    # Page 87: the eleven text-only related words.
    ("상태", "sangtae", "நிலை.", "condition", "Assembly Tools and Parts Related Words", 87,
     "조립 전에 부품의 상태를 확인해요.", "Jorip jeone bupumui sangtaereul hwaginhaeyo.", "பொருத்துவதற்கு முன் பாகத்தின் நிலையைச் சரிபார்க்கிறோம்.", "Check the condition of the parts before assembly.", "easy"),
    ("확인하다", "hwaginhada", "உறுதிப்படுத்துதல்; சரிபார்த்தல்.", "to confirm", "Assembly Tools and Parts Related Words", 87,
     "도면을 보고 작업 순서를 확인해요.", "Domyeoneul bogo jageop sunseoreul hwaginhaeyo.", "வரைபடத்தைப் பார்த்து வேலை வரிசையைச் சரிபார்க்கிறோம்.", "Check the work sequence using the blueprint.", "easy"),
    ("조립하다", "joriphada", "பொருத்துதல்; ஒன்றிணைத்தல்.", "to assemble", "Assembly Tools and Parts Related Words", 87,
     "설명서를 보면서 기계를 조립해요.", "Seolmyeongseoreul bomyeonseo gigyereul joriphaeyo.", "வழிமுறைகளைப் பார்த்தபடி இயந்திரத்தைப் பொருத்துகிறோம்.", "Assemble the machine while following the instructions.", "easy"),
    ("단단하다", "dandanhada", "உறுதியானதாக இருத்தல்.", "to be solid", "Assembly Tools and Parts Related Words", 87,
     "볼트가 단단하게 조여졌어요.", "Bolteuga dandanhage joyeojyeosseoyo.", "போல்ட் உறுதியாக இறுக்கப்பட்டுள்ளது.", "The bolt has been tightened firmly.", "medium"),
    ("파손되다", "pasondoeda", "சேதமடைதல்; உடைதல்.", "to be damaged", "Assembly Tools and Parts Related Words", 87,
     "볼트가 파손되지 않도록 토크 값을 확인하세요.", "Bolteuga pasondoeeji antorok tokeu gapseul hwaginhaseyo.", "போல்ட் சேதமடையாமல் இருக்க முறுக்குவிசை அளவைச் சரிபாருங்கள்.", "Check the torque value so the bolt is not damaged.", "medium"),
    ("느슨하다", "neuseunhada", "தளர்வானதாக இருத்தல்.", "to be loose", "Assembly Tools and Parts Related Words", 87,
     "너트가 느슨해졌어요.", "Neoteuga neuseonhaejyeosseoyo.", "நட் தளர்ந்துவிட்டது.", "The nut has become loose.", "easy"),
    ("고정하다", "gojeonghada", "நிலையாகப் பொருத்துதல்.", "to make something fixed", "Assembly Tools and Parts Related Words", 87,
     "부품을 작업대에 단단히 고정해요.", "Bupumeul jageopdae-e dandanh-i gojeonghaeyo.", "பாகத்தை வேலை மேசையில் உறுதியாகப் பொருத்துகிறோம்.", "Secure the part firmly to the workbench.", "medium"),
    ("조절하다", "jojeolhada", "சரிசெய்தல்; கட்டுப்படுத்துதல்.", "to control", "Assembly Tools and Parts Related Words", 87,
     "공구의 크기를 부품에 맞게 조절해요.", "Gongguui keugireul bupume matge jojeolhaeyo.", "கருவியின் அளவைப் பாகத்துக்கு ஏற்றபடி சரிசெய்கிறோம்.", "Adjust the tool to fit the part.", "medium"),
    ("철사", "cheolsa", "கம்பி.", "wire", "Assembly Tools and Parts Related Words", 87,
     "철사를 작업대 위에 놓아요.", "Cheolsareul jageopdae wie noayo.", "கம்பியை வேலை மேசையின் மீது வைக்கிறோம்.", "Place the wire on the workbench.", "easy"),
    ("힘", "him", "விசை; வலிமை.", "strength", "Assembly Tools and Parts Related Words", 87,
     "부품을 조립할 때 알맞은 힘을 사용해요.", "Bupumeul joriphal ttae almajeun himeul sayonghaeyo.", "பாகங்களைப் பொருத்தும்போது சரியான விசையைப் பயன்படுத்துகிறோம்.", "Use the right amount of force when assembling parts.", "easy"),
    ("분해하다", "bunhaehada", "பிரித்தல்; கழற்றுதல்.", "to disassemble", "Assembly Tools and Parts Related Words", 87,
     "기계를 분해하고 부품을 살펴봐요.", "Gigyereul bunhaehago bupumeul salpyeobwayo.", "இயந்திரத்தைப் பிரித்து பாகங்களைப் பார்வையிடுகிறோம்.", "Disassemble the machine and inspect its parts.", "medium"),
    # Page 90: eleven illustrated Assembly and Disassembly Process terms.
    ("일자 드라이버", "ilja deuraibeo", "தட்டைத்தலை ஸ்க்ரூடிரைவர்.", "flat-head screwdriver", "Assembly and Disassembly Process", 90,
     "일자 드라이버로 일자 나사를 풀어요.", "Ilja deuraibeoro ilja nasareul pureoyo.", "தட்டைத்தலை ஸ்க்ரூடிரைவரால் தட்டையான திருகைத் தளர்த்துகிறோம்.", "Loosen a flat-head screw with a flat-head screwdriver.", "easy"),
    ("십자드라이버", "sipja deuraibeo", "குறுக்குத் தலை ஸ்க்ரூடிரைவர்.", "phillips screwdriver", "Assembly and Disassembly Process", 90,
     "십자드라이버로 십자 나사를 조여요.", "Sipja deuraibeoro sipja nasareul joyeoyo.", "குறுக்குத் தலை ஸ்க்ரூடிரைவரால் குறுக்குத் திருகை இறுக்குகிறோம்.", "Tighten a Phillips screw with a Phillips screwdriver.", "easy"),
    ("베어링", "beeoring", "தாங்கி.", "bearings", "Assembly and Disassembly Process", 90,
     "베어링을 교체하면 축이 부드럽게 돌아가요.", "Beeoringeul gyochehamyeon chugi budeureopge doragayo.", "தாங்கியை மாற்றினால் அச்சு மென்மையாகச் சுழலும்.", "When the bearing is replaced, the shaft turns smoothly.", "medium"),
    ("기어", "gieo", "பற்சக்கரம்; கியர்.", "gear", "Assembly and Disassembly Process", 90,
     "두 기어가 서로 맞물려 돌아가요.", "Du gieoga seoro manneullyeo doragayo.", "இரு கியர்களும் ஒன்றோடொன்று இணைந்து சுழல்கின்றன.", "The two gears mesh and turn together.", "medium"),
    ("코일 스프링", "koil seupeuring", "சுருள் வில்.", "coil spring", "Assembly and Disassembly Process", 90,
     "코일 스프링이 부품을 받쳐 줘요.", "Koil seupeuringi bupumeul batchyeo jwoyo.", "சுருள் வில் பாகத்தைத் தாங்குகிறது.", "The coil spring supports the part.", "medium"),
    ("풀러", "pulleo", "பிரித்தெடுக்கும் கருவி.", "puller", "Assembly and Disassembly Process", 90,
     "풀러를 사용해서 기어를 분리해요.", "Pulleoreul sayonghaeseo gieoreul bunrihaeyo.", "புல்லரைப் பயன்படுத்தி கியரைப் பிரிக்கிறோம்.", "Use a puller to remove a gear.", "medium"),
    ("수준기", "sujungi", "நிலையளவி; நீர்மட்டக் கருவி.", "level instrument", "Assembly and Disassembly Process", 90,
     "수준기로 기계의 수평을 확인해요.", "Sujungiro gigyeui supyeongeul hwaginhaeyo.", "நிலையளவியால் இயந்திரத்தின் சமநிலையைச் சரிபார்க்கிறோம்.", "Check that the machine is level with a level instrument.", "medium"),
    ("육각형", "yukgakhyeong", "அறுகோணம்.", "hexagon", "Assembly and Disassembly Process", 90,
     "볼트 머리의 모양이 육각형이에요.", "Bolteu meoriui moyangi yukgakhyeongieyo.", "போல்ட்டின் தலை அறுகோண வடிவில் உள்ளது.", "The bolt head is hexagonal.", "easy"),
    ("사각형", "sagakhyeong", "நாற்கரம்.", "quadrilateral", "Assembly and Disassembly Process", 90,
     "이 부품의 단면은 사각형이에요.", "I bupumui danmyeoneun sagakhyeongieyo.", "இந்தப் பாகத்தின் குறுக்குவெட்டு நாற்கரமாக உள்ளது.", "The cross-section of this part is quadrilateral.", "medium"),
    ("원형", "wonhyeong", "வட்ட வடிவம்.", "circle", "Assembly and Disassembly Process", 90,
     "축의 단면이 원형이에요.", "Chugui danmyeoni wonhyeongieyo.", "அச்சின் குறுக்குவெட்டு வட்ட வடிவில் உள்ளது.", "The cross-section of the shaft is circular.", "easy"),
    ("마모되다", "mamodoeda", "தேய்தல்; தேய்ந்து போதல்.", "to be worn down", "Assembly and Disassembly Process", 90,
     "오래 사용한 드라이버가 마모됐어요.", "Orae sayonghan deuraibeoga mamodwaesseoyo.", "நீண்டகாலம் பயன்படுத்திய ஸ்க்ரூடிரைவர் தேய்ந்துவிட்டது.", "The screwdriver has worn down after long use.", "medium"),
    # Page 90: ten text-only related words.
    ("교체하다", "gyochehada", "மாற்றுதல்; பதிலிடுதல்.", "to substitute", "Assembly and Disassembly Process Related Words", 90,
     "마모된 공구를 새것으로 교체해요.", "Mamodoen gonggureul saegeoseuro gyochehaeyo.", "தேய்ந்த கருவியைப் புதியதுடன் மாற்றுகிறோம்.", "Replace the worn tool with a new one.", "medium"),
    ("생기다", "saenggida", "ஏற்படுதல்; உருவாகுதல்.", "to be formed", "Assembly and Disassembly Process Related Words", 90,
     "기계에 문제가 생겼어요.", "Gigyee munjega saenggyeosseoyo.", "இயந்திரத்தில் பிரச்சினை ஏற்பட்டது.", "A problem has occurred with the machine.", "easy"),
    ("없어지다", "eopseojida", "மறைதல்; இல்லாமல் போதல்.", "to disappear", "Assembly and Disassembly Process Related Words", 90,
     "수리한 후에 소음이 없어졌어요.", "Surihan hue soeumi eopseojyeosseoyo.", "பழுதுபார்த்த பிறகு சத்தம் மறைந்துவிட்டது.", "The noise disappeared after the repair.", "medium"),
    ("경사", "gyeongsa", "சாய்வு; சரிவு.", "slope", "Assembly and Disassembly Process Related Words", 90,
     "경사가 있는 곳에는 기계를 설치하지 마세요.", "Gyeongsaga inneun goseneun gigyereul seolchihaji maseyo.", "சாய்வான இடத்தில் இயந்திரத்தை நிறுவ வேண்டாம்.", "Do not install the machine on a slope.", "medium"),
    ("해결", "haegyeol", "தீர்வு.", "solution", "Assembly and Disassembly Process Related Words", 90,
     "문제의 해결 방법을 함께 찾아요.", "Munjaui haegyeol bangbeobeul hamkke chajayo.", "பிரச்சினைக்கான தீர்வை ஒன்றாகத் தேடுகிறோம்.", "Let’s find a solution to the problem together.", "easy"),
    ("자석", "jaseok", "காந்தம்.", "magnet", "Assembly and Disassembly Process Related Words", 90,
     "자석으로 작은 나사를 집어요.", "Jaseogeuro jageun nasareul jib-eoyo.", "காந்தத்தால் சிறிய திருகைப் பிடிக்கிறோம்.", "Pick up a small screw with a magnet.", "easy"),
    ("가져오다", "gajyeooda", "கொண்டு வருதல்.", "to bring", "Assembly and Disassembly Process Related Words", 90,
     "창고에서 필요한 부품을 가져와요.", "Changgoeseo piryohan bupumeul gajyeowayo.", "கிடங்கிலிருந்து தேவையான பாகங்களைக் கொண்டு வருகிறோம்.", "Bring the necessary parts from the warehouse.", "easy"),
    ("평평하다", "pyeongpyeonghada", "சமமானதாக இருத்தல்.", "to be flat", "Assembly and Disassembly Process Related Words", 90,
     "작업대가 평평한지 확인해요.", "Jageopdaega pyeongpyeonghanji hwaginhaeyo.", "வேலை மேசை சமமாக உள்ளதா எனச் சரிபார்க்கிறோம்.", "Check whether the workbench is flat.", "medium"),
    ("축", "chuk", "அச்சு; தண்டு.", "shaft", "Assembly and Disassembly Process Related Words", 90,
     "축이 부드럽게 돌아가요.", "Chugi budeureopge doragayo.", "அச்சு மென்மையாகச் சுழல்கிறது.", "The shaft turns smoothly.", "medium"),
    ("돌아가다", "doragada", "சுழலுதல்; இயங்குதல்.", "to rotate", "Assembly and Disassembly Process Related Words", 90,
     "기어가 천천히 돌아가요.", "Gieoga cheoncheonhi doragayo.", "கியர் மெதுவாகச் சுழல்கிறது.", "The gear rotates slowly.", "easy"),
]

category_tags = {
    "Assembly Tools and Parts": "assembly-tools-and-parts",
    "Assembly Tools and Parts Related Words": "assembly-tools-related",
    "Assembly and Disassembly Process": "assembly-disassembly-process",
    "Assembly and Disassembly Process Related Words": "assembly-disassembly-related",
}
vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    item_id = f"ch38-v{index:03d}"
    image_path = ASSETS / "vocabulary" / "items" / f"{item_id}.webp"
    if not image_path.is_file():
        raise FileNotFoundError(f"Missing source vocabulary crop: {image_path}")
    vocabulary.append({
        "id": item_id,
        "chapter": 38,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-38/vocabulary/items/{item_id}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-38", category_tags[category]],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 38,
    "slug": "chapter-38",
    "title": "기계 조립",
    "englishTitle": "Machine Assembly",
    "description": "Talk about assembly tools and parts, ask and answer questions about how tools are used, and describe actions in progress with -(으)면서 and -는 중이다.",
    "heroImage": "/images/chapter-38/hero-machine-assembly.webp",
    "categoryDescriptions": {
        "Assembly Tools and Parts": "Fourteen illustrated tools, fasteners, and operations printed on page 87.",
        "Assembly Tools and Parts Related Words": "Eleven related terms printed in the page 87 blue word strip.",
        "Assembly and Disassembly Process": "Eleven illustrated terms printed on page 90.",
        "Assembly and Disassembly Process Related Words": "Ten related terms printed in the page 90 blue word strip.",
    },
    "practicePattern": {
        "korean": "도면을 보면서 필요한 부품하고 공구도 챙겨 놓고 작업 순서도 확인했어요.",
        "romanization": "Domyeoneul bomyeonseo piryohan bupumhago gonggudo chaenggyeonoko jageop sunseodo hwaginhaesseoyo.",
        "tamilMeaning": "வரைபடத்தைப் பார்த்தபடி தேவையான பாகங்களையும் கருவிகளையும் எடுத்துவைத்து வேலை வரிசையையும் சரிபார்த்தேன்.",
        "englishMeaning": "I checked the blueprint, gathered the necessary parts and tools, and reviewed the work sequence.",
        "note": "A printed opening-page dialogue line. Romanization, Tamil, and English are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "simultaneous-actions-eumyeonseo",
            "koreanPattern": "-(으)면서",
            "tamilTitle": "ஒரே நேரத்தில் நடைபெறும் செயல்களைக் குறிக்கும் -(으)면서",
            "beginnerSummaryTamil": "ஒரு வினைச்சொல்லுடன் -(으)면서 சேர்த்து, இரண்டு செயல்கள் ஒரே நேரத்தில் நடப்பதையோ அல்லது இரு நிலைகளும் தொடர்ந்து இருப்பதையோ சொல்லலாம்.",
            "rules": [
                {
                    "titleTamil": "மெய்யெழுத்தில் முடியும் வேர்கள்",
                    "formula": "받침 O → -으면서 · 앉다 → 앉으면서",
                    "explanationTamil": "வேர்ச்சொல் மெய்யெழுத்தில் முடிந்தால் -으면서 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "உயிரெழுத்து அல்லது ㄹ-இல் முடியும் வேர்கள்",
                    "formula": "받침 X, ㄹ → -면서 · 일하다 → 일하면서 · 만들다 → 만들면서",
                    "explanationTamil": "வேர்ச்சொல் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -면서 சேர்க்கப்படுகிறது.",
                },
            ],
            "examples": [
                {
                    "korean": "마두 씨는 항상 웃으면서 이야기를 해요.",
                    "romanization": "Madu ssineun hangsang useumyeonseo iyagireul haeyo.",
                    "tamilMeaning": "மா டு எப்போதும் சிரித்தபடி பேசுகிறார்.",
                    "source": "textbook",
                    "sourcePage": 88,
                },
                {
                    "korean": "위험하니까 작업하면서 이야기하지 마세요.",
                    "romanization": "Wiheomhanikka jageophamyeonseo iyagihaji maseyo.",
                    "tamilMeaning": "ஆபத்தானதால் வேலை செய்யும்போது பேச வேண்டாம்.",
                    "source": "textbook",
                    "sourcePage": 88,
                },
                {
                    "korean": "공구함을 정리하면서 공구 상태를 꼭 확인하세요.",
                    "romanization": "Gongguhameul jeongrihamyeonseo gonggu sangtaereul kkok hwaginhaseyo.",
                    "tamilMeaning": "கருவிப் பெட்டியை ஒழுங்குபடுத்தும்போது கருவிகளின் நிலையை நிச்சயமாகச் சரிபாருங்கள்.",
                    "source": "textbook",
                    "sourcePage": 88,
                },
            ],
            "tipTamil": "-(으)면서 பொதுவாக ஒரே நபர் செய்யும் இரண்டு செயல்களை இணைக்கிறது; சூழலைப் பொறுத்து ஒரே நேரத் தொடர்பை உணர்த்துகிறது.",
            "sourcePages": [88],
        },
        {
            "id": "action-in-progress-neun-jung-ida",
            "koreanPattern": "-는 중이다",
            "tamilTitle": "நடந்து கொண்டிருக்கும் செயலைக் குறிக்கும் -는 중이다",
            "beginnerSummaryTamil": "ஒரு செயல் தற்போது நடைபெற்று கொண்டிருக்கிறது என்பதைச் சொல்ல வினைச்சொல்லுடன் -는 중이다 சேர்க்கப்படுகிறது. பெயர்ச்சொல்லுக்குப் பின் 중이다 என்று பயன்படுத்தலாம்.",
            "rules": [
                {
                    "titleTamil": "வினைச்சொல்லுடன் -는 중이다",
                    "formula": "동사 어간 + -는 중이다 · 싣다 → 싣는 중이다",
                    "explanationTamil": "செயல் இப்போது நடைபெறுகிறது என்பதை வினைச்சொல்லுடன் -는 중이다 சேர்த்துச் சொல்லுங்கள்.",
                },
                {
                    "titleTamil": "பெயர்ச்சொல்லுடன் 중이다",
                    "formula": "명사 + 중이다 · 작동 + 중이다 → 작동 중이다",
                    "explanationTamil": "பெயர்ச்சொல்லுக்குப் பின் 중이다 சேர்த்து அந்தச் செயல் அல்லது நிலை தற்போது நடைபெறுகிறது எனக் கூறலாம்.",
                },
            ],
            "examples": [
                {
                    "korean": "지금 트럭에 제품을 싣는 중입니다.",
                    "romanization": "Jigeum teureoge jepumeul sinneun jungimnida.",
                    "tamilMeaning": "இப்போது லாரியில் பொருட்களை ஏற்றிக்கொண்டிருக்கிறோம்.",
                    "source": "textbook",
                    "sourcePage": 91,
                },
                {
                    "korean": "반장님은 지금 사장님과 이야기를 나누는 중이에요.",
                    "romanization": "Banjangnimeun jigeum sajangnim-gwa iyagireul nanuneun jungieyo.",
                    "tamilMeaning": "மேற்பார்வையாளர் இப்போது நிறுவனத் தலைவருடன் பேசிக்கொண்டிருக்கிறார்.",
                    "source": "textbook",
                    "sourcePage": 91,
                },
                {
                    "korean": "도면을 보면서 작업 순서를 확인하는 중이니까 잠시만 기다려 주세요.",
                    "romanization": "Domyeoneul bomyeonseo jageop sunseoreul hwaginhaneun junginikka jamsiman gidaryeo juseyo.",
                    "tamilMeaning": "வரைபடத்தைப் பார்த்தபடி வேலை வரிசையைச் சரிபார்த்துக்கொண்டிருக்கிறேன்; சிறிது நேரம் காத்திருக்கவும்.",
                    "source": "textbook",
                    "sourcePage": 91,
                },
                {
                    "korean": "기계가 작동 중일 때는 전원을 끄지 마세요.",
                    "romanization": "Gigega jakdong jungil ttaeneun jeonwoneul kkeuji maseyo.",
                    "tamilMeaning": "இயந்திரம் இயங்கிக்கொண்டிருக்கும்போது மின்சாரத்தை அணைக்க வேண்டாம்.",
                    "source": "textbook",
                    "sourcePage": 91,
                },
            ],
            "tipTamil": "-는 중이다 செயல் நடைபெறும் நேரத்தை வலியுறுத்துகிறது; பெயர்ச்சொற்களுடன் ‘பெயர்ச்சொல் + 중이다’ அமைப்பைப் பயன்படுத்தலாம்.",
            "sourcePages": [91],
        },
    ],
    "source": {
        "file": "38.pdf (user-provided source)",
        "pages": "Printed pages 86–95",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 86–95. The opener and objectives, both vocabulary spreads and related-word strips, all printed vocabulary exercises, both grammar lessons and their unanswered exercises, both conversations and speaking prompts, the pronunciation rule and five examples, useful expression, Korea's Automobile Industry article, unmarked self-assessment, five reading questions, five listening questions, and all five printed listening-script items are represented in the source-book sidecar.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(86, 96)),
        "limitations": [
            "Tracks 213, 214, 215, 216, and 217 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. All workbook blanks, matching tasks, reading and listening questions, and the three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
            "Tamil meanings and translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Assembly Tools and Parts",
        "Assembly Tools and Parts Related Words",
        "Assembly and Disassembly Process",
        "Assembly and Disassembly Process Related Words",
    ],
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 86,
    text("기계 조립", "Machine Assembly", learnerTamil="இயந்திரப் பொருத்துதல்"),
    [
        block("chapter-opening", "chapter-intro", text("기계 조립", "Machine Assembly", learnerTamil="இயந்திரப் பொருத்துதல்"), 1, 86,
            illustration=illustration("hero-machine-assembly.webp", "Printed page 86 chapter opener showing a worker assembling a machine and the unit speech bubbles."),
            paragraphs=[
                text("문법: -(으)면서 · -는 중이다", learnerEnglish="Grammar: -(으)면서 · -는 중이다", learnerTamil="இலக்கணம்: -(으)면서 · -는 중이다"),
                text("어휘: 조립 공구와 부품 · 조립 및 분해 작업", learnerEnglish="Vocabulary: Assembly Tools and Parts · Assembly and Disassembly Process", learnerTamil="சொற்கள்: பொருத்தும் கருவிகளும் பாகங்களும் · பொருத்துதல் மற்றும் பிரித்தல்"),
                text("문화와 정보: 한국의 자동차 산업", learnerEnglish="Culture & Information: Korea's Automobile Industry", learnerTamil="கலாச்சாரத் தகவல்: கொரியாவின் வாகனத் தொழில்"),
            ],
            examples=[
                text("조립할 때 쓸 부품하고 공구는 준비됐어요?", learnerEnglish="Are the parts and tools for assembly ready?", learnerTamil="பொருத்துவதற்கான பாகங்களும் கருவிகளும் தயாராக உள்ளனவா?"),
                text("네, 도면을 보면서 필요한 부품하고 공구도 챙겨 놓고 작업 순서도 확인했어요.", learnerEnglish="Yes. I checked the blueprint, gathered the required parts and tools, and reviewed the work sequence.", learnerTamil="ஆம். வரைபடத்தைப் பார்த்து தேவையான பாகங்களையும் கருவிகளையும் எடுத்துவைத்து வேலை வரிசையையும் சரிபார்த்தேன்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 86,
            paragraphs=[
                text("조립 공구와 부품에 대해 말할 수 있다.", "Can talk about assembly tools and parts.", learnerTamil="பொருத்தும் கருவிகளும் பாகங்களும் பற்றி பேச முடியும்."),
                text("공구 사용법에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about how to use tools.", learnerTamil="கருவிகளை எப்படிப் பயன்படுத்துவது என்று கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 87,
    text("어휘 1 · 조립 공구와 부품", "Vocabulary 1 · Assembly Tools and Parts", learnerTamil="சொற்கள் 1 · பொருத்தும் கருவிகளும் பாகங்களும்"),
    [
        block("assembly-tools-vocabulary", "vocabulary", text("조립 공구와 부품", "Assembly Tools and Parts", learnerTamil="பொருத்தும் கருவிகளும் பாகங்களும்"), 2, 87,
            illustration=illustration("vocabulary/assembly-tools-and-parts.webp", "Printed page 87 Assembly Tools and Parts spread with fourteen illustrated headwords."),
            vocabularyIds=[f"ch38-v{index:03d}" for index in range(1, 15)]),
        block("assembly-tools-related-words", "related-words", text("조립 공구와 부품 관련 어휘", "Related Words", learnerTamil="பொருத்தும் கருவிகள் மற்றும் பாகங்கள் தொடர்பான சொற்கள்"), 2, 87,
            source_note="The eleven Korean words and printed English glosses appear in the blue related-word strip; they have no separate pictograms.",
            illustration=illustration("vocabulary/assembly-tools-related-words.webp", "Printed page 87 blue related-word strip with eleven terms."),
            vocabularyIds=[f"ch38-v{index:03d}" for index in range(15, 26)]),
        block("assembly-tools-picture-conversations", "activity", text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 2, 87,
            illustration=illustration("practice/assembly-tools-picture-conversations.webp", "Printed page 87 four picture-based assembly-tool conversation prompts; all response blanks are empty."),
            activities=[activity("assembly-tools-picture-dialogues", "open-response",
                text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("assembly-tools-dialogue-1", text("(1) 가: 이 철사는 뭘로 잘라요?\n나: ____________________(으)로 자르면 돼요.", learnerEnglish="(1) A: What should I use to cut this wire? B: You can cut it with ____________________.", learnerTamil="(1) அ: இந்தக் கம்பியை எதனால் வெட்டுவது? ஆ: ____________________ கொண்டு வெட்டலாம்.")),
                    question("assembly-tools-dialogue-2", text("(2) 가: 스패너로 조립할까요?\n나: 아니요, ____________________(으)로 조이는 게 더 좋아요.", learnerEnglish="(2) A: Shall we assemble it with a wrench? B: No, it is better to tighten it with ____________________.", learnerTamil="(2) அ: ஸ்பேனரால் பொருத்தலாமா? ஆ: இல்லை, ____________________ கொண்டு இறுக்குவது நல்லது.")),
                    question("assembly-tools-dialogue-3", text("(3) 가: 이 ____________________은/는 다른 것과 모양이 다르네요.\n나: 맞아요. 부품 사이즈에 맞게 조절할 수 있어서 좋아요.", learnerEnglish="(3) A: This ____________________ has a different shape from the others. B: That's right. It is useful because it can be adjusted to fit the part size.", learnerTamil="(3) அ: இந்த ____________________ மற்றவற்றிலிருந்து வேறுபட்ட வடிவத்தில் உள்ளது. ஆ: ஆம், பாகத்தின் அளவுக்கு ஏற்றபடி சரிசெய்யலாம்.")),
                    question("assembly-tools-dialogue-4", text("(4) 가: 반장님, 파이프를 조일 때는 무슨 공구를 사용해요?\n나: ____________________을/를 사용하면 돼요.", learnerEnglish="(4) A: Foreman, what tool should I use to tighten a pipe? B: You can use ____________________.", learnerTamil="(4) அ: மேற்பார்வையாளரே, குழாயை இறுக்க எந்தக் கருவியைப் பயன்படுத்த வேண்டும்? ஆ: ____________________ பயன்படுத்தலாம்.")),
                ],
                note="All four picture-based conversation blanks remain unanswered.")]),
    ]))

pages.append(page(3, 88,
    text("문법 1 · -(으)면서", "Grammar 1 · -(으)면서", learnerTamil="இலக்கணம் 1 · -(으)면서"),
    [
        block("while-connecting-grammar", "grammar", text("-(으)면서", "Grammar 1 · -(으)면서", learnerTamil="ஒரே நேரத்தில் நடைபெறும் செயல்களைக் குறிக்கும் -(으)면서"), 3, 88,
            illustration=illustration("grammar/while-connecting-pattern.webp", "Printed page 88 -(으)면서 explanation, conjugation table, and three completed examples."),
            paragraphs=[
                text("‘-(으)면서’는 동사, 형용사에 붙어 앞 절의 행위가 뒤 절의 행위와 동시에 일어남을 나타내거나 앞 절과 뒤 절에서 말하는 상태가 동시에 유지되고 있음을 나타낸다.", "‘-(으)면서’ is attached to verbs or adjectives to indicate that the actions in the first and second clauses happen simultaneously, or that the states in both clauses are maintained at the same time.", learnerTamil="‘-(으)면서’ வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, இரண்டு செயல்கள் ஒரே நேரத்தில் நடப்பதையோ இரு நிலைகளும் ஒரே நேரத்தில் தொடர்வதையோ குறிக்கிறது."),
                text("받침 O → -으면서 · 앉다 → 앉으면서", learnerEnglish="With a final consonant: -으면서 · 앉다 → 앉으면서", learnerTamil="மெய்யெழுத்தில் முடிந்தால் -으면서 சேர்க்கப்படுகிறது."),
                text("받침 X, 받침 ‘ㄹ’ → -면서 · 일하다 → 일하면서 · 만들다 → 만들면서", learnerEnglish="With no final consonant or final ㄹ: -면서 · 일하다 → 일하면서 · 만들다 → 만들면서", learnerTamil="உயிரெழுத்து அல்லது ㄹ-இல் முடிந்தால் -면서 சேர்க்கப்படுகிறது."),
            ],
            examples=[
                text("마두 씨는 항상 웃으면서 이야기를 해요.", learnerEnglish="Ma Du always talks while smiling.", learnerTamil="மா டு எப்போதும் சிரித்தபடி பேசுகிறார்."),
                text("위험하니까 작업하면서 이야기하지 마세요.", learnerEnglish="It is dangerous, so do not talk while working.", learnerTamil="ஆபத்தானதால் வேலை செய்யும்போது பேச வேண்டாம்."),
                text("공구함을 정리하면서 공구 상태를 꼭 확인하세요.", learnerEnglish="Be sure to check the condition of the tools while organizing the toolbox.", learnerTamil="கருவிப் பெட்டியை ஒழுங்குபடுத்தும்போது கருவிகளின் நிலையை நிச்சயமாகச் சரிபாருங்கள்."),
            ]),
        block("while-connecting-word-bank-practice", "activity", text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 88,
            illustration=illustration("grammar/while-connecting-word-bank-practice.webp", "Printed page 88 -(으)면서 word bank and four unanswered sentence blanks."),
            activities=[activity("while-connecting-word-bank-sentences", "open-response",
                text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("돕다", learnerEnglish="to help", learnerTamil="உதவுதல்"),
                    text("당기다", learnerEnglish="to pull", learnerTamil="இழுத்தல்"),
                    text("조이다", learnerEnglish="to tighten", learnerTamil="இறுக்குதல்"),
                    text("확인하다", learnerEnglish="to confirm", learnerTamil="சரிபார்த்தல்"),
                ],
                questions=[
                    question("while-connecting-sentence-1", text("(1) 스패너를 앞쪽으로 ____________________ 돌려야 조립이 잘돼요.", learnerEnglish="(1) Turn the wrench forward while ____________________ to assemble it properly.", learnerTamil="(1) ஸ்பேனரை முன்புறமாக ____________________ திருப்பினால்தான் நன்றாகப் பொருத்த முடியும்.")),
                    question("while-connecting-sentence-2", text("(2) 직장에서는 서로 ____________________ 사이좋게 일해야 돼요.", learnerEnglish="(2) At work, we should work together harmoniously while ____________________ one another.", learnerTamil="(2) பணியிடத்தில் ஒருவருக்கொருவர் ____________________ நல்லிணக்கமாக வேலை செய்ய வேண்டும்.")),
                    question("while-connecting-sentence-3", text("(3) 재작업하지 않게 작업 도면을 ____________________ 부품을 조립하세요.", learnerEnglish="(3) To avoid rework, assemble the parts while ____________________ the work blueprint.", learnerTamil="(3) மீண்டும் வேலை செய்ய வேண்டாம் என்பதற்காக வேலை வரைபடத்தை ____________________ பாகங்களைப் பொருத்துங்கள்.")),
                    question("while-connecting-sentence-4", text("(4) 멍키 스패너로 ____________________ 부품의 고정 상태를 확인했어요.", learnerEnglish="(4) I checked that the part was secure while ____________________ it with an adjustable wrench.", learnerTamil="(4) மங்கி ஸ்பேனரால் ____________________ பாகம் நிலையாக உள்ளதா என்று சரிபார்த்தேன்.")),
                ],
                note="All four sentence blanks remain unanswered; the printed word bank is preserved.")]),
        block("while-connecting-matching-practice", "activity", text("[보기]와 같이 알맞은 것을 연결하고 문장을 쓰세요.", "Connect the related items and write sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல தொடர்புடையவற்றை இணைத்து வாக்கியங்களை எழுதுங்கள்."), 3, 88,
            illustration=illustration("grammar/while-connecting-matching-practice.webp", "Printed page 88 matching-and-sentence exercise; the source example is connected and the three remaining items are unanswered."),
            examples=[text("[보기] 안전 규칙을 지키다 → 작업하다\n안전 규칙을 지키면서 작업하세요.", learnerEnglish="[Example] Follow safety rules → work\nWork while following the safety rules.", learnerTamil="[எடுத்துக்காட்டு] பாதுகாப்பு விதிகளைப் பின்பற்றுதல் → வேலை செய்தல்\nபாதுகாப்பு விதிகளைப் பின்பற்றியபடி வேலை செய்யுங்கள்.")],
            activities=[activity("while-connecting-matching-sentences", "matching",
                text("[보기]와 같이 알맞은 것을 연결하고 문장을 쓰세요.", "Connect the related items and write sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல தொடர்புடையவற்றை இணைத்து வாக்கியங்களை எழுதுங்கள்."),
                prompt_items=[
                    text("(1) 창고를 정리하다", learnerEnglish="(1) organize the warehouse", learnerTamil="(1) கிடங்கை ஒழுங்குபடுத்துதல்"),
                    text("(2) 힘 조절을 하다", learnerEnglish="(2) control the force", learnerTamil="(2) விசையைக் கட்டுப்படுத்துதல்"),
                    text("(3) 작업 도면을 보다", learnerEnglish="(3) look at the work blueprint", learnerTamil="(3) வேலை வரைபடத்தைப் பார்ப்பது"),
                    text("작업하다", learnerEnglish="to work", learnerTamil="வேலை செய்தல்"),
                    text("너트를 조이다", learnerEnglish="tighten the nut", learnerTamil="நட்டை இறுக்குதல்"),
                    text("작업 순서를 확인하다", learnerEnglish="check the work sequence", learnerTamil="வேலை வரிசையைச் சரிபார்த்தல்"),
                    text("재고를 파악하다", learnerEnglish="check the inventory", learnerTamil="சரக்கு இருப்பை அறிதல்"),
                ],
                questions=[
                    question("while-connecting-matching-sentence-1", text("(1) ________________________________________________________________.", learnerEnglish="(1) ________________________________________________________________.", learnerTamil="(1) ________________________________________________________________.")),
                    question("while-connecting-matching-sentence-2", text("(2) ________________________________________________________________.", learnerEnglish="(2) ________________________________________________________________.", learnerTamil="(2) ________________________________________________________________.")),
                    question("while-connecting-matching-sentence-3", text("(3) ________________________________________________________________.", learnerEnglish="(3) ________________________________________________________________.", learnerTamil="(3) ________________________________________________________________.")),
                ],
                note="The printed example is complete; the remaining three matches and sentences are unanswered.")]),
    ]))

pages.append(page(4, 89,
    text("대화 1 · 조립 공구", "Conversation 1 · Assembly Tools", learnerTamil="உரையாடல் 1 · பொருத்தும் கருவிகள்"),
    [
        block("assembly-tools-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 89,
            illustration=illustration("conversation/assembly-tools-dialogue.webp", "Printed page 89 conversation about the torque wrench, bolt torque, and preparing assembly tools."),
            audio={"track": 213, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            dialogue=[
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("조립할 때 쓸 부품하고 공구는 준비됐어요?", "Are the parts and tools ready for assembly?", learnerTamil="பொருத்துவதற்கான பாகங்களும் கருவிகளும் தயாராக உள்ளனவா?")]},
                {"speaker": "마 두", "speakerEnglish": "Ma Du", "lines": [
                    text("네, 볼트하고 너트, 토크 렌치를 준비해 놓았습니다.", "Yes, I’ve prepared the bolts, nuts, and torque wrench,", learnerTamil="ஆம், போல்ட்கள், நட்கள், முறுக்குவிசை ஸ்பேனர் ஆகியவற்றைத் தயாராக வைத்துள்ளேன்."),
                    text("그리고 이게 오늘 조립할 기계의 도면입니다.", "and here is the blueprint for today’s machine assembly.", learnerTamil="இது இன்று பொருத்த வேண்டிய இயந்திரத்தின் வரைபடம்."),
                    text("그런데 반장님, 여기 있는 토크 값이 뭐예요?", "By the way, what does the torque value here mean?", learnerTamil="ஆனால் மேற்பார்வையாளரே, இங்கே உள்ள முறுக்குவிசை அளவு என்ன?"),
                ]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("볼트를 돌릴 때 들어가는 힘을 말해요. 여기 있는 토크 값대로 조여야 볼트가 파손되지 않아요.", "It refers to the amount of force needed to tighten the bolt. You must tighten it according to the torque value to not damage the bolt.", learnerTamil="போல்ட்டை இறுக்கத் தேவையான விசையைக் குறிக்கிறது. போல்ட் சேதமடையாமல் இருக்க இங்குள்ள முறுக்குவிசை அளவின்படி இறுக்க வேண்டும்.")]},
                {"speaker": "마 두", "speakerEnglish": "Ma Du", "lines": [text("아, 그래서 토크 렌치가 있어야 되네요.", "Ah, so that's why the torque wrench is necessary.", learnerTamil="ஆ, அதனால்தான் முறுக்குவிசை ஸ்பேனர் தேவைப்படுகிறது." )]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("네, 맞아요. 토크 렌치가 있으면 토크 값을 미리 설정해서 볼트를 조일 수 있어요.", "Yes, with a torque wrench, you can set the torque value in advance and tighten the bolt accordingly.", learnerTamil="ஆம், முறுக்குவிசை ஸ்பேனர் இருந்தால் அளவை முன்கூட்டியே அமைத்து அதற்கேற்ப போல்ட்டை இறுக்கலாம்.")]},
                {"speaker": "마 두", "speakerEnglish": "Ma Du", "lines": [text("아, 이제 이해했습니다. 그럼 도면을 보면서 토크 값을 먼저 확인하겠습니다.", "I understand now. I will check the torque value first while reading the blueprint.", learnerTamil="இப்போது புரிந்தது. அப்படியானால் வரைபடத்தைப் பார்த்தபடி முதலில் முறுக்குவிசை அளவைச் சரிபார்க்கிறேன்.")]},
            ]),
        block("assembly-tools-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 89,
            illustration=illustration("practice/assembly-tools-answer-me.webp", "Printed page 89 Answer Me box with two unanswered questions about assembly parts and the torque wrench."),
            activities=[activity("assembly-tools-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("assembly-tools-question-1", text("오늘 조립 작업에 필요한 부품과 공구는 뭐예요?", "What parts and tools are needed for today's assembly work?", learnerTamil="இன்றைய பொருத்தும் வேலைக்கு என்ன பாகங்களும் கருவிகளும் தேவை?")),
                    question("assembly-tools-question-2", text("토크 렌치의 기능은 뭐예요?", "What is the function of a torque wrench?", learnerTamil="முறுக்குவிசை ஸ்பேனரின் பயன்பாடு என்ன?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("assembly-tools-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 89,
            illustration=illustration("practice/assembly-tools-speaking-practice.webp", "Printed page 89 speaking practice with one completed example dialogue and two cue sets."),
            examples=[text("가: 지금 무슨 작업을 하고 있어요?\n나: 도면을 보면서 기계 부품을 조립하고 있어요.\n가: 무슨 공구로 작업하고 있어요?\n나: 스패너로 작업하고 있어요.", learnerEnglish="A: What are you working on now? B: I am assembling machine parts while looking at the blueprint. A: What tool are you using? B: I am working with a wrench.", learnerTamil="அ: இப்போது என்ன வேலை செய்கிறீர்கள்? ஆ: வரைபடத்தைப் பார்த்தபடி இயந்திரப் பாகங்களைப் பொருத்துகிறேன். அ: எந்தக் கருவியால் வேலை செய்கிறீர்கள்? ஆ: ஸ்பேனரால் வேலை செய்கிறேன்.")],
            activities=[activity("assembly-tools-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("도면을 보다, 기계 부품을 조립하다, 스패너", learnerEnglish="look at the blueprint; assemble machine parts; wrench", learnerTamil="வரைபடத்தைப் பார்ப்பது; இயந்திரப் பாகங்களைப் பொருத்துவது; ஸ்பேனர்"),
                    text("기계를 분해하다, 고장 원인을 찾다, 육각 렌치", learnerEnglish="disassemble the machine; find the cause of the malfunction; hex key", learnerTamil="இயந்திரத்தைப் பிரிப்பது; பழுதுக்கான காரணத்தைக் கண்டறிவது; அறுகோணத் திறவுகோல்"),
                ],
                note="The printed example dialogue is completed; both cue sets remain speaking prompts.")]),
        block("assembly-cluster-pronunciation", "pronunciation", text("발음 · 된소리되기", "PRONUNCIATION", learnerTamil="உச்சரிப்பு · வலியொலியாக மாறுதல்"), 4, 89,
            illustration=illustration("pronunciation/cluster-tensing-pattern.webp", "Printed page 89 pronunciation rule for final ㅄ, ㄵ, and ㄼ before ㄱ, ㄷ, ㅂ, ㅅ, or ㅈ, with five examples."),
            audio={"track": 214, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            paragraphs=[text("받침 ‘ㅄ, ㄵ, ㄼ’ 뒤에 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’가 연결되는 경우, 겹자음 중 앞의 것만 발음하고 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’는 된소리로 발음한다.", "When ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ follows the final clusters ‘ㅄ, ㄵ, ㄼ’, only the first consonant of the cluster is pronounced, and ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ are pronounced as tense sounds.", learnerTamil="받침 ㅄ, ㄵ, ㄼ 뒤에 ㄱ, ㄷ, ㅂ, ㅅ, ㅈ가 오면 கூட்டெழுத்தின் முதல் மெய் மட்டும் ஒலித்து, தொடர்ந்து வரும் மெய் வலியொலியாக உச்சரிக்கப்படும்.")],
            examples=[
                text(korean="(1) 값지다[갑찌다] · 앉자[안짜] · 없고[업꼬]"),
                text(korean="(2) 넓다[널따] · 어렵게[어렵께]"),
            ]),
    ]))

pages.append(page(5, 90,
    text("어휘 2 · 조립 및 분해 작업", "Vocabulary 2 · Assembly and Disassembly Process", learnerTamil="சொற்கள் 2 · பொருத்துதல் மற்றும் பிரித்தல்"),
    [
        block("assembly-disassembly-vocabulary", "vocabulary", text("조립 및 분해 작업 관련 어휘", "Assembly and Disassembly Process", learnerTamil="பொருத்துதல் மற்றும் பிரித்தல் தொடர்பான சொற்கள்"), 5, 90,
            illustration=illustration("vocabulary/assembly-and-disassembly-process.webp", "Printed page 90 Assembly and Disassembly Process spread with eleven illustrated headwords."),
            vocabularyIds=[f"ch38-v{index:03d}" for index in range(26, 37)]),
        block("assembly-disassembly-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 90,
            source_note="The ten Korean words and printed English glosses appear in the blue related-word strip.",
            illustration=illustration("vocabulary/assembly-process-related-words.webp", "Printed page 90 blue related-word strip with ten terms."),
            vocabularyIds=[f"ch38-v{index:03d}" for index in range(37, 47)]),
        block("disassembly-picture-sentences", "activity", text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 5, 90,
            illustration=illustration("practice/disassembly-picture-sentences.webp", "Printed page 90 four picture-based sentence prompts with all response blanks empty."),
            activities=[activity("assembly-disassembly-picture-sentences", "open-response",
                text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("disassembly-picture-sentence-1", text("(1) ____________________(으)로 경사를 측정해서 평평한 곳에 기계를 설치해요.", learnerEnglish="(1) Measure the slope with ____________________ and install the machine on a flat surface.", learnerTamil="(1) ____________________ கொண்டு சாய்வை அளந்து, சமமான இடத்தில் இயந்திரத்தை நிறுவுங்கள்.")),
                    question("disassembly-picture-sentence-2", text("(2) 기계 부품이 단단하게 고정되어 있어서 ____________________을/를 사용해서 부품을 분리했어요.", learnerEnglish="(2) Since the machine part was fixed firmly, I used ____________________ to remove it.", learnerTamil="(2) இயந்திரப் பாகம் உறுதியாகப் பொருத்தப்பட்டிருந்ததால், அதை அகற்ற ____________________ பயன்படுத்தினேன்.")),
                    question("disassembly-picture-sentence-3", text("(3) 기계에 ____________________을/를 장착하여 부품들이 손상되지 않았습니다.", learnerEnglish="(3) I installed ____________________ in the machine, so the parts were not damaged.", learnerTamil="(3) இயந்திரத்தில் ____________________ பொருத்தியதால் பாகங்கள் சேதமடையவில்லை.")),
                    question("disassembly-picture-sentence-4", text("(4) ____________________을/를 교체해서 기계의 축이 부드럽게 돌아갑니다.", learnerEnglish="(4) The machine shaft turns smoothly after replacing the ____________________.", learnerTamil="(4) ____________________ மாற்றியதால் இயந்திரத்தின் அச்சு மென்மையாகச் சுழல்கிறது.")),
                ],
                note="All four pictured sentence blanks remain unanswered.")]),
    ]))

pages.append(page(6, 91,
    text("문법 2 · -는 중이다", "Grammar 2 · -는 중이다", learnerTamil="இலக்கணம் 2 · -는 중이다"),
    [
        block("in-progress-grammar", "grammar", text("-는 중이다", "Grammar 2 · -는 중이다", learnerTamil="நடந்து கொண்டிருக்கும் செயலைக் குறிக்கும் -는 중이다"), 6, 91,
            illustration=illustration("grammar/in-progress-pattern.webp", "Printed page 91 -는 중이다 explanation, four completed examples, and the noun + 중이다 construction."),
            paragraphs=[
                text("‘-는 중이다’는 동사에 붙어 어떤 행위가 진행되고 있음을 나타낸다.", "‘-는 중이다’ is attached to verbs to indicate that an action is currently in progress.", learnerTamil="ஒரு செயல் தற்போது நடைபெற்று கொண்டிருக்கிறது என்பதைக் குறிக்க -는 중이다 வினைச்சொல்லுடன் சேர்க்கப்படுகிறது."),
                text("명사와 함께 사용할 때는 ‘명사 중이다’의 구성으로 사용한다.", "When used with nouns, it takes the form ‘noun 중이다’.", learnerTamil="பெயர்ச்சொல்லுடன் ‘பெயர்ச்சொல் + 중이다’ என்ற அமைப்பைப் பயன்படுத்தலாம்."),
            ],
            examples=[
                text("지금 트럭에 제품을 싣는 중입니다.", learnerEnglish="I am loading products onto the truck now.", learnerTamil="இப்போது லாரியில் பொருட்களை ஏற்றிக்கொண்டிருக்கிறேன்."),
                text("반장님은 지금 사장님과 이야기를 나누는 중이에요.", learnerEnglish="The foreman is talking with the company president now.", learnerTamil="மேற்பார்வையாளர் இப்போது நிறுவனத் தலைவருடன் பேசிக்கொண்டிருக்கிறார்."),
                text("도면을 보면서 작업 순서를 확인하는 중이니까 잠시만 기다려 주세요.", learnerEnglish="I am checking the work sequence while looking at the blueprint, so please wait a moment.", learnerTamil="வரைபடத்தைப் பார்த்தபடி வேலை வரிசையைச் சரிபார்க்கிறேன்; சிறிது நேரம் காத்திருக்கவும்."),
                text("기계가 작동 중일 때는 전원을 끄지 마세요.", learnerEnglish="Do not turn off the power while the machine is operating.", learnerTamil="இயந்திரம் இயங்கிக்கொண்டிருக்கும்போது மின்சாரத்தை அணைக்க வேண்டாம்."),
            ]),
        block("in-progress-sentence-exercise", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 6, 91,
            illustration=illustration("grammar/in-progress-sentence-practice.webp", "Printed page 91 -는 중이다 word bank, one completed model, and four unanswered sentence blanks."),
            examples=[text("[보기] 생산된 제품을 출하하려고 지금 포장하는 중입니다.", learnerEnglish="[Example] I am packaging the manufactured products now to ship them.", learnerTamil="[எடுத்துக்காட்டு] தயாரிக்கப்பட்ட பொருட்களை அனுப்புவதற்காக இப்போது பொதியிடுகிறேன்.")],
            activities=[activity("in-progress-word-bank-sentences", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("풀다", learnerEnglish="to loosen", learnerTamil="தளர்த்துதல்"),
                    text("조이다", learnerEnglish="to tighten", learnerTamil="இறுக்குதல்"),
                    text("가져오다", learnerEnglish="to bring", learnerTamil="கொண்டு வருதல்"),
                    text("포장하다", learnerEnglish="to package", learnerTamil="பொதியிடுதல்"),
                    text("분해하다", learnerEnglish="to disassemble", learnerTamil="பிரித்தல்"),
                ],
                questions=[
                    question("in-progress-sentence-1", text("(1) 조립이 잘못되어서 지금 제품을 ____________________.", learnerEnglish="(1) The assembly was incorrect, so I am ____________________ the product now.", learnerTamil="(1) பொருத்துதல் தவறாகிவிட்டதால் இப்போது பொருளை ____________________.")),
                    question("in-progress-sentence-2", text("(2) 지금 스패너로 너트를 단단하게 ____________________.", learnerEnglish="(2) I am ____________________ the nut tightly with a wrench now.", learnerTamil="(2) இப்போது ஸ்பேனரால் நட்டை உறுதியாக ____________________.")),
                    question("in-progress-sentence-3", text("(3) 고장난 제품을 수리하려고 일자 드라이버로 나사못을 ____________________.", learnerEnglish="(3) I am ____________________ the screw with a flat-head screwdriver to repair the broken product.", learnerTamil="(3) பழுதான பொருளைப் பழுதுபார்க்க தட்டைத்தலை ஸ்க்ரூடிரைவரால் திருகாணியை ____________________.")),
                    question("in-progress-sentence-4", text("(4) 조립할 부품을 창고에서 ____________________.", learnerEnglish="(4) I am ____________________ the parts for assembly from the warehouse.", learnerTamil="(4) பொருத்துவதற்கான பாகங்களை கிடங்கிலிருந்து ____________________.")),
                ],
                note="The printed model is completed; all four sentence blanks remain unanswered.")]),
        block("in-progress-conversation-exercise", "activity", text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 91,
            illustration=illustration("grammar/in-progress-conversation-practice.webp", "Printed page 91 conversation word bank and four unanswered response blanks."),
            activities=[activity("in-progress-conversation-blanks", "open-response",
                text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("분류하다", learnerEnglish="to sort", learnerTamil="வகைப்படுத்துதல்"),
                    text("교체하다", learnerEnglish="to replace", learnerTamil="மாற்றுதல்"),
                    text("확인하다", learnerEnglish="to confirm", learnerTamil="சரிபார்த்தல்"),
                    text("점검하다", learnerEnglish="to inspect", learnerTamil="ஆய்வு செய்தல்"),
                ],
                questions=[
                    question("in-progress-conversation-1", text("(1) 가: 지금 뭐 하고 있어요?\n나: 부품을 조립하려고 도면을 ____________________.", learnerEnglish="(1) A: What are you doing now? B: I am ____________________ the blueprint to assemble the parts.", learnerTamil="(1) அ: இப்போது என்ன செய்கிறீர்கள்? ஆ: பாகங்களைப் பொருத்துவதற்காக வரைபடத்தை ____________________.")),
                    question("in-progress-conversation-2", text("(2) 가: 지금 작업을 시작할 수 있어요?\n나: 아니요, 기계가 작동하지 않아서 기계를 ____________________.", learnerEnglish="(2) A: Can we start working now? B: No, the machine is not operating, so I am ____________________ it.", learnerTamil="(2) அ: இப்போது வேலையைத் தொடங்கலாமா? ஆ: இல்லை, இயந்திரம் இயங்காததால் அதை ____________________.")),
                    question("in-progress-conversation-3", text("(3) 가: 이 드라이버들은 왜 여기에 있어요?\n나: 지금 마모된 드라이버들을 ____________________.", learnerEnglish="(3) A: Why are these screwdrivers here? B: I am ____________________ the worn screwdrivers now.", learnerTamil="(3) அ: இந்த ஸ்க்ரூடிரைவர்கள் ஏன் இங்கே உள்ளன? ஆ: இப்போது தேய்ந்த ஸ்க்ரூடிரைவர்களை ____________________.")),
                    question("in-progress-conversation-4", text("(4) 가: 고장난 기계의 부품은 도착했어요?\n나: 네, 아까 도착해서 지금 부품을 크기에 따라 ____________________.", learnerEnglish="(4) A: Have the parts for the broken machine arrived? B: Yes, they arrived earlier, so I am ____________________ them by size now.", learnerTamil="(4) அ: பழுதான இயந்திரத்திற்கான பாகங்கள் வந்துவிட்டனவா? ஆ: ஆம், சற்று முன் வந்தன; இப்போது பாகங்களை அளவின்படி ____________________.")),
                ],
                note="All four conversation response blanks remain unanswered.")]),
    ]))

pages.append(page(7, 92,
    text("대화 2 · 조립 작업", "Conversation 2 · Assembly Work", learnerTamil="உரையாடல் 2 · பொருத்தும் வேலை"),
    [
        block("magnetic-screwdriver-conversation", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 92,
            illustration=illustration("conversation/magnetic-screwdriver-dialogue.webp", "Printed page 92 conversation about tightening screws in a narrow space with a magnetic screwdriver and removing metal debris."),
            audio={"track": 215, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            dialogue=[
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("지금 무슨 작업을 하고 있어요?", "What task are you doing right now?", learnerTamil="இப்போது என்ன வேலை செய்கிறீர்கள்?")]},
                {"speaker": "아 궁", "speakerEnglish": "Agung", "lines": [text("나사못을 조이는 중입니다. 방금 조립이 끝났는데 이 부분이 단단하게 고정이 안 되어 있어서요.", "I'm tightening the screws. I just finished the assembly, but this part isn't fixed tightly enough.", learnerTamil="திருகாணிகளை இறுக்கிக்கொண்டிருக்கிறேன். பொருத்துதல் இப்போதுதான் முடிந்தது; ஆனால் இந்தப் பகுதி உறுதியாகப் பொருத்தப்படவில்லை.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("여기는 공간이 좁아서 자석식 드라이버로 조립해야 될 거예요. 한 손으로 나사와 드라이버를 다룰 수 있어서 좁은 곳에 있는 나사를 쉽게 조일 수 있어요. 공구함에 있으니까 그걸로 작업해 보세요.", "Since the space here is narrow, you'll need to assemble it with a magnetic screwdriver. You can use one hand for both the screw and the screwdriver, making it easier to tighten screws in tight spaces. It's in the toolbox, so try using it.", learnerTamil="இங்கே இடம் குறுகலாக இருப்பதால் காந்த ஸ்க்ரூடிரைவரால் பொருத்த வேண்டும். ஒரு கையால் திருகையும் ஸ்க்ரூடிரைவரையும் கையாள முடிவதால் குறுகிய இடத்தில் உள்ள திருகுகளை எளிதாக இறுக்கலாம். அது கருவிப் பெட்டியில் உள்ளது; அதைப் பயன்படுத்திப் பாருங்கள்.")]},
                {"speaker": "아 궁", "speakerEnglish": "Agung", "lines": [text("네, 자석식 드라이버로 다시 조립해 보겠습니다.", "Okay, I'll try assembling it again using the magnetic screwdriver.", learnerTamil="சரி, காந்த ஸ்க்ரூடிரைவரால் மீண்டும் பொருத்திப் பார்க்கிறேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("아, 그리고 작업할 때 이물질을 자주 제거해 주세요. 자석에 금속 이물질이 쉽게 붙어요.", "Also, when you are working, please frequently remove any foreign objects. Metal debris tends to stick to the magnet.", learnerTamil="வேலை செய்யும்போது வெளிப்பொருட்களை அடிக்கடி அகற்றுங்கள். உலோகத் துகள்கள் காந்தத்தில் எளிதாக ஒட்டிக்கொள்ளும்.")]},
            ]),
        block("magnetic-screwdriver-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 92,
            illustration=illustration("practice/magnetic-screwdriver-answer-me.webp", "Printed page 92 Answer Me box with two unanswered questions about Agung's work and the magnetic screwdriver."),
            activities=[activity("magnetic-screwdriver-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("magnetic-screwdriver-question-1", text("아궁 씨는 지금 무엇을 하고 있어요?", "What is Agung doing right now?", learnerTamil="அகுங் இப்போது என்ன செய்கிறார்?")),
                    question("magnetic-screwdriver-question-2", text("왜 자석식 드라이버를 사용해야 돼요?", "Why does he need to use a magnetic screwdriver?", learnerTamil="அவர் ஏன் காந்த ஸ்க்ரூடிரைவரைப் பயன்படுத்த வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("assembly-tools-speaking-practice", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 92,
            illustration=illustration("practice/assembly-tools-speaking-practice-page-92.webp", "Printed page 92 speaking practice with one completed example and two cue sets."),
            examples=[text("가: 무슨 작업을 하고 있어요?\n나: 지금 작업 공구를 정리하는 중입니다.\n가: 작업 공구를 정리하면서 공구 상태를 확인하세요.", learnerEnglish="A: What are you working on? B: I am organizing the work tools now. A: Check their condition while organizing the tools.", learnerTamil="அ: என்ன வேலை செய்கிறீர்கள்? ஆ: இப்போது வேலைக் கருவிகளை ஒழுங்குபடுத்திக்கொண்டிருக்கிறேன். அ: கருவிகளை ஒழுங்குபடுத்தும்போது அவற்றின் நிலையைச் சரிபாருங்கள்.")],
            activities=[activity("assembly-tools-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("작업 공구를 정리하다, 공구 상태를 확인하다", learnerEnglish="organize the work tools; check the condition of the tools", learnerTamil="வேலைக் கருவிகளை ஒழுங்குபடுத்துதல்; கருவிகளின் நிலையைச் சரிபார்த்தல்"),
                    text("도면을 확인하다, 필요한 부품을 적어 놓다", learnerEnglish="check the blueprint; write down the necessary parts", learnerTamil="வரைபடத்தைச் சரிபார்த்தல்; தேவையான பாகங்களைக் குறிப்பெடுத்தல்"),
                ],
                note="The printed example dialogue is completed; both cue sets remain prompts.")]),
        block("useful-expression-call-now", "useful-expression", text("지금 통화 괜찮으세요?", "Is it okay to call right now?", learnerTamil="இப்போது தொலைபேசியில் பேசலாமா?"), 7, 92,
            source_note="Audio track 216 accompanies the useful expression; the printed two-line dialogue is preserved here.",
            illustration=illustration("useful-expression/is-it-okay-to-call.webp", "Printed page 92 useful expression 지금 통화 괜찮으세요? and its short dialogue."),
            audio={"track": 216, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            examples=[
                text("가: 반장님, 지금 통화 괜찮으세요?", "A: Banjangnim, is it okay to talk right now?", learnerTamil="அ: மேற்பார்வையாளரே, இப்போது பேசலாமா?"),
                text("나: 네, 괜찮아요. 무슨 일 있어요?", "B: Yes, it's fine. What's going on?", learnerTamil="ஆ: ஆம், பரவாயில்லை. என்ன விஷயம்?"),
            ]),
    ]))

pages.append(page(8, 93,
    text("한국의 자동차 산업", "Korea's Automobile Industry", learnerTamil="கொரியாவின் வாகனத் தொழில்"),
    [
        block("koreas-automobile-industry", "culture", text("한국의 자동차 산업", "Korea's Automobile Industry", learnerTamil="கொரியாவின் வாகனத் தொழில்"), 8, 93,
            illustration=illustration("culture/koreas-automobile-industry.webp", "Printed page 93 Korea's Automobile Industry article with an automobile assembly-line photo, parked-car photo, and the full three-statement self-assessment panel below."),
            paragraphs=[
                text(sourceEnglish="Various Korean companies such as Hyundai Motor, Kia Motors, KGM, GM Korea, and Renault Korea operate in the automotive industry. Among them, Hyundai Motor is a global leader, ranking third in global car sales in 2023."),
                text("자동차 산업은 한국의 주요 성장 동력 산업의 하나입니다. 한국은 수출을 중심으로 자동차 산업을 꾸준히 발전시켜 2023년 기준 세계 5위의 자동차 생산국이 되었습니다. 2023년 세계 자동차 시장의 점유율을 보면 일본이 29.1%로 1위, 유럽이 24.9%로 2위, 3위는 17.9%의 중국이며, 점유율 8.5%인 한국은 15.2%인 미국에 이어 5위를 차지하였습니다.", "The automotive industry is one of Korea's major growth industries. Korea has steadily developed its automotive sector with a focus on exports, becoming the world's fifth-largest car producer as of 2023. In the global automotive market share for 2023, Japan leads with 29.1%, Europe ranks second with 24.9%, China is third with 17.9%, fourth is the United States with 15.2%, and Korea follows with 8.5%.", learnerTamil="வாகனத் தொழில் கொரியாவின் முக்கிய வளர்ச்சித் துறைகளில் ஒன்றாகும். ஏற்றுமதியை மையமாகக் கொண்டு கொரியா வாகனத் துறையைத் தொடர்ந்து வளர்த்ததால், 2023ஆம் ஆண்டில் உலகின் ஐந்தாவது பெரிய வாகன உற்பத்தி நாடாக ஆனது. 2023 உலக வாகனச் சந்தைப் பங்கில் ஜப்பான் 29.1% உடன் முதலிடத்திலும், ஐரோப்பா 24.9% உடன் இரண்டாமிடத்திலும், சீனா 17.9% உடன் மூன்றாமிடத்திலும், அமெரிக்கா 15.2% உடன் நான்காமிடத்திலும், கொரியா 8.5% உடன் ஐந்தாமிடத்திலும் இருந்தன."),
                text("한국의 자동차 기업들은 최근 전기차(EV)나 수소차와 같은 친환경 자동차 분야의 기술 개발에 많은 투자를 하고 있습니다. 친환경 자동차 분야의 기술 혁신을 바탕으로 현대자동차와 기아자동차는 2024년 1분기를 기준으로 전기차 판매 실적에서 세계 4위에 오르기도 했습니다. 또한 미래 자동차 기술의 핵심인 자율주행 기술의 연구와 개발에도 투자를 아끼지 않고 있습니다.", "Korean automotive companies are heavily investing in the development of eco-friendly vehicles like electric vehicles (EVs) and hydrogen vehicles. Hyundai Motor and Kia Motors ranked fourth in global electric vehicle sales in the first quarter of 2024 based on technological innovations in the eco-friendly automotive sector. They are also dedicating substantial resources to researching and developing autonomous driving technology, which is considered to be a key aspect of future automotive advancements.", learnerTamil="கொரிய வாகன நிறுவனங்கள் மின்சார வாகனங்கள் (EV) மற்றும் ஹைட்ரஜன் வாகனங்கள் போன்ற சுற்றுச்சூழலுக்கு உகந்த வாகனத் துறைகளின் தொழில்நுட்ப வளர்ச்சியில் பெரிதும் முதலீடு செய்கின்றன. இந்தத் துறையின் தொழில்நுட்பப் புதுமைகளின் அடிப்படையில், 2024 முதல் காலாண்டில் ஹ்யூண்டாய் மோட்டார் மற்றும் கியா மோட்டார் மின்சார வாகன விற்பனையில் உலகளவில் நான்காம் இடத்தைப் பெற்றன. எதிர்கால வாகனத் தொழில்நுட்பத்தின் முக்கிய அம்சமான தானியங்கி ஓட்டுநர் தொழில்நுட்ப ஆராய்ச்சி மற்றும் வளர்ச்சியிலும் அவை முதலீடு செய்கின்றன."),
                text("한국의 주요 자동차 회사들은 글로벌 경쟁력을 바탕으로 현재 세계 시장에서 선도적인 역할을 하고 있습니다. 한국에는 현대자동차, 기아자동차, KGM, 한국GM, 르노코리아 등 다양한 기업이 있는데 그중 현대자동차는 2023년 자동차 판매량에서 세계 3위를 차지한 글로벌 기업입니다.", "Korea's major automotive companies currently play a leading role in the global market thanks to their competitive edge.", learnerTamil="கொரியாவின் முக்கிய வாகன நிறுவனங்கள் உலகளாவிய போட்டித் திறனின் அடிப்படையில் தற்போது உலகச் சந்தையில் முன்னணி பங்கு வகிக்கின்றன. கொரியாவில் ஹ்யூண்டாய் மோட்டார், கியா மோட்டார், KGM, GM Korea, Renault Korea உள்ளிட்ட பல நிறுவனங்கள் உள்ளன; அவற்றில் ஹ்யூண்டாய் 2023 வாகன விற்பனையில் உலகளவில் மூன்றாமிடம் பெற்ற நிறுவனம்."),
            ]),
        block("machine-assembly-self-assessment", "self-assessment", text("확인해요", "self assessment", learnerTamil="சுய மதிப்பீடு"), 8, 93,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 93 self-assessment panel with all three checkboxes unmarked."),
            selfAssessmentIds=["talk-about-assembly-tools-and-parts", "ask-about-tool-use", "describe-ongoing-activity"],
            paragraphs=[
                text("조립 공구와 부품의 명칭을 활용하여 대화할 수 있다.", "I can have a conversation using the names of assembly tools and parts.", learnerTamil="பொருத்தும் கருவிகள் மற்றும் பாகங்களின் பெயர்களைப் பயன்படுத்தி உரையாட முடியும்."),
                text("공구 사용법에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about how to use tools.", learnerTamil="கருவிகளை எப்படிப் பயன்படுத்துவது என்று கேட்டு பதிலளிக்க முடியும்."),
                text("지금 하고 있는 일을 표현할 수 있다.", "I can express what I am currently doing.", learnerTamil="இப்போது செய்து கொண்டிருக்கும் செயலை விவரிக்க முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("드라이버입니다.", learnerEnglish="It is a screwdriver.", learnerTamil="இது ஒரு ஸ்க்ரூடிரைவர்.")]),
    question("reading-question-2",
        text("다음 단어와 관계있는 것은 무엇입니까?", learnerEnglish="Which item is related to the following word?", learnerTamil="பின்வரும் சொல்லுடன் தொடர்புடையது எது?"),
        options=[
            option("reading-question-2-option-1", "① 기계", "machine", "இயந்திரம்"),
            option("reading-question-2-option-2", "② 공구", "tool", "கருவி"),
            option("reading-question-2-option-3", "③ 자재", "materials", "மூலப்பொருள்"),
            option("reading-question-2-option-4", "④ 부품", "part", "பாகம்"),
        ],
        stimulus=[text("스패너", learnerEnglish="wrench", learnerTamil="ஸ்பேனர்")]),
    question("reading-question-3",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-3-option-1", "① 펜치로 철사를 재요.", "Measure the wire with pincers.", "பென்சியால் கம்பியை அளக்கிறோம்."),
            option("reading-question-3-option-2", "② 니퍼로 철사를 뚫어요.", "Pierce the wire with nippers.", "நிப்பரால் கம்பியில் துளையிடுகிறோம்."),
            option("reading-question-3-option-3", "③ 스패너로 너트를 묶어요.", "Tie the nut with a wrench.", "ஸ்பேனரால் நட்டை கட்டுகிறோம்."),
            option("reading-question-3-option-4", "④ 드라이버로 나사를 돌려요.", "Turn the screw with a screwdriver.", "ஸ்க்ரூடிரைவரால் திருகைத் திருப்புகிறோம்."),
        ]),
    question("reading-question-4",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-4-option-1", "① 청소", "cleaning", "சுத்தம் செய்தல்"),
            option("reading-question-4-option-2", "② 포장", "packaging", "பொதியிடல்"),
            option("reading-question-4-option-3", "③ 점검", "inspection", "ஆய்வு"),
            option("reading-question-4-option-4", "④ 분류", "sorting", "வகைப்படுத்துதல்"),
        ],
        stimulus=[text("오늘은 기계 ____________ 을/를 하는 날입니다. 제대로 작동하는지 확인해야 합니다.", learnerEnglish="Today is the day for ____________ the machine. We need to check whether it works properly.", learnerTamil="இன்று இயந்திரத்தை ____________ நாள். அது சரியாக இயங்குகிறதா எனச் சரிபார்க்க வேண்டும்.")]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-5-option-1", "① 미국은 2023년에 세계에서 가장 많은 자동차를 생산했습니다.", "The United States produced the most cars in the world in 2023.", "2023ஆம் ஆண்டில் அமெரிக்கா உலகிலேயே அதிக வாகனங்களை உற்பத்தி செய்தது."),
            option("reading-question-5-option-2", "② 한국의 자동차 기업들은 수소차 개발에 투자를 하지 않습니다.", "Korean automotive companies do not invest in developing hydrogen vehicles.", "கொரிய வாகன நிறுவனங்கள் ஹைட்ரஜன் வாகன வளர்ச்சியில் முதலீடு செய்வதில்லை."),
            option("reading-question-5-option-3", "③ 한국의 자동차 기업들은 자율주행 기술 개발에 관심이 없습니다.", "Korean automotive companies are not interested in developing autonomous-driving technology.", "கொரிய வாகன நிறுவனங்களுக்கு தானியங்கி ஓட்டுநர் தொழில்நுட்ப வளர்ச்சியில் ஆர்வமில்லை."),
            option("reading-question-5-option-4", "④ 2023년 한국의 자동차 시장 점유율은 세계에서 다섯 번째로 높습니다.", "Korea's share of the global automotive market was the fifth highest in 2023.", "2023ஆம் ஆண்டில் கொரியாவின் வாகனச் சந்தைப் பங்கு உலகில் ஐந்தாவது உயர்ந்ததாக இருந்தது."),
        ],
        stimulus=[text("한국의 자동차 산업은 한국 경제 성장을 이끄는 중요한 산업 중 하나입니다. 2023년 기준 한국의 자동차 시장 점유율은 일본, 유럽, 중국, 미국에 이어 세계 5위입니다. 한국의 자동차 회사들은 미래의 자동차 기술인 전기차, 수소차와 같은 친환경 자동차기술과 자율주행 기술 개발에 많은 투자를 하고 있습니다.", learnerEnglish="The Korean automotive industry is an important sector driving Korea's economic growth. As of 2023, Korea ranked fifth in global automotive market share, after Japan, Europe, China, and the United States. Korean automotive companies are investing heavily in developing future technologies such as eco-friendly electric and hydrogen vehicles and autonomous driving.", learnerTamil="கொரிய வாகனத் தொழில் கொரியாவின் பொருளாதார வளர்ச்சியை முன்னெடுக்கும் முக்கியத் துறைகளில் ஒன்றாகும். 2023ஆம் ஆண்டில் ஜப்பான், ஐரோப்பா, சீனா, அமெரிக்காவுக்கு அடுத்தபடியாக கொரியா உலக வாகனச் சந்தைப் பங்கில் ஐந்தாவது இடத்தில் இருந்தது. மின்சார மற்றும் ஹைட்ரஜன் வாகனங்கள் போன்ற சுற்றுச்சூழலுக்கு உகந்த வாகனங்களும் தானியங்கி ஓட்டுநர் தொழில்நுட்பமும் உள்ளிட்ட எதிர்காலத் தொழில்நுட்பங்களை வளர்க்க கொரிய நிறுவனங்கள் பெரிதும் முதலீடு செய்கின்றன.")]),
]
pages.append(page(9, 94,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 94,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 94 EPS-TOPIK reading exercise with four screwdriver-picture choices, five unanswered questions, and the automobile-industry passage."),
            paragraphs=[
                text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("다음 단어와 관계있는 것은 무엇입니까?", learnerEnglish="Which item is related to the following word?", learnerTamil="பின்வரும் சொல்லுடன் தொடர்புடையது எது?"),
                text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
                text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
                text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's four picture choices and Question 3's underlines are preserved in the source illustration; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 제가 할 거예요.", "I will do it.", "நான் செய்வேன்."),
            option("listening-question-2-option-2", "② 혼자 할 거예요.", "I will do it alone.", "நான் தனியாகச் செய்வேன்."),
            option("listening-question-2-option-3", "③ 내일부터 할 거예요.", "I will do it starting tomorrow.", "நாளை முதல் செய்வேன்."),
            option("listening-question-2-option-4", "④ 작업장에서 할 거예요.", "I will do it at the worksite.", "வேலைத்தளத்தில் செய்வேன்."),
        ]),
    question("listening-question-3",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
        options=[
            option("listening-question-3-option-1", "① 작업 도구", "work tools", "வேலைக் கருவிகள்"),
            option("listening-question-3-option-2", "② 작업 순서", "work sequence", "வேலை வரிசை"),
            option("listening-question-3-option-3", "③ 작업 시간", "work time", "வேலை நேரம்"),
            option("listening-question-3-option-4", "④ 작업 장소", "workplace", "வேலை இடம்"),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 필요한 기계를 미리 준비하세요.", "Prepare the necessary machine in advance.", "தேவையான இயந்திரத்தை முன்கூட்டியே தயாரியுங்கள்."),
            option("listening-question-4-option-2", "② 작동을 멈추고 점검을 요청합시다.", "Let's stop the operation and request an inspection.", "இயக்கத்தை நிறுத்தி ஆய்வு கோருவோம்."),
            option("listening-question-4-option-3", "③ 도면을 보고 작업 순서를 확인할게요.", "I will check the work sequence by looking at the blueprint.", "வரைபடத்தைப் பார்த்து வேலை வரிசையைச் சரிபார்க்கிறேன்."),
            option("listening-question-4-option-4", "④ 작업하기 전에 조립 부품을 가져오세요.", "Bring the assembly parts before starting work.", "வேலை தொடங்குவதற்கு முன் பொருத்தும் பாகங்களைக் கொண்டு வாருங்கள்."),
        ]),
    question("listening-question-5",
        text("여자가 다른 공구로 작업해야 하는 이유는 무엇입니까?", learnerEnglish="Why does the woman have to work with a different tool?", learnerTamil="பெண் ஏன் வேறு கருவியால் வேலை செய்ய வேண்டும்?"),
        options=[
            option("listening-question-5-option-1", "① 스패너가 부러져서", "because the wrench is broken", "ஸ்பேனர் உடைந்ததால்"),
            option("listening-question-5-option-2", "② 스패너가 무거워서", "because the wrench is heavy", "ஸ்பேனர் கனமாக இருப்பதால்"),
            option("listening-question-5-option-3", "③ 스패너가 너무 커서", "because the wrench is too big", "ஸ்பேனர் மிகவும் பெரியதாக இருப்பதால்"),
            option("listening-question-5-option-4", "④ 스패너를 잃어버려서", "because she lost the wrench", "ஸ்பேனரைத் தொலைத்ததால்"),
        ]),
]

listening_script = [
    text("1. 여: 플라이어가 의자 위에 있어요.", learnerEnglish="1. Woman: The pliers are on the chair.", learnerTamil="1. பெண்: பிளையர்ஸ் நாற்காலியின் மேல் இருக்கிறது."),
    text("2. 남: 언제 부품 조립을 시작할 거예요?", learnerEnglish="2. Man: When will you start assembling the parts?", learnerTamil="2. ஆண்: பாகங்களை எப்போது பொருத்தத் தொடங்குவீர்கள்?"),
    text("3. 여: 이 나사는 뭘로 조여야 돼요? 남: 나사가 커서 제일 큰 드라이버로 조여야 돼요.", learnerEnglish="3. Woman: What should I use to tighten this screw? Man: The screw is large, so you should tighten it with the largest screwdriver.", learnerTamil="3. பெண்: இந்தத் திருகை எதனால் இறுக்க வேண்டும்? ஆண்: திருகு பெரியதாக இருப்பதால் மிகப் பெரிய ஸ்க்ரூடிரைவரால் இறுக்க வேண்டும்."),
    text("4. 남: 기계에서 소음이 나요.", learnerEnglish="4. Man: The machine is making a noise.", learnerTamil="4. ஆண்: இயந்திரத்திலிருந்து சத்தம் வருகிறது."),
    text("5. 남: 지금 무슨 작업을 하고 있어요? 여: 이 부품을 조여야 되는데 잘 안 되네요. 남: 스패너 치수가 안 맞는 것 같아요. 아주 작은 치수의 스패너로 해 보세요. 여: 알겠어요. 작은 스패너로 해 볼게요.", learnerEnglish="5. Man: What are you working on now? Woman: I need to tighten this part, but it's not going well. Man: It seems the wrench size is wrong. Try a much smaller wrench. Woman: Okay. I'll try a small wrench.", learnerTamil="5. ஆண்: இப்போது என்ன வேலை செய்கிறீர்கள்? பெண்: இந்தப் பாகத்தை இறுக்க வேண்டும்; ஆனால் சரியாக முடியவில்லை. ஆண்: ஸ்பேனரின் அளவு பொருந்தவில்லை போலிருக்கிறது. மிகவும் சிறிய ஸ்பேனரால் முயற்சி செய்யுங்கள். பெண்: சரி, சிறிய ஸ்பேனரால் முயற்சி செய்கிறேன்."),
]
pages.append(page(10, 95,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 95,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 95 EPS-TOPIK listening exercise with four picture choices and four multiple-choice question groups; no answers are marked."),
            audio={"track": 217, "status": "unavailable", "note": "No playable recording was supplied or found in the repository or user-upload directory. No generated speech is presented as textbook audio."},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("여자가 다른 공구로 작업해야 하는 이유는 무엇입니까?", learnerEnglish="Why does the woman have to work with a different tool?", learnerTamil="பெண் ஏன் வேறு கருவியால் வேலை செய்ய வேண்டும்?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's four picture choices are preserved in the source illustration; no response or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 95,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 95 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 38,
    "sourceFile": "38.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 86–95. The sidecar preserves the chapter opener and objectives, both vocabulary spreads and blue related-word panels, all printed vocabulary exercises, both grammar lessons and their unanswered exercises, both conversations and speaking practice, the pronunciation rule and five examples, the useful expression, Korea's Automobile Industry article, all three unmarked self-assessment statements, all five reading questions, all five listening questions, and all five printed listening-script items. Tracks 213–217 are marked unavailable only after checking the repository and user-upload directory; no source audio is invented or replaced.",
    "limitations": chapter_content["source"]["limitations"],
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-38.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-38-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-38.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-38-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
