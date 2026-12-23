"""Generate Chapter 43 learner data and its verified source-book sidecar.

Run generate-chapter-43-assets.py against the supplied 43.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-43/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-43"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "43.pdf (user-provided source)"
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
            "src": "/images/chapter-43/" + rel,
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
    image_path = f"/images/chapter-43/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 137 and 140.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
vocabulary_source = [
    # Page 137: twelve pictured rebar-reinforcement and concrete terms.
    vocab("철근", "cheolgeun", "கட்டுமான இரும்புக் கம்பி.", "rebar", "Rebar Reinforcement", 137,
          "공사장에 철근이 도착했어요.", "Gongsajange cheolgeuni dochakhaesseoyo.", "கட்டுமானத் தளத்திற்கு இரும்புக் கம்பிகள் வந்து சேர்ந்தன.", "The rebar arrived at the construction site."),
    vocab("배근하다", "baegeunhada", "இரும்புக் கம்பி அமைத்தல்.", "to arrange rebar", "Rebar Reinforcement", 137,
          "건물 바닥에 철근을 배근해요.", "Geonmul badage cheolgeuneul baegeunhaeyo.", "கட்டிடத்தின் தளத்தில் இரும்புக் கம்பிகளை வரிசையாக அமைக்கிறேன்.", "I arrange the rebar on the building floor.", "medium"),
    vocab("물", "mul", "தண்ணீர்.", "water", "Rebar Reinforcement", 137,
          "시멘트에 물을 넣고 섞어요.", "Simenteue mureul neoko seokkeoyo.", "சிமெண்டில் தண்ணீர் சேர்த்துக் கலக்கிறேன்.", "I add water to the cement and mix it."),
    vocab("모래", "morae", "மணல்.", "sand", "Rebar Reinforcement", 137,
          "모래와 시멘트를 섞어요.", "Moraewa simenteureul seokkeoyo.", "மணலையும் சிமெண்டையும் கலக்கிறேன்.", "I mix sand and cement."),
    vocab("결속선", "gyeolsokseon", "கட்டுக் கம்பி.", "binding wire", "Rebar Reinforcement", 137,
          "결속선으로 철근을 묶어요.", "Gyeolsokseoneuro cheolgeuneul mukkeoyo.", "கட்டுக் கம்பியால் இரும்புக் கம்பிகளைக் கட்டுகிறேன்.", "I tie the rebar with binding wire."),
    vocab("결속하다", "gyeolsokhada", "கட்டுதல்; பிணைத்தல்.", "to bind/tie", "Rebar Reinforcement", 137,
          "철근이 만나는 곳을 결속해요.", "Cheolgeuni mannaneun goseul gyeolsokhaeyo.", "இரும்புக் கம்பிகள் சந்திக்கும் இடத்தைக் கட்டுகிறேன்.", "I tie the rebar where the bars meet.", "medium"),
    vocab("시멘트", "simenteu", "சிமெண்ட்.", "cement", "Rebar Reinforcement", 137,
          "시멘트를 창고로 옮겼어요.", "Simenteureul changgoro omgyeosseoyo.", "சிமெண்டைக் கிடங்குக்கு எடுத்துச் சென்று வைத்தேன்.", "I moved the cement to the storage room."),
    vocab("자갈", "jagal", "சரளைக்கல்; ஜல்லி.", "gravel", "Rebar Reinforcement", 137,
          "트럭에 자갈을 실어요.", "Teureoge jagareul sireoyo.", "லாரியில் ஜல்லியை ஏற்றுகிறேன்.", "I load gravel onto the truck."),
    vocab("결속 핸들", "gyeolsok haendeul", "கம்பி கட்டும் கைக்கருவி.", "rebar tying handle", "Rebar Reinforcement", 137,
          "결속 핸들로 결속선을 꽉 묶어요.", "Gyeolsok haendeullo gyeolsokseoneul kkwak mukkeoyo.", "கம்பி கட்டும் கைக்கருவியால் கட்டுக் கம்பியை இறுக்கமாகக் கட்டுகிறேன்.", "I tie the binding wire tightly with a rebar tying handle.", "medium"),
    vocab("콘크리트", "konkeuriteu", "கான்கிரீட்.", "concrete", "Rebar Reinforcement", 137,
          "콘크리트가 아직 굳지 않았어요.", "Konkeuriteuga ajik gutji anasseoyo.", "கான்கிரீட் இன்னும் இறுகவில்லை.", "The concrete has not hardened yet."),
    vocab("콘크리트 믹서 트럭", "konkeuriteu mikseo teureok", "கான்கிரீட் கலவை லாரி.", "concrete mixer truck", "Rebar Reinforcement", 137,
          "콘크리트 믹서 트럭이 공사장으로 와요.", "Konkeuriteu mikseo teureogi gongsajangeuro wayo.", "கான்கிரீட் கலவை லாரி கட்டுமானத் தளத்திற்கு வருகிறது.", "The concrete mixer truck is coming to the construction site."),
    vocab("타설하다", "taseolhada", "கான்கிரீட் ஊற்றுதல்.", "to pour concrete", "Rebar Reinforcement", 137,
          "내일 콘크리트를 타설해요.", "Naeil konkeuriteureul taseolhaeyo.", "நாளை கான்கிரீட் ஊற்றுகிறோம்.", "We pour the concrete tomorrow.", "medium"),
    # Page 137: eleven related words in the blue strip.
    vocab("필요하다", "piryohada", "தேவைப்படுதல்.", "to be necessary", "Rebar Reinforcement Related Words", 137,
          "결속선이 더 필요해요.", "Gyeolsokseoni deo piryohaeyo.", "இன்னும் கட்டுக் கம்பி தேவை.", "We need more binding wire."),
    vocab("완료하다", "wallyohada", "நிறைவு செய்தல்; முடித்தல்.", "to complete", "Rebar Reinforcement Related Words", 137,
          "오늘 배근 작업을 완료했어요.", "Oneul baegeun jageobeul wallyohaesseoyo.", "இன்று கம்பி அமைக்கும் வேலையை முடித்தோம்.", "We completed the rebar arrangement work today."),
    vocab("가져가다", "gajyeogada", "எடுத்துச் செல்லுதல்.", "to take", "Rebar Reinforcement Related Words", 137,
          "창고에 갈 때 손전등을 가져가세요.", "Changgoe gal ttae sonjeondeungeul gajyeogaseyo.", "கிடங்குக்குச் செல்லும்போது டார்ச் விளக்கை எடுத்துச் செல்லுங்கள்.", "Take a flashlight when you go to the storage room."),
    vocab("손전등", "sonjeondeung", "கைவிளக்கு; டார்ச் விளக்கு.", "flashlight", "Rebar Reinforcement Related Words", 137,
          "창고가 어두워서 손전등을 켰어요.", "Changgoga eoduwoseo sonjeondeungeul kyeosseoyo.", "கிடங்கு இருட்டாக இருந்ததால் டார்ச் விளக்கைப் போட்டேன்.", "The storage room was dark, so I turned on a flashlight."),
    vocab("움직이다", "umjigida", "அசைதல்; நகர்தல்.", "to move", "Rebar Reinforcement Related Words", 137,
          "꽉 묶으면 철근이 움직이지 않아요.", "Kkwak mukkeumyeon cheolgeuni umjigiji anayo.", "இறுக்கமாகக் கட்டினால் இரும்புக் கம்பி அசையாது.", "If you tie it tightly, the rebar does not move."),
    vocab("교차점", "gyochajeom", "சந்திக்கும் இடம்.", "intersection", "Rebar Reinforcement Related Words", 137,
          "철근의 교차점을 확인해요.", "Cheolgeunui gyochajeomeul hwaginhaeyo.", "இரும்புக் கம்பிகள் சந்திக்கும் இடத்தைச் சரிபார்க்கிறேன்.", "I check the intersections of the rebar.", "medium"),
    vocab("꽉", "kkwak", "இறுக்கமாக.", "tightly", "Rebar Reinforcement Related Words", 137,
          "결속선을 꽉 묶어 주세요.", "Gyeolsokseoneul kkwak mukkeo juseyo.", "கட்டுக் கம்பியை இறுக்கமாகக் கட்டுங்கள்.", "Please tie the binding wire tightly."),
    vocab("부탁하다", "butakhada", "கேட்டுக்கொள்ளுதல்.", "to request", "Rebar Reinforcement Related Words", 137,
          "동료에게 도움을 부탁했어요.", "Dongnyoege doumeul butakhaesseoyo.", "சக ஊழியரிடம் உதவி கேட்டேன்.", "I asked my coworker for help."),
    vocab("복잡하다", "bokjaphada", "நெரிசல்; சிக்கலாக இருத்தல்.", "to be messy/complicated", "Rebar Reinforcement Related Words", 137,
          "창고가 복잡해서 정리해야 돼요.", "Changgoga bokjaphaeseo jeongnihaeya dwaeyo.", "கிடங்கு ஒழுங்கின்றி இருப்பதால் அதை ஒழுங்குபடுத்த வேண்டும்.", "The storage room is cluttered, so we need to organize it."),
    vocab("다녀오다", "danyeooda", "போய்விட்டு வருதல்.", "to go and come back", "Rebar Reinforcement Related Words", 137,
          "잠깐 사무실에 다녀올게요.", "Jamkkan samusire danyeoolgeyo.", "சற்று நேரம் அலுவலகத்திற்குப் போய்விட்டு வருகிறேன்.", "I'll go to the office for a moment and come back."),
    vocab("충분히", "chungbunhi", "போதுமான அளவு.", "sufficiently", "Rebar Reinforcement Related Words", 137,
          "작업 전에 물을 충분히 마셔요.", "Jageop jeone mureul chungbunhi masyeoyo.", "வேலைக்கு முன் போதுமான அளவு தண்ணீர் குடிக்கிறேன்.", "I drink enough water before work."),
    # Page 140: six pictured formwork terms and the two fasteners labeled inside the 체결하다 photo.
    vocab("건물을 짓다", "geonmureul jitda", "கட்டிடம் கட்டுதல்.", "to build a building", "Formwork Assembly", 140,
          "회사 옆에 새 건물을 지어요.", "Hoesa yeope sae geonmureul jieoyo.", "நிறுவனத்திற்கு அருகில் புதிய கட்டிடம் கட்டுகிறார்கள்.", "They are building a new building next to the company."),
    vocab("공사장", "gongsajang", "கட்டுமானத் தளம்.", "construction site", "Formwork Assembly", 140,
          "공사장에서는 안전모를 써야 돼요.", "Gongsajangeseoneun anjeonmoreul sseoya dwaeyo.", "கட்டுமானத் தளத்தில் பாதுகாப்புத் தலைக்கவசம் அணிய வேண்டும்.", "You must wear a hard hat at a construction site."),
    vocab("거푸집", "geopujip", "அச்சுச் சட்டம்; ஷட்டரிங்.", "formwork", "Formwork Assembly", 140,
          "거푸집 상태를 확인해요.", "Geopujip sangtaereul hwaginhaeyo.", "அச்சுச் சட்டத்தின் நிலையைச் சரிபார்க்கிறேன்.", "I check the condition of the formwork."),
    vocab("거푸집을 설치하다", "geopujibeul seolchihada", "அச்சுச் சட்டம் பொருத்துதல்.", "to assemble formwork", "Formwork Assembly", 140,
          "동료와 같이 거푸집을 설치해요.", "Dongnyowa gachi geopujibeul seolchihaeyo.", "சக ஊழியருடன் சேர்ந்து அச்சுச் சட்டத்தைப் பொருத்துகிறேன்.", "I assemble the formwork together with a coworker.", "medium"),
    vocab("체결하다", "chegyeolhada", "இறுக்கிப் பொருத்துதல்.", "to bind/fasten", "Formwork Assembly", 140,
          "거푸집을 단단하게 체결해 주세요.", "Geopujibeul dandanhage chegyeolhae juseyo.", "அச்சுச் சட்டத்தை உறுதியாக இறுக்கிப் பொருத்துங்கள்.", "Please fasten the formwork firmly.", "medium"),
    vocab("하중을 받다", "hajungeul batda", "பாரத்தைத் தாங்குதல்.", "to bear a load", "Formwork Assembly", 140,
          "이 기둥은 하중을 많이 받아요.", "I gidungeun hajungeul mani badayo.", "இந்தத் தூண் அதிகப் பாரத்தைத் தாங்குகிறது.", "This column bears a heavy load.", "medium", source_english="to get under pressure"),
    vocab("플랫 타이", "peullaet tai", "ஃபிளாட் டை (இணைப்பி).", "flat tie", "Formwork Assembly", 140,
          "플랫 타이가 몇 개 필요해요?", "Peullaet taiga myeot gae piryohaeyo?", "எத்தனை ஃபிளாட் டை தேவை?", "How many flat ties do we need?", "medium"),
    vocab("웨지 핀", "weji pin", "வெட்ஜ் பின்; ஆப்புப் பின்.", "wedge pin", "Formwork Assembly", 140,
          "창고에서 웨지 핀을 가져왔어요.", "Changgoeseo weji pineul gajyeowasseoyo.", "கிடங்கிலிருந்து வெட்ஜ் பின்களைக் கொண்டு வந்தேன்.", "I brought the wedge pins from the storage room.", "medium"),
    # Page 140: five related words in the blue strip.
    vocab("기둥", "gidung", "தூண்.", "column", "Formwork Assembly Related Words", 140,
          "여기에 기둥을 세울 거예요.", "Yeogie gidungeul seul geoyeyo.", "இங்கே தூண் எழுப்பப் போகிறோம்.", "We are going to put up a column here."),
    vocab("사라지다", "sarajida", "மறைதல்; காணாமல் போதல்.", "to disappear", "Formwork Assembly Related Words", 140,
          "창고에 있던 손전등이 사라졌어요.", "Changgoe itdeon sonjeondeungi sarajyeosseoyo.", "கிடங்கில் இருந்த டார்ச் விளக்கு காணாமல் போய்விட்டது.", "The flashlight that was in the storage room has disappeared."),
    vocab("철거하다", "cheolgeohada", "இடித்து அகற்றுதல்; நீக்குதல்.", "to remove", "Formwork Assembly Related Words", 140,
          "오래된 건물을 철거해요.", "Oraedoen geonmureul cheolgeohaeyo.", "பழைய கட்டிடத்தை இடித்து அகற்றுகிறார்கள்.", "They are removing the old building.", "medium"),
    vocab("마주", "maju", "எதிரெதிராக; நேருக்கு நேர்.", "face to face", "Formwork Assembly Related Words", 140,
          "두 사람이 마주 보고 있어요.", "Du sarami maju bogo isseoyo.", "இருவரும் நேருக்கு நேர் பார்த்துக்கொண்டிருக்கிறார்கள்.", "Two people are facing each other."),
    vocab("양", "yang", "இரு (பக்கங்கள் போன்றவை).", "both; bi- (two sides)", "Formwork Assembly Related Words", 140,
          "거푸집의 양 옆을 잘 확인하세요.", "Geopujibui yang yeopeul jal hwaginhaseyo.", "அச்சுச் சட்டத்தின் இரு பக்கங்களையும் நன்றாகச் சரிபாருங்கள்.", "Check both sides of the formwork carefully.", source_english="bi-"),
]

category_descriptions = {
    "Rebar Reinforcement": "Twelve pictured materials, tools, and actions for arranging rebar and pouring concrete on page 137.",
    "Rebar Reinforcement Related Words": "Eleven useful words printed in the page 137 related-word strip.",
    "Formwork Assembly": "Six pictured formwork terms plus the flat tie and wedge pin labeled in the page 140 photo.",
    "Formwork Assembly Related Words": "Five useful words printed in the page 140 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    "Rebar Reinforcement": "rebar-reinforcement",
    "Rebar Reinforcement Related Words": "rebar-reinforcement-related-words",
    "Formwork Assembly": "formwork-assembly",
    "Formwork Assembly Related Words": "formwork-assembly-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch43-v{item_index:03d}",
        "chapter": 43,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-43/vocabulary/items/ch43-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-43", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "inference-background-eul-tende",
        "koreanPattern": "-(으)ㄹ 텐데",
        "tamilTitle": "ஒரு நிலையை ஊகித்து, அதைப் பின்னணியாகச் சொல்லும் -(으)ㄹ 텐데",
        "beginnerSummaryTamil": "முதல் பகுதியில் ‘இப்படி இருக்கும்’ என்று ஒரு சூழலை ஊகித்து, அந்த ஊகத்தைப் பின்னர் வரும் அறிவுரை, கேள்வி அல்லது பரிந்துரைக்கு பின்னணியாகக் காட்ட வினைச்சொல் அல்லது பெயரடையுடன் -(으)ㄹ 텐데 சேர்க்கப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "받침 உள்ள வேர்கள்",
                "formula": "받침 O → -을 텐데 · 넣다 → 넣을 텐데",
                "explanationTamil": "வினைச்சொல் அல்லது பெயரடை வேரில் இறுதி மெய் இருந்தால் -을 텐데 சேர்க்கவும்.",
            },
            {
                "titleTamil": "받침 இல்லாத அல்லது ㄹ-இல் முடியும் வேர்கள்",
                "formula": "받침 X, ㄹ → -ㄹ 텐데 · 치우다 → 치울 텐데 · 만들다 → 만들 텐데",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -ㄹ 텐데 சேர்க்கவும்; ㄹ-இல் முடிந்தால் அந்த ㄹ-உடனேயே 텐데 வரும்.",
            },
        ],
        "examples": [
            {
                "korean": "내일은 타설 작업이 많을 텐데 미리 배근 상태를 확인해 봅시다.",
                "romanization": "Naeireun taseol jageobi maneul tende miri baegeun sangtaereul hwaginhae bopsida.",
                "tamilMeaning": "நாளை கான்கிரீட் ஊற்றும் வேலை அதிகமாக இருக்கும்; அதனால் கம்பி அமைப்பின் நிலையை முன்கூட்டியே சரிபார்ப்போம்.",
                "source": "textbook",
                "sourcePage": 138,
            },
            {
                "korean": "결속선을 두는 곳은 아미나 씨가 알 텐데 한번 물어보세요.",
                "romanization": "Gyeolsokseoneul duneun goseun Amina ssiga al tende hanbeon mureoboseyo.",
                "tamilMeaning": "கட்டுக் கம்பி வைக்கும் இடம் அமினாவுக்குத் தெரிந்திருக்கும்; ஒருமுறை கேட்டுப் பாருங்கள்.",
                "source": "textbook",
                "sourcePage": 138,
            },
            {
                "korean": "날씨가 추울 텐데 옷을 따뜻하게 입고 가세요.",
                "romanization": "Nalssiga chuul tende oseul ttatteuthage ipgo gaseyo.",
                "tamilMeaning": "வானிலை குளிராக இருக்கும்; வெதுவெதுப்பான உடை அணிந்து செல்லுங்கள்.",
                "source": "textbook",
                "sourcePage": 138,
            },
        ],
        "tipTamil": "எடுத்துக்காட்டில் உள்ள 춥다 → 추울 텐데 என்பதைக் கவனியுங்கள்: ㅂ ஒழுங்கற்ற சொற்களில் ㅂ மறைந்து 우 வரும்.",
        "sourcePages": [138],
    },
    {
        "id": "conversational-guess-eulgeolyo",
        "koreanPattern": "-(으)ㄹ걸요",
        "tamilTitle": "பேச்சில் ஊகத்தைச் சொல்லும் -(으)ㄹ걸요",
        "beginnerSummaryTamil": "ஒரு செயல் அல்லது சூழலைப் பற்றி ‘அநேகமாக இப்படி இருக்கும்’ என்று பேசுபவர் ஊகிக்கும்போது -(으)ㄹ걸요 பயன்படுத்தப்படுகிறது. இது பெரும்பாலும் பேச்சு வழக்கில் வரும்; வாக்கியத்தின் முடிவில் குரலை உயர்த்திச் சொல்ல வேண்டும்.",
        "rules": [
            {
                "titleTamil": "받침 உள்ள வேர்கள்",
                "formula": "받침 O → -을걸요 · 닦다 → 닦을걸요",
                "explanationTamil": "வினைச்சொல் அல்லது பெயரடை வேரில் இறுதி மெய் இருந்தால் -을걸요 சேர்க்கவும்.",
            },
            {
                "titleTamil": "받침 இல்லாத அல்லது ㄹ-இல் முடியும் வேர்கள்",
                "formula": "받침 X, ㄹ → -ㄹ걸요 · 쓰다 → 쓸걸요 · 힘들다 → 힘들걸요",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -ㄹ걸요 சேர்க்கவும்; ㄹ-இல் முடிந்தால் அந்த ㄹ-உடனேயே 걸요 வரும்.",
            },
            {
                "titleTamil": "요 இல்லாத -(으)ㄹ걸",
                "formula": "-(으)ㄹ걸 · 출근하다 → 출근할걸",
                "explanationTamil": "요 இல்லாமல் தனக்குத் தானே சொல்லும்போது, ஊகத்தைத் தவிர ‘அப்படிச் செய்திருக்கலாமே’ என்ற லேசான வருத்தத்தையும் குறிக்கும்.",
            },
        ],
        "examples": [
            {
                "korean": "오늘 작업한 상품은 내일 오전에 출고할걸요.",
                "romanization": "Oneul jageophan sangpumeun naeil ojeone chulgohalgeollyo.",
                "tamilMeaning": "இன்று வேலை செய்த பொருட்களை அநேகமாக நாளை முற்பகலில் அனுப்புவார்கள்.",
                "source": "textbook",
                "sourcePage": 141,
            },
            {
                "korean": "방금 염색 작업이 끝나서 작업장이 더러울걸요.",
                "romanization": "Banggeum yeomsaek jageobi kkeunnaseo jageopjangi deoreoulgeollyo.",
                "tamilMeaning": "சாயமிடும் வேலை இப்போதுதான் முடிந்ததால் வேலை இடம் அநேகமாக அழுக்காக இருக்கும்.",
                "source": "textbook",
                "sourcePage": 141,
            },
            {
                "korean": "가: 플랫타이하고 웨지핀 재고가 있을까요? · 나: 아마 남은 게 있을걸요. 창고에 가서 확인해 볼게요.",
                "romanization": "Ga: Peullaettaihago wejipin jaegoga isseulkkayo? · Na: Ama nameun ge isseulgeollyo. Changgoe gaseo hwaginhae bolgeyo.",
                "tamilMeaning": "அ: ஃபிளாட் டையும் வெட்ஜ் பின்னும் இருப்பில் இருக்குமா? · ஆ: அநேகமாக மீதம் இருக்கும். கிடங்குக்குச் சென்று சரிபார்க்கிறேன்.",
                "source": "textbook",
                "sourcePage": 141,
            },
            {
                "korean": "조금 더 일찍 출근할걸.",
                "romanization": "Jogeum deo iljjik chulgeunhalgeol.",
                "tamilMeaning": "இன்னும் கொஞ்சம் சீக்கிரம் வேலைக்கு வந்திருக்கலாமே.",
                "source": "textbook",
                "sourcePage": 141,
            },
        ],
        "tipTamil": "எழுத்தில் 걸요 என்று இருந்தாலும் பேச்சில் ㄱ வலிய ஒலியாக [ㄲ] ஒலிக்கும். இது உறுதியான தகவல் அல்ல, ஊகம் மட்டுமே; அதனால் 아마 (அநேகமாக) என்ற சொல்லுடன் அடிக்கடி வரும்.",
        "sourcePages": [141],
    },
]

source_limitations = [
    "Tracks 238, 239, 240, 241, and 242 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Picture-sentence completion, grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 43,
    "slug": "chapter-43",
    "title": "건축 시공",
    "englishTitle": "Building Construction",
    "description": "Learn vocabulary for tying rebar and assembling formwork, make inferences with -(으)ㄹ 텐데 and -(으)ㄹ걸요, and explore heavy machinery at construction sites.",
    "heroImage": "/images/chapter-43/hero-building-construction.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "체결 상태를 점검해야 되니까 하루 이틀 정도는 기다려야 할걸요.",
        "romanization": "Chegyeol sangtaereul jeomgeomhaeya doenikka haru iteul jeongdoneun gidaryeoya halgeollyo.",
        "tamilMeaning": "இணைப்பின் நிலையைச் சரிபார்க்க வேண்டும் என்பதால் அநேகமாக ஒன்று அல்லது இரண்டு நாட்கள் காத்திருக்க வேண்டும்.",
        "englishMeaning": "We have to check the fastening, so we will probably need to wait a day or two.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 136–145",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 136–145. The source-book sidecar preserves the opener and objectives, the page 137 rebar vocabulary and unanswered picture-sentence task, the page 140 formwork vocabulary and unanswered word-bank task, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the heavy-machinery article with all thirteen labeled machines, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(136, 146)),
        "limitations": source_limitations,
    },
    "categories": categories,
    "vocabulary": vocabulary,
}

SPEAK_TAMIL = "கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."
ANSWER_INSTRUCTIONS = text(
    learnerEnglish="Answer the questions using the conversation.",
    learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்.",
)

pages = []
pages.append(page(1, 136,
    text("건축 시공", "Building Construction", learnerTamil="கட்டிடக் கட்டுமானம்"),
    [
        block("chapter-opening", "chapter-intro", text("건축 시공", "Building Construction", learnerTamil="கட்டிடக் கட்டுமானம்"), 1, 136,
            illustration=illustration("hero-building-construction.webp", "Printed page 136 Chapter 43 opener showing two workers in hard hats at a construction site with a tower crane and red column formwork, plus two speech bubbles about pouring concrete."),
            paragraphs=[
                text("문법: -(으)ㄹ 텐데 · -(으)ㄹ걸요", learnerEnglish="Grammar: -(으)ㄹ 텐데 · -(으)ㄹ걸요"),
                text("철근 결속 관련 어휘", "Vocabulary Related to Rebar Reinforcement", learnerTamil="இரும்புக் கம்பி கட்டுதல் தொடர்பான சொற்கள்"),
                text("거푸집 설치 관련 어휘", "Vocabulary Related to Formwork Assembly", learnerTamil="அச்சுச் சட்டம் பொருத்துதல் தொடர்பான சொற்கள்"),
                text("문화와 정보: 건설 현장의 중장비", "Culture & Information: Heavy Machinery at Construction Sites", learnerTamil="கலாச்சாரமும் தகவலும்: கட்டுமானத் தளத்தின் கனரக இயந்திரங்கள்"),
            ],
            examples=[
                text("거푸집을 설치하고 나면 바로 콘크리트를 타설해요?", learnerEnglish="Do we pour the concrete right after we assemble the formwork?", learnerTamil="அச்சுச் சட்டத்தைப் பொருத்தியவுடன் உடனே கான்கிரீட் ஊற்றுகிறோமா?"),
                text("체결 상태를 점검해야 되니까 하루 이틀 정도는 기다려야 할걸요.", learnerEnglish="We have to check the fastening, so we will probably need to wait a day or two.", learnerTamil="இணைப்பின் நிலையைச் சரிபார்க்க வேண்டும் என்பதால் அநேகமாக ஒன்று அல்லது இரண்டு நாட்கள் காத்திருக்க வேண்டும்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 136,
            paragraphs=[
                text("철근을 결속하는 방법과 이유에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the methods and reasons for binding rebar.", learnerTamil="இரும்புக் கம்பிகளைக் கட்டும் முறையையும் காரணத்தையும் பற்றி கேட்டு பதிலளிக்க முடியும்."),
                text("거푸집 설치 방법에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about how to assemble formwork.", learnerTamil="அச்சுச் சட்டத்தைப் பொருத்தும் முறையைப் பற்றி கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 137,
    text("어휘 1 · 철근 결속", "VOCABULARY 1 · Rebar Reinforcement", learnerTamil="சொற்கள் 1 · இரும்புக் கம்பி கட்டுதல்"),
    [
        block("rebar-reinforcement-vocabulary", "vocabulary", text("철근 결속 관련 어휘", "Rebar Reinforcement", learnerTamil="இரும்புக் கம்பி கட்டுதல் தொடர்பான சொற்கள்"), 2, 137,
            illustration=illustration("vocabulary/rebar-reinforcement.webp", "Printed page 137 twelve pictured terms for rebar, binding tools, concrete ingredients, and pouring concrete."),
            vocabularyIds=[f"ch43-v{i:03d}" for i in range(1, 13)]),
        block("rebar-reinforcement-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 137,
            source_note="The blue strip below the page 137 vocabulary contains eleven related words.",
            vocabularyIds=[f"ch43-v{i:03d}" for i in range(13, 24)]),
        block("rebar-picture-sentence-practice", "activity", text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 2, 137,
            illustration=illustration("practice/rebar-picture-sentences.webp", "Printed page 137 four pictures beside four unanswered sentence-completion prompts about construction materials."),
            activities=[activity("rebar-picture-sentence-completion", "open-response",
                text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("rebar-picture-sentence-1", text("(1) 결속 작업을 하려면 ____________________을/를 충분히 준비해야 돼요.", learnerEnglish="(1) To do the tying work, you need to prepare enough ____________________.", learnerTamil="(1) கட்டும் வேலையைச் செய்ய ____________________ போதுமான அளவு தயாரிக்க வேண்டும்.")),
                    question("rebar-picture-sentence-2", text("(2) 건물 바닥에 ____________________을/를 모두 배근했어요.", learnerEnglish="(2) I arranged all the ____________________ on the building floor.", learnerTamil="(2) கட்டிடத்தின் தளத்தில் ____________________ முழுவதையும் வரிசையாக அமைத்தேன்.")),
                    question("rebar-picture-sentence-3", text("(3) 배근이 끝났는데 ____________________은/는 언제 타설해요?", learnerEnglish="(3) The rebar arrangement is finished; when do we pour the ____________________?", learnerTamil="(3) கம்பி அமைக்கும் வேலை முடிந்தது; ____________________ எப்போது ஊற்றுகிறோம்?")),
                    question("rebar-picture-sentence-4", text("(4) ____________________와/과 자갈, 물, 모래를 섞어서 콘크리트를 만들어요.", learnerEnglish="(4) We make concrete by mixing ____________________ with gravel, water, and sand.", learnerTamil="(4) ____________________ உடன் ஜல்லி, தண்ணீர், மணல் ஆகியவற்றைக் கலந்து கான்கிரீட் தயாரிக்கிறோம்.")),
                ],
                note="The four picture-based blanks remain unanswered; no word is assigned to a prompt.")]),
    ]))

pages.append(page(3, 138,
    text("문법 1 · -(으)ㄹ 텐데", "GRAMMAR 1 · -(으)ㄹ 텐데", learnerTamil="இலக்கணம் 1 · -(으)ㄹ 텐데"),
    [
        block("eul-tende-grammar", "grammar", text(korean="-(으)ㄹ 텐데", learnerEnglish="Grammar: -(으)ㄹ 텐데", learnerTamil="ஒரு நிலையை ஊகித்து, அதைப் பின்னணியாகச் சொல்லும் -(으)ㄹ 텐데"), 3, 138,
            illustration=illustration("grammar/eul-tende-pattern.webp", "Printed page 138 explanation and conjugation table for -(으)ㄹ 텐데, with three examples about concrete work, binding wire, and cold weather."),
            paragraphs=[
                text("‘-(으)ㄹ 텐데’는 동사, 형용사에 붙어 앞 절에서 말하는 상황일 것으로 미루어 짐작하면서 그 짐작이 뒤 내용의 배경이 됨을 나타낸다.", "‘-(으)ㄹ 텐데’ is used to infer a situation in the first clause that then provides background for the following clause.", learnerTamil="‘-(으)ㄹ 텐데’ வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, முதல் பகுதியில் சொல்லும் சூழல் அப்படித்தான் இருக்கும் என்று ஊகித்து, அந்த ஊகம் பின்வரும் பகுதிக்குப் பின்னணியாக அமைவதைக் காட்டுகிறது."),
                text("받침이 있으면 -을 텐데, 받침이 없거나 ㄹ 받침이면 -ㄹ 텐데를 사용한다.", learnerEnglish="Use -을 텐데 after a stem ending in a consonant; use -ㄹ 텐데 after a vowel or ㄹ-ending stem.", learnerTamil="வேரில் இறுதி மெய் இருந்தால் -을 텐데, உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -ㄹ 텐데 பயன்படுத்தவும்."),
            ],
            examples=[
                text("내일은 타설 작업이 많을 텐데 미리 배근 상태를 확인해 봅시다.", learnerEnglish="There will probably be a lot of concrete pouring tomorrow, so let’s check the rebar arrangement in advance.", learnerTamil="நாளை கான்கிரீட் ஊற்றும் வேலை அதிகமாக இருக்கும்; அதனால் கம்பி அமைப்பின் நிலையை முன்கூட்டியே சரிபார்ப்போம்."),
                text("결속선을 두는 곳은 아미나 씨가 알 텐데 한번 물어보세요.", learnerEnglish="Amina probably knows where the binding wire is kept, so try asking her.", learnerTamil="கட்டுக் கம்பி வைக்கும் இடம் அமினாவுக்குத் தெரிந்திருக்கும்; ஒருமுறை கேட்டுப் பாருங்கள்."),
                text("날씨가 추울 텐데 옷을 따뜻하게 입고 가세요.", learnerEnglish="The weather will probably be cold, so dress warmly when you go.", learnerTamil="வானிலை குளிராக இருக்கும்; வெதுவெதுப்பான உடை அணிந்து செல்லுங்கள்."),
            ]),
        block("eul-tende-sentence-practice", "activity", text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the examples.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 138,
            illustration=illustration("practice/eul-tende-sentences.webp", "Printed page 138 completed example and four unanswered sentence-completion prompts using -(으)ㄹ 텐데."),
            examples=[text("배가 고프다, 식사하다 → 아침을 안 먹어서 배가 고플 텐데 식사하세요.", learnerEnglish="be hungry, have a meal → You didn’t eat breakfast, so you must be hungry; please have a meal.", learnerTamil="பசியாக இருத்தல், உணவு உண்ணுதல் → காலை உணவு சாப்பிடாததால் பசியாக இருக்கும்; உணவு உண்ணுங்கள்.")],
            activities=[activity("eul-tende-sentence-completion", "open-response",
                text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the examples.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("eul-tende-sentence-1", text("(1) 냄새가 심하다, 꼭 작업장을 환기시키다\n→ 도장 작업 후에는 ____________________.", learnerEnglish="(1) the smell is strong, be sure to ventilate the workplace\n→ After painting work, ____________________.", learnerTamil="(1) வாசனை கடுமையாக இருத்தல், வேலை இடத்தைக் கட்டாயம் காற்றோட்டமாக்குதல்\n→ பூச்சு வேலைக்குப் பிறகு ____________________.")),
                    question("eul-tende-sentence-2", text("(2) 힘들다, 일찍 퇴근해서 쉬다\n→ 오늘 작업을 많이 해서 ____________________.", learnerEnglish="(2) be tired, leave work early and rest\n→ You worked a lot today, so ____________________.", learnerTamil="(2) களைப்பாக இருத்தல், சீக்கிரம் வேலை முடித்து ஓய்வெடுத்தல்\n→ இன்று அதிகம் வேலை செய்ததால் ____________________.")),
                    question("eul-tende-sentence-3", text("(3) 어둡다, 손전등을 가져가다\n→ 창고가 ____________________.", learnerEnglish="(3) be dark, take a flashlight\n→ The storage room ____________________.", learnerTamil="(3) இருட்டாக இருத்தல், டார்ச் விளக்கை எடுத்துச் செல்லுதல்\n→ கிடங்கு ____________________.")),
                    question("eul-tende-sentence-4", text("(4) 철근 결속 작업을 하다, 결속선을 충분히 가져가다\n→ 오후에 ____________________.", learnerEnglish="(4) do rebar tying work, take enough binding wire\n→ In the afternoon, ____________________.", learnerTamil="(4) இரும்புக் கம்பி கட்டும் வேலையைச் செய்தல், கட்டுக் கம்பியைப் போதுமான அளவு எடுத்துச் செல்லுதல்\n→ பிற்பகலில் ____________________.")),
                ],
                note="The printed example is complete; all four sentence prompts remain unanswered.")]),
        block("eul-tende-conversation-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 138,
            illustration=illustration("practice/eul-tende-conversations.webp", "Printed page 138 five-item word bank, one completed example, and four unanswered conversations using -(으)ㄹ 텐데."),
            examples=[text("가: 내일 콘크리트를 타설할 텐데 준비를 잘해 주세요.\n나: 네, 철근 결속 상태를 한 번 더 점검하겠습니다.", learnerEnglish="A: We will be pouring concrete tomorrow, so please prepare well.\nB: Yes, I will check the rebar ties one more time.", learnerTamil="அ: நாளை கான்கிரீட் ஊற்றுவோம்; அதனால் நன்றாகத் தயார் செய்யுங்கள்.\nஆ: சரி, கம்பிக் கட்டுகளின் நிலையை இன்னொரு முறை சரிபார்க்கிறேன்.")],
            activities=[activity("eul-tende-conversation-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("있다", learnerEnglish="to exist; to have", learnerTamil="இருத்தல்"),
                    text("춥다", learnerEnglish="to be cold", learnerTamil="குளிராக இருத்தல்"),
                    text("비가 오다", learnerEnglish="to rain", learnerTamil="மழை பெய்தல்"),
                    text("실어야 하다", learnerEnglish="to have to load", learnerTamil="ஏற்ற வேண்டியிருத்தல்"),
                    text("콘크리트를 타설하다", learnerEnglish="to pour concrete", learnerTamil="கான்கிரீட் ஊற்றுதல்"),
                ],
                questions=[
                    question("eul-tende-conversation-1", text("(1) 가: 결속선이 더 필요할 것 같은데 재고가 있어요?\n나: 창고에 결속선이 ____________________ 제가 확인해 보겠습니다.", learnerEnglish="(1) A: I think we need more binding wire. Is there any in stock?\nB: ____________________ binding wire in the storage room; I will check.", learnerTamil="(1) அ: இன்னும் கட்டுக் கம்பி தேவைப்படும் போலிருக்கிறது; இருப்பில் இருக்கிறதா?\nஆ: கிடங்கில் கட்டுக் கம்பி ____________________; நான் சரிபார்க்கிறேன்.")),
                    question("eul-tende-conversation-2", text("(2) 가: 마두 씨, 냉동 창고에 들어가면 ____________________ 옷을 따뜻하게 입으세요.\n나: 네, 그럼 옷을 갈아입고 올게요.", learnerEnglish="(2) A: Madhu, when you go into the freezer storage, ____________________, so dress warmly.\nB: Okay, then I’ll change my clothes and come back.", learnerTamil="(2) அ: மாது, குளிர்பதனக் கிடங்குக்குள் சென்றால் ____________________; வெதுவெதுப்பான உடை அணியுங்கள்.\nஆ: சரி, அப்படியானால் உடை மாற்றிக்கொண்டு வருகிறேன்.")),
                    question("eul-tende-conversation-3", text("(3) 가: 저녁에 ____________________ 시멘트를 옮겨야 하지 않을까요?\n나: 그래요? 그럼 제가 시멘트를 창고로 옮기고 퇴근하겠습니다.", learnerEnglish="(3) A: ____________________ in the evening; shouldn’t we move the cement?\nB: Really? Then I’ll move the cement to the storage room before I leave work.", learnerTamil="(3) அ: மாலையில் ____________________; சிமெண்டை நகர்த்த வேண்டாமா?\nஆ: அப்படியா? அப்படியானால் சிமெண்டைக் கிடங்குக்கு நகர்த்திவிட்டு வேலை முடித்துச் செல்கிறேன்.")),
                    question("eul-tende-conversation-4", text("(4) 가: 지금 차에 철근을 ____________________ 누가 좀 도와줄 수 있어요?\n나: 제가 방금 작업이 끝나 쉬고 있는데 도와드릴게요.", learnerEnglish="(4) A: ____________________ the rebar onto the truck now. Can someone help?\nB: I just finished my work and am resting, so I’ll help you.", learnerTamil="(4) அ: இப்போது வண்டியில் இரும்புக் கம்பிகளை ____________________; யாராவது உதவ முடியுமா?\nஆ: என் வேலை இப்போதுதான் முடிந்து ஓய்வெடுக்கிறேன்; நான் உதவுகிறேன்.")),
                ],
                note="Only the printed example is complete; the word bank and four conversation blanks remain unanswered.")]),
    ]))

pages.append(page(4, 139,
    text("대화 1 · 철근 결속", "CONVERSATION 1 · Rebar Reinforcement", learnerTamil="உரையாடல் 1 · இரும்புக் கம்பி கட்டுதல்"),
    [
        block("rebar-tying-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 139,
            source_note="Printed audio track 238; no playable recording was supplied or found.",
            illustration=illustration("conversation/rebar-tying-dialogue.webp", "Printed page 139 conversation between a foreman and Yusuf about tying rebar intersections tightly and fetching the tying tools."),
            audio={"track": 238, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("유수프 씨, 지금부터 철근을 결속해야 되는데 결속하는 방법은 알고 있죠?", "Yusuf, we will need to tie the rebar now. You know how to do it, right?", learnerTamil="யூசுஃப், இப்போதிலிருந்து இரும்புக் கம்பிகளைக் கட்ட வேண்டும்; கட்டும் முறை தெரியும் அல்லவா?")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("네, 지난번에 해 봤습니다. 가로 철근과 세로 철근이 만나는 교차점에 결속선을 묶으면 되죠?", "Yes, I’ve done it before. I just need to tie the binding wire at the intersections of the horizontal and vertical rebar, right?", learnerTamil="ஆம், கடந்த முறை செய்திருக்கிறேன். கிடைக் கம்பியும் செங்குத்துக் கம்பியும் சந்திக்கும் இடத்தில் கட்டுக் கம்பியைக் கட்டினால் சரிதானே?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("맞아요. 철근이 움직이지 않게 결속선을 꽉 묶어야 돼요. 잘못 묶으면 콘크리트 무게 때문에 철근이 움직여요. 결속 핸들하고 결속선은 가져왔죠?", "Exactly. You need to tie the wire tightly so the rebar doesn’t move. If you tie it wrong, the rebar will shift due to the weight of the concrete. You brought the rebar tying handle and binding wire, right?", learnerTamil="சரி. இரும்புக் கம்பி அசையாதபடி கட்டுக் கம்பியை இறுக்கமாகக் கட்ட வேண்டும். தவறாகக் கட்டினால் கான்கிரீட்டின் எடையால் கம்பி நகர்ந்துவிடும். கம்பி கட்டும் கைக்கருவியையும் கட்டுக் கம்பியையும் கொண்டு வந்தீர்கள் அல்லவா?")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("아, 아직 안 들고 왔습니다. 지금 바로 가지러 가겠습니다.", "Oh, I didn’t bring them yet. I’ll go get them right now.", learnerTamil="ஓ, இன்னும் கொண்டு வரவில்லை. இப்போதே எடுத்துவரச் செல்கிறேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("창고 안이 복잡해서 찾기 힘들 텐데 내가 다녀올게요.", "The warehouse is so cluttered it might be hard to find them. I’ll go and look for it myself.", learnerTamil="கிடங்கு ஒழுங்கின்றி இருப்பதால் கண்டுபிடிக்கக் கடினமாக இருக்கும்; நான் போய்விட்டு வருகிறேன்.")]},
            ]),
        block("rebar-tying-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 139,
            illustration=illustration("practice/rebar-tying-answer-me.webp", "Printed page 139 two unanswered comprehension questions about where to tie the binding wire and what happens if it is tied wrong."),
            activities=[activity("rebar-tying-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("rebar-tying-question-1", text("결속선은 어디에 묶어야 돼요?", "Where should the binding wire be tied?", learnerTamil="கட்டுக் கம்பியை எங்கே கட்ட வேண்டும்?")),
                    question("rebar-tying-question-2", text("결속선을 잘못 묶으면 어떻게 돼요?", "What happens if the binding wire is not tied properly?", learnerTamil="கட்டுக் கம்பியைத் தவறாகக் கட்டினால் என்ன ஆகும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("rebar-tying-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL), 4, 139,
            illustration=illustration("practice/rebar-tying-speaking.webp", "Printed page 139 completed sample dialogue and two speaking cue sets about rain and a shortage of binding wire, beside a photo of concrete being poured over rebar."),
            examples=[text("가: 내일 비가 올 텐데 콘크리트를 타설할 수 있을까요?\n나: 아마 못 할 거예요. 어떻게 할지 반장님께 물어볼게요.\n가: 물어보고 저한테도 어떻게 할지 말해 주세요.", learnerEnglish="A: It will probably rain tomorrow. Will we be able to pour the concrete?\nB: We probably won’t. I’ll ask the foreman what to do.\nA: After you ask, please tell me what we’ll do too.", learnerTamil="அ: நாளை மழை பெய்யும் போலிருக்கிறது; கான்கிரீட் ஊற்ற முடியுமா?\nஆ: அநேகமாக முடியாது. என்ன செய்வது என்று மேற்பார்வையாளரிடம் கேட்கிறேன்.\nஅ: கேட்டுவிட்டு என்ன செய்வது என்று எனக்கும் சொல்லுங்கள்.")],
            activities=[activity("rebar-tying-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL),
                prompt_items=[
                    text("내일 비가 오다 · 콘크리트를 타설하다", learnerEnglish="it rains tomorrow · pour concrete", learnerTamil="நாளை மழை பெய்தல் · கான்கிரீட் ஊற்றுதல்"),
                    text("결속선이 더 없다 · 오늘 철근 결속 작업을 완료하다", learnerEnglish="there is no more binding wire · complete the rebar tying work today", learnerTamil="கட்டுக் கம்பி மேலும் இல்லாமல் இருத்தல் · இன்று கம்பி கட்டும் வேலையை முடித்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("sino-korean-rieul-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 139,
            source_note="Printed audio track 239; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/sino-korean-rieul-tensing.webp", "Printed page 139 pronunciation rule for tense ㄷ, ㅅ, and ㅈ after final ㄹ in Sino-Korean words, with six examples."),
            audio={"track": 239, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[text("한자어에서 ‘ㄹ’ 받침 뒤에 결합되는 ‘ㄷ, ㅅ, ㅈ’는 된소리로 발음한다.", "When initial consonants ‘ㄷ, ㅅ, ㅈ’ are preceded by the final consonant ‘ㄹ’ in Sino-Korean words, these consonants are pronounced as tense sounds.", learnerTamil="சீன-கொரியச் சொற்களில் இறுதி மெய் ‘ㄹ’-க்குப் பின் வரும் ‘ㄷ, ㅅ, ㅈ’ ஆகியவை வலிய ஒலிகளாக உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("(1) 갈등[갈뜽] · 발달[발딸] · 열심[열씸]", learnerEnglish="conflict · development/growth · diligence", learnerTamil="கருத்து மோதல் · வளர்ச்சி · முழு முனைப்பு"),
                text("(2) 발전[발쩐] · 갈증[갈쯩] · 물질[물찔]", learnerEnglish="development/progress · thirst · substance", learnerTamil="முன்னேற்றம் · தாகம் · பொருள்"),
            ]),
    ]))

pages.append(page(5, 140,
    text("어휘 2 · 거푸집 설치", "VOCABULARY 2 · Formwork Assembly", learnerTamil="சொற்கள் 2 · அச்சுச் சட்டம் பொருத்துதல்"),
    [
        block("formwork-assembly-vocabulary", "vocabulary", text("거푸집 설치 관련 어휘", "Formwork Assembly", learnerTamil="அச்சுச் சட்டம் பொருத்துதல் தொடர்பான சொற்கள்"), 5, 140,
            source_note="The flat tie and wedge pin are labeled inside the 체결하다 photo.",
            illustration=illustration("vocabulary/formwork-assembly.webp", "Printed page 140 pictured terms for a building under construction, a construction site, formwork, fastening, a flat tie, a wedge pin, and load pressure."),
            vocabularyIds=[f"ch43-v{i:03d}" for i in range(24, 32)]),
        block("formwork-assembly-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 140,
            source_note="The blue strip below the page 140 vocabulary contains five related words.",
            vocabularyIds=[f"ch43-v{i:03d}" for i in range(32, 37)]),
        block("formwork-word-bank-practice", "activity", text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 5, 140,
            illustration=illustration("practice/formwork-word-bank.webp", "Printed page 140 five-item word bank and five unanswered sentence-completion prompts about formwork."),
            activities=[activity("formwork-word-bank-sentences", "open-response",
                text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("거푸집", learnerEnglish="formwork", learnerTamil="அச்சுச் சட்டம்"),
                    text("공사장", learnerEnglish="construction site", learnerTamil="கட்டுமானத் தளம்"),
                    text("하중을 받다", learnerEnglish="to bear a load", learnerTamil="பாரத்தைத் தாங்குதல்"),
                    text("체결하다", learnerEnglish="to fasten", learnerTamil="இறுக்கிப் பொருத்துதல்"),
                    text("건물을 짓다", learnerEnglish="to build a building", learnerTamil="கட்டிடம் கட்டுதல்"),
                ],
                questions=[
                    question("formwork-word-bank-1", text("(1) 이곳에 내년부터 새 ____________________(으)려고 준비 중이에요.", learnerEnglish="(1) We are preparing to ____________________ (new) here from next year.", learnerTamil="(1) அடுத்த ஆண்டிலிருந்து இங்கே புதிய ____________________ தயாராகி வருகிறோம்.")),
                    question("formwork-word-bank-2", text("(2) 거푸집이 움직이지 않게 웨지핀과 플랫타이로 ____________________아/어 주세요", learnerEnglish="(2) Please ____________________ with wedge pins and flat ties so that the formwork does not move", learnerTamil="(2) அச்சுச் சட்டம் அசையாதபடி வெட்ஜ் பின், ஃபிளாட் டை ஆகியவற்றால் ____________________")),
                    question("formwork-word-bank-3", text("(3) 학교 근처에 아파트 ____________________이/가 있어서 소음이 심해요.", learnerEnglish="(3) There is an apartment ____________________ near the school, so it is very noisy.", learnerTamil="(3) பள்ளிக்கு அருகில் அடுக்குமாடிக் குடியிருப்பு ____________________ இருப்பதால் சத்தம் அதிகமாக உள்ளது.")),
                    question("formwork-word-bank-4", text("(4) 철근 결속 작업을 마쳤으니까 이제 ____________________을/를 설치할 거예요.", learnerEnglish="(4) We have finished tying the rebar, so now we will install the ____________________.", learnerTamil="(4) இரும்புக் கம்பி கட்டும் வேலை முடிந்ததால் இப்போது ____________________ பொருத்தப் போகிறோம்.")),
                    question("formwork-word-bank-5", text("(5) 타설을 하면 콘크리트가 무거워서 거푸집 아래쪽은 큰 ____________________아요/어요.", learnerEnglish="(5) When pouring, the concrete is heavy, so the lower part of the formwork ____________________ (great).", learnerTamil="(5) கான்கிரீட் ஊற்றும்போது அது கனமாக இருப்பதால் அச்சுச் சட்டத்தின் கீழ்ப்பகுதி அதிக ____________________.")),
                ],
                note="The printed word bank and all five blanks remain unanswered; no option is assigned to a sentence.")]),
    ]))

pages.append(page(6, 141,
    text("문법 2 · -(으)ㄹ걸요", "GRAMMAR 2 · -(으)ㄹ걸요", learnerTamil="இலக்கணம் 2 · -(으)ㄹ걸요"),
    [
        block("eulgeolyo-grammar", "grammar", text(korean="-(으)ㄹ걸요", learnerEnglish="Grammar: -(으)ㄹ걸요", learnerTamil="பேச்சில் ஊகத்தைச் சொல்லும் -(으)ㄹ걸요"), 6, 141,
            illustration=illustration("grammar/eulgeolyo-pattern.webp", "Printed page 141 explanation, conjugation table, and examples for -(으)ㄹ걸요, with a tip on using -(으)ㄹ걸 for light regret."),
            paragraphs=[
                text("‘-(으)ㄹ걸요’는 동사, 형용사에 붙여 말하는 사람이 어떤 일이나 상황을 추측할 때 사용한다. 주로 말할 때 사용하며 문장의 끝부분을 올려 발음한다.", "‘-(으)ㄹ걸요’ is used to express a guess or assumption about a situation or event. It is mostly used in conversation with a rising intonation at the end of the sentence.", learnerTamil="ஒரு செயல் அல்லது சூழலைப் பற்றிப் பேசுபவர் ஊகிக்கும்போது வினைச்சொல் அல்லது பெயரடையுடன் ‘-(으)ㄹ걸요’ சேர்க்கப்படுகிறது. இது பெரும்பாலும் பேச்சில் வரும்; வாக்கியத்தின் முடிவில் குரலை உயர்த்தி உச்சரிக்க வேண்டும்."),
                text("받침이 있으면 -을걸요, 받침이 없거나 ㄹ 받침이면 -ㄹ걸요를 사용한다.", learnerEnglish="Use -을걸요 after a stem ending in a consonant; use -ㄹ걸요 after a vowel or ㄹ-ending stem.", learnerTamil="வேரில் இறுதி மெய் இருந்தால் -을걸요, உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -ㄹ걸요 பயன்படுத்தவும்."),
                text("‘요’가 없는 ‘-(으)ㄹ걸’은 추측의 의미 이외에 혼잣말에 쓰여 가벼운 후회의 의미를 나타낸다.", "Without ‘요’, ‘-(으)ㄹ걸’ can also imply light regret when spoken to oneself.", learnerTamil="‘요’ இல்லாத ‘-(으)ㄹ걸’ ஊகப் பொருளைத் தவிர, தனக்குத் தானே பேசும்போது லேசான வருத்தத்தையும் குறிக்கும்."),
            ],
            examples=[
                text("오늘 작업한 상품은 내일 오전에 출고할걸요.", learnerEnglish="The products we worked on today will probably be shipped tomorrow morning.", learnerTamil="இன்று வேலை செய்த பொருட்களை அநேகமாக நாளை முற்பகலில் அனுப்புவார்கள்."),
                text("방금 염색 작업이 끝나서 작업장이 더러울걸요.", learnerEnglish="The dyeing work just finished, so the workplace is probably dirty.", learnerTamil="சாயமிடும் வேலை இப்போதுதான் முடிந்ததால் வேலை இடம் அநேகமாக அழுக்காக இருக்கும்."),
                text("가: 플랫타이하고 웨지핀 재고가 있을까요?\n나: 아마 남은 게 있을걸요. 창고에 가서 확인해 볼게요.", learnerEnglish="A: Do we have flat ties and wedge pins in stock?\nB: There are probably some left. I’ll go to the storage room and check.", learnerTamil="அ: ஃபிளாட் டையும் வெட்ஜ் பின்னும் இருப்பில் இருக்குமா?\nஆ: அநேகமாக மீதம் இருக்கும். கிடங்குக்குச் சென்று சரிபார்க்கிறேன்."),
                text("조금 더 일찍 출근할걸.", learnerEnglish="I should have come to work a little earlier.", learnerTamil="இன்னும் கொஞ்சம் சீக்கிரம் வேலைக்கு வந்திருக்கலாமே."),
            ]),
        block("eulgeolyo-conversation-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the examples.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 141,
            illustration=illustration("practice/eulgeolyo-conversations.webp", "Printed page 141 five-item word bank, one completed example, and four unanswered conversations using -(으)ㄹ걸요."),
            examples=[text("가: 콘크리트 믹서는 언제 와요?\n나: 오전에 출발했으니까 곧 도착할걸요.", learnerEnglish="A: When is the concrete mixer coming?\nB: It left in the morning, so it will probably arrive soon.", learnerTamil="அ: கான்கிரீட் கலவை லாரி எப்போது வரும்?\nஆ: முற்பகலிலேயே புறப்பட்டதால் அநேகமாக விரைவில் வந்துவிடும்.")],
            activities=[activity("eulgeolyo-conversation-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the examples.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("있다", learnerEnglish="to exist; to have", learnerTamil="இருத்தல்"),
                    text("되다", learnerEnglish="to be fine; to work out", learnerTamil="சரியாக இருத்தல்; ஆகுதல்"),
                    text("걸리다", learnerEnglish="to take (time)", learnerTamil="நேரம் எடுத்தல்"),
                    text("식사하다", learnerEnglish="to have a meal", learnerTamil="உணவு உண்ணுதல்"),
                    text("도착하다", learnerEnglish="to arrive", learnerTamil="வந்து சேருதல்"),
                ],
                questions=[
                    question("eulgeolyo-conversation-1", text("(1) 가: 웨지핀이 부족한데 더 있을까요?\n나: 웨지핀은 창고에 더 ____________________. 창고에서 가져오면 될 거예요.", learnerEnglish="(1) A: We don’t have enough wedge pins. Are there any more?\nB: ____________________ more wedge pins in the storage room. You can bring them from there.", learnerTamil="(1) அ: வெட்ஜ் பின் போதவில்லை; இன்னும் இருக்குமா?\nஆ: வெட்ஜ் பின் கிடங்கில் இன்னும் ____________________. கிடங்கிலிருந்து கொண்டு வந்தால் போதும்.")),
                    question("eulgeolyo-conversation-2", text("(2) 가: 기둥 거푸집 설치는 혼자 하면 되나요?\n나: 혼자 하면 오래 ____________________. 유수프 씨하고 같이 하세요.", learnerEnglish="(2) A: Can I install the column formwork alone?\nB: If you do it alone, ____________________ a long time. Do it together with Yusuf.", learnerTamil="(2) அ: தூணின் அச்சுச் சட்டத்தைத் தனியாகப் பொருத்தலாமா?\nஆ: தனியாகச் செய்தால் அதிக நேரம் ____________________. யூசுஃப்புடன் சேர்ந்து செய்யுங்கள்.")),
                    question("eulgeolyo-conversation-3", text("(3) 가: 유수프 씨가 안 보이는데 어디에서 뭘 하고 있어요?\n나: 아마 식당에서 ____________________. 너무 바빠서 점심시간에 밥을 못 먹었거든요.", learnerEnglish="(3) A: I don’t see Yusuf. Where is he and what is he doing?\nB: ____________________ in the cafeteria. He was so busy that he couldn’t eat at lunchtime.", learnerTamil="(3) அ: யூசுஃப்பைக் காணவில்லையே; எங்கே என்ன செய்துகொண்டிருக்கிறார்?\nஆ: அநேகமாக உணவகத்தில் ____________________. மிகவும் பிஸியாக இருந்ததால் மதிய உணவு நேரத்தில் சாப்பிட முடியவில்லை.")),
                    question("eulgeolyo-conversation-4", text("(4) 가: 다음에 무슨 작업을 할지 누구한테 물어보면 될까요?\n나: 반장님이 알고 있을 테니까 반장님한테 물어보면 ____________________.", learnerEnglish="(4) A: Whom should I ask about what work to do next?\nB: The foreman will know, so if you ask him, ____________________.", learnerTamil="(4) அ: அடுத்து என்ன வேலை செய்வது என்று யாரிடம் கேட்கலாம்?\nஆ: மேற்பார்வையாளருக்குத் தெரிந்திருக்கும்; அவரிடம் கேட்டால் ____________________.")),
                ],
                note="Only the printed example is complete; the word bank and four conversation blanks remain unanswered.")]),
        block("eulgeolyo-picture-speaking-practice", "activity", text("[보기]와 같이 대화해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்."), 6, 141,
            illustration=illustration("practice/eulgeolyo-picture-speaking.webp", "Printed page 141 completed example about assembling formwork and three unanswered picture-based speaking prompts."),
            examples=[text("가: 반장님, 유수프 씨는 지금 뭐 해요?\n나: 글쎄요, 아마 거푸집을 설치하고 있을걸요.", learnerEnglish="A: Banjangnim, what is Yusuf doing now?\nB: Well, he is probably assembling the formwork.", learnerTamil="அ: மேற்பார்வையாளரே, யூசுஃப் இப்போது என்ன செய்கிறார்?\nஆ: சரியாகத் தெரியவில்லை; அநேகமாக அச்சுச் சட்டத்தைப் பொருத்திக்கொண்டிருப்பார்.")],
            activities=[activity("eulgeolyo-picture-speaking-prompts", "speaking",
                text("[보기]와 같이 대화해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("(1) 콘크리트를 타설하다", learnerEnglish="(1) to pour concrete", learnerTamil="(1) கான்கிரீட் ஊற்றுதல்"),
                    text("(2) 배근 작업을 하다", learnerEnglish="(2) to do rebar arrangement work", learnerTamil="(2) கம்பி அமைக்கும் வேலையைச் செய்தல்"),
                    text("(3) 철근을 결속하다", learnerEnglish="(3) to tie rebar", learnerTamil="(3) இரும்புக் கம்பிகளைக் கட்டுதல்"),
                ],
                note="The first printed exchange is a completed example; all three pictured speaking prompts remain unanswered.")]),
    ]))

pages.append(page(7, 142,
    text("대화 2 · 거푸집 설치", "CONVERSATION 2 · Formwork Assembly", learnerTamil="உரையாடல் 2 · அச்சுச் சட்டம் பொருத்துதல்"),
    [
        block("formwork-assembly-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 142,
            source_note="Printed audio track 240; no playable recording was supplied or found.",
            illustration=illustration("conversation/formwork-assembly-dialogue.webp", "Printed page 142 conversation between a foreman and Yusuf about using wedge pins and flat ties on formwork and waiting before pouring concrete."),
            audio={"track": 240, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("오늘은 거푸집을 설치해야 할 텐데 웨지핀하고 플랫타이는 가져왔죠?", "Today we need to assemble the formwork. Did you bring the wedge pins and flat ties?", learnerTamil="இன்று அச்சுச் சட்டத்தைப் பொருத்த வேண்டியிருக்கும்; வெட்ஜ் பின்னையும் ஃபிளாட் டையையும் கொண்டு வந்தீர்கள் அல்லவா?")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("네, 가져왔습니다. 그런데 웨지핀하고 플랫타이를 어떻게 사용해야 돼요?", "Yes, I brought them. But how do I use the wedge pins and flat ties?", learnerTamil="ஆம், கொண்டு வந்தேன். ஆனால் வெட்ஜ் பின்னையும் ஃபிளாட் டையையும் எப்படிப் பயன்படுத்த வேண்டும்?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("양 옆의 거푸집은 웨지핀으로 고정하고 마주보는 거푸집은 플랫타이로 고정하면 돼요. 그리고 가장 아래에 있는 거푸집은 콘크리트를 타설할 때 하중을 많이 받으니까 플랫타이를 두 개씩 쓰고요.", "Use the wedge pins to fasten the formwork on both sides and the flat ties for the facing formwork. And for the lowest formwork use two flat ties since it gets a lot of pressure when pouring concrete.", learnerTamil="இரு பக்கங்களிலும் உள்ள அச்சுச் சட்டங்களை வெட்ஜ் பின்னாலும், எதிரெதிராக உள்ளவற்றை ஃபிளாட் டையாலும் நிலைநிறுத்தினால் போதும். மிகக் கீழே உள்ள அச்சுச் சட்டம் கான்கிரீட் ஊற்றும்போது அதிகப் பாரத்தைத் தாங்குவதால், அங்கே ஒவ்வொரு இடத்திலும் இரண்டு ஃபிளாட் டை பயன்படுத்துங்கள்.")]},
                {"speaker": "유수프", "speakerEnglish": "Yusuf", "lines": [text("알겠습니다. 그런데 거푸집을 설치하고 나면 바로 콘크리트를 타설해요?", "Got it. After fastening the formwork, do we pour the concrete right away?", learnerTamil="சரி. ஆனால் அச்சுச் சட்டத்தைப் பொருத்தியவுடன் உடனே கான்கிரீட் ஊற்றுகிறோமா?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("체결 상태도 확인하고 타설 준비도 해야 되니까 하루이틀 정도는 기다려야 할걸요.", "We need to check the fastening and prepare to pour the concrete, so we’ll probably need to wait a day or two.", learnerTamil="இணைப்பின் நிலையைச் சரிபார்த்து, கான்கிரீட் ஊற்றுவதற்கும் தயார் செய்ய வேண்டும் என்பதால் அநேகமாக ஒன்று அல்லது இரண்டு நாட்கள் காத்திருக்க வேண்டும்.")]},
            ]),
        block("formwork-assembly-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 142,
            illustration=illustration("practice/formwork-assembly-answer-me.webp", "Printed page 142 two unanswered comprehension questions about flat ties on the lowest formwork and the next step after assembly."),
            activities=[activity("formwork-assembly-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("formwork-assembly-question-1", text("아래쪽 거푸집에는 플랫타이를 몇 개 사용해요? 이유는 뭐예요?", "How many flat ties should be used for the lowest formwork? Why?", learnerTamil="கீழ்ப்பக்க அச்சுச் சட்டத்திற்கு எத்தனை ஃபிளாட் டை பயன்படுத்த வேண்டும்? காரணம் என்ன?")),
                    question("formwork-assembly-question-2", text("거푸집 설치가 끝나면 무엇을 해요?", "What should be done after the formwork assembly is finished?", learnerTamil="அச்சுச் சட்டம் பொருத்தும் வேலை முடிந்ததும் என்ன செய்ய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("formwork-assembly-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL), 7, 142,
            illustration=illustration("practice/formwork-assembly-speaking.webp", "Printed page 142 completed sample dialogue and two speaking cue sets about finishing one construction step before the next."),
            examples=[text("가: 철근 결속 작업을 마쳤는데 오늘 거푸집 설치도 해요?\n나: 거푸집 설치는 내일 할걸요. 일이 끝났으면 좀 쉬세요.\n가: 그럼 쉬기 전에 철근 결속 상태를 한 번 더 점검해 보겠습니다.", learnerEnglish="A: I finished tying the rebar. Are we also installing the formwork today?\nB: We’ll probably install the formwork tomorrow. If your work is done, get some rest.\nA: Then before I rest, I’ll check the rebar ties one more time.", learnerTamil="அ: இரும்புக் கம்பி கட்டும் வேலையை முடித்துவிட்டேன்; இன்று அச்சுச் சட்டத்தையும் பொருத்துகிறோமா?\nஆ: அச்சுச் சட்டத்தை அநேகமாக நாளை பொருத்துவோம். வேலை முடிந்திருந்தால் கொஞ்சம் ஓய்வெடுங்கள்.\nஅ: அப்படியானால் ஓய்வெடுப்பதற்கு முன் கம்பிக் கட்டுகளின் நிலையை இன்னொரு முறை சரிபார்க்கிறேன்.")],
            activities=[activity("formwork-assembly-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil=SPEAK_TAMIL),
                prompt_items=[
                    text("철근 결속 작업을 마치다 · 거푸집 설치 · 철근 결속", learnerEnglish="finish the rebar tying work · formwork installation · rebar tying", learnerTamil="இரும்புக் கம்பி கட்டும் வேலையை முடித்தல் · அச்சுச் சட்டம் பொருத்துதல் · இரும்புக் கம்பி கட்டுதல்"),
                    text("거푸집 설치를 완료하다 · 콘크리트 타설 · 거푸집 설치", learnerEnglish="complete the formwork installation · concrete pouring · formwork installation", learnerTamil="அச்சுச் சட்டம் பொருத்தும் வேலையை நிறைவு செய்தல் · கான்கிரீட் ஊற்றுதல் · அச்சுச் சட்டம் பொருத்துதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-watch-and-follow", "useful-expression", text("잘 보고 따라 해 봐요.", "Watch closely and try to follow along.", learnerTamil="நன்றாகப் பார்த்து அதேபோல் செய்து பாருங்கள்."), 7, 142,
            source_note="Printed audio track 241; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/watch-and-follow-along.webp", "Printed page 142 useful expression 잘 보고 따라 해 봐요, meaning ‘Watch closely and try to follow along,’ with a short request-and-answer example."),
            audio={"track": 241, "status": "unavailable", "note": AUDIO_NOTE},
            examples=[
                text("가: 반장님, 어떻게 하는지 한 번만 더 보여 주세요.", "Banjangnim, could you show me one more time how to do it?", learnerTamil="அ: மேற்பார்வையாளரே, எப்படிச் செய்வது என்று இன்னும் ஒரே ஒரு முறை காட்டுங்கள்."),
                text("나: 알았어요. 다시 한번 잘 보고 따라 해 봐요.", "Okay. Watch closely again and try to follow along.", learnerTamil="ஆ: சரி. மீண்டும் ஒருமுறை நன்றாகப் பார்த்து அதேபோல் செய்து பாருங்கள்."),
            ]),
    ]))

pages.append(page(8, 143,
    text("문화와 정보 · 건설 현장의 중장비", "CULTURE & INFORMATION · Heavy Machinery at Construction Sites", learnerTamil="கலாச்சாரமும் தகவலும் · கட்டுமானத் தளத்தின் கனரக இயந்திரங்கள்"),
    [
        block("heavy-machinery-culture", "culture", text("건설 현장의 중장비", "Heavy Machinery at Construction Sites", learnerTamil="கட்டுமானத் தளத்தின் கனரக இயந்திரங்கள்"), 8, 143,
            illustration=illustration("culture/heavy-machinery-overview.webp", "Printed page 143 introduction explaining that construction machinery is grouped by purpose and must be used safely."),
            paragraphs=[
                text(
                    "교량이나 도로, 큰 건물을 짓는 대규모의 공사 현장에서는 다양한 중장비가 사용됩니다. 건설 중장비는 사용 목적에 따라 아래와 같이 토목 장비, 운반 장비, 포장 장비 등으로 분류되는데 무엇보다 안전하게 사용하는 것이 중요합니다.",
                    "In large-scale construction sites, such as those for bridges, roads, or large buildings, a variety of heavy equipment is used. Construction machinery is classified based on its purpose into categories such as civil engineering equipment, transportation equipment, and paving equipment. Ensuring safety with the use of these machines is of utmost importance.",
                    learnerTamil="பாலங்கள், சாலைகள், பெரிய கட்டிடங்கள் போன்றவற்றைக் கட்டும் பெரிய கட்டுமானத் தளங்களில் பல்வேறு கனரக இயந்திரங்கள் பயன்படுத்தப்படுகின்றன. அவை பயன்பாட்டு நோக்கத்தைப் பொறுத்து, கீழே உள்ளபடி சிவில் பொறியியல் இயந்திரங்கள், போக்குவரத்து இயந்திரங்கள், சாலை அமைக்கும் இயந்திரங்கள் எனப் பிரிக்கப்படுகின்றன. எல்லாவற்றையும் விட அவற்றைப் பாதுகாப்பாகப் பயன்படுத்துவதே முக்கியம்.",
                ),
            ]),
        block("civil-engineering-equipment-culture", "culture", text("토목 장비", "civil engineering equipment", learnerTamil="சிவில் பொறியியல் இயந்திரங்கள்"), 8, 143,
            illustration=illustration("culture/civil-engineering-equipment.webp", "Printed page 143 photos and descriptions of a bulldozer, crane, excavator, scraper, and loader."),
            examples=[
                text("불도저 · 땅을 깎거나 평평하게 하는 장비", "bulldozer · machine used for grading or leveling land", learnerTamil="புல்டோசர் · நிலத்தைச் செதுக்கவோ சமப்படுத்தவோ பயன்படும் இயந்திரம்"),
                text("크레인 · 무거운 것을 옮기는 장비", "crane · machine used for lifting and moving heavy objects", learnerTamil="கிரேன் · கனமான பொருட்களைத் தூக்கி நகர்த்தும் இயந்திரம்"),
                text("굴착기 · 땅을 파거나 암석을 뚫는 장비", "excavator · machine used for digging soil or breaking rock", learnerTamil="அகழ்வு இயந்திரம் (எக்ஸ்கவேட்டர்) · நிலத்தைத் தோண்டவோ பாறையைத் துளைக்கவோ பயன்படும் இயந்திரம்"),
                text("스크레이퍼 · 도로의 표면을 긁어내거나 평평하게 하는 장비", "scraper · machine used for scraping or leveling road surfaces", learnerTamil="ஸ்கிரேப்பர் · சாலையின் மேற்பரப்பைச் சுரண்டவோ சமப்படுத்தவோ பயன்படும் இயந்திரம்"),
                text("로더 · 흙이나 모래를 트럭에 싣거나 운반하는 장비", "loader · machine used for scooping and transporting soil or sand into trucks", learnerTamil="லோடர் · மண் அல்லது மணலை லாரியில் ஏற்றவோ எடுத்துச் செல்லவோ பயன்படும் இயந்திரம்"),
            ]),
        block("transportation-equipment-culture", "culture", text("운반 장비", "transportation equipment", learnerTamil="போக்குவரத்து இயந்திரங்கள்"), 8, 143,
            illustration=illustration("culture/transportation-equipment.webp", "Printed page 143 photos and descriptions of a dump truck, concrete mixer truck, tractor, and forklift."),
            examples=[
                text("덤프트럭 · 흙이나 자갈 등을 실어 운반하는 차량", "dump truck · vehicle used for transporting and carrying soil, gravel, or other materials", learnerTamil="டிப்பர் லாரி · மண், ஜல்லி போன்றவற்றை ஏற்றிச் செல்லும் வாகனம்"),
                text("콘크리트 믹서 트럭 · 콘크리트를 섞으면서 운반하는 차량", "concrete mixer truck · vehicle used for transporting and mixing concrete while in transit", learnerTamil="கான்கிரீட் கலவை லாரி · கான்கிரீட்டைக் கலந்துகொண்டே எடுத்துச் செல்லும் வாகனம்"),
                text("트랙터 · 무거운 장비나 짐을 견인하는 차량", "tractor · vehicle used for towing heavy equipment or loads", learnerTamil="டிராக்டர் · கனமான இயந்திரங்களையோ சுமைகளையோ இழுத்துச் செல்லும் வாகனம்"),
                text("지게차 · 무거운 물건을 들어 올려 운반하는 차량", "forklift · vehicle used for lifting and transporting heavy objects", learnerTamil="ஃபோர்க்லிஃப்ட் · கனமான பொருட்களைத் தூக்கி எடுத்துச் செல்லும் வாகனம்"),
            ]),
        block("paving-equipment-culture", "culture", text("포장 장비", "paving equipment", learnerTamil="சாலை அமைக்கும் இயந்திரங்கள்"), 8, 143,
            illustration=illustration("culture/paving-equipment.webp", "Printed page 143 photos and descriptions of a grader, roller, concrete pump truck, and asphalt spreader."),
            examples=[
                text("그레이더 · 땅바닥을 고르거나 정리하는 데 사용하는 장비", "grader · machine used for leveling and smoothing surfaces such as roads or ground", learnerTamil="கிரேடர் · தரையைச் சமப்படுத்தவோ ஒழுங்குபடுத்தவோ பயன்படும் இயந்திரம்"),
                text("롤러 · 흙이나 아스팔트 등의 재료를 압축하고 지면을 다지는 데 사용하는 장비", "roller · machine used for compacting materials such as soil or asphalt and for flattening surfaces", learnerTamil="ரோலர் · மண், அஸ்பால்ட் போன்றவற்றை அழுத்தி நிலத்தை இறுக்கப் பயன்படும் இயந்திரம்"),
                text("콘크리트 펌프 트럭 · 콘크리트를 구조물의 표면에 뿌리는 장비", "concrete pump truck · machine used for spreading concrete on the surface of structures", learnerTamil="கான்கிரீட் பம்ப் லாரி · கட்டமைப்பின் மேற்பரப்பில் கான்கிரீட்டை ஊற்றிப் பரப்பும் இயந்திரம்"),
                text("아스팔트 살포기 · 아스팔트 혼합물을 도로 표면에 뿌리는 장비", "asphalt spreader · machine used for spreading asphalt mixture on the surface of roads", learnerTamil="அஸ்பால்ட் பரப்பி · அஸ்பால்ட் கலவையைச் சாலையின் மேற்பரப்பில் பரப்பும் இயந்திரம்"),
            ]),
        block("building-construction-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 143,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 143 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["rebar-tying-methods-and-reasons", "formwork-assembly-methods", "situation-inferences"],
            paragraphs=[
                text("철근을 결속하는 방법과 이유에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the methods and reasons for binding rebar.", learnerTamil="இரும்புக் கம்பிகளைக் கட்டும் முறையையும் காரணத்தையும் பற்றி என்னால் கேட்டு பதிலளிக்க முடியும்."),
                text("거푸집 설치 방법에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about how to assemble formwork.", learnerTamil="அச்சுச் சட்டத்தைப் பொருத்தும் முறையைப் பற்றி என்னால் கேட்டு பதிலளிக்க முடியும்."),
                text("어떤 상황에 대한 추측을 말할 수 있다.", "I can make inferences about certain situations.", learnerTamil="ஒரு சூழலைப் பற்றிய ஊகத்தை என்னால் சொல்ல முடியும்."),
            ]),
    ]))

BLANK_ENGLISH = "Choose the most appropriate word for the blank."
BLANK_TAMIL = "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."
reading_questions = [
    question("reading-question-1",
        text("다음 그림과 관계있는 내용은 무엇입니까?", learnerEnglish="What is related to the following picture?", learnerTamil="பின்வரும் படத்துடன் தொடர்புடைய தகவல் எது?"),
        options=[
            option("reading-question-1-option-1", "① 굴착기 - 땅을 파요.", "① Excavator – it digs the ground.", "① அகழ்வு இயந்திரம் – நிலத்தைத் தோண்டுகிறது."),
            option("reading-question-1-option-2", "② 굴착기 - 흙을 깎아요.", "② Excavator – it cuts away soil.", "② அகழ்வு இயந்திரம் – மண்ணைச் செதுக்குகிறது."),
            option("reading-question-1-option-3", "③ 콘크리트 믹서 - 콘크리트를 다져요.", "③ Concrete mixer – it compacts concrete.", "③ கான்கிரீட் கலவை லாரி – கான்கிரீட்டை அழுத்தி இறுக்குகிறது."),
            option("reading-question-1-option-4", "④ 콘크리트 믹서 - 콘크리트를 운반해요.", "④ Concrete mixer – it transports concrete.", "④ கான்கிரீட் கலவை லாரி – கான்கிரீட்டை எடுத்துச் செல்கிறது."),
        ]),
    question("reading-question-2",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish=BLANK_ENGLISH, learnerTamil=BLANK_TAMIL),
        stimulus=[text("이제 ____________________을/를 설치해야 합니다. 이 작업에는 플랫타이와 웨지핀이 필요합니다.", learnerEnglish="Now we have to install the ____________________. This work requires flat ties and wedge pins.", learnerTamil="இப்போது ____________________ பொருத்த வேண்டும். இந்த வேலைக்கு ஃபிளாட் டையும் வெட்ஜ் பின்னும் தேவை.")],
        options=[
            option("reading-question-2-option-1", "① 철근", "① rebar", "① இரும்புக் கம்பி"),
            option("reading-question-2-option-2", "② 건물", "② building", "② கட்டிடம்"),
            option("reading-question-2-option-3", "③ 시멘트", "③ cement", "③ சிமெண்ட்"),
            option("reading-question-2-option-4", "④ 거푸집", "④ formwork", "④ அச்சுச் சட்டம்"),
        ]),
    question("reading-question-3",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish=BLANK_ENGLISH, learnerTamil=BLANK_TAMIL),
        stimulus=[text("오늘은 콘크리트를 ____________________ 날입니다. 곧 공사장에 콘크리트 믹서 트럭이 도착할 겁니다.", learnerEnglish="Today is the day for ____________________ concrete. The concrete mixer truck will arrive at the construction site soon.", learnerTamil="இன்று கான்கிரீட்டை ____________________ நாள். விரைவில் கட்டுமானத் தளத்திற்குக் கான்கிரீட் கலவை லாரி வந்து சேரும்.")],
        options=[
            option("reading-question-3-option-1", "① 타설하는", "① pouring", "① ஊற்றும்"),
            option("reading-question-3-option-2", "② 해체하는", "② dismantling", "② கழற்றிப் பிரிக்கும்"),
            option("reading-question-3-option-3", "③ 검사하는", "③ inspecting", "③ பரிசோதிக்கும்"),
            option("reading-question-3-option-4", "④ 체결하는", "④ fastening", "④ இறுக்கிப் பொருத்தும்"),
        ]),
    question("reading-question-4",
        text("빈칸에 들어갈 알맞은 표현을 골라 문장을 완성하십시오.", learnerEnglish="Choose the correct expression for the blank and complete the sentence.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுத்து வாக்கியத்தை நிறைவு செய்யவும்."),
        stimulus=[text("철근을 튼튼하게 고정하면 콘크리트를 부어도 철근이 움직이지 않습니다. 철근을 고정할 때에는 결속선과 결속 핸들로 잘 ____________________.", learnerEnglish="If the rebar is fixed firmly, it does not move even when concrete is poured. When fixing rebar, ____________________ well with binding wire and a rebar tying handle.", learnerTamil="இரும்புக் கம்பியை உறுதியாக நிலைநிறுத்தினால் கான்கிரீட் ஊற்றினாலும் கம்பி அசையாது. கம்பியை நிலைநிறுத்தும்போது கட்டுக் கம்பியாலும் கம்பி கட்டும் கைக்கருவியாலும் நன்றாக ____________________.")],
        options=[
            option("reading-question-4-option-1", "① 묶어야 고정할 수 있습니다", "① it must be tied to be fixed", "① கட்டினால்தான் நிலைநிறுத்த முடியும்"),
            option("reading-question-4-option-2", "② 갈아야 고정할 수 있습니다", "② it must be ground to be fixed", "② அரைத்தால்தான் நிலைநிறுத்த முடியும்"),
            option("reading-question-4-option-3", "③ 구부려야 고정할 수 있습니다", "③ it must be bent to be fixed", "③ வளைத்தால்தான் நிலைநிறுத்த முடியும்"),
            option("reading-question-4-option-4", "④ 도려내야 고정할 수 있습니다", "④ it must be cut out to be fixed", "④ வெட்டி எடுத்தால்தான் நிலைநிறுத்த முடியும்"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the text and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("교량이나 도로, 큰 건물을 짓는 대규모의 공사 현장에서는 다양한 중장비가 사용됩니다. 건설 중장비는 사용 목적에 따라 분류됩니다. 크게 토목 장비, 운반 장비, 포장 장비로 나누는데 무엇보다 안전하게 사용하는 것이 중요합니다.", learnerEnglish="A variety of heavy equipment is used at large-scale construction sites where bridges, roads, or large buildings are built. Construction machinery is classified by its purpose of use. It is broadly divided into civil engineering, transportation, and paving equipment, and above all it is important to use it safely.", learnerTamil="பாலங்கள், சாலைகள், பெரிய கட்டிடங்கள் கட்டும் பெரிய கட்டுமானத் தளங்களில் பல்வேறு கனரக இயந்திரங்கள் பயன்படுத்தப்படுகின்றன. அவை பயன்பாட்டு நோக்கத்தைப் பொறுத்து வகைப்படுத்தப்படுகின்றன. சிவில் பொறியியல் இயந்திரங்கள், போக்குவரத்து இயந்திரங்கள், சாலை அமைக்கும் இயந்திரங்கள் எனப் பெரிதாகப் பிரிக்கப்படுகின்றன; எல்லாவற்றையும் விட அவற்றைப் பாதுகாப்பாகப் பயன்படுத்துவதே முக்கியம்.")],
        options=[
            option("reading-question-5-option-1", "① 큰 공사 현장에서는 다양한 중장비를 사용합니다.", "① Large construction sites use a variety of heavy equipment.", "① பெரிய கட்டுமானத் தளங்களில் பல்வேறு கனரக இயந்திரங்கள் பயன்படுத்தப்படுகின்றன."),
            option("reading-question-5-option-2", "② 건설 중장비는 크게 두 종류로 분류할 수 있습니다.", "② Construction machinery can be broadly classified into two types.", "② கட்டுமான இயந்திரங்களைப் பெரிதாக இரண்டு வகைகளாகப் பிரிக்கலாம்."),
            option("reading-question-5-option-3", "③ 공사 규모에 따라 건설 중장비를 분류할 수 있습니다.", "③ Construction machinery can be classified by the scale of the construction.", "③ கட்டுமானத்தின் அளவைப் பொறுத்துக் கட்டுமான இயந்திரங்களை வகைப்படுத்தலாம்."),
            option("reading-question-5-option-4", "④ 건설 중장비는 고장 없이 사용하는 것이 가장 중요합니다.", "④ The most important thing is to use construction machinery without breakdowns.", "④ கட்டுமான இயந்திரங்களைப் பழுதின்றிப் பயன்படுத்துவதே மிக முக்கியம்."),
        ]),
]
pages.append(page(9, 144,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 144,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 144 EPS-TOPIK reading section with five unanswered questions, a photo of a yellow truck with a rotating drum, and a heavy-machinery passage."),
            paragraphs=[text("[2~3] 빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="[2–3] Choose the most appropriate word for each blank.", learnerTamil="[2–3] ஒவ்வொரு வெற்றிடத்திற்கும் மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்.")],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text(learnerEnglish="Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's photo is preserved in the page illustration; no option is selected.")]),
    ]))

FIT_ENGLISH = "Listen and choose the answer that fits the question."
FIT_TAMIL = "கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."
listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① Two workers setting up a formwork panel.", tamil="① இரண்டு பணியாளர்கள் அச்சுச் சட்டத்தைப் பொருத்துதல்."),
            option("listening-question-1-option-2", english="② A worker laying out rebar on a floor.", tamil="② ஒரு பணியாளர் தளத்தில் இரும்புக் கம்பிகளை அமைத்தல்."),
            option("listening-question-1-option-3", english="③ A gloved hand tying rebar with wire.", tamil="③ கையுறை அணிந்த கை கம்பியால் இரும்புக் கம்பிகளைக் கட்டுதல்."),
            option("listening-question-1-option-4", english="④ Concrete being poured over rebar.", tamil="④ இரும்புக் கம்பிகளின் மேல் கான்கிரீட் ஊற்றுதல்."),
        ]),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish=FIT_ENGLISH, learnerTamil=FIT_TAMIL),
        options=[
            option("listening-question-2-option-1", "① 네, 설치해야 돼요.", "① Yes, it has to be installed.", "① ஆம், பொருத்த வேண்டும்."),
            option("listening-question-2-option-2", "② 네, 설치할 줄 알아요.", "② Yes, I know how to install it.", "② ஆம், பொருத்தத் தெரியும்."),
            option("listening-question-2-option-3", "③ 아니요, 설치해 놓았어요.", "③ No, I have already installed it.", "③ இல்லை, பொருத்தி வைத்துவிட்டேன்."),
            option("listening-question-2-option-4", "④ 아니요, 설치하는 중이에요.", "④ No, I am installing it now.", "④ இல்லை, பொருத்திக்கொண்டிருக்கிறேன்."),
        ]),
    question("listening-question-3",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish=FIT_ENGLISH, learnerTamil=FIT_TAMIL),
        options=[
            option("listening-question-3-option-1", "① 철근을 강하게 결속해야 돼요.", "① The rebar must be tied tightly.", "① இரும்புக் கம்பிகளை வலுவாகக் கட்ட வேண்டும்."),
            option("listening-question-3-option-2", "② 철근의 교차점을 결속해야 돼요.", "② The rebar intersections must be tied.", "② இரும்புக் கம்பிகள் சந்திக்கும் இடத்தைக் கட்ட வேண்டும்."),
            option("listening-question-3-option-3", "③ 결속선과 결속핸들이 있어야 돼요.", "③ You need binding wire and a rebar tying handle.", "③ கட்டுக் கம்பியும் கம்பி கட்டும் கைக்கருவியும் வேண்டும்."),
            option("listening-question-3-option-4", "④ 철근 배근 작업이 끝나면 결속해요.", "④ We tie it once the rebar arrangement work is finished.", "④ கம்பி அமைக்கும் வேலை முடிந்ததும் கட்டுகிறோம்."),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 그래요? 몇 개나 있어야 돼요?", "① Really? How many do we need?", "① அப்படியா? எத்தனை வேண்டும்?"),
            option("listening-question-4-option-2", "② 그래요? 플랫타이를 쓰면 안 돼요?", "② Really? Can’t we use flat ties?", "② அப்படியா? ஃபிளாட் டையைப் பயன்படுத்தக் கூடாதா?"),
            option("listening-question-4-option-3", "③ 그래요? 거푸집을 벌써 설치했어요?", "③ Really? Did you already install the formwork?", "③ அப்படியா? அச்சுச் சட்டத்தை ஏற்கெனவே பொருத்திவிட்டீர்களா?"),
            option("listening-question-4-option-4", "④ 그래요? 체결 작업이 덜 끝났어요?", "④ Really? Is the fastening work not finished yet?", "④ அப்படியா? இணைக்கும் வேலை இன்னும் முழுமையாக முடியவில்லையா?"),
        ]),
    question("listening-question-5",
        text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which of the following matches what you heard?", learnerTamil="பின்வருவனவற்றில் கேட்ட தகவலுடன் பொருந்துவது எது?"),
        options=[
            option("listening-question-5-option-1", "① 거푸집 설치를 완료했습니다.", "① The formwork installation is complete.", "① அச்சுச் சட்டம் பொருத்தும் வேலை முடிந்துவிட்டது."),
            option("listening-question-5-option-2", "② 오늘 콘크리트를 타설합니다.", "② The concrete is being poured today.", "② இன்று கான்கிரீட் ஊற்றுகிறார்கள்."),
            option("listening-question-5-option-3", "③ 콘크리트 믹서가 공사장에 도착했습니다.", "③ The concrete mixer has arrived at the construction site.", "③ கான்கிரீட் கலவை லாரி கட்டுமானத் தளத்திற்கு வந்துவிட்டது."),
            option("listening-question-5-option-4", "④ 콘크리트 타설 후에 거푸집을 조립합니다.", "④ The formwork is assembled after the concrete is poured.", "④ கான்கிரீட் ஊற்றிய பிறகு அச்சுச் சட்டத்தைப் பொருத்துகிறார்கள்."),
        ]),
]

listening_script = [
    text("1. 남: 유수프 씨는 지금 무슨 일을 하고 있어요?\n여: 철근을 배근하고 있어요.", learnerEnglish="1. Man: What work is Yusuf doing now?\nWoman: He is arranging the rebar.", learnerTamil="1. ஆண்: யூசுஃப் இப்போது என்ன வேலை செய்துகொண்டிருக்கிறார்?\nபெண்: இரும்புக் கம்பிகளை வரிசையாக அமைத்துக்கொண்டிருக்கிறார்."),
    text("2. 남: 거푸집 설치하는 방법을 알아요?", learnerEnglish="2. Man: Do you know how to install formwork?", learnerTamil="2. ஆண்: அச்சுச் சட்டத்தைப் பொருத்தும் முறை தெரியுமா?"),
    text("3. 여: 철근을 묶을 때 뭐가 필요해요?", learnerEnglish="3. Woman: What do you need when tying rebar?", learnerTamil="3. பெண்: இரும்புக் கம்பிகளைக் கட்டும்போது என்ன தேவை?"),
    text("4. 남: 가장 아래층 거푸집을 설치할 때에는 플랫타이가 여러 개 필요해요.", learnerEnglish="4. Man: When installing the formwork on the lowest level, you need several flat ties.", learnerTamil="4. ஆண்: மிகக் கீழ் அடுக்கின் அச்சுச் சட்டத்தைப் பொருத்தும்போது பல ஃபிளாட் டைகள் தேவை."),
    text("5. 여: 거푸집 설치 작업도 끝났으니까 이제 콘크리트를 타설하겠네요.\n남: 네, 내일 오후에 콘크리트 믹서가 도착할걸요.\n여: 아, 그럼 오늘은 콘크리트 타설 작업이 없는 거네요.", learnerEnglish="5. Woman: The formwork installation is finished too, so now we’ll be pouring the concrete.\nMan: Yes, the concrete mixer will probably arrive tomorrow afternoon.\nWoman: Ah, so there is no concrete pouring work today.", learnerTamil="5. பெண்: அச்சுச் சட்டம் பொருத்தும் வேலையும் முடிந்துவிட்டதால் இனி கான்கிரீட் ஊற்றுவோம் போலிருக்கிறது.\nஆண்: ஆம், நாளை பிற்பகலில் அநேகமாகக் கான்கிரீட் கலவை லாரி வந்து சேரும்.\nபெண்: ஓ, அப்படியானால் இன்று கான்கிரீட் ஊற்றும் வேலை இல்லை."),
]
pages.append(page(10, 145,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 145,
            source_note="Printed audio track 242; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 145 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio={"track": 242, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="[2–3] Listen and choose the answer that fits each question.", learnerTamil="[2–3] கேட்டு ஒவ்வொரு வினாவுக்கும் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which of the following matches what you heard?", learnerTamil="பின்வருவனவற்றில் கேட்ட தகவலுடன் பொருந்துவது எது?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text(learnerEnglish="Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are preserved in the page illustration; no response or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 145,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 145 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 43,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 136–145. The sidecar preserves the opener and objectives, all 36 vocabulary entries from pages 137 and 140, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the heavy-machinery article with all thirteen labeled machines, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 238–242 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-43.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-43-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-43.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-43-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
