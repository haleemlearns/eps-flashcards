"""Regenerate Chapter 37 learner data and its verified source-book sidecar.

The user-supplied 37.pdf scans and reviewed WebP crops live in
public/images/chapter-37/. Run generate-chapter-37-assets.py first when
rebuilding the crops, then run this script to write the two JSON data files.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-37"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"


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
            "src": "/images/chapter-37/" + rel,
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
        "image": f"/images/chapter-37/source-pages/page-{printed}.webp",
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


# Printed Korean headwords and their English glosses below were transcribed
# from pp.77 and 80. Tamil meanings, romanization, and example sentences are
# supplementary learner support, not printed textbook content.
vocabulary_source = [
    # Page 77: Operating Machines (17 headwords, including paired directions).
    ("작동하다", "jakdonghada", "இயக்குதல்; செயல்படுதல்.", "to operate", "Operating Machines", 77,
     "새로 설치한 기계가 잘 작동해요.", "Saero seolchihan gigega jal jakdonghaeyo.", "புதிதாக நிறுவிய இயந்திரம் நன்றாக இயங்குகிறது.", "The newly installed machine operates well.", "easy"),
    ("멈추다", "meomchuda", "நிறுத்துதல்.", "to stop", "Operating Machines", 77,
     "기계를 멈추고 작업을 확인해요.", "Gigyereul meomchugo jageobeul hwaginhaeyo.", "இயந்திரத்தை நிறுத்திவிட்டு வேலையைச் சரிபார்க்கிறோம்.", "Stop the machine and check the work.", "easy"),
    ("전원을 켜다", "jeonwoneul kyeoda", "மின்சாரத்தை இயக்குதல்.", "to turn on the power", "Operating Machines", 77,
     "전원을 켜고 버튼을 눌러요.", "Jeonwoneul kyeogo beoteuneul nulleoyo.", "மின்சாரத்தை இயக்கி பொத்தானை அழுத்துகிறோம்.", "Turn on the power and press the button.", "easy"),
    ("전원을 끄다", "jeonwoneul kkeuda", "மின்சாரத்தை அணைத்தல்.", "to turn off the power", "Operating Machines", 77,
     "작업을 마친 후 전원을 꺼요.", "Jageobeul machin hu jeonwoneul kkeoyo.", "வேலை முடிந்த பிறகு மின்சாரத்தை அணைக்கிறோம்.", "Turn off the power after finishing the work.", "easy"),
    ("스위치를 올리다", "seuwichireul ollida", "சுவிட்சை மேலே உயர்த்துதல்.", "to turn on the switch", "Operating Machines", 77,
     "기계를 작동하려면 스위치를 올려요.", "Gigyereul jakdongharyeomyeon seuwichireul ollyeoyo.", "இயந்திரத்தை இயக்க சுவிட்சை மேலே உயர்த்துகிறோம்.", "Turn up the switch to operate the machine.", "easy"),
    ("스위치를 내리다", "seuwichireul naerida", "சுவிட்சைக் கீழிறக்குதல்.", "to turn off the switch", "Operating Machines", 77,
     "정비가 끝나면 스위치를 내려요.", "Jeongbiga kkeunnamyeon seuwichireul naeryeoyo.", "பராமரிப்பு முடிந்ததும் சுவிட்சைக் கீழிறக்குகிறோம்.", "Turn down the switch when maintenance is finished.", "easy"),
    ("레버를 당기다", "rebeoreul danggida", "நெம்புகோலை இழுத்தல்.", "to pull the lever", "Operating Machines", 77,
     "비상시에는 레버를 당기세요.", "Bisangsieneun rebeoreul danggiseyo.", "அவசரநிலையில் நெம்புகோலை இழுக்கவும்.", "Pull the lever in an emergency.", "easy"),
    ("레버를 밀다", "rebeoreul milda", "நெம்புகோலைத் தள்ளுதல்.", "to push the lever", "Operating Machines", 77,
     "레버를 밀어서 기계를 움직여요.", "Rebeoreul mireoseo gigyereul umjigyeoyo.", "நெம்புகோலைத் தள்ளி இயந்திரத்தை நகர்த்துகிறோம்.", "Push the lever to move the machine.", "easy"),
    ("부품을 장착하다/끼우다", "bupumeul jangchakhada/kkiuda", "பாகத்தைப் பொருத்துதல்; உள்ளிடுதல்.", "to install/insert a part", "Operating Machines", 77,
     "드릴에 새 부품을 장착해요.", "Deurire sae bupumeul jangchakaeyo.", "துளையிடும் கருவியில் புதிய பாகத்தைப் பொருத்துகிறோம்.", "Install a new part in the drill.", "medium"),
    ("부품을 해체하다/빼다", "bupumeul haechehada/ppaeda", "பாகத்தைப் பிரித்தல்; வெளியே எடுத்தல்.", "to disassemble/remove a part", "Operating Machines", 77,
     "고장 난 부품을 해체해서 교체해요.", "Gojang nan bupumeul haechehaeseo gyochehaeyo.", "பழுதான பாகத்தைப் பிரித்து மாற்றுகிறோம்.", "Disassemble and replace the broken part.", "medium"),
    ("(버튼을) 누르다", "(beoteuneul) nureuda", "(பொத்தானை) அழுத்துதல்.", "to press (a button)", "Operating Machines", 77,
     "시작 버튼을 눌러요.", "Sijak beoteuneul nulleoyo.", "தொடக்கப் பொத்தானை அழுத்துகிறோம்.", "Press the start button.", "easy"),
    ("(핸들을) 돌리다", "(haendeureul) dollida", "(கைப்பிடியை) திருப்புதல்.", "to turn (a handle)", "Operating Machines", 77,
     "핸들을 천천히 돌리세요.", "Haendeureul cheoncheonhi dolliseyo.", "கைப்பிடியை மெதுவாகத் திருப்புங்கள்.", "Turn the handle slowly.", "easy"),
    ("좌", "jwa", "இடது.", "left", "Operating Machines", 77,
     "손잡이를 좌로 움직여요.", "Sonjabireul jwa-ro umjigyeoyo.", "கைப்பிடியை இடப்புறமாக நகர்த்துகிறோம்.", "Move the handle to the left.", "easy"),
    ("우", "u", "வலது.", "right", "Operating Machines", 77,
     "부품을 우로 조금 옮겨요.", "Bupumeul uro jogeum omgyeoyo.", "பாகத்தைச் சற்றே வலப்புறம் நகர்த்துகிறோம்.", "Move the part a little to the right.", "easy"),
    ("상", "sang", "மேல்.", "up", "Operating Machines", 77,
     "작업대를 상으로 올려요.", "Jageopdaereul sang-euro ollyeoyo.", "வேலை மேசையை மேலே உயர்த்துகிறோம்.", "Raise the worktable up.", "easy"),
    ("하", "ha", "கீழ்.", "down", "Operating Machines", 77,
     "공작물이 하로 내려가요.", "Gongjangmuri haro naeryeogayo.", "வேலைப்பொருள் கீழே இறங்குகிறது.", "The workpiece moves down.", "easy"),
    ("회전", "hoejeon", "சுழற்சி; சுழலுதல்.", "rotation", "Operating Machines", 77,
     "드릴이 회전하면서 구멍을 내요.", "Deuriri hoejeonhamyeonseo gumeongeul naeyo.", "துளையிடும் கருவி சுழன்று துளை செய்கிறது.", "The drill rotates as it makes a hole.", "medium"),
    # Page 77: the eight printed terms in the blue related-word strip.
    ("밀리다", "millida", "தாமதமடைதல்; வேலை குவிதல்.", "to be delayed", "Operating Machines Related Words", 77,
     "작업이 밀려서 오늘 야근을 해요.", "Jageobi millyeoseo oneul yageuneul haeyo.", "வேலை தாமதமானதால் இன்று கூடுதல் நேரம் வேலை செய்கிறோம்.", "The work is delayed, so we are working overtime today.", "medium"),
    ("우선", "useon", "முதலில்; முன்னுரிமையாக.", "first of all", "Operating Machines Related Words", 77,
     "우선 전원을 확인하세요.", "Useon jeonwoneul hwaginhaseyo.", "முதலில் மின்சாரத்தைச் சரிபாருங்கள்.", "First of all, check the power.", "easy"),
    ("이물질", "imuljil", "வெளிப்பொருள்; அந்நியப் பொருள்.", "foreign substance", "Operating Machines Related Words", 77,
     "기계 안에 이물질이 들어갔어요.", "Gigye ane imuljiri deureogasseoyo.", "இயந்திரத்திற்குள் வெளிப்பொருள் சென்றுவிட்டது.", "A foreign substance got inside the machine.", "medium"),
    ("끼다", "kkida", "சிக்கிக்கொள்ளுதல்.", "to get stuck", "Operating Machines Related Words", 77,
     "금속 조각이 기계에 끼었어요.", "Geumsok jogagi gigyee kkieosseoyo.", "உலோகத் துண்டு இயந்திரத்தில் சிக்கிக்கொண்டது.", "A piece of metal got stuck in the machine.", "medium"),
    ("제대로", "jedaero", "சரியாக; முறையாக.", "properly", "Operating Machines Related Words", 77,
     "부품을 제자리에 제대로 끼우세요.", "Bupumeul jejari-e jedaero kkiuseyo.", "பாகத்தை அதன் இடத்தில் சரியாகப் பொருத்துங்கள்.", "Insert the part properly in its place.", "easy"),
    ("점검하다", "jeomgeomhada", "ஆய்வு செய்தல்; சரிபார்த்தல்.", "to inspect", "Operating Machines Related Words", 77,
     "작업 전에 기계를 점검해요.", "Jageop jeone gigyereul jeomgeomhaeyo.", "வேலைக்கு முன் இயந்திரத்தை ஆய்வு செய்கிறோம்.", "Inspect the machine before work.", "medium"),
    ("아무리", "amuri", "எவ்வளவு … என்றாலும்.", "no matter how", "Operating Machines Related Words", 77,
     "아무리 바빠도 안전을 확인해야 해요.", "Amuri bappado anjeoneul hwaginhaeya haeyo.", "எவ்வளவு வேலையாக இருந்தாலும் பாதுகாப்பைச் சரிபார்க்க வேண்டும்.", "No matter how busy you are, you must check safety.", "medium"),
    ("환풍기", "hwanpunggi", "காற்றோட்ட விசிறி.", "ventilator", "Operating Machines Related Words", 77,
     "환풍기를 켜서 작업장 공기를 바꿔요.", "Hwanpunggireul kyeoseo jageopjang gonggireul bakkwoyo.", "காற்றோட்ட விசிறியை இயக்கி வேலைப்பகுதியின் காற்றை மாற்றுகிறோம்.", "Turn on the ventilator to refresh the air in the work area.", "medium"),
    # Page 80: Tools and their Uses (15 illustrated headwords).
    ("공작물을 갈다", "gongjakmureul galda", "வேலைப்பொருளை அரைத்தல்.", "to grind a workpiece", "Tools and their Uses", 80,
     "밀링 머신으로 공작물을 갈아요.", "Milling meosineuro gongjakmureul garayo.", "மில்லிங் இயந்திரத்தால் வேலைப்பொருளை அரைக்கிறோம்.", "Grind the workpiece with a milling machine.", "medium"),
    ("도려내다", "doryeonaeda", "செதுக்கி அகற்றுதல்.", "to carve", "Tools and their Uses", 80,
     "기계로 금속의 필요한 부분을 도려내요.", "Gigyero geumsogui piryohan bubuneul doryeonaeyo.", "இயந்திரத்தால் உலோகத்தின் தேவையான பகுதியைச் செதுக்கி அகற்றுகிறோம்.", "Carve out the needed part of the metal with the machine.", "hard"),
    ("철판을 구부리다", "cheolpaneul guburida", "உலோகத் தகட்டை வளைத்தல்.", "to bend a metal plate", "Tools and their Uses", 80,
     "프레스 기계로 철판을 구부려요.", "Peureseu gigyero cheolpaneul guburyeoyo.", "பிரஸ் இயந்திரத்தால் உலோகத் தகட்டை வளைக்கிறோம்.", "Bend a metal plate with a press machine.", "medium"),
    ("철판을 찍어 내다", "cheolpaneul jjigeo naeda", "உலோகத் தகட்டில் முத்திரையிட்டு வடிவம் வெட்டுதல்.", "to stamp a metal plate", "Tools and their Uses", 80,
     "프레스로 같은 모양의 철판을 찍어 내요.", "Peureseuro gateun moyangui cheolpaneul jjigeo naeyo.", "பிரஸ்ஸால் ஒரே வடிவிலான உலோகத் தகடுகளை முத்திரையிட்டு வெட்டுகிறோம்.", "Stamp out metal plates of the same shape with the press.", "hard"),
    ("밀링 머신", "milling meosin", "மில்லிங் இயந்திரம்.", "milling machine", "Tools and their Uses", 80,
     "이 밀링 머신으로 표면을 다듬어요.", "I milling meosineuro pyomyeoneul dadeumeoyo.", "இந்த மில்லிங் இயந்திரத்தால் மேற்பரப்பைச் செம்மைப்படுத்துகிறோம்.", "We finish the surface with this milling machine.", "medium"),
    ("선반 기계", "seonban gigye", "லேத் இயந்திரம்.", "lathe machine", "Tools and their Uses", 80,
     "선반 기계로 금속 부품을 가공해요.", "Seonban gigyero geumsok bupumeul gagonghaeyo.", "லேத் இயந்திரத்தால் உலோகப் பாகங்களை இயந்திரமாகச் செய்கிறோம்.", "Machine the metal parts with a lathe machine.", "medium"),
    ("프레스 기계", "peureseu gigye", "பிரஸ் இயந்திரம்.", "press machine", "Tools and their Uses", 80,
     "프레스 기계로 금속을 눌러요.", "Peureseu gigyero geumsogeul nulleoyo.", "பிரஸ் இயந்திரத்தால் உலோகத்தை அழுத்துகிறோம்.", "Press the metal with a press machine.", "medium"),
    ("깎다", "kkakda", "செதுக்குதல்; வெட்டி ஒழுங்குபடுத்துதல்.", "to trim", "Tools and their Uses", 80,
     "필요한 만큼 금속을 깎아요.", "Piryohan mankeum geumsogeul kkakkayo.", "தேவையான அளவுக்கு உலோகத்தைச் செதுக்குகிறோம்.", "Trim the metal as much as needed.", "medium"),
    ("압축하다", "apchukhada", "அழுத்திச் சுருக்குதல்.", "to compress", "Tools and their Uses", 80,
     "재료를 기계로 압축해요.", "Jaeryoreul gigyero apchukhaeyo.", "பொருளை இயந்திரத்தால் அழுத்திச் சுருக்குகிறோம்.", "Compress the material with the machine.", "medium"),
    ("자르다", "jareuda", "வெட்டுதல்.", "to cut", "Tools and their Uses", 80,
     "작업 전에 철판을 필요한 크기로 잘라요.", "Jageop jeone cheolpaneul piryohan keugiro jallayo.", "வேலைக்கு முன் உலோகத் தகட்டைத் தேவையான அளவுக்கு வெட்டுகிறோம்.", "Cut the metal plate to the required size before work.", "easy"),
    ("구멍을 내다/뚫다", "gumeongeul naeda/ttulda", "துளையிடுதல்.", "to drill holes", "Tools and their Uses", 80,
     "드릴링머신으로 철판에 구멍을 뚫어요.", "Deurilling meosineuro cheolpane gumeongeul ttureoyo.", "துளையிடும் இயந்திரத்தால் உலோகத் தகட்டில் துளை செய்கிறோம்.", "Drill holes in the metal plate with the drilling machine.", "medium"),
    ("드릴링머신", "deurilling meosin", "துளையிடும் இயந்திரம்.", "drilling machine", "Tools and their Uses", 80,
     "드릴링머신으로 금속판에 구멍을 내요.", "Deurilling meosineuro geumsokpane gumeongeul naeyo.", "துளையிடும் இயந்திரத்தால் உலோகத் தகட்டில் துளை செய்கிறோம்.", "Make holes in the metal plate with a drilling machine.", "medium"),
    ("전동커터기", "jeondong keoteogi", "மின்சார வெட்டுக் கருவி.", "electric cutter", "Tools and their Uses", 80,
     "전동커터기로 얇은 판을 잘라요.", "Jeondong keoteogiro yalbeun paneul jallayo.", "மின்சார வெட்டுக் கருவியால் மெல்லிய தகட்டை வெட்டுகிறோம்.", "Cut a thin plate with an electric cutter.", "medium"),
    ("에어컴프레서", "eeo keompeureseo", "காற்றழுத்தி.", "air compressor", "Tools and their Uses", 80,
     "에어컴프레서로 기계에 공기를 공급해요.", "Eeo keompeureseoro gigyee gonggireul gonggeuphaeyo.", "காற்றழுத்தியால் இயந்திரத்திற்கு காற்றை வழங்குகிறோம்.", "Supply air to the machine with an air compressor.", "medium"),
    ("먼지를 떨다", "meonjireul tteolda", "தூசியைத் தட்டுதல்; அகற்றுதல்.", "to dust off", "Tools and their Uses", 80,
     "작업대의 먼지를 털고 일을 시작해요.", "Jageopdae-ui meonjireul teolgo ireul sijakhaeyo.", "வேலை மேசையின் தூசியைத் தட்டி அகற்றிவிட்டு வேலையைத் தொடங்குகிறோம்.", "Dust off the worktable before starting.", "medium"),
    # Page 80: five terms in the blue related-word strip.
    ("칩", "chip", "உலோகச் சில்லு.", "chip", "Tools and their Uses Related Words", 80,
     "작업 후에는 칩을 깨끗이 치워요.", "Jageop hueneun chibeul kkaekkeusi chiwoyo.", "வேலைக்குப் பிறகு உலோகச் சில்லுகளைச் சுத்தமாக அகற்றுகிறோம்.", "Clean up the chips after work.", "easy"),
    ("도면", "domyeon", "தொழில்நுட்ப வரைபடம்.", "blueprint", "Tools and their Uses Related Words", 80,
     "도면을 보고 치수를 확인해요.", "Domyeoneul bogo chisureul hwaginhaeyo.", "வரைபடத்தைப் பார்த்து அளவுகளைச் சரிபார்க்கிறோம்.", "Check the dimensions using the blueprint.", "medium"),
    ("정확하다", "jeonghwakhada", "துல்லியமானதாக இருத்தல்.", "to be accurate", "Tools and their Uses Related Words", 80,
     "이 기계는 절단이 정확해요.", "I gigyeneun jeoldani jeonghwakhaeyo.", "இந்த இயந்திரத்தின் வெட்டு துல்லியமாக இருக்கிறது.", "This machine cuts accurately.", "medium"),
    ("양", "yang", "அளவு; எண்ணிக்கை.", "quantity", "Tools and their Uses Related Words", 80,
     "오늘은 주문량이 많아요.", "Oneureun jumunryangi manayo.", "இன்று ஆர்டர் அளவு அதிகமாக உள்ளது.", "The order quantity is large today.", "easy"),
    ("낫다", "natda", "சிறந்ததாக இருத்தல்; மேம்பட்டதாக இருத்தல்.", "to be better", "Tools and their Uses Related Words", 80,
     "이 방법이 전보다 나아요.", "I bangbeobi jeonboda nayo.", "இந்த முறை முன்பைவிடச் சிறந்தது.", "This method is better than before.", "medium"),
]

category_tags = {
    "Operating Machines": "machine-operation",
    "Operating Machines Related Words": "machine-operation-related",
    "Tools and their Uses": "tools-and-uses",
    "Tools and their Uses Related Words": "tools-and-uses-related",
}
vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    item_id = f"ch37-v{index:03d}"
    image_path = ASSETS / "vocabulary" / "items" / f"{item_id}.webp"
    if not image_path.is_file():
        raise FileNotFoundError(f"Missing source vocabulary crop: {image_path}")
    vocabulary.append({
        "id": item_id,
        "chapter": 37,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-37/vocabulary/items/{item_id}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-37", category_tags[category]],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 37,
    "slug": "chapter-37",
    "title": "기계 가공",
    "englishTitle": "Machine Processing",
    "description": "Talk about operating machines and ask and answer questions about tools and tasks using -아도/어도 and -자고 하다.",
    "heroImage": "/images/chapter-37/hero-machine-processing.webp",
    "categoryDescriptions": {
        "Operating Machines": "Seventeen illustrated operating-machine terms printed on page 77.",
        "Operating Machines Related Words": "Eight related terms printed in the page 77 blue strip.",
        "Tools and their Uses": "Fifteen illustrated tools and machining actions printed on page 80.",
        "Tools and their Uses Related Words": "Five related terms printed in the page 80 blue strip.",
    },
    "practicePattern": {
        "korean": "전원을 켜도 기계가 작동하지 않아요.",
        "romanization": "Jeonwoneul kyeodo gigega jakdonghaji anayo.",
        "tamilMeaning": "மின்சாரத்தை இயக்கினாலும் இயந்திரம் இயங்கவில்லை.",
        "englishMeaning": "The machine does not work even if I turn on the power.",
        "note": "Korean opening speech bubbles on printed page 76; romanization, Tamil, and English are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "even-if-ado-eodo",
            "koreanPattern": "-아도/어도",
            "tamilTitle": "எதிர்பார்ப்புக்கு மாறான விளைவைச் சொல்லும் -아도/어도",
            "beginnerSummaryTamil": "வினைச்சொல் அல்லது பெயரடையுடன் -아도/어도 சேர்த்து, முந்தைய கருத்திலிருந்து எதிர்பார்க்கப்படும் விளைவுக்கு மாறான நிலையைச் சொல்லலாம்.",
            "rules": [
                {
                    "titleTamil": "ㅏ அல்லது ㅗ உயிருடன் முடியும் வேர்கள்",
                    "formula": "ㅏ·ㅗ → -아도 · 자다 → 자도",
                    "explanationTamil": "வினை அல்லது பெயரடை வேர் ㅏ அல்லது ㅗ உயிரில் முடிந்தால் -아도 சேர்க்கவும்.",
                },
                {
                    "titleTamil": "பிற உயிரெழுத்துகள்",
                    "formula": "பிற உயிர்கள் → -어도 · 쉬다 → 쉬어도",
                    "explanationTamil": "மற்ற உயிரெழுத்துகளில் முடியும் வேர்களுக்கு -어도 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "하다 வினைச்சொற்கள்",
                    "formula": "하다 → -해도 · 일하다 → 일해도",
                    "explanationTamil": "하다 வினைச்சொற்களில் 하다 பகுதி 해도 என மாறுகிறது.",
                },
            ],
            "examples": [
                {
                    "korean": "잔업 후에는 늦잠을 자도 피곤해요.",
                    "romanization": "Janeop hueneun neutjameul jado pigonhaeyo.",
                    "tamilMeaning": "கூடுதல் வேலையின் பிறகு தாமதமாக எழுந்தாலும் சோர்வாக இருக்கிறேன்.",
                    "source": "textbook",
                    "sourcePage": 78,
                },
                {
                    "korean": "버튼을 눌러도 작동하지 않아서 수리를 맡겼습니다.",
                    "romanization": "Beoteuneul nulleodo jakdonghaji anaseo surireul matgyeotseumnida.",
                    "tamilMeaning": "பொத்தானை அழுத்தினாலும் இயங்காததால் பழுதுபார்க்க ஒப்படைத்தேன்.",
                    "source": "textbook",
                    "sourcePage": 78,
                },
                {
                    "korean": "작업이 끝나면 피곤해도 작업장 정리를 해야 해요.",
                    "romanization": "Jageobi kkeunnamyeon pigonhaedo jageopjang jeongrireul haeya haeyo.",
                    "tamilMeaning": "வேலை முடிந்ததும் சோர்வாக இருந்தாலும் வேலைப்பகுதியை ஒழுங்குபடுத்த வேண்டும்.",
                    "source": "textbook",
                    "sourcePage": 78,
                },
            ],
            "tipTamil": "-아도/어도 வினைச்சொற்களுடனும் பெயரடைகளுடனும் பயன்படுகிறது; எதிர்பார்ப்புக்கு மாறான விளைவை இணைக்கிறது.",
            "sourcePages": [78],
        },
        {
            "id": "reported-suggestion-jago-hada",
            "koreanPattern": "-자고 하다",
            "tamilTitle": "பிறர் ஒன்றாகச் செய்ய முன்மொழிந்ததைத் தெரிவிக்கும் -자고 하다",
            "beginnerSummaryTamil": "வேறொருவர் ஒன்றாகச் செய்ய முன்மொழிந்த செயலைப் பிறரிடம் தெரிவிக்க, வினைச்சொல் வேருடன் -자고 하다 சேர்க்கப்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "ஒன்றாகச் செய்யும் முன்மொழிவைத் தெரிவிப்பது",
                    "formula": "동사 어간 + -자고 하다 · 하다 → 하자고 하다",
                    "explanationTamil": "மற்றொருவர் ‘செய்வோம்’ என்று கூறிய முன்மொழிவைச் சொல்ல வினைச்சொல்லுடன் -자고 하다 சேர்க்கவும்.",
                },
            ],
            "examples": [
                {
                    "korean": "민민아웅 씨가 오늘 저녁에 같이 퇴근하자고 했어요.",
                    "romanization": "Minminaung ssiga oneul jeonyeoge gachi toegeunhajago haesseoyo.",
                    "tamilMeaning": "இன்று மாலை ஒன்றாக வேலை முடித்து வீட்டிற்குச் செல்லலாம் என்று மின் மின் ஆங் கூறினார்.",
                    "source": "textbook",
                    "sourcePage": 81,
                },
                {
                    "korean": "프엉 씨가 오전에 작업이 끝나면 같이 점심을 먹자고 했어요.",
                    "romanization": "Peuong ssiga jeoneone jageobi kkeunnamyeon gachi jeomsimeul meokjago haesseoyo.",
                    "tamilMeaning": "காலையில் வேலை முடிந்ததும் ஒன்றாக மதிய உணவு சாப்பிடலாம் என்று புவாங் கூறினார்.",
                    "source": "textbook",
                    "sourcePage": 81,
                },
                {
                    "korean": "반장님께서 다음 주에 회식을 하자고 하셨어요.",
                    "romanization": "Banjangnimkkeseo daeum jue hoesigeul hajago hasyeosseoyo.",
                    "tamilMeaning": "அடுத்த வாரம் குழுவாக உணவருந்தலாம் என்று மேற்பார்வையாளர் கூறினார்.",
                    "source": "textbook",
                    "sourcePage": 81,
                },
            ],
            "tipTamil": "முன்மொழிவின் உள்ளடக்கத்தில் வினைச்சொல் மட்டும் வருகிறது; அதைச் சொன்ன நபர் வாக்கியத்தில் தெரிவிக்கப்படுகிறார்.",
            "sourcePages": [81],
        },
    ],
    "source": {
        "file": "37.pdf (user-provided source)",
        "pages": "Printed pages 76–85",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 76–85. The opener and objectives, all four vocabulary groups and their exercises, both grammar lessons and exercises, both conversations and speaking prompts, pronunciation rule and six examples, useful expression, Korea’s Home Appliances article and graph, unmarked self-assessment, five reading questions, five listening questions, and all five printed listening-script items are represented in the source-book sidecar. Source-page scans and source-derived WebP illustrations are local. Printed English is kept separate from supplementary Tamil translations, romanization, and guided-practice examples.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(76, 86)),
        "limitations": [
            "Tracks 208, 209, 210, 211, and 212 are printed in the supplied pages. No playable recordings were supplied or found in the repository media assets or user-upload directory, so each is marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. All workbook blanks, matching tasks, reading and listening choices, and the three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are filled.",
            "Tamil meanings and translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Operating Machines",
        "Operating Machines Related Words",
        "Tools and their Uses",
        "Tools and their Uses Related Words",
    ],
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 76,
    text("기계 가공", "Machine Processing", learnerTamil="இயந்திர செயலாக்கம்"),
    [
        block("chapter-opening", "chapter-intro", text("기계 가공", "Machine Processing", learnerTamil="இயந்திர செயலாக்கம்"), 1, 76,
            illustration=illustration("hero-machine-processing.webp", "The printed chapter-opening photograph of a CNC machine processing a metal workpiece."),
            paragraphs=[
                text("문법: -아도/어도 · -자고 하다", learnerEnglish="Grammar: -아도/어도 · -자고 하다", learnerTamil="இலக்கணம்: -아도/어도 · -자고 하다"),
                text("어휘: 기계 작동 관련 어휘 · 기구와 용도 관련 어휘", learnerEnglish="Vocabulary: Operating Machines · Tools and their Uses", learnerTamil="சொற்கள்: இயந்திர இயக்கம் · கருவிகளும் அவற்றின் பயன்பாடுகளும்"),
                text("문화와 정보: 한국의 가전제품", learnerEnglish="Culture & Information: Korea’s Home Appliances", learnerTamil="கலாச்சாரத் தகவல்: கொரியாவின் வீட்டு மின்சாதனங்கள்"),
            ],
            examples=[
                text("무슨 일이에요?", learnerEnglish="What happened?", learnerTamil="என்ன நடந்தது?"),
                text("전원을 켜도 기계가 작동하지 않아요.", learnerEnglish="The machine does not work even if I turn on the power.", learnerTamil="மின்சாரத்தை இயக்கினாலும் இயந்திரம் இயங்கவில்லை."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 76,
            paragraphs=[
                text("기계 작동 방법에 대해 말할 수 있다.", "Can talk about how to operate a machine.", learnerTamil="இயந்திரத்தை இயக்கும் முறை பற்றி பேச முடியும்."),
                text("기구와 작업에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about tools and tasks.", learnerTamil="கருவிகள் மற்றும் பணிகள் பற்றி கேள்வி கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 77,
    text("어휘 1 · 기계 작동", "Vocabulary 1 · Operating Machines", learnerTamil="சொற்கள் 1 · இயந்திர இயக்கம்"),
    [
        block("operating-machines-vocabulary", "vocabulary", text("기계 작동 관련 어휘", "Operating Machines", learnerTamil="இயந்திர இயக்கம் தொடர்பான சொற்கள்"), 2, 77,
            illustration=illustration("vocabulary/operating-machines.webp", "Printed page 77 Operating Machines vocabulary spread with seventeen illustrated headwords."),
            vocabularyIds=[f"ch37-v{index:03d}" for index in range(1, 18)]),
        block("operating-machines-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 77,
            source_note="These eight Korean terms and printed English glosses appear in the blue related-word strip; they have no separate pictograms.",
            illustration=illustration("vocabulary/operating-machines-related-words.webp", "Printed page 77 blue related-word strip, preserved locally."),
            vocabularyIds=[f"ch37-v{index:03d}" for index in range(18, 26)]),
        block("operating-machines-conversation-exercise", "activity", text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 2, 77,
            activities=[activity("operating-machines-picture-conversations", "open-response",
                text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("operating-machines-dialogue-1", text("(1) 가: 뭐 하고 있어요?\n나: ____________________고 있어요.", learnerEnglish="(1) A: What are you doing? B: I am ____________________.", learnerTamil="(1) அ: என்ன செய்கிறீர்கள்? ஆ: ____________________.")),
                    question("operating-machines-dialogue-2", text("(2) 가: 이 기계는 어떻게 작동해요?\n나: ____________________아야/어야 돼요.", learnerEnglish="(2) A: How does this machine work? B: You have to ____________________.", learnerTamil="(2) அ: இந்த இயந்திரம் எப்படி இயங்குகிறது? ஆ: ____________________ வேண்டும்.")),
                    question("operating-machines-dialogue-3", text("(3) 가: 이 기계는 어떻게 작동해요?\n나: ____________________아야/어야 돼요.", learnerEnglish="(3) A: How does this machine work? B: You have to ____________________.", learnerTamil="(3) அ: இந்த இயந்திரம் எப்படி இயங்குகிறது? ஆ: ____________________ வேண்டும்.")),
                    question("operating-machines-dialogue-4", text("(4) 가: 뭐 하고 있어요?\n나: ____________________고 있어요.", learnerEnglish="(4) A: What are you doing? B: I am ____________________.", learnerTamil="(4) அ: என்ன செய்கிறீர்கள்? ஆ: ____________________.")),
                ],
                note="The four picture-based dialogue blanks remain unanswered.",
                illustration_obj=illustration("practice/operating-machines-conversation-practice.webp", "Printed page 77 picture-based dialogue exercise with four unanswered blanks."))]),
    ]))

pages.append(page(3, 78,
    text("문법 1 · -아도/어도", "Grammar 1 · -아도/어도", learnerTamil="இலக்கணம் 1 · -아도/어도"),
    [
        block("even-if-grammar", "grammar", text("-아도/어도", "Grammar 1 · -아도/어도", learnerTamil="எதிர்பார்ப்புக்கு மாறான விளைவைக் குறிக்கும் -아도/어도"), 3, 78,
            illustration=illustration("grammar/even-if-pattern.webp", "Printed page 78 -아도/어도 explanation, conjugation table, and three examples."),
            paragraphs=[
                text("‘-아도/어도’는 동사, 형용사에 붙어 뒤의 내용이 앞의 내용을 바탕으로 한 기대에 어긋남을 나타낸다.", "‘-아도/어도’ is attached to a verb or adjective to express that the following content goes against the expectations of the preceding content.", learnerTamil="‘-아도/어도’ வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, முந்தைய கருத்திலிருந்து எதிர்பார்க்கப்படும் விளைவுக்கு மாறான நிலையைச் சொல்கிறது."),
                text("ㅏ, ㅗ → -아도 · 자다 → 자도", learnerEnglish="With ㅏ or ㅗ: -아도 · 자다 → 자도", learnerTamil="ㅏ அல்லது ㅗ உயிரில் முடிந்தால் -아도 சேர்க்கப்படுகிறது."),
                text("ㅓ, ㅜ, ㅣ, ... → -어도 · 쉬다 → 쉬어도", learnerEnglish="With other vowels: -어도 · 쉬다 → 쉬어도", learnerTamil="பிற உயிரெழுத்துகளில் முடிந்தால் -어도 சேர்க்கப்படுகிறது."),
                text("-하다 → -해도 · 일하다 → 일해도", learnerEnglish="-하다 → -해도 · 일하다 → 일해도", learnerTamil="하다 வினைச்சொற்களில் -해도 பயன்படுத்தப்படுகிறது."),
            ],
            examples=[
                text("잔업 후에는 늦잠을 자도 피곤해요.", learnerEnglish="Even if I sleep in after overtime, I am tired.", learnerTamil="கூடுதல் வேலையின் பிறகு தாமதமாக எழுந்தாலும் சோர்வாக இருக்கிறேன்."),
                text("버튼을 눌러도 작동하지 않아서 수리를 맡겼습니다.", learnerEnglish="Even when I pressed the button, it did not work, so I had it repaired.", learnerTamil="பொத்தானை அழுத்தினாலும் இயங்காததால் பழுதுபார்க்க ஒப்படைத்தேன்."),
                text("작업이 끝나면 피곤해도 작업장 정리를 해야 해요.", learnerEnglish="When the work is done, you have to tidy the work area even if you are tired.", learnerTamil="வேலை முடிந்ததும் சோர்வாக இருந்தாலும் வேலைப்பகுதியை ஒழுங்குபடுத்த வேண்டும்."),
            ]),
        block("even-if-sentence-exercise", "activity", text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 78,
            illustration=illustration("grammar/even-if-sentence-practice.webp", "Printed page 78 -아도/어도 word-bank exercise with four unanswered sentences."),
            activities=[activity("even-if-word-bank-sentences", "open-response",
                text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியான தெரிவுகளைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("전원을 켜다", learnerEnglish="to turn on the power", learnerTamil="மின்சாரத்தை இயக்குதல்"),
                    text("여러 번 읽다", learnerEnglish="to read several times", learnerTamil="பல முறை வாசித்தல்"),
                    text("계속 전화하다", learnerEnglish="to keep calling", learnerTamil="தொடர்ந்து தொலைபேசி செய்தல்"),
                    text("오랫동안 환기를 하다", learnerEnglish="to ventilate for a long time", learnerTamil="நீண்ட நேரம் காற்றோட்டம் செய்தல்"),
                ],
                questions=[
                    question("even-if-sentence-1", text("(1) 늦은 밤이라서 ____________________ 받지 않아요.", learnerEnglish="(1) It is late at night, so I do not answer ____________________.", learnerTamil="(1) இரவு மிகவும் தாமதமாக இருப்பதால் ____________________ பதிலளிக்கவில்லை.")),
                    question("even-if-sentence-2", text("(2) ____________________ 기계가 작동되지 않으면 점검을 하세요.", learnerEnglish="(2) If the machine still does not work ____________________, inspect it.", learnerTamil="(2) ____________________ இயந்திரம் இயங்கவில்லை என்றால் அதைச் சரிபாருங்கள்.")),
                    question("even-if-sentence-3", text("(3) 한국어 실력이 부족해서 설명서를 ____________________ 이해하지 못했어요.", learnerEnglish="(3) My Korean is not good enough, so I could not understand the manual ____________________.", learnerTamil="(3) கொரிய மொழித் திறன் குறைவாக இருப்பதால் கையேட்டை ____________________ புரிந்துகொள்ள முடியவில்லை.")),
                    question("even-if-sentence-4", text("(4) 환풍기를 안 켜서 ____________________ 냄새가 없어지지 않아요.", learnerEnglish="(4) The ventilator is off, so the smell does not go away ____________________.", learnerTamil="(4) காற்றோட்ட விசிறியை இயக்காததால் ____________________ நாற்றம் மறையவில்லை.")),
                ],
                note="The word bank is printed; all four sentence blanks remain unanswered.")]),
        block("even-if-speaking-practice", "activity", text("그림을 보고 [보기]와 같이 대화해 보세요.", "Look at the pictures and practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து உரையாடிப் பயிற்சி செய்யுங்கள்."), 3, 78,
            illustration=illustration("grammar/even-if-speaking-practice.webp", "Printed page 78 speaking practice with one completed example and four unanswered picture cues."),
            examples=[text("가: 무슨 문제가 있어요?\n나: 스위치를 올려도 작동이 안 돼요.", learnerEnglish="A: What is the problem? B: It does not work even when I turn up the switch.", learnerTamil="அ: என்ன பிரச்சினை? ஆ: சுவிட்சை மேலே உயர்த்தினாலும் இயங்கவில்லை.")],
            activities=[activity("even-if-picture-speaking-cues", "speaking",
                text("그림을 보고 [보기]와 같이 대화해 보세요.", "Look at the pictures and practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("(1) 전원을 끄다 / 기계가 멈추지 않다", learnerEnglish="(1) Turn off the power / the machine does not stop", learnerTamil="(1) மின்சாரத்தை அணைத்தல் / இயந்திரம் நிற்கவில்லை"),
                    text("(2) 버튼을 누르다 / 전원이 안 켜지다", learnerEnglish="(2) Press the button / the power does not come on", learnerTamil="(2) பொத்தானை அழுத்துதல் / மின்சாரம் இயங்கவில்லை"),
                    text("(3) 창문을 열다 / 냄새가 나다", learnerEnglish="(3) Open the window / there is a smell", learnerTamil="(3) ஜன்னலைத் திறத்தல் / நாற்றம் வருகிறது"),
                    text("(4) 일이 많아 바쁘다 / 기계를 꼼꼼하게 점검해야 되다", learnerEnglish="(4) Be busy with a lot of work / carefully inspect the machine", learnerTamil="(4) வேலை அதிகமாக இருப்பதால் பிஸியாக இருத்தல் / இயந்திரத்தை நன்றாக ஆய்வு செய்ய வேண்டும்"),
                ],
                note="The four speaking cues remain prompts; no sample answers are added.")]),
    ]))

pages.append(page(4, 79,
    text("대화 1 · 기계 작동", "Conversation 1", learnerTamil="உரையாடல் 1 · இயந்திர இயக்கம்"),
    [
        block("machine-stoppage-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 79,
            illustration=illustration("conversation/machine-stoppage-dialogue.webp", "Printed page 79 conversation about a machine that repeatedly stops and the need to inspect it before work."),
            audio={"track": 208, "status": "unavailable", "note": "No playable recording was supplied or found in the repository media assets or user-upload directory. No generated speech is presented as textbook audio."},
            dialogue=[
                {"speaker": "마 두", "speakerEnglish": "Ma Du", "lines": [text("반장님, 기계가 자꾸 멈춰서 작업이 많이 밀렸어요.", "Banjangnim, the machine keeps stopping, so it's delaying the work a lot.", learnerTamil="மேற்பார்வையாளரே, இயந்திரம் அடிக்கடி நின்றுவிடுவதால் வேலை மிகவும் தாமதமாகிறது.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("어제까지는 괜찮았는데 갑자기 왜요? 우선 전원부터 끄세요.", "It was fine only yesterday. What happened? First, turn off the power.", learnerTamil="நேற்று வரை நன்றாக இருந்ததே; திடீரென்று என்ன ஆனது? முதலில் மின்சாரத்தை அணையுங்கள்.")]},
                {"speaker": "마 두", "speakerEnglish": "Ma Du", "lines": [text("오전에는 문제가 없었는데 오후 작업 때부터 작동이 잘 안 돼요.", "There was no problem in the morning, but since the afternoon, the machine hasn’t been working well.", learnerTamil="காலையில் பிரச்சினை இல்லை; பிற்பகல் வேலையிலிருந்து சரியாக இயங்கவில்லை.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("아, 여기에 이물질이 껴 있네요. 작업 전에 점검 안 했어요?", "Ah, there’s some foreign substance stuck here. Didn’t you inspect it before starting work?", learnerTamil="ஆ, இங்கே வெளிப்பொருள் சிக்கியிருக்கிறது. வேலைக்கு முன் ஆய்வு செய்யவில்லையா?")]},
                {"speaker": "마 두", "speakerEnglish": "Ma Du", "lines": [text("죄송합니다. 오늘은 작업할 게 많아서 제대로 점검을 못 했어요.", "Sorry. There’s so much work today that I couldn’t inspect it properly.", learnerTamil="மன்னிக்கவும். இன்று வேலை அதிகமாக இருந்ததால் சரியாக ஆய்வு செய்யவில்லை.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("아무리 바빠도 작업 전에 꼼꼼하게 점검해야 돼요. 잘못하면 사고가 날 수 있어요.", "No matter how busy you are, you need to inspect the machine thoroughly before starting. Otherwise, it could lead to an accident.", learnerTamil="எவ்வளவு பிஸியாக இருந்தாலும் வேலையைத் தொடங்கும் முன் கவனமாக ஆய்வு செய்ய வேண்டும். தவறினால் விபத்து ஏற்படலாம்.")]},
            ]),
        block("machine-stoppage-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 79,
            illustration=illustration("practice/machine-stoppage-answer-me.webp", "Printed page 79 Answer Me box with two unanswered questions about the machine-stopping conversation."),
            activities=[activity("machine-stoppage-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("machine-stoppage-question-1", text("기계는 언제부터 작동이 안 돼요?", "Since when did the machine stop working?", learnerTamil="இயந்திரம் எப்போதிலிருந்து இயங்கவில்லை?")),
                    question("machine-stoppage-question-2", text("기계는 왜 작동이 안 돼요?", "Why is the machine not working?", learnerTamil="இயந்திரம் ஏன் இயங்கவில்லை?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("machine-stoppage-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 79,
            illustration=illustration("practice/machine-stoppage-speaking.webp", "Printed page 79 speaking practice with an example dialogue and two expression cue sets."),
            examples=[text("가: 푸팟 씨, 일 다 끝났어요?\n나: 아니요, 기계에 문제가 생겨서 작업을 못 하고 있어요.\n가: 전원을 확인했어요?\n나: 네, 전원을 켜도 작동이 안 돼요.", learnerEnglish="A: Phuphat, have you finished all the work? B: No, I can’t work because there is a problem with the machine. A: Did you check the power? B: Yes. It still does not work even when I turn on the power.", learnerTamil="அ: பூபாட், எல்லா வேலையும் முடித்துவிட்டீர்களா? ஆ: இல்லை, இயந்திரத்தில் பிரச்சினை இருப்பதால் வேலை செய்ய முடியவில்லை. அ: மின்சாரத்தைச் சரிபார்த்தீர்களா? ஆ: ஆம், இயக்கினாலும் இயங்கவில்லை.")],
            activities=[activity("machine-stoppage-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("기계에 문제가 생기다, 전원을 확인하다, 전원을 켜다", learnerTamil="இயந்திரத்தில் பிரச்சினை ஏற்படுதல்; மின்சாரத்தைச் சரிபார்த்தல்; மின்சாரத்தை இயக்குதல்"),
                    text("기계가 멈추다, 기계를 점검하다, 이물질을 없애다", learnerTamil="இயந்திரம் நிற்றல்; இயந்திரத்தை ஆய்வு செய்தல்; வெளிப்பொருளை அகற்றுதல்"),
                ],
                note="The source example dialogue is preserved; the cue sets are practice prompts.")]),
        block("cluster-tensing-pronunciation", "pronunciation", text("발음 · 된소리되기", "PRONUNCIATION", learnerTamil="உச்சரிப்பு · வலியொலியாக மாறுதல்"), 4, 79,
            illustration=illustration("pronunciation/cluster-tensing-pattern.webp", "Printed page 79 pronunciation rule for final ㄺ, ㄼ clusters followed by ㄱ, ㄷ, ㅂ, ㅅ, or ㅈ, with six examples."),
            audio={"track": 209, "status": "unavailable", "note": "No playable recording was supplied or found in the repository media assets or user-upload directory. No generated speech is presented as textbook audio."},
            paragraphs=[text("받침 ‘ㄺ, ㄼ’ 뒤에 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’가 연결되는 경우, 겹자음 중 뒤의 것만 발음하고 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’는 된소리로 발음한다.", "When ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ follows the final clusters ‘ㄺ, ㄼ’, only the second consonant of the cluster is pronounced, and ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ are pronounced as tense sounds.", learnerTamil="받침 ㄺ அல்லது ㄼ-க்கு பின் ㄱ, ㄷ, ㅂ, ㅅ, ㅈ வந்தால், கூட்டெழுத்தின் இரண்டாவது மெய் மட்டும் ஒலிக்கும்; தொடர்ந்து வரும் மெய் வலியொலியாக உச்சரிக்கப்படும்.")],
            examples=[
                text("(1) 닭고기[닥꼬기] · 흙바닥[흑빠닥] · 맑다[막따]", learnerTamil="(1) 닭고기, 흙바닥, 맑다 — அச்சிடப்பட்ட உச்சரிப்பு வடிவங்கள்."),
                text("(2) 젊지[점찌] · 삶다[삼따] · 닮고[담꼬]", learnerTamil="(2) 젊지, 삶다, 닮고 — அச்சிடப்பட்ட உச்சரிப்பு வடிவங்கள்."),
            ]),
    ]))

pages.append(page(5, 80,
    text("어휘 2 · 기구와 용도", "Vocabulary 2 · Tools and their Uses", learnerTamil="சொற்கள் 2 · கருவிகளும் அவற்றின் பயன்பாடுகளும்"),
    [
        block("tools-and-uses-vocabulary", "vocabulary", text("기구와 용도 관련 어휘", "Tools and their Uses", learnerTamil="கருவிகளும் அவற்றின் பயன்பாடுகளும் தொடர்பான சொற்கள்"), 5, 80,
            illustration=illustration("vocabulary/tools-and-their-uses.webp", "Printed page 80 Tools and their Uses vocabulary spread with machine types, machining operations, and tools."),
            vocabularyIds=[f"ch37-v{index:03d}" for index in range(26, 41)]),
        block("tools-and-uses-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 80,
            source_note="These five Korean terms and printed English glosses appear in the blue related-word strip.",
            illustration=illustration("vocabulary/tools-related-words.webp", "Printed page 80 blue related-word strip, preserved locally."),
            vocabularyIds=[f"ch37-v{index:03d}" for index in range(41, 46)]),
        block("tools-and-uses-matching-exercise", "activity", text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்."), 5, 80,
            illustration=illustration("practice/tools-related-matching.webp", "Printed page 80 matching activity with four tool names and four uses; no connections are drawn."),
            activities=[activity("tools-and-uses-matching", "matching",
                text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்."),
                prompt_items=[
                    text("선반 기계", learnerEnglish="lathe machine", learnerTamil="லேத் இயந்திரம்"),
                    text("프레스 기계", learnerEnglish="press machine", learnerTamil="பிரஸ் இயந்திரம்"),
                    text("드릴링머신", learnerEnglish="drilling machine", learnerTamil="துளையிடும் இயந்திரம்"),
                    text("에어컴프레서", learnerEnglish="air compressor", learnerTamil="காற்றழுத்தி"),
                    text("먼지를 털어요.", learnerEnglish="dust off", learnerTamil="தூசியைத் தட்டுங்கள்."),
                    text("공작물을 갈아요.", learnerEnglish="grind a workpiece", learnerTamil="வேலைப்பொருளை அரையுங்கள்."),
                    text("구멍을 뚫어요.", learnerEnglish="drill holes", learnerTamil="துளையிடுங்கள்."),
                    text("철판을 구부려요.", learnerEnglish="bend a metal plate", learnerTamil="உலோகத் தகட்டை வளையுங்கள்."),
                ],
                note="The source presents two matching columns in this order; no matches are drawn or supplied.")]),
    ]))

pages.append(page(6, 81,
    text("문법 2 · -자고 하다", "Grammar 2 · -자고 하다", learnerTamil="இலக்கணம் 2 · -자고 하다"),
    [
        block("reported-suggestion-grammar", "grammar", text("-자고 하다", "Grammar 2 · -자고 하다", learnerTamil="பிறர் முன்மொழிந்த செயலைத் தெரிவிக்கும் -자고 하다"), 6, 81,
            illustration=illustration("grammar/suggestion-reporting-pattern.webp", "Printed page 81 -자고 하다 explanation and three completed examples."),
            paragraphs=[text("‘-자고 하다’는 동사에 붙여 다른 사람이 함께 하자고 요청한 내용을 전달할 때 사용한다.", "‘-자고 하다’ is attached to a verb when relaying a suggestion made by someone else to do something together.", learnerTamil="மற்றொருவர் ஒன்றாகச் செய்ய முன்மொழிந்ததைத் தெரிவிக்க வினைச்சொல்லுடன் ‘-자고 하다’ சேர்க்கப்படுகிறது.")],
            examples=[
                text("민민아웅 씨가 오늘 저녁에 같이 퇴근하자고 했어요.", learnerEnglish="Min Min Aung said that we should leave work together this evening.", learnerTamil="இன்று மாலை ஒன்றாக வேலை முடித்து வீட்டிற்குச் செல்லலாம் என்று மின் மின் ஆங் கூறினார்."),
                text("프엉 씨가 오전에 작업이 끝나면 같이 점심을 먹자고 했어요.", learnerEnglish="Phuong said we should have lunch together when the morning work is finished.", learnerTamil="காலையில் வேலை முடிந்ததும் ஒன்றாக மதிய உணவு சாப்பிடலாம் என்று புவாங் கூறினார்."),
                text("반장님께서 다음 주에 회식을 하자고 하셨어요.", learnerEnglish="The foreman said we should have a group dinner next week.", learnerTamil="அடுத்த வாரம் குழுவாக உணவருந்தலாம் என்று மேற்பார்வையாளர் கூறினார்."),
            ]),
        block("reported-suggestion-sentence-exercise", "activity", text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."), 6, 81,
            illustration=illustration("grammar/suggestion-sentence-practice.webp", "Printed page 81 sentence transformation exercise with one completed example and four unanswered prompts."),
            examples=[text("마두: 같이 작업장을 청소합시다. → 마두 씨가 같이 작업장을 청소하자고 했어요.", learnerEnglish="Ma Du: Let’s clean the work area together. → Ma Du said we should clean the work area together.", learnerTamil="மா டு: வேலைப்பகுதியை ஒன்றாகச் சுத்தம் செய்வோம். → மா டு வேலைப்பகுதியை ஒன்றாகச் சுத்தம் செய்யலாம் என்று கூறினார்.")],
            activities=[activity("reported-suggestion-sentence-changes", "open-response",
                text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."),
                questions=[
                    question("reported-suggestion-change-1", text("(1) 칼로: 작업 전에 기계를 점검합시다.\n→ ________________________________________________.", learnerEnglish="(1) Carlo: Let’s inspect the machine before work. → ________________________________________________.", learnerTamil="(1) கார்லோ: வேலைக்கு முன் இயந்திரத்தை ஆய்வு செய்வோம். → ________________________________________________.")),
                    question("reported-suggestion-change-2", text("(2) 아궁: 안전 교육을 같이 들읍시다.\n→ ________________________________________________.", learnerEnglish="(2) Agung: Let’s attend the safety training together. → ________________________________________________.", learnerTamil="(2) அகுங்: பாதுகாப்புப் பயிற்சியை ஒன்றாகக் கேட்போம். → ________________________________________________.")),
                    question("reported-suggestion-change-3", text("(3) 다라: 공구를 사용한 후에 제자리에 둡시다.\n→ ________________________________________________.", learnerEnglish="(3) Dara: Let’s put the tools back after using them. → ________________________________________________.", learnerTamil="(3) தாரா: கருவிகளைப் பயன்படுத்திய பிறகு அவற்றின் இடத்தில் வைப்போம். → ________________________________________________.")),
                    question("reported-suggestion-change-4", text("(4) 반장님: 작업할 때는 창문을 열어서 환기합시다.\n→ ________________________________________________.", learnerEnglish="(4) Foreman: Let’s open the window for ventilation while working. → ________________________________________________.", learnerTamil="(4) மேற்பார்வையாளர்: வேலை செய்யும்போது ஜன்னலைத் திறந்து காற்றோட்டம் செய்வோம். → ________________________________________________.")),
                ],
                note="The printed model is completed; all four sentence transformations remain unanswered.")]),
        block("reported-suggestion-conversation-exercise", "activity", text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 81,
            illustration=illustration("grammar/suggestion-conversation-practice.webp", "Printed page 81 conversation exercise with one completed example and four unanswered blanks."),
            examples=[text("가: 유수프 씨가 뭐라고 했어요?\n나: 한 시부터 작업을 시작하자고 했어요. (한 시부터 작업을 시작하다)", learnerEnglish="A: What did Yusuf say? B: He said we should start work at one o’clock. (start work at one o’clock)", learnerTamil="அ: யூசுப் என்ன சொன்னார்? ஆ: ஒரு மணியிலிருந்து வேலையைத் தொடங்கலாம் என்று கூறினார். (ஒரு மணியிலிருந்து வேலையைத் தொடங்குதல்)")],
            activities=[activity("reported-suggestion-conversation-blanks", "open-response",
                text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("reported-suggestion-conversation-1", text("(1) 가: 공장장님이 뭐라고 하셨어요?\n나: 주문해야 되니까 ________________________________. (창고에 가서 필요한 공구를 조사하다)", learnerEnglish="(1) A: What did the factory manager say? B: Since we need to order, ________________________________. (go to the warehouse and check the tools needed)", learnerTamil="(1) அ: தொழிற்சாலை மேலாளர் என்ன சொன்னார்? ஆ: ஆர்டர் செய்ய வேண்டியதால் ________________________________. (கிடங்கிற்குச் சென்று தேவையான கருவிகளைச் சரிபார்த்தல்)")),
                    question("reported-suggestion-conversation-2", text("(2) 가: 유진 씨가 뭐라고 했어요?\n나: 위험하니까 ________________________________. (기계 주변에 있는 칩을 정리하다)", learnerEnglish="(2) A: What did Yujin say? B: Because it is dangerous, ________________________________. (clear away the chips around the machine)", learnerTamil="(2) அ: யூஜின் என்ன சொன்னார்? ஆ: ஆபத்தாக இருப்பதால் ________________________________. (இயந்திரத்தைச் சுற்றியுள்ள சில்லுகளை அகற்றுதல்)")),
                    question("reported-suggestion-conversation-3", text("(3) 가: 반장님이 뭐라고 하셨어요?\n나: 주문이 많이 들어왔으니까 ________________________________. (오늘 야근을 하다)", learnerEnglish="(3) A: What did the foreman say? B: Since many orders came in, ________________________________. (work overtime today)", learnerTamil="(3) அ: மேற்பார்வையாளர் என்ன சொன்னார்? ஆ: நிறைய ஆர்டர்கள் வந்ததால் ________________________________. (இன்று கூடுதல் நேரம் வேலை செய்தல்)")),
                    question("reported-suggestion-conversation-4", text("(4) 가: 프엉 씨를 만났어요?\n나: 아니요, 오늘은 시간이 없으니까 ________________________________. (내일 만나다)", learnerEnglish="(4) A: Did you meet Phuong? B: No, since there is no time today, ________________________________. (meet tomorrow)", learnerTamil="(4) அ: புவாங்கைச் சந்தித்தீர்களா? ஆ: இல்லை, இன்று நேரமில்லாததால் ________________________________. (நாளைச் சந்தித்தல்)")),
                ],
                note="The printed model is completed; all four conversation blanks remain unanswered.")]),
    ]))

pages.append(page(7, 82,
    text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"),
    [
        block("drilling-machine-conversation", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 82,
            illustration=illustration("conversation/drilling-machine-dialogue.webp", "Printed page 82 conversation comparing a milling machine and drilling machine for making holes in metal plates."),
            audio={"track": 210, "status": "unavailable", "note": "No playable recording was supplied or found in the repository media assets or user-upload directory. No generated speech is presented as textbook audio."},
            dialogue=[
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("아궁 씨, 반장님이 오후에 철판에 구멍 뚫는 작업을 하자고 하셨어요. 여기 이 도면을 보고 구멍 좀 뚫어 주세요.", "Agung, the banjangnim said we should work on drilling holes in the metal plate this afternoon. Could you look at this blueprint and drill the holes?", learnerTamil="அகுங், இன்று பிற்பகல் உலோகத் தகட்டில் துளையிடலாம் என்று மேற்பார்வையாளர் கூறினார். இந்த வரைபடத்தைப் பார்த்து துளையிடுங்கள்." )]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("네, 알겠습니다. 밀링 머신으로 하면 되지요?", "Yes, understood. I should use the milling machine, right?", learnerTamil="சரி, புரிந்தது. மில்லிங் இயந்திரத்தைப் பயன்படுத்தலாம்தானே?")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("이건 밀링 머신보다 드릴링머신으로 하는 게 좋을 거예요.", "It’s better to use the drilling machine for this job than the milling machine.", learnerTamil="இந்த வேலைக்கு மில்லிங் இயந்திரத்தைவிட துளையிடும் இயந்திரத்தைப் பயன்படுத்துவது நல்லது.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("그래요? 밀링 머신이 정확하지 않아요?", "Really? Isn’t the milling machine accurate?", learnerTamil="அப்படியா? மில்லிங் இயந்திரம் துல்லியமாக இல்லையா?")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("네, 맞아요. 그런데 오늘은 양이 많고 구멍을 뚫기만 하면 되니까 드릴링머신으로 하는 게 나아요.", "Yes, it is. But since we have a large quantity today and just need to drill holes, the drilling machine is better.", learnerTamil="ஆம், அது துல்லியமானது. ஆனால் இன்று அளவு அதிகம்; துளையிட்டால் மட்டும் போதும் என்பதால் துளையிடும் இயந்திரம் சிறந்தது.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("아, 밀링 머신은 꼼꼼하게 작업할 때 쓰는 게 좋다고 하셨지요? 알겠습니다. 드릴링머신으로 작업할게요.", "Ah, you said the milling machine is better for detailed work, right? Understood. I’ll use the drilling machine for this job.", learnerTamil="ஆ, நுணுக்கமாக வேலை செய்யும்போது மில்லிங் இயந்திரம் சிறந்தது என்று சொன்னீர்கள், அல்லவா? புரிந்தது. துளையிடும் இயந்திரத்தால் வேலை செய்கிறேன்.")]},
            ]),
        block("drilling-machine-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 82,
            illustration=illustration("practice/drilling-machine-answer-me.webp", "Printed page 82 Answer Me box with two unanswered questions about the drilling-machine conversation."),
            activities=[activity("drilling-machine-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("drilling-machine-question-1", text("반장님은 오늘 무슨 작업을 하자고 하셨어요?", "What task did the banjangnim ask them to do today?", learnerTamil="இன்று என்ன வேலை செய்யலாம் என்று மேற்பார்வையாளர் கூறினார்?")),
                    question("drilling-machine-question-2", text("진수 씨는 왜 오늘 작업에 드릴링머신이 좋다고 생각해요?", "Why does Jinsu think the drilling machine is better for today’s work?", learnerTamil="இன்றைய வேலைக்கு துளையிடும் இயந்திரம் சிறந்தது என்று ஜின்சு ஏன் நினைக்கிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("drilling-machine-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 82,
            illustration=illustration("practice/drilling-machine-speaking.webp", "Printed page 82 speaking practice with one completed example dialogue and two cue sets."),
            examples=[text("가: 오늘 철판에 구멍을 뚫자고 했지요?\n나: 네, 같이 합시다.\n가: 전기 절단기로 하면 돼요?\n나: 아니요, 드릴링머신으로 작업해야 돼요.", learnerEnglish="A: We said we would drill holes in the metal plate today, right? B: Yes, let’s do it together. A: Can we use the electric cutter? B: No, we should work with the drilling machine.", learnerTamil="அ: இன்று உலோகத் தகட்டில் துளையிடலாம் என்று சொன்னோம், அல்லவா? ஆ: ஆம், ஒன்றாகச் செய்வோம். அ: மின்சார வெட்டுக் கருவியைப் பயன்படுத்தலாமா? ஆ: இல்லை, துளையிடும் இயந்திரத்தால் வேலை செய்ய வேண்டும்.")],
            activities=[activity("drilling-machine-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("철판에 구멍을 뚫다, 전기 절단기, 드릴링머신", learnerTamil="உலோகத் தகட்டில் துளையிடுதல்; மின்சார வெட்டுக் கருவி; துளையிடும் இயந்திரம்"),
                    text("철판을 구부리다, 선반 기계, 프레스 기계", learnerTamil="உலோகத் தகட்டை வளைத்தல்; லேத் இயந்திரம்; பிரஸ் இயந்திரம்"),
                ],
                note="The source example dialogue is preserved; the cue sets are practice prompts.")]),
        block("useful-expression-still-learning", "useful-expression", text("부족한 게 많습니다.", "I still have much to learn.", learnerTamil="இன்னும் கற்றுக்கொள்ள வேண்டியது நிறைய இருக்கிறது."), 7, 82,
            source_note="Audio track 211 accompanies the useful expression; the printed dialogue is preserved here.",
            illustration=illustration("useful-expression/still-have-much-to-learn.webp", "Printed page 82 useful expression 부족한 게 많습니다 (I still have much to learn) and its example dialogue."),
            audio={"track": 211, "status": "unavailable", "note": "No playable recording was supplied or found in the repository media assets or user-upload directory. No generated speech is presented as textbook audio."},
            examples=[
                text("가: 일을 참 잘하네요. 이제 내가 배워야겠어요.", "You’re really good at your work. Now I must learn from you.", learnerTamil="வேலையை மிகவும் நன்றாகச் செய்கிறீர்கள். இனி நான் உங்களிடமிருந்து கற்றுக்கொள்ள வேண்டும்."),
                text("나: 아닙니다. 아직 부족한 게 많습니다.", "No, I still have much to learn.", learnerTamil="இல்லை, இன்னும் கற்றுக்கொள்ள வேண்டியது நிறைய இருக்கிறது."),
            ]),
    ]))

pages.append(page(8, 83,
    text("한국의 가전제품", "Korea’s Home Appliances", learnerTamil="கொரியாவின் வீட்டு மின்சாதனங்கள்"),
    [
        block("korean-home-appliances", "culture", text("한국의 가전제품", "Korea’s Home Appliances", learnerTamil="கொரியாவின் வீட்டு மின்சாதனங்கள்"), 8, 83,
            illustration=illustration("culture/korean-home-appliances.webp", "Printed page 83 article Korea’s Home Appliances, with its market-share chart and bespoke-kitchen photograph."),
            paragraphs=[
                text("한국의 가전제품은 최신 기능과 세련된 디자인을 바탕으로 세계인들의 사랑을 받고 있습니다. 삼성과 LG가 한국 가전제품의 대표적인 브랜드인데, 텔레비전(TV), 냉장고, 세탁기, 에어컨, 청소기, 전자레인지 등과 같은 다양한 가전제품이 전 세계 가전제품 시장을 휩쓸고 있습니다. 2023년 미국 가전제품 시장 점유율을 보면 이 두 회사의 점유율이 40%를 차지할 정도로 한국의 가전제품은 인기가 많습니다.", "Korean home appliances are loved by people around the world for their latest functions and sophisticated design. Samsung and LG are the leading brands in Korean home appliances, with a range of products such as televisions, refrigerators, washing machines, air conditioners, vacuum cleaners, and microwaves dominating the global market. In 2023, Korean home appliances were so popular that Samsung and LG together held a 40% share of the U.S. home appliance market.", learnerTamil="புதிய செயல்பாடுகளும் நவீன வடிவமைப்பும் கொண்ட கொரிய வீட்டு மின்சாதனங்கள் உலகம் முழுவதும் விரும்பப்படுகின்றன. சாம்சங் மற்றும் எல்ஜி முக்கிய கொரிய பிராண்டுகள்; தொலைக்காட்சி, குளிர்சாதனப் பெட்டி, சலவை இயந்திரம், குளிரூட்டி, தூசி உறிஞ்சி, மைக்ரோவேவ் போன்றவை உலகச் சந்தையில் பிரபலமாக உள்ளன. 2023ஆம் ஆண்டு அமெரிக்க வீட்டு மின்சாதனச் சந்தையில் இந்த இரு நிறுவனங்களின் பங்கு மொத்தம் 40 சதவீதமாக இருந்தது."),
                text("한국의 가전제품은 IoT(Internet of Things, 사물인터넷) 등의 첨단 기술을 활용한 스마트 기능도 잘 갖추고 있어 사용자가 더욱 편리하게 사용할 수 있습니다. 예를 들어, 사용자가 집 근처에 오면 에어컨이 자동으로 켜져서 더운 날 집에 들어가서 바로 땀을 식힐 수 있습니다. 냉장고에는 원격 제어 기능뿐만 아니라 식품의 재고를 관리하고 유통 기한을 알려 주며 레시피를 추천하는 등의 스마트 기능이 탑재되어 있습니다.", "Korean home appliances are well-equipped with smart features that utilize advanced technologies such as the Internet of Things (IoT), enhancing user convenience. For example, air conditioners can automatically turn on when a user approaches their home, allowing them to enter a cool environment on a hot day. Refrigerators come with remote control capabilities and smart features that manage food inventory, notify users of expiration dates, and even recommend recipes.", learnerTamil="சாதனங்களின் இணையம் (IoT) போன்ற மேம்பட்ட தொழில்நுட்பங்களைப் பயன்படுத்தும் அறிவார்ந்த அம்சங்கள் கொரிய வீட்டு மின்சாதனங்களில் உள்ளன. உதாரணமாக, பயனர் வீட்டை அணுகும்போது குளிரூட்டி தானாக இயங்கி, வெப்பமான நாளில் குளிர்ந்த சூழலை அளிக்கலாம். குளிர்சாதனப் பெட்டிகள் தொலைநிலைக் கட்டுப்பாடு, உணவுப் பொருள் இருப்பு மேலாண்மை, காலாவதி அறிவிப்பு, சமையல் குறிப்புப் பரிந்துரை போன்ற அம்சங்களைக் கொண்டுள்ளன."),
                text("한편 최근에는 디자인과 기능을 소비자의 취향에 맞춘 비스포크(bespoke) 가전제품들이 출시되어, 한국 제품의 인지도를 더욱 높이고 있습니다. 비스포크 냉장고는 색상과 소재뿐만 아니라 냉동실과 냉장실의 위치를 소비자가 선택할 수 있고, 제균 및 탈취 기능이나 쇼케이스(홈바)의 탑재 여부도 소비자가 결정할 수 있습니다.", "Lately, Bespoke home appliances have been introduced, catering to consumers’ preferences in both design and functionality, further enhancing the recognition of Korean products. Bespoke refrigerators allow consumers to choose not only the color and material but also the placement of the freezer and refrigerator compartments. Additionally, users can decide whether to include features such as sterilization and deodorization functions or a home bar.", learnerTamil="அண்மையில், வடிவமைப்பும் செயல்பாடும் நுகர்வோரின் விருப்பத்திற்கேற்ப அமைந்த பெஸ்போக் வீட்டு மின்சாதனங்கள் அறிமுகமாகி, கொரியப் பொருட்களின் அறிமுகத்தை உயர்த்தியுள்ளன. பெஸ்போக் குளிர்சாதனப் பெட்டியில் நிறம், பொருள், உறைவிப்பான் மற்றும் குளிர்சாதனப் பகுதியின் இடம் ஆகியவற்றைத் தேர்ந்தெடுக்கலாம்; கிருமி நீக்கம், நாற்றம் நீக்கம் அல்லது ஹோம் பார் அம்சங்களையும் சேர்க்கலாமா என முடிவு செய்யலாம்."),
            ],
            examples=[text("2023년 미국 생활가전 시장 점유율 · 삼성전자 21% · LG전자 19% · GE 18% · 월풀 15%", learnerEnglish="2023 U.S. household-appliance market share: Samsung Electronics 21%, LG Electronics 19%, GE 18%, and Whirlpool 15%.", learnerTamil="2023 அமெரிக்க வீட்டு மின்சாதனச் சந்தைப் பங்கு: சாம்சங் எலக்ட்ரானிக்ஸ் 21%, எல்ஜி எலக்ட்ரானிக்ஸ் 19%, GE 18%, வேர்ல்பூல் 15%." )]),
        block("machine-processing-self-assessment", "self-assessment", text("확인해요", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 83,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 83 self-assessment statements with all three checkboxes unmarked."),
            selfAssessmentIds=["talk-about-machine-operation", "ask-about-tool-purpose", "relay-suggestions-and-advice"],
            paragraphs=[
                text("기계 작동 방법에 대해 말할 수 있다.", "I can talk about how to operate machines.", learnerTamil="இயந்திரங்களை இயக்கும் முறை பற்றி பேச முடியும்."),
                text("기구의 용도에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the purpose of tools.", learnerTamil="கருவிகளின் பயன்பாடு பற்றி கேள்வி கேட்டு பதிலளிக்க முடியும்."),
                text("제안하거나 권유하는 말을 듣고 다른 사람에게 전달할 수 있다.", "I can listen to suggestions or advice and relay them to others.", learnerTamil="பரிந்துரை அல்லது ஆலோசனையைக் கேட்டு மற்றவர்களிடம் தெரிவிக்க முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 그림과 관계있는 내용은 무엇입니까?", learnerEnglish="Which statement is related to the picture?", learnerTamil="படத்துடன் தொடர்புடைய கூற்று எது?"),
        options=[
            option("reading-question-1-option-1", "① 밀링 머신 - 철판을 구부려요.", "A milling machine bends a metal plate.", "மில்லிங் இயந்திரம் உலோகத் தகட்டை வளைக்கிறது."),
            option("reading-question-1-option-2", "② 밀링 머신 - 공작물을 갈아요.", "A milling machine grinds a workpiece.", "மில்லிங் இயந்திரம் வேலைப்பொருளை அரைக்கிறது."),
            option("reading-question-1-option-3", "③ 프레스 기계 - 철판을 구부려요.", "A press machine bends a metal plate.", "பிரஸ் இயந்திரம் உலோகத் தகட்டை வளைக்கிறது."),
            option("reading-question-1-option-4", "④ 프레스 기계 - 공작물을 갈아요.", "A press machine grinds a workpiece.", "பிரஸ் இயந்திரம் வேலைப்பொருளை அரைக்கிறது."),
        ],
        stimulus=[text("그림: 프레스 기계", learnerEnglish="Picture: press machine", learnerTamil="படம்: பிரஸ் இயந்திரம்")]),
    question("reading-question-2",
        text("다음 단어와 관계있는 것은 무엇입니까?", learnerEnglish="Which item is related to the following word?", learnerTamil="பின்வரும் சொல்லுடன் தொடர்புடையது எது?"),
        options=[
            option("reading-question-2-option-1", "① 기계 가공", "machine processing", "இயந்திர செயலாக்கம்"),
            option("reading-question-2-option-2", "② 상품 포장", "product packaging", "பொருள் பொதியிடல்"),
            option("reading-question-2-option-3", "③ 제품 운반", "product transport", "பொருள் எடுத்துச் செல்லுதல்"),
            option("reading-question-2-option-4", "④ 자재 관리", "materials management", "மூலப்பொருள் மேலாண்மை"),
        ],
        stimulus=[text("선반 기계", learnerEnglish="lathe machine", learnerTamil="லேத் இயந்திரம்")]),
    question("reading-question-3",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-3-option-1", "① 전원을 끄도 멈추지 않아요.", "It does not stop even when I turn off the power.", "மின்சாரத்தை அணைத்தாலும் அது நிற்கவில்லை."),
            option("reading-question-3-option-2", "② 비가 안 와도 덮개를 덮으세요.", "Cover it even if it does not rain.", "மழை பெய்யாவிட்டாலும் மூடியைப் போடுங்கள்."),
            option("reading-question-3-option-3", "③ 창문을 열도 냄새가 계속 나요.", "Even when I open the window, the smell continues.", "ஜன்னலைத் திறந்தாலும் நாற்றம் தொடர்ந்து வருகிறது."),
            option("reading-question-3-option-4", "④ 스위치를 올리도 작동이 안 돼요.", "It does not work even when I turn up the switch.", "சுவிட்சை உயர்த்தினாலும் அது இயங்கவில்லை."),
        ]),
    question("reading-question-4",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-4-option-1", "① 핸들", "handle", "கைப்பிடி"),
            option("reading-question-4-option-2", "② 커터", "cutter", "வெட்டுக் கருவி"),
            option("reading-question-4-option-3", "③ 스위치", "switch", "சுவிட்ச்"),
            option("reading-question-4-option-4", "④ 환풍기", "ventilator", "காற்றோட்ட விசிறி"),
        ],
        stimulus=[text("선반 기계의 높이가 좀 낮아요. 그래서 ____________ 을/를 돌려 높이를 맞췄어요.", learnerEnglish="The lathe machine is a little low, so I turned the ____________ to adjust the height.", learnerTamil="லேத் இயந்திரத்தின் உயரம் சற்றுக் குறைவு. அதனால் உயரத்தைச் சரிசெய்ய ____________ திருப்பினேன்.")]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-5-option-1", "① 한국의 가전제품은 세계 여러 나라에서 인기가 있습니다.", "Korean home appliances are popular in many countries around the world.", "கொரிய வீட்டு மின்சாதனங்கள் உலகின் பல நாடுகளில் பிரபலமாக உள்ளன."),
            option("reading-question-5-option-2", "② 한국의 기업은 아직 미국 시장으로는 진출하지 않았습니다.", "Korean companies have not yet entered the U.S. market.", "கொரிய நிறுவனங்கள் இன்னும் அமெரிக்கச் சந்தையில் நுழையவில்லை."),
            option("reading-question-5-option-3", "③ 한국의 가전제품은 디자인보다는 기능에 집중하고 있습니다.", "Korean home appliances focus on function rather than design.", "கொரிய வீட்டு மின்சாதனங்கள் வடிவமைப்பைவிட செயல்பாட்டில் கவனம் செலுத்துகின்றன."),
            option("reading-question-5-option-4", "④ 한국의 기업들은 소형 가전제품 개발에 중점을 두고 있습니다.", "Korean companies are focusing on developing small home appliances.", "கொரிய நிறுவனங்கள் சிறிய வீட்டு மின்சாதனங்களை உருவாக்குவதில் கவனம் செலுத்துகின்றன."),
        ],
        stimulus=[text("한국의 가전제품은 최신 기능과 세련된 디자인으로 세계인들의 사랑을 받고 있습니다. 텔레비전, 냉장고, 세탁기, 에어컨 등과 같은 다양한 가전제품이 전 세계 가전제품 시장을 휩쓸고 있습니다. 2023년 미국 가전제품 시장에서 한국 상품의 시장 점유율이 40%를 차지할 정도로 인기가 많습니다.", learnerEnglish="Korean home appliances are loved around the world for their latest functions and sophisticated design. A variety of products, including televisions, refrigerators, washing machines, and air conditioners, are dominating the global home-appliance market. In 2023, Korean products were so popular that they held a 40% share of the U.S. home-appliance market.", learnerTamil="புதிய செயல்பாடுகளும் நவீன வடிவமைப்பும் கொண்ட கொரிய வீட்டு மின்சாதனங்கள் உலகம் முழுவதும் விரும்பப்படுகின்றன. தொலைக்காட்சி, குளிர்சாதனப் பெட்டி, சலவை இயந்திரம், குளிரூட்டி போன்றவை உலகச் சந்தையில் பிரபலமாக உள்ளன. 2023ஆம் ஆண்டு அமெரிக்கச் சந்தையில் கொரியப் பொருட்களின் பங்கு 40 சதவீதமாக இருந்தது.")]),
]
pages.append(page(9, 84,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 84,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 84 EPS-TOPIK reading exercise with the press-machine picture, all five unanswered questions, choices, and passage."),
            paragraphs=[
                text("다음 그림과 관계있는 내용은 무엇입니까?", learnerEnglish="Which statement is related to the picture?", learnerTamil="படத்துடன் தொடர்புடைய கூற்று எது?"),
                text("다음 단어와 관계있는 것은 무엇입니까?", learnerEnglish="Which item is related to the following word?", learnerTamil="பின்வரும் சொல்லுடன் தொடர்புடையது எது?"),
                text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
                text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
                text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 3’s underlines remain visible in the source illustration; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")),
    question("listening-question-2",
        text("2. 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="2. Choose the most appropriate continuation.", learnerTamil="2. தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 미리 바꿔 놨어요.", "I changed it ahead of time.", "முன்கூட்டியே மாற்றி வைத்தேன்."),
            option("listening-question-2-option-2", "② 먼저 들어가겠습니다.", "I will go in first.", "நான் முதலில் உள்ளே செல்கிறேன்."),
            option("listening-question-2-option-3", "③ 조심해서 작업하세요.", "Work carefully.", "கவனமாக வேலை செய்யுங்கள்."),
            option("listening-question-2-option-4", "④ 곧 작업을 시작할게요.", "I will start the work soon.", "விரைவில் வேலையைத் தொடங்குகிறேன்."),
        ]),
    question("listening-question-3",
        text("3. 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="3. Choose the most appropriate continuation.", learnerTamil="3. தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-3-option-1", "① 치우는 걸 깜빡했어요.", "I forgot to clean it up.", "அதைச் சுத்தம் செய்ய மறந்துவிட்டேன்."),
            option("listening-question-3-option-2", "② 제가 깨끗하게 치웠어요.", "I cleaned it up thoroughly.", "நான் அதைச் சுத்தமாக அகற்றினேன்."),
            option("listening-question-3-option-3", "③ 칩이 튀니까 조심하세요.", "Be careful because chips may fly off.", "சில்லுகள் பறக்கக்கூடும்; கவனமாக இருங்கள்."),
            option("listening-question-3-option-4", "④ 기계에 칩이 끼면 고장이 잘 나요.", "If chips get stuck in the machine, it often breaks down.", "இயந்திரத்தில் சில்லுகள் சிக்கினால் அது அடிக்கடி பழுதாகும்."),
        ]),
    question("listening-question-4",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
        options=[
            option("listening-question-4-option-1", "① 작동 순서", "operating sequence", "இயக்க வரிசை"),
            option("listening-question-4-option-2", "② 작업 수칙", "work rules", "வேலை விதிமுறைகள்"),
            option("listening-question-4-option-3", "③ 작동 방법", "how to operate", "இயக்கும் முறை"),
            option("listening-question-4-option-4", "④ 작업 복장", "work clothes", "வேலை உடை"),
        ]),
    question("listening-question-5",
        text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which statement matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்துவது எது?"),
        options=[
            option("listening-question-5-option-1", "① 남자는 작업을 하면서 다른 생각을 했습니다.", "The man was thinking about something else while working.", "வேலை செய்யும்போது ஆண் வேறு ஒன்றைப் பற்றி நினைத்தார்."),
            option("listening-question-5-option-2", "② 남자는 프레스 기계 때문에 손을 다쳤습니다.", "The man injured his hand because of the press machine.", "பிரஸ் இயந்திரத்தால் ஆணின் கை காயமடைந்தது."),
            option("listening-question-5-option-3", "③ 여자는 남자에게 작업 방법을 알려 주고 있습니다.", "The woman is explaining the work method to the man.", "பெண் ஆணுக்கு வேலை முறையை விளக்குகிறார்."),
            option("listening-question-5-option-4", "④ 여자는 프레스 기계를 사용해서 작업하고 있습니다.", "The woman is working with a press machine.", "பெண் பிரஸ் இயந்திரத்தைப் பயன்படுத்தி வேலை செய்கிறார்."),
        ]),
]

listening_script = [
    text("1. 남: 무슨 버튼을 눌러야 돼요? 여: 빨간색 버튼을 누르세요.", learnerEnglish="1. Man: Which button should I press? Woman: Press the red button.", learnerTamil="1. ஆண்: எந்தப் பொத்தானை அழுத்த வேண்டும்? பெண்: சிவப்பு பொத்தானை அழுத்துங்கள்."),
    text("2. 남: 커터를 좀 교체해 주세요.", learnerEnglish="2. Man: Please replace the cutter.", learnerTamil="2. ஆண்: வெட்டுக் கருவியை மாற்றிக் கொடுங்கள்."),
    text("3. 남: 작업하고 나서 칩을 안 치웠네요.", learnerEnglish="3. Man: You didn’t clean up the chips after working.", learnerTamil="3. ஆண்: வேலை செய்த பிறகு சில்லுகளை அகற்றவில்லையே."),
    text("4. 여: 반장님, 밀링 머신의 먼지를 털고 작업해야 되지요? 남: 그럼요, 밀링 작업을 할 때는 작업대 위를 깨끗이 치우고 해야 돼요.", learnerEnglish="4. Woman: Foreman, we should dust off the milling machine before working, right? Man: Of course. When doing milling work, you need to clean the worktable first.", learnerTamil="4. பெண்: மேற்பார்வையாளரே, மில்லிங் இயந்திரத்தின் தூசியைத் தட்டிவிட்டு வேலை செய்ய வேண்டும், அல்லவா? ஆண்: நிச்சயமாக. மில்லிங் வேலை செய்யும்போது வேலை மேசையைச் சுத்தமாக்கிவிட்டுத்தான் செய்ய வேண்டும்."),
    text("5. 여: 마두 씨, 손 괜찮아요? 프레스 기계는 조금만 방심해도 큰 사고가 날 수 있어요. 남: 네, 괜찮아요. 잠깐 딴생각을 했어요. 다칠 뻔했네요. 여: 많이 놀랐죠? 좀 쉬었다가 하세요.", learnerEnglish="5. Woman: Ma Du, is your hand okay? Even a moment’s carelessness with a press machine can cause a serious accident. Man: Yes, I’m okay. I was distracted for a moment. I almost got hurt. Woman: That must have scared you. Take a short break before continuing.", learnerTamil="5. பெண்: மா டு, உங்கள் கை நலமாக இருக்கிறதா? பிரஸ் இயந்திரத்தில் சிறிது கவனக்குறைவாக இருந்தாலும் பெரிய விபத்து ஏற்படலாம். ஆண்: ஆம், நலமாக இருக்கிறேன். சிறிது நேரம் வேறு யோசனையில் இருந்தேன். காயமடையத் தவறிவிட்டேன். பெண்: மிகவும் பயந்துவிட்டீர்களா? சிறிது ஓய்வெடுத்துவிட்டு தொடருங்கள்."),
]
pages.append(page(10, 85,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 85,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 85 EPS-TOPIK listening exercise with picture choices, four multiple-choice questions, and no answers marked."),
            audio={"track": 212, "status": "unavailable", "note": "No playable recording was supplied or found in the repository media assets or user-upload directory. No generated speech is presented as textbook audio."},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="[2–3] Listen and choose the most appropriate continuation.", learnerTamil="[2–3] கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
                text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which statement matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்துவது எது?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1’s four choices are pictures preserved in the source illustration; no response or substitute recording is provided." )]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 85,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 85 listening script for all five EPS-TOPIK items; the script is not audio."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 37,
    "sourceFile": "37.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 76–85. The sidecar preserves the chapter opener and objectives, both vocabulary spreads and related-word strips, all printed vocabulary and grammar exercises, both conversations with comprehension and speaking practice, the pronunciation rule and six examples, the useful expression, the complete Korea’s Home Appliances article and chart values, all three unmarked self-assessment statements, all five reading questions, all five listening questions, and all five printed listening-script items. Tracks 208–212 are marked unavailable only after checking the repository media assets and user-upload directory; no source audio is invented or replaced.",
    "limitations": chapter_content["source"]["limitations"],
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-37.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-37-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-37.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-37-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
