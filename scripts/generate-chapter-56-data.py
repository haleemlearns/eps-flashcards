"""Generate Chapter 56 learner data and its verified source-book sidecar.

Run generate-chapter-56-assets.py against the supplied 56.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-56/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-56"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-25"
SOURCE_FILE = "56.pdf (user-provided source)"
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
            "src": "/images/chapter-56/" + rel,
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
    image_path = f"/images/chapter-56/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 267 and 270.
# Tamil meanings, romanization, and the example sentences are supplementary learner support.
# The accident cards on p. 267 use the printed first response for that accident in their examples.
FIRE_SIGNS = "Fire Signs"
ACCIDENTS = "Accident Types"
INJURY_WORDS = "Injury Words"
EMERGENCY_STEPS = "Emergency Steps"

vocabulary_source = [
    vocab("소화기", "sohwagi", "தீயை அணைக்கும் கருவி (தீ அணைப்பான்).", "fire extinguisher", FIRE_SIGNS, 267,
          "불이 나면 소화기로 끄세요.", "Burina myeon sohwagiro kkeuseyo.", "தீ பிடித்தால் தீயணைப்பானால் அணையுங்கள்.", "If there is a fire, put it out with a fire extinguisher."),
    vocab("소방 호스릴 (소화전)", "sobang hoseuril (sohwajeon)", "நீர் வரும் தீயணைப்புக் குழாய் நிலையம்.", "fire hose station (fire hydrant)", FIRE_SIGNS, 267,
          "소방 호스릴에서 물이 나와요.", "Sobang hoseurireseo muri nawayo.", "தீயணைப்புக் குழாய் நிலையத்திலிருந்து நீர் வருகிறது.", "Water comes out from the fire hose station.", "medium"),
    vocab("소방 사다리", "sobang sadari", "தீயணைப்புக்கான ஏணி.", "fire ladder", FIRE_SIGNS, 267,
          "소방 사다리로 내려갔어요.", "Sobang sadariro naeryeogasseoyo.", "தீயணைப்பு ஏணி வழியாக இறங்கினேன்.", "I went down by the fire ladder."),
    vocab("소방장비", "sobangjangbi", "தீயணைப்பு உபகரணங்கள்.", "firefighting equipment", FIRE_SIGNS, 267,
          "화재가 나면 소방장비를 사용하세요.", "Hwajaega namyeon sobangjangbireul sayonghaseyo.", "தீ பிடித்தால் தீயணைப்பு உபகரணங்களைப் பயன்படுத்துங்கள்.", "If there is a fire, use the firefighting equipment.", "medium"),
    vocab("화재 경보기", "hwajae gyeongbogi", "தீ எச்சரிக்கை மணி (அலாரம்).", "fire alarm", FIRE_SIGNS, 267,
          "화재 경보기가 울렸어요.", "Hwajae gyeongbogiga ullyeosseoyo.", "தீ எச்சரிக்கை மணி ஒலித்தது.", "The fire alarm rang.", "medium"),
    vocab("화재 비상 전화", "hwajae bisang jeonhwa", "தீ அவசரத் தொலைபேசி.", "fire emergency phone", FIRE_SIGNS, 267,
          "화재 비상 전화로 신고했어요.", "Hwajae bisang jeonhwaro singohaesseoyo.", "தீ அவசரத் தொலைபேசியால் புகார் செய்தேன்.", "I reported it with the fire emergency phone.", "hard"),
    vocab("방화문", "banghwamun", "தீ பரவாமல் தடுக்கும் கதவு.", "fire door", FIRE_SIGNS, 267,
          "방화문을 꼭 닫으세요.", "Banghwamuneul kkok dadeuseyo.", "தீ தடுப்புக் கதவைக் கண்டிப்பாக மூடுங்கள்.", "Be sure to close the fire door.", "medium"),
    vocab("감전", "gamjeon", "மின்சாரம் தாக்குதல்.", "electric shock", ACCIDENTS, 267,
          "감전이 되면 전원을 차단하세요.", "Gamjeoni doemyeon jeonwoneul chadanhaseyo.", "மின்சாரம் தாக்கினால் மின்சாரத்தைத் துண்டியுங்கள்.", "If there is an electric shock, cut off the power.", "medium"),
    vocab("질식", "jilsik", "மூச்சுத் திணறல்.", "suffocation", ACCIDENTS, 267,
          "질식이 되면 작업을 중지하고 대피하세요.", "Jilsigi doemyeon jageobeul jungjihago daepihaseyo.", "மூச்சுத் திணறல் ஏற்பட்டால் வேலையை நிறுத்தி வெளியேறுங்கள்.", "If there is suffocation, stop work and evacuate.", "hard"),
    vocab("화재", "hwajae", "தீ பிடித்தல்.", "fire", ACCIDENTS, 267,
          "화재가 나면 소화기로 불을 끄고 대피하세요.", "Hwajaega namyeon sohwagiro bureul kkeugo daepihaseyo.", "தீ பிடித்தால் தீயணைப்பானால் அணைத்து வெளியேறுங்கள்.", "If there is a fire, put out the fire with an extinguisher and evacuate."),
    vocab("무너짐", "muneojim", "சரிந்து விழுதல்.", "collapse", ACCIDENTS, 267,
          "무너짐이 생기면 작업을 중지하고 대피하세요.", "Muneojimi saenggimyeon jageobeul jungjihago daepihaseyo.", "சரிவு ஏற்பட்டால் வேலையை நிறுத்தி வெளியேறுங்கள்.", "If there is a collapse, stop work and evacuate.", "medium"),
    vocab("기계 재해", "gigye jaehae", "இயந்திரத்தால் ஏற்படும் விபத்து.", "machinery accident", ACCIDENTS, 267,
          "기계 재해가 나면 기계를 정지하세요.", "Gigye jaehaega namyeon gigyereul jeongjihaseyo.", "இயந்திர விபத்து ஏற்பட்டால் இயந்திரத்தை நிறுத்துங்கள்.", "If there is a machinery accident, stop the machinery.", "hard"),
    vocab("유해 물질 유출", "yuhae muljil yuchul", "தீங்கான பொருள் கசிவு.", "hazardous material spill", ACCIDENTS, 267,
          "유해 물질이 유출되면 밸브를 차단하고 대피하세요.", "Yuhae muljiri yuchuldoemyeon baelbeureul chadanhago daepihaseyo.", "தீங்கான பொருள் கசிந்தால் அடைப்பானை மூடி வெளியேறுங்கள்.", "If hazardous material spills, cut off the valve and evacuate.", "hard"),
    vocab("인화성·산화성 물질 유출", "inhwasong·sanhwasong muljil yuchul", "எளிதில் தீப்பிடிக்கும் பொருள் கசிவு.", "flammable and oxidizing material spill", ACCIDENTS, 267,
          "인화성 물질이 유출되면 점화원을 제거하세요.", "Inhwasong muljiri yuchuldoemyeon jeomhwawoneul jeogeohaseyo.", "எளிதில் தீப்பிடிக்கும் பொருள் கசிந்தால் தீப்பற்றும் மூலங்களை அகற்றுங்கள்.", "If flammable material spills, remove ignition sources.", "hard"),
    vocab("삐다", "ppida", "(கணுக்கால் போன்றவை) முறுகி வலித்தல்.", "to sprain", INJURY_WORDS, 267,
          "계단에서 발목을 삐었어요.", "Gyedaneseo balmogeul ppi-eosseoyo.", "படிக்கட்டில் கணுக்கால் முறுகிவிட்டது.", "I sprained my ankle on the stairs.", "medium"),
    vocab("베이다", "beida", "கத்தி போன்றவற்றால் வெட்டுப்படுதல்.", "to get cut", INJURY_WORDS, 267,
          "요리를 하다가 손을 베었어요.", "Yorireul hadaga soneul be-eosseoyo.", "சமைக்கும்போது கையை வெட்டிக்கொண்டேன்.", "I cut my hand while cooking.", "medium"),
    vocab("작업 중지 및 긴급 대피", "jageop jungji mit geunggeup daepi", "வேலையை நிறுத்தி உடனே வெளியேறுதல்.", "stop work and urgently evacuate", EMERGENCY_STEPS, 270,
          "사고가 나면 작업 중지 및 긴급 대피를 하세요.", "Sagoga namyeon jageop jungji mit geunggeup daepireul haseyo.", "விபத்து ஏற்பட்டால் வேலையை நிறுத்தி உடனே வெளியேறுங்கள்.", "If an accident happens, stop work and urgently evacuate.", "hard"),
    vocab("신고 및 응급조치", "singo mit eunggeupjochi", "புகார் செய்து அவசர நடவடிக்கை எடுத்தல்.", "report and take emergency measures", EMERGENCY_STEPS, 270,
          "사고가 나면 신고 및 응급조치를 하세요.", "Sagoga namyeon singo mit eunggeupjochireul haseyo.", "விபத்து ஏற்பட்டால் புகார் செய்து அவசர நடவடிக்கை எடுங்கள்.", "If an accident happens, report it and take emergency measures.", "hard"),
    vocab("현장 보존", "hyeonjang bojon", "விபத்து இடத்தை அப்படியே வைத்திருத்தல்.", "preserve the site", EMERGENCY_STEPS, 270,
          "사고 원인을 조사할 때까지 현장을 보존하세요.", "Sago wonineul josahal ttaekkaji hyeonjangeul bojonhaseyo.", "விபத்துக் காரணத்தை ஆய்வு செய்யும்வரை இடத்தை அப்படியே வையுங்கள்.", "Preserve the site until the cause of the accident is investigated.", "hard"),
    vocab("소화기로 진화하기", "sohwagiro jinhwahagi", "தீயணைப்பானால் தீயை அணைத்தல்.", "put out the fire with a fire extinguisher", EMERGENCY_STEPS, 270,
          "불이 나면 소화기로 진화하세요.", "Burina myeon sohwagiro jinhwahaseyo.", "தீ பிடித்தால் தீயணைப்பானால் அணையுங்கள்.", "If there is a fire, put out the fire with an extinguisher.", "medium"),
    vocab("진화가 어려우면 대피하기", "jinhwaga eoryeowomyeon daepihagi", "அணைப்பது கடினமானால் வெளியேறுதல்.", "if it's difficult to put out, evacuate", EMERGENCY_STEPS, 270,
          "진화가 어려우면 대피하세요.", "Jinhwaga eoryeowomyeon daepihaseyo.", "அணைப்பது கடினமானால் வெளியேறுங்கள்.", "If it is difficult to put out, evacuate.", "hard"),
    vocab("상태 파악하기", "sangtae paakhagi", "நிலைமையை அறிதல்.", "assess the situation", EMERGENCY_STEPS, 270,
          "먼저 상태를 파악하세요.", "Meonjeo sangtaereul paakhaseyo.", "முதலில் நிலைமையை அறிந்துகொள்ளுங்கள்.", "First assess the situation.", "medium"),
    vocab("도움 요청하기", "doum yocheonghagi", "உதவி கேட்குதல்.", "call for help", EMERGENCY_STEPS, 270,
          "위험하면 도움 요청하세요.", "Wiheomhamyeon doum yocheonghaseyo.", "ஆபத்தானால் உதவி கேளுங்கள்.", "If it is dangerous, call for help."),
    vocab("응급 처치하기", "eunggeup cheochihagi", "முதலுதவி செய்தல்.", "administer first aid", EMERGENCY_STEPS, 270,
          "다친 사람이 있으면 응급 처치하세요.", "Dachin sarami isseumyeon eunggeup cheochihaseyo.", "காயமடைந்தவர் இருந்தால் முதலுதவி செய்யுங்கள்.", "If someone is injured, administer first aid.", "medium"),
    vocab("소방서(119)에 신고하기", "sobangseo (119)e singohagi", "தீயணைப்பு நிலையம்(119)-க்கு அறிவித்தல்.", "report to the fire department (119)", EMERGENCY_STEPS, 270,
          "불이 나면 소방서에 신고하세요.", "Burina myeon sobangseoe singohaseyo.", "தீ பிடித்தால் தீயணைப்பு நிலையத்திற்கு அறிவியுங்கள்.", "If there is a fire, report it to the fire department.", "medium"),
]

category_descriptions = {
    FIRE_SIGNS: "Seven fire safety equipment signs from page 267.",
    ACCIDENTS: "Seven accident types from page 267 with printed first responses.",
    INJURY_WORDS: "Two useful words from the strip on page 267.",
    EMERGENCY_STEPS: "Nine steps from page 270 for responding to accidents and fires.",
}
categories = list(category_descriptions)
category_tags = {
    FIRE_SIGNS: "fire-safety-equipment-signs",
    ACCIDENTS: "accident-types",
    INJURY_WORDS: "injury-words",
    EMERGENCY_STEPS: "emergency-steps",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch56-v{item_index:03d}",
        "chapter": 56,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-56/vocabulary/items/ch56-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-56", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "almost-happened-ppeonhada",
        "koreanPattern": "-(으)ㄹ 뻔하다",
        "tamilTitle": "நடக்க இருந்து தப்பியது: ‘…할 뻔했어요’",
        "beginnerSummaryTamil": "உண்மையில் நடக்கவில்லை என்றாலும், நடக்க வாய்ப்பு மிகவும் அதிகமாக இருந்ததைச் சொல்ல வினைச்சொல்லுடன் -(으)ㄹ 뻔하다 சேர்க்கப்படுகிறது. பெரும்பாலும் ‘…할 뻔했어요’ என்று கடந்தகாலத்தில் சொல்வார்கள்.",
        "rules": [
            {
                "titleTamil": "மெய்யெழுத்தில் முடியும் வேர்",
                "formula": "받침 ○ → -을 뻔하다 · 늦다 → 늦을 뻔하다",
                "explanationTamil": "வேர் மெய்யெழுத்தில் முடிந்தால் -을 뻔하다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "உயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் வேர்",
                "formula": "받침 ×, 받침 ㄹ → -ㄹ 뻔하다 · 다치다 → 다칠 뻔하다",
                "explanationTamil": "உயிரெழுத்தில் முடிந்தால் -ㄹ 뻔하다. வேர் ㄹ-இல் முடிந்தால் ㄹ ஒருமுறை மட்டுமே வரும்: 넘어지다 → 넘어질 뻔하다.",
            },
            {
                "titleTamil": "உண்மையில் நடக்கவில்லை",
                "formula": "…-(으)ㄹ 뻔했어요 = …할 뻔했다",
                "explanationTamil": "‘…할 뻔했어요’ என்றால் அந்தச் செயல் உண்மையில் நடக்கவில்லை என்று பொருள். ‘다행히’ என்ற நிம்மதியும் சேர்ந்து தெரிவிக்கும்.",
            },
        ],
        "examples": [
            {
                "korean": "길이 막혀서 늦을 뻔했어요.",
                "romanization": "Giri makhyeoseo neujeul ppeonhaesseoyo.",
                "tamilMeaning": "போக்குவரத்து நெரிசலால் தாமதமாகியிருக்கும்.",
                "source": "textbook",
                "sourcePage": 268,
            },
            {
                "korean": "바닥이 미끄러워서 넘어질 뻔했어요.",
                "romanization": "Badagi mikkeureowoseo neomeojil ppeonhaesseoyo.",
                "tamilMeaning": "தரை வழுக்கியதால் விழுந்திருக்கும்.",
                "source": "textbook",
                "sourcePage": 268,
            },
            {
                "korean": "보안경을 쓰지 않았으면 크게 다칠 뻔했어요.",
                "romanization": "Boangyeongeul sseuji anatmeon keuge dachil ppeonhaesseoyo.",
                "tamilMeaning": "பாதுகாப்புக் கண்ணாடி அணியாமல் இருந்திருந்தால் பெரிதாகக் காயமடைந்திருக்கும்.",
                "source": "textbook",
                "sourcePage": 268,
            },
        ],
        "tipTamil": "பாடத்தின் தொடக்க வாக்கியம் ‘정말 큰일 날 뻔했네요’ போல, வியப்பையும் நிம்மதியையும் சேர்த்துச் சொல்லும்போது அடிக்கடி பயன்படுகிறது. உண்மையில் நடந்துவிட்ட செயலுக்கு இதைப் பயன்படுத்தாதீர்கள்.",
        "sourcePages": [268],
    },
    {
        "id": "immediately-after-jamaja",
        "koreanPattern": "-자마자",
        "tamilTitle": "…செய்தவுடனே 바로: ‘…하자마자’",
        "beginnerSummaryTamil": "முதல் செயல் முடிந்தவுடனே, அடுத்த செயல் உடனே தொடர்ந்து நடந்ததைச் சொல்ல வினைச்சொல்லுடன் -자마자 சேர்க்கப்படுகிறது. வேர் எப்படி முடிந்தாலும் -자마자 என்றே சேர்க்கவும்; வடிவம் மாறாது.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல்லுடன் 그대로",
                "formula": "도착하다 → 도착하자마자 · 발생하다 → 발생하자마자 · 나다 → 나자마자",
                "explanationTamil": "மெய்யெழுத்து இருந்தாலும் இல்லாவிட்டாலும் வினைச்சொல்லுக்கு நேராக -자마자 சேர்க்கவும்: ‘…하자마자 바로…’ என்று சொல்லும்போது பயன்படுகிறது.",
            },
            {
                "titleTamil": "தற்செயலான தொடருக்கும் -자마자",
                "formula": "집에 도착하자마자 전화가 왔어요 (○) · 집에 도착하는 대로 전화가 왔어요 (×)",
                "explanationTamil": "‘-는 대로’는 தற்செயலாகத் தொடர்ந்து நடந்ததற்குப் பயன்படாது; அப்போது -자마자 மட்டுமே பயன்படும். முந்தைய பாடத்தின் -는/(으)ㄴ 대로와 헷갈리지 마세요.",
            },
        ],
        "examples": [
            {
                "korean": "회사에 도착하자마자 전화할게요.",
                "romanization": "Hoesae dochakhajamaja jeonhwahalgeyo.",
                "tamilMeaning": "நிறுவனத்திற்கு வந்து சேர்ந்தவுடனே தொடர்புகொள்கிறேன்.",
                "source": "textbook",
                "sourcePage": 271,
            },
            {
                "korean": "불이 나자마자 119에 신고했어요.",
                "romanization": "Buri najamaja 119e singohaesseoyo.",
                "tamilMeaning": "தீ பிடித்தவுடனே 119-க்கு அறிவித்தேன்.",
                "source": "textbook",
                "sourcePage": 271,
            },
            {
                "korean": "사고가 발생하자마자 작업을 중지했어요.",
                "romanization": "Sagoga balsaenghajamaja jageobeul jungjihaesseoyo.",
                "tamilMeaning": "விபத்து ஏற்பட்டவுடனே வேலையை நிறுத்தினேன்.",
                "source": "textbook",
                "sourcePage": 271,
            },
        ],
        "tipTamil": "55-ஆம் பாடத்தின் -는/(으)ㄴ 대로와 비교하세요: -자마자는 முடிந்தவுடனே உடனடியாக என்ற நேரத்தைச் சொல்கிறது; -는 대로는 அப்படியே பின்பற்றுகிறேன் என்ற முறையைச் சொல்கிறது. தற்செயலான தொடரில் -는 대로를 쓰면 틀립니다.",
        "sourcePages": [271],
    },
]

source_limitations = [
    "Tracks 303, 304, 305, 306, and 307 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. The sign-connection, sentence-completion, picture-story, picture-text, and matching exercises, the conversation questions, the speaking prompts, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "On page 267 each accident type is printed with its first response (for example 감전 with 전원 차단). The flashcards are the accident names; the printed responses are transcribed in the source-book sidecar and are used in the accident cards' example sentences.",
    "Related words in the blue strip on page 267 are printed without pictures, so their flashcards show the printed lines. The strip prints 삐다 as ‘to sprain’ and 베이다 as ‘to get cut’.",
    "The book spaces 소방 호스릴 two ways: 소방 호스릴 (소화전) on page 267 and 소방 호스 릴 in reading question 5 on page 274. Each line keeps the spacing printed on its own page.",
    "The opener bubble on page 266 prints 소화기로 꼈어요 and conversation 1 on page 269 prints 불은 바로 꼈대요; the standard forms would be 껐어요 and 껐대요. The printed forms are kept exactly as printed.",
    "The ten emergency situation signs on page 273 belong to the Culture & Information page. They appear in the source book and are not added to the flashcards. The printed English explanation for 산소 호흡기 reads ‘device that supplies air so one can breath’ and is kept as printed.",
    "The names 진수 and 강연자 are printed without an English form, so ‘Jin-su’ and ‘Lecturer’ are learner support. 마두 is printed with the English ‘Madhu’ under the conversation.",
    "Tamil translations, romanization, grammar explanations, and all flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 56,
    "slug": "chapter-56",
    "title": "산업 재해 및 응급 처치",
    "englishTitle": "Industrial Accidents and First Aid",
    "description": "Learn fire safety equipment signs and the first responses for accidents, how to say something almost happened with -(으)ㄹ 뻔하다, how to say ‘as soon as …’ with -자마자, and what ten emergency situation signs mean.",
    "heroImage": "/images/chapter-56/hero-industrial-accidents-and-first-aid.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "불이 나자마자 소화기로 꼈어요.",
        "romanization": "Buri najamaja sohwagiro kkyeosseoyo.",
        "tamilMeaning": "தீ பிடித்தவுடனே தீயணைப்பானால் அணைத்தேன்.",
        "englishMeaning": "As soon as the fire broke out, I put it out with a fire extinguisher.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble (printed as 꼈어요). English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 266–275",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 266–275. The source-book sidecar preserves the opener and objectives, the page 267 fire safety equipment signs and accident initial-response table with its unanswered sign-connection exercise and related-word strip, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the page 270 accident and emergency response guidelines with their unanswered picture-text exercise, the useful expression, the ten emergency situation signs on the page 273 culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(266, 276)),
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
CONNECT_RELATED = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணையுங்கள்.")
CHOOSE_AND_COMPLETE = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_AND_COMPLETE = text("그림을 보고 글을 완성하세요.", "Look at the pictures and complete the text.", learnerTamil="படங்களைப் பார்த்து உரையை நிறைவு செய்யுங்கள்.")
CONNECT_AND_WRITE = text("[보기]와 같이 알맞은 것을 연결하고 문장을 쓰세요.", "Connect the related items and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானவற்றை இணைத்து வாக்கியங்களை எழுதுங்கள்.")
STANDARD_NOTE = text("※ 산업표준심의회의 KS S ISO 7010:2019를 따라 제시하였습니다.", learnerEnglish="The signs are shown according to KS S ISO 7010:2019 of the Korean Industrial Standards Council.", learnerTamil="இந்த அடையாளங்கள் கொரியத் தொழில்துறைத் தர மன்றத்தின் KS S ISO 7010:2019 தரத்தின்படி காட்டப்பட்டுள்ளன.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch56-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 266,
    text("산업 재해 및 응급 처치", "Industrial Accidents and First Aid", learnerTamil="தொழில் விபத்துகள் மற்றும் முதலுதவி"),
    [
        block("chapter-opening", "chapter-intro", text("산업 재해 및 응급 처치", "Industrial Accidents and First Aid", learnerTamil="தொழில் விபத்துகள் மற்றும் முதலுதவி"), 1, 266,
            illustration=illustration("hero-industrial-accidents-and-first-aid.webp", "Printed page 266 Chapter 56 opener showing a welder with sparks flying and a red fire extinguisher in the foreground, plus two speech bubbles about putting out a fire right away and about it being a close call."),
            paragraphs=[
                text("문법: -(으)ㄹ 뻔하다 · -자마자", learnerEnglish="Grammar: -(으)ㄹ 뻔하다 · -자마자", learnerTamil="இலக்கணம்: -(으)ㄹ 뻔하다 · -자마자"),
                text("소방 장비 표지", "Fire Safety Equipment Signs", learnerTamil="தீயணைப்பு உபகரண அடையாளங்கள்"),
                text("응급 상황 대처 요령", "Emergency Response Guidelines", learnerTamil="அவசர நிலை 대처 வழிமுறைகள்"),
                text("문화와 정보: 비상 상황 표지", "Culture & Information: Emergency Situation Signs", learnerTamil="கலாச்சாரமும் தகவலும்: அவசர நிலை அடையாளங்கள்"),
            ],
            examples=[
                text("불이 나자마자 소화기로 꼈어요.", learnerEnglish="As soon as the fire broke out, I put it out with a fire extinguisher.", learnerTamil="தீ பிடித்தவுடனே தீயணைப்பானால் அணைத்தேன்."),
                text("정말 큰일 날 뻔했네요.", learnerEnglish="That was really a close call.", learnerTamil="உண்மையிலேயே பெரிய விபத்தாகியிருக்கும்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 266,
            paragraphs=[
                text("사고 상황별 초기 대응 요령에 대해 말할 수 있다.", "Can talk about how to respond to different types of accidents.", learnerTamil="விபத்து வகைக்கேற்ப முதல் 대처 வழிமுறைகள் பற்றிச் சொல்ல முடியும்."),
                text("응급 상황 대처 방법에 대해 말할 수 있다.", "Can talk about how to respond to emergency situations.", learnerTamil="அவசர நிலை 대처 முறை பற்றிச் சொல்ல முடியும்."),
            ]),
    ]))

pages.append(page(2, 267,
    text("어휘 1 · 소방 장비 표지", "VOCABULARY 1 · Fire Safety Equipment Signs", learnerTamil="சொற்கள் 1 · தீயணைப்பு உபகரண அடையாளங்கள்"),
    [
        block("fire-safety-equipment-signs", "vocabulary", text("소방 장비 표지", "Fire Safety Equipment Signs", learnerTamil="தீயணைப்பு உபகரண அடையாளங்கள்"), 2, 267,
            illustration=illustration("vocabulary/fire-safety-equipment-signs.webp", "Printed page 267 seven red fire safety equipment signs in a row, each with its Korean and English label underneath."),
            vocabularyIds=vocabulary_ids(1, 7)),
        block("accident-initial-response", "vocabulary", text("사고 상황별 초기 대응 요령", "initial response guidelines by accident", learnerTamil="விபத்து வகைக்கேற்ப முதல் 대처 வழிமுறைகள்"), 2, 267,
            source_note="Each of the seven accident types is printed with an icon on the left, its Korean and English name in the middle, and its printed first response on the right.",
            illustration=illustration("vocabulary/accident-initial-response.webp", "Printed page 267 table of seven accident types with icons, names, and first responses, above the blue strip with two related words."),
            paragraphs=[
                text("감전: 전원 차단", "electric shock: cut off power", learnerTamil="மின்சாரம் தாக்குதல்: மின்சாரத்தைத் துண்டித்தல்"),
                text("질식: 작업 중지, 대피", "suffocation: stop work, evacuate", learnerTamil="மூச்சுத் திணறல்: வேலையை நிறுத்தி வெளியேறுதல்"),
                text("화재: 초기 진화 및 대피", "fire: try to extinguish and evacuate", learnerTamil="தீ: முதலில் அணைக்க முயன்று வெளியேறுதல்"),
                text("무너짐: 작업 중지, 대피", "collapse: stop work, evacuate", learnerTamil="சரிந்து விழுதல்: வேலையை நிறுத்தி வெளியேறுதல்"),
                text("기계 재해: 기계 정지", "machinery accident: stop machinery", learnerTamil="இயந்திர விபத்து: இயந்திரத்தை நிறுத்துதல்"),
                text("유해 물질 유출: 밸브 차단, 대피, 호흡기 및 피부 보호", "hazardous material spill: cut off valve, evacuate, protect respiratory system and skin", learnerTamil="தீங்கான பொருள் கசிவு: அடைப்பானை மூடி வெளியேறுதல், சுவாசமும் தோலும் பாதுகாத்தல்"),
                text("인화성·산화성 물질 유출: 점화원 제거, 화기 사용 금지", "flammable and oxidizing material spill: remove ignition sources, prohibit use of open flames", learnerTamil="எளிதில் தீப்பிடிக்கும் பொருள் கசிவு: தீப்பற்றும் மூலங்களை அகற்றுதல், தீ பயன்படுத்துவதைத் தடை செய்தல்"),
            ],
            vocabularyIds=vocabulary_ids(8, 14)),
        block("fire-safety-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 267,
            source_note="The blue strip below the table contains two related words.",
            vocabularyIds=vocabulary_ids(15, 16)),
        block("fire-sign-connection-practice", "activity", CONNECT_RELATED, 2, 267,
            illustration=illustration("practice/fire-sign-connection.webp", "Printed page 267 four fire safety sign pictures numbered (1) to (4) on the left, and four description boxes on the right, with no lines drawn between them."),
            activities=[activity("fire-sign-connection", "matching", CONNECT_RELATED,
                prompt_items=[
                    text("(1) picture: a fire hose reel sign", learnerEnglish="(1) picture: a fire hose reel sign", learnerTamil="(1) படம்: தீயணைப்புக் குழாய் அடையாளம்"),
                    text("(2) picture: a fire extinguisher sign", learnerEnglish="(2) picture: a fire extinguisher sign", learnerTamil="(2) படம்: தீயணைப்பான் அடையாளம்"),
                    text("(3) picture: a fire door sign", learnerEnglish="(3) picture: a fire door sign", learnerTamil="(3) படம்: தீ தடுப்புக் கதவு அடையாளம்"),
                    text("(4) picture: a hand pressing a fire alarm sign", learnerEnglish="(4) picture: a hand pressing a fire alarm sign", learnerTamil="(4) படம்: தீ எச்சரிக்கையை அழுத்தும் கை அடையாளம்"),
                    text("불이 났을 때 자동으로 경보를 울리는 장치", "a device that automatically sounds an alarm when a fire breaks out", learnerTamil="தீ பிடித்தால் தானாக எச்சரிக்கை ஒலி எழுப்பும் சாதனம்"),
                    text("화재의 확산을 막기 위해 설치한 문", "a door installed to prevent the spread of fire", learnerTamil="தீ பரவுவதைத் தடுக்கப் பொருத்திய கதவு"),
                    text("불을 끌 때 사용하는 기구", "a tool used to put out a fire", learnerTamil="தீயை அணைக்கப் பயன்படும் கருவி"),
                    text("수도에 연결되어 물이 나오는 시설", "a facility connected to a water tap that gives out water", learnerTamil="குழாய் நீருடன் இணைந்து நீர் வரும் வசதி"),
                ],
                note="The four numbered sign pictures from the left column come first, then the four description boxes from the right column in printed order. No matches are assigned.")]),
    ]))

pages.append(page(3, 268,
    text("문법 1 · -(으)ㄹ 뻔하다", "GRAMMAR 1 · -(으)ㄹ 뻔하다", learnerTamil="இலக்கணம் 1 · -(으)ㄹ 뻔하다"),
    [
        block("ppeonhada-grammar", "grammar", text(korean="-(으)ㄹ 뻔하다", learnerEnglish="Grammar: -(으)ㄹ 뻔하다", learnerTamil="நடக்க இருந்து தப்பியதைச் சொல்லும் -(으)ㄹ 뻔하다"), 3, 268,
            illustration=illustration("grammar/ppeonhada-pattern.webp", "Printed page 268 explanation of -(으)ㄹ 뻔하다 in Korean and English, with a two-row form table and three examples."),
            paragraphs=[
                text("‘-(으)ㄹ 뻔하다’는 동사에 붙어 어떤 일이 실제로 일어나지는 않았지만 일어날 가능성이 매우 높았음을 나타낸다.", "‘-(으)ㄹ 뻔하다' is attached to a verb to indicate that although an action did not actually happen, the possibility of its happening was very high.", learnerTamil="‘-(으)ㄹ 뻔하다’는 வினைச்சொல்லுடன் சேர்ந்து, ஒரு செயல் உண்மையில் நடக்கவில்லை என்றாலும் நடக்க வாய்ப்பு மிகவும் அதிகமாக இருந்ததைக் குறிக்கிறது."),
                text("받침 ○: -을 뻔하다 · 늦다 → 늦을 뻔하다\n받침 ×, 받침 ‘ㄹ’: -ㄹ 뻔하다 · 다치다 → 다칠 뻔하다", learnerEnglish="Stem ending in a consonant: -을 뻔하다\nStem ending in a vowel or ㄹ: -ㄹ 뻔하다", learnerTamil="மெய்யெழுத்தில் முடியும் வேர்: -을 뻔하다\nஉயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் வேர்: -ㄹ 뻔하다"),
            ],
            examples=[
                text("길이 막혀서 늦을 뻔했어요.", learnerEnglish="The road was blocked, so I almost got late.", learnerTamil="போக்குவரத்து நெரிசலால் தாமதமாகியிருக்கும்."),
                text("바닥이 미끄러워서 넘어질 뻔했어요.", learnerEnglish="The floor was slippery, so I almost fell.", learnerTamil="தரை வழுக்கியதால் விழுந்திருக்கும்."),
                text("보안경을 쓰지 않았으면 크게 다칠 뻔했어요.", learnerEnglish="If I hadn't worn safety goggles, I would have been badly hurt.", learnerTamil="பாதுகாப்புக் கண்ணாடி அணியாமல் இருந்திருந்தால் பெரிதாகக் காயமடைந்திருக்கும்."),
            ]),
        block("ppeonhada-sentence-practice", "activity", CHOOSE_AND_COMPLETE, 3, 268,
            illustration=illustration("practice/ppeonhada-picture-sentences.webp", "Printed page 268 four-item word bank and four pictures of small injuries, each beside a sentence with one unanswered blank."),
            paragraphs=[text("삐다 · 데다 · 베이다 · 넘어지다", learnerEnglish="Word bank: sprain · burn oneself · get cut · fall over", learnerTamil="சொற்கள்: முறுகுதல் · சூடுபடுதல் · வெட்டுப்படுதல் · விழுதல்")],
            activities=[activity("ppeonhada-sentence-completion", "open-response", CHOOSE_AND_COMPLETE,
                questions=[
                    question("ppeonhada-sentence-1", text(f"(1) 손가락이 {BLANK}.", learnerEnglish=f"(1) My finger {BLANK}.", learnerTamil=f"(1) என் விரல் {BLANK}.")),
                    question("ppeonhada-sentence-2", text(f"(2) 손을 {BLANK}.", learnerEnglish=f"(2) I {BLANK} my hand.", learnerTamil=f"(2) நான் என் கையை {BLANK}.")),
                    question("ppeonhada-sentence-3", text(f"(3) 발목을 {BLANK}.", learnerEnglish=f"(3) I {BLANK} my ankle.", learnerTamil=f"(3) நான் என் கணுக்காலை {BLANK}.")),
                    question("ppeonhada-sentence-4", text(f"(4) 빨리 걷다가 {BLANK}.", learnerEnglish=f"(4) While walking quickly, I {BLANK}.", learnerTamil=f"(4) வேகமாக நடக்கும்போது நான் {BLANK}.")),
                ],
                note="All four printed blanks remain unanswered; the injury in each picture is not named here.")]),
        block("ppeonhada-dangerous-day-practice", "activity", PICTURE_AND_COMPLETE, 3, 268,
            illustration=illustration("practice/ppeonhada-dangerous-day-story.webp", "Printed page 268 four cartoon panels of a cracked gas pipe, a worker at a no-entry barrier, a falling brick, and a worker tripping over iron bars, beside a short text with three unanswered blanks."),
            paragraphs=[text("다치다 · 들어가다 · 넘어지다 · 누출되다", learnerEnglish="Word bank: get hurt · enter · fall over · leak out", learnerTamil="சொற்கள்: காயமடைதல் · உள்ளே செல்லுதல் · விழுதல் · கசிதல்")],
            examples=[text("가스 배관이 조금 깨져 있었습니다. 가스가 누출될 뻔했습니다. 빨리 발견해서 다행이었습니다.", learnerEnglish="The gas pipe was cracked a little. The gas almost leaked out. It was fortunate that it was found quickly.", learnerTamil="வாயுக் குழாய் கொஞ்சம் உடைந்திருந்தது. வாயு கசிந்திருக்கும். சீக்கிரம் கண்டுபிடித்தது நல்லது.")],
            activities=[activity("ppeonhada-dangerous-day-text-completion", "open-response", PICTURE_AND_COMPLETE,
                questions=[
                    question("ppeonhada-dangerous-day-1", text(f"(1) 그리고 안전표지를 못 보고 출입 금지 구역에 {BLANK}.", learnerEnglish=f"(1) And, not seeing the safety sign, I {BLANK} into the no-entry area.", learnerTamil=f"(1) அதோடு, பாதுகாப்பு அடையாளத்தைப் பார்க்காமல் நான் நுழைவுத் தடைப் பகுதிக்குள் {BLANK}.")),
                    question("ppeonhada-dangerous-day-2", text(f"(2) 그래서 머리를 {BLANK}.", learnerEnglish=f"(2) So I {BLANK} my head.", learnerTamil=f"(2) அதனால் நான் என் தலையை {BLANK}.")),
                    question("ppeonhada-dangerous-day-3", text(f"(3) 퇴근하기 전에는 뛰어가다가 철근에 걸려서 {BLANK}.", learnerEnglish=f"(3) Before leaving work, while running I tripped over the iron bars and {BLANK}.", learnerTamil=f"(3) வேலை முடித்துப் புறப்படுமுன் ஓடும்போது இரும்புக் கம்பிகளில் சிக்கி நான் {BLANK}.")),
                ],
                note="Only the printed example sentence is complete; the other three blanks remain unanswered. The full printed text also says the foreman told the workers to watch the signs, and ends with a promise to be careful from now on.")]),
    ]))

pages.append(page(4, 269,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Madhu's friend's factory fire", learnerTamil="உரையாடல் 1 · மாதுவின் நண்பரின் தொழிற்சாலைத் தீ"),
    [
        block("near-fire-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 269,
            source_note="Printed audio track 303; no playable recording was supplied or found.",
            illustration=illustration("conversation/near-fire-call.webp", "Printed page 269 conversation between 진수 and 마두 about a fire that almost started at Madhu's friend's factory, with a photo of welding sparks and a fire extinguisher being used."),
            audio=unavailable_audio(303),
            dialogue=[
                turn("진수", "Jin-su", "마두 씨, 무슨 일 있어요? 얼굴이 안 좋아 보여요.", "Madhu, is something wrong? You don't look well.", "மாது அவர்களே, என்ன ஆயிற்று? முகம் சரியாகத் தெரியவில்லை."),
                turn("마두", "Madhu", "친구한테 전화가 왔는데 공장에서 일하다가 불을 낼 뻔했대요. 용접하다가 불꽃이 주변에 있던 상자에 튀었대요.", "I got a call from my friend and he said while he was working at the factory he almost started a fire. A spark flew off while welding and hit a box nearby.", "நண்பரிடமிருந்து தொலைபேசி வந்தது; தொழிற்சாலையில் வேலை செய்யும்போது தீ பிடித்திருக்கும் என்றார். வெல்டிங் செய்யும்போது தீப்பொறி அருகிலிருந்த பெட்டியில் பறந்தது என்றார்."),
                turn("진수", "Jin-su", "친구는 괜찮아요? 많이 놀랐겠어요. 불은 바로 꼈대요?", "Is your friend okay? They must have been very scared. Did they manage to put out the fire right away?", "நண்பர் நலமாக இருக்கிறாரா? மிகவும் பயந்திருப்பார். தீயை உடனே அணைத்தார்களா?"),
                turn("마두", "Madhu", "다행히 옆에 있던 동료가 소화기로 진화했대요.", "Fortunately, a colleague was nearby and put it out with a fire extinguisher.", "அதிர்ஷ்டவசமாக அருகிலிருந்த சக ஊழியர் தீயணைப்பானால் அணைத்தார் என்றார்."),
                turn("진수", "Jin-su", "정말 큰일 날 뻔했네요. 마두 씨도 용접할 때 조심하세요. 작업을 시작하기 전에 주변에 불이 쉽게 붙을 것 같은 물건이 없는지 확인하는 거 잊지 마세요.", "That was a close call. Madhu, you be careful when welding, too. Before starting work, don't forget to check if there are any objects around that could catch fire easily.", "உண்மையிலேயே பெரிய விபத்தாகியிருக்கும். மாது அவர்களே, நீங்களும் வெல்டிங் செய்யும்போது கவனமாக இருங்கள். வேலையைத் தொடங்குவதற்கு முன், சுற்றிலும் எளிதில் தீப்பிடிக்கும் பொருள் இல்லையா என்று சரிபார்ப்பதை மறக்காதீர்கள்."),
                turn("마두", "Madhu", "네, 항상 조심할게요.", "Yes, I'll always be careful.", "சரி, எப்போதும் கவனமாக இருப்பேன்."),
            ]),
        block("near-fire-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 269,
            illustration=illustration("practice/near-fire-answer-me.webp", "Printed page 269 two unanswered comprehension questions about why a fire almost started and what the colleagues did."),
            activities=[activity("near-fire-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("near-fire-question-1", text("마두 씨 친구의 공장에서 왜 불이 날 뻔했어요?", "Why did a fire almost happen in Madhu's friend's factory?", learnerTamil="மாது அவர்களின் நண்பரின் தொழிற்சாலையில் ஏன் தீ பிடித்திருக்கும்?")),
                    question("near-fire-question-2", text("불이 났을 때 동료들이 어떻게 했어요?", "What did the colleagues do when the fire broke out?", learnerTamil="தீ பிடித்தபோது சக ஊழியர்கள் என்ன செய்தார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("slippery-floor-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 269,
            illustration=illustration("practice/slippery-floor-speaking.webp", "Printed page 269 drawing of a woman slipping on a wet floor, two speaking cue sets, and a completed sample dialogue."),
            examples=[text("가: 바닥이 미끄러워서 넘어질 뻔했어요.\n나: 큰일 날 뻔했네요. 넘어지지 않도록 조심하세요.\n가: 네, 주의하겠습니다.", learnerEnglish="A: The floor was slippery, so I almost fell.\nB: That was a close call. Be careful not to fall.\nA: Yes, I'll be careful.", learnerTamil="அ: தரை வழுக்கியதால் விழுந்திருக்கும்.\nஆ: பெரிய விபத்தாகியிருக்கும். விழாதபடி கவனமாக இருங்கள்.\nஅ: சரி, கவனமாக இருப்பேன்.")],
            activities=[activity("slippery-floor-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("바닥이 미끄럽다, 넘어지다", learnerEnglish="the floor is slippery, fall over", learnerTamil="தரை வழுக்குதல், விழுதல்"),
                    text("파편이 튀다, 손을 다치다", learnerEnglish="a shard flies off, hurt one's hand", learnerTamil="துண்டு பறத்தல், கையில் காயமடைதல்"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("n-insertion-after-r-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 269,
            source_note="Printed audio track 304; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/n-insertion-after-r.webp", "Printed page 269 pronunciation rule for inserting ㄴ after an initial ㄹ-final part when the next syllable begins with 이, 야, 여, 요, or 유, with eight example words and their pronunciation in brackets."),
            audio=unavailable_audio(304),
            paragraphs=[
                text("합성어 및 파생어에서, 앞 낱말이나 접두사의 끝이 ‘ㄹ’이고 뒤 낱말이나 접미사의 첫음절이 ‘이, 야, 여, 요, 유’인 경우에는, ‘ㄴ’ 소리를 첨가한다. ‘ㄹ’ 받침 뒤에 첨가되는 ‘ㄴ’ 소리는 [리]로 발음한다.", "In compound words and derived words, when the final consonant of the first word or prefix is ‘ㄹ’ and the first syllable of the following word or suffix is ‘이, 야, 여, 요, 유’, ‘ㄴ’ is inserted. The ‘ㄴ’ inserted after a ‘ㄹ’ in the final consonant is pronounced as [리].", learnerTamil="கூட்டுச் சொற்களிலும் முன்னொட்டு அல்லது பின்னொட்டுச் சேர்ந்த சொற்களிலும், முதல் பகுதி ‘ㄹ’-இல் முடிந்து அடுத்த பகுதி ‘이, 야, 여, 요, 유’ என்று தொடங்கினால், ‘ㄴ’ ஒலி சேர்க்கப்படுகிறது. ‘ㄹ’ பின்னொட்டுக்குப் பின் சேரும் ‘ㄴ’ ஒலி [리] என்று உச்சரிக்கப்படுகிறது."),
            ],
            examples=[
                text("(1) 들-일[들릴], 별-일[별릴], 설-익다[설릭따], 볼-일[볼릴]", learnerEnglish="something to do, a special day, get used to (food), something to do", learnerTamil="செய்ய வேண்டிய வேலை, விசேஷ நாள், (உணவிற்கு) பழகுதல், செய்ய வேண்டிய வேலை"),
                text("(2) 물-약[물럑], 서울-역[서울력], 물-엇[물련], 휘발-유[휘발류]", learnerEnglish="liquid medicine, Seoul Station, taffy (a rice cake sweet), volatile oil", learnerTamil="திரவ மருந்து, சியோல் நிலையம், முல்-யோட் (இனிப்புப் பலகாரம்), ஆவியாகும் எண்ணெய்"),
            ]),
    ]))


pages.append(page(5, 270,
    text("어휘 2 · 응급 상황 대처 요령", "VOCABULARY 2 · Emergency Response Guidelines", learnerTamil="சொற்கள் 2 · அவசர நிலை 대처 வழிமுறைகள்"),
    [
        block("accident-response-guidelines", "vocabulary", text("사고 대응 요령", "accident response guidelines", learnerTamil="விபத்து 대처 வழிமுறைகள்"), 5, 270,
            source_note="The four-step flow runs 사고 발생 → 작업 중지 및 긴급 대피 → 신고 및 응급조치 → 현장 보존, with two report notes above it and a site-preservation note below it.",
            illustration=illustration("vocabulary/accident-response-guidelines.webp", "Printed page 270 accident response guidelines: two report notes, a four-step flow from accident occurs to preserve the site, and a note to preserve the site until the investigation is finished."),
            paragraphs=[
                text("사고 발생 → 작업 중지 및 긴급 대피 → 신고 및 응급조치 → 현장 보존", "accident occurs → stop work and urgently evacuate → report and take emergency measures → preserve the site", learnerTamil="விபத்து ஏற்படுதல் → வேலையை நிறுத்தி உடனே வெளியேறுதல் → புகார் செய்து அவசர நடவடிக்கை எடுத்தல் → இடத்தை அப்படியே வைத்திருத்தல்"),
                text("관리자, 상급자에게 보고하기", "report to the supervisor or superior", learnerTamil="மேற்பார்வையாளர், மேலாளரிடம் புகார் செய்தல்"),
                text("소방서(119), 경찰서(112)에 신고하기", "report to the fire department (119) or police (112)", learnerTamil="தீயணைப்பு நிலையம்(119), காவல் நிலையம்(112)-க்கு அறிவித்தல்"),
                text("사고 원인 조사가 끝날 때까지 현장 보존하기", "preserve the site until the investigation of the accident's cause is finished", learnerTamil="விபத்துக் காரண ஆய்வு முடியும்வரை இடத்தை அப்படியே வைத்திருத்தல்"),
            ],
            vocabularyIds=vocabulary_ids(17, 19)),
        block("emergency-response-guidelines", "vocabulary", text("응급 상황 대처 요령", "emergency response guidelines", learnerTamil="அவசர நிலை 대처 வழிமுறைகள்"), 5, 270,
            source_note="The fire row has four numbered steps, the emergency row has three numbered steps, and the blue box on the right of the emergency row explains how to report to the fire department (119).",
            illustration=illustration("vocabulary/emergency-response-guidelines.webp", "Printed page 270 two rows of numbered cartoon panels: four steps for when a fire breaks out, three steps for when an emergency occurs, and a side box on how to report to the fire department (119)."),
            paragraphs=[
                text("화재가 났을 때: ① “불이야!” 하고 외치기 · 화재 경보기 누르기 ② 소화기로 진화하기 ③ 진화가 어려우면 대피하기 ④ 소방서(119)에 신고하기", "In case of fire: ① shout “fire!” · press the fire alarm ② put out the fire with a fire extinguisher ③ if it's difficult to put out, evacuate ④ report to the fire department (119)", learnerTamil="தீ பிடித்தபோது: ① “தீ!” என்று கத்துதல் · தீ எச்சரிக்கையை அழுத்துதல் ② தீயணைப்பானால் அணைத்தல் ③ அணைப்பது கடினமானால் வெளியேறுதல் ④ தீயணைப்பு நிலையம்(119)-க்கு அறிவித்தல்"),
                text("응급 상황이 생겼을 때: ① 상태 파악하기 · 도움 요청하기 ② 소방서(119)에 신고하기 ③ 응급 처치하기", "When an emergency occurs: ① assess the situation · call for help ② report to the fire department (119) ③ administer first aid", learnerTamil="அவசர நிலை ஏற்பட்டபோது: ① நிலைமையை அறிதல் · உதவி கேட்குதல் ② தீயணைப்பு நிலையம்(119)-க்கு அறிவித்தல் ③ முதலுதவி செய்தல்"),
                text("소방서(119) 신고 방법: ① 응급 상황에 대해 설명하기 ② 사고가 발생한 주소 말하기 ③ 신고 후 다른 사람과 통화하지 않기", "How to report to the fire department (119): ① explain the emergency ② say the address where the accident occurred ③ after reporting, don't phone other people", learnerTamil="தீயணைப்பு நிலையம்(119)-க்கு அறிவிக்கும் முறை: ① அவசர நிலையை விளக்குதல் ② விபத்து நடந்த முகவரியைச் சொல்லுதல் ③ அறிவித்த பின் வேறு யாருக்கும் தொலைபேசி செய்யாதிருத்தல்"),
            ],
            vocabularyIds=vocabulary_ids(20, 25)),
        block("fire-response-picture-text-practice", "activity", PICTURE_AND_COMPLETE, 5, 270,
            illustration=illustration("practice/fire-response-picture-text.webp", "Printed page 270 four small numbered pictures of the fire steps beside a short text with four unanswered blanks."),
            activities=[activity("fire-response-picture-text-completion", "open-response", PICTURE_AND_COMPLETE,
                questions=[
                    question("fire-response-text-1", text(f"(1) 그리고 {BLANK}을/를 눌러야 합니다.", learnerEnglish=f"(1) And you have to press {BLANK}.", learnerTamil=f"(1) அதோடு, {BLANK}-ஐ அழுத்த வேண்டும்.")),
                    question("fire-response-text-2", text(f"(2) {BLANK}(으)로 불을 끕니다.", learnerEnglish=f"(2) Put out the fire with {BLANK}.", learnerTamil=f"(2) {BLANK}-ஆல் தீயை அணைக்கிறோம்.")),
                    question("fire-response-text-3", text(f"(3) 그런데 화재 규모가 크면 바로 {BLANK}을/를 하는 것이 좋습니다.", learnerEnglish=f"(3) But if the fire is large, it is better to {BLANK} right away.", learnerTamil=f"(3) ஆனால் தீ பெரிதானால் உடனே {BLANK} செய்வது நல்லது.")),
                    question("fire-response-text-4", text(f"(4) 그리고 {BLANK}에 신고해야 합니다.", learnerEnglish=f"(4) And you have to report it to {BLANK}.", learnerTamil=f"(4) அதோடு, {BLANK}-க்கு அறிவிக்க வேண்டும்.")),
                ],
                note="All four printed blanks remain unanswered. The printed text begins by saying to shout “Fire!” loudly first.")]),
    ]))

pages.append(page(6, 271,
    text("문법 2 · -자마자", "GRAMMAR 2 · -자마자", learnerTamil="இலக்கணம் 2 · -자마자"),
    [
        block("jamaja-grammar", "grammar", text(korean="-자마자", learnerEnglish="Grammar: -자마자", learnerTamil="…செய்தவுடனே 바로 என்ற -자마자"), 6, 271,
            illustration=illustration("grammar/jamaja-pattern.webp", "Printed page 271 explanation of -자마자 in Korean and English, with three examples and a tip box comparing -자마자 with -는 대로."),
            paragraphs=[
                text("‘-자마자’는 동사에 붙어 앞의 행위가 끝난 후에 뒤의 행위가 곧바로 이어짐을 나타낸다.", "‘-자마자’ is attached to a verb to indicate that after the completion of the first action, the following action immediately occurs.", learnerTamil="‘-자마자’ வினைச்சொல்லுடன் சேர்ந்து, முதல் செயல் முடிந்த பிறகு அடுத்த செயல் உடனே தொடர்வதைக் குறிக்கிறது."),
                text("Tip: ‘-는 대로’는 앞의 행위가 우연히 이어서 일어났을 때는 사용할 수 없으나, ‘-자마자’는 가능하다.", "‘-는 대로’ cannot be used when the second action coincidentally follows the first, but ‘-자마자’ can.", learnerTamil="குறிப்பு: ‘-는 대로’는 முந்தைய செயலுக்குப் பிறகு தற்செயலாக அடுத்த செயல் நடந்தபோது பயன்படுத்த முடியாது; ஆனால் ‘-자마자’는 가능하다."),
            ],
            examples=[
                text("회사에 도착하자마자 전화할게요.", learnerEnglish="As soon as I arrive at the company, I'll call you.", learnerTamil="நிறுவனத்திற்கு வந்து சேர்ந்தவுடனே தொடர்புகொள்கிறேன்."),
                text("불이 나자마자 119에 신고했어요.", learnerEnglish="As soon as the fire broke out, I reported it to 119.", learnerTamil="தீ பிடித்தவுடனே 119-க்கு அறிவித்தேன்."),
                text("사고가 발생하자마자 작업을 중지했어요.", learnerEnglish="As soon as the accident occurred, I stopped the work.", learnerTamil="விபத்து ஏற்பட்டவுடனே வேலையை நிறுத்தினேன்."),
                text("집에 도착하자마자 회사에서 전화가 왔어요. (○)", learnerEnglish="Tip example: As soon as I got home, the company called. (O)", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: வீட்டிற்கு வந்து சேர்ந்தவுடனே நிறுவனத்திலிருந்து தொலைபேசி வந்தது. (○)"),
                text("집에 도착하는 대로 회사에서 전화가 왔어요. (×)", learnerEnglish="Tip example: As soon as I got home (with -는 대로), the company called. (×)", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: வீட்டிற்கு வந்து சேர்ந்தபடி நிறுவனத்திலிருந்து தொலைபேசி வந்தது. (×)"),
            ]),
        block("jamaja-sentence-practice", "activity", CHOOSE_AND_COMPLETE, 6, 271,
            illustration=illustration("practice/jamaja-sentences.webp", "Printed page 271 four-item word bank and four sentences, each with one unanswered blank."),
            paragraphs=[text("받다 · 끝내다 · 도색하다 · 도착하다", learnerEnglish="Word bank: receive · finish · paint · arrive", learnerTamil="சொற்கள்: பெறுதல் · முடித்தல் · வண்ணம் பூசுதல் · வந்து சேருதல்")],
            activities=[activity("jamaja-sentence-completion", "open-response", CHOOSE_AND_COMPLETE,
                questions=[
                    question("jamaja-sentence-1", text(f"(1) 신청한 제품이 {BLANK} 정리했어요.", learnerEnglish=f"(1) I organized it {BLANK} the ordered product arrived.", learnerTamil=f"(1) ஆர்டர் செய்த பொருள் {BLANK} நான் அதை ஒழுங்குபடுத்தினேன்.")),
                    question("jamaja-sentence-2", text(f"(2) {BLANK} 바로 만지면 안 돼요.", learnerEnglish=f"(2) You must not touch it {BLANK} right away.", learnerTamil=f"(2) {BLANK} உடனே தொடக்கூடாது.")),
                    question("jamaja-sentence-3", text(f"(3) 작업을 {BLANK} 작업장을 정리하세요.", learnerEnglish=f"(3) {BLANK} the work, clean up the workplace.", learnerTamil=f"(3) வேலையை {BLANK} பணியிடத்தைச் சுத்தம் செய்யுங்கள்.")),
                    question("jamaja-sentence-4", text(f"(4) 월급을 {BLANK} 부모님께 송금했어요.", learnerEnglish=f"(4) I sent the money to my parents {BLANK} my salary.", learnerTamil=f"(4) சம்பளத்தை {BLANK} நான் பெற்றோருக்குப் பணம் அனுப்பினேன்.")),
                ],
                note="All four printed blanks remain unanswered.")]),
        block("jamaja-matching-practice", "activity", CONNECT_AND_WRITE, 6, 271,
            illustration=illustration("practice/jamaja-matching-sentences.webp", "Printed page 271 example statement connected by a red line to 밖으로 대피하다, three more statements on the left, three responses on the right, and four answer lines below."),
            examples=[text("유해 물질이 유출되자마자 밖으로 대피했어요.", learnerEnglish="As soon as the hazardous material leaked, I evacuated outside.", learnerTamil="தீங்கான பொருள் கசிந்தவுடனே நான் வெளியே வெளியேறினேன்.")],
            activities=[
                activity("jamaja-matching", "matching", CONNECT_AND_WRITE,
                    prompt_items=[
                        text("[보기] 유해 물질이 유출되다", learnerEnglish="[Example] hazardous material leaks out", learnerTamil="[எடுத்துக்காட்டு] தீங்கான பொருள் கசிதல்"),
                        text("(1) 플러그에 물을 쏟다", learnerEnglish="(1) spill water on a plug", learnerTamil="(1) மின்செருகியில் நீரைச் சிந்துதல்"),
                        text("(2) 기계에 장갑이 끼이다", learnerEnglish="(2) a glove gets caught in a machine", learnerTamil="(2) இயந்திரத்தில் கையுறை மாட்டிக்கொள்ளுதல்"),
                        text("(3) 화재가 발생하다", learnerEnglish="(3) a fire breaks out", learnerTamil="(3) தீ பிடித்தல்"),
                        text("기계의 전원을 차단하다", learnerEnglish="cut off the machine's power", learnerTamil="இயந்திரத்தின் மின்சாரத்தைத் துண்டித்தல்"),
                        text("기계를 정지하다", learnerEnglish="stop the machine", learnerTamil="இயந்திரத்தை நிறுத்துதல்"),
                        text("밖으로 대피하다", learnerEnglish="evacuate outside", learnerTamil="வெளியே வெளியேறுதல்"),
                        text("소화기로 불을 끄다", learnerEnglish="put out the fire with a fire extinguisher", learnerTamil="தீயணைப்பானால் தீயை அணைத்தல்"),
                    ],
                    note="The example is already connected and completed in the source. The three numbered statements come first, then the four responses in printed order. No other matches are assigned."),
                activity("jamaja-matching-sentence-completion", "open-response", CONNECT_AND_WRITE,
                    questions=[
                        question("jamaja-matching-sentence-1", text(f"(1) {BLANK}.", learnerEnglish=f"(1) {BLANK}.", learnerTamil=f"(1) {BLANK}.")),
                        question("jamaja-matching-sentence-2", text(f"(2) {BLANK}.", learnerEnglish=f"(2) {BLANK}.", learnerTamil=f"(2) {BLANK}.")),
                        question("jamaja-matching-sentence-3", text(f"(3) {BLANK}.", learnerEnglish=f"(3) {BLANK}.", learnerTamil=f"(3) {BLANK}.")),
                    ],
                    note="The printed example sentence is complete; the other three answer lines remain empty."),
            ]),
    ]))

pages.append(page(7, 272,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Lecture on responding to accidents", learnerTamil="உரையாடல் 2 · விபத்துக்கு எப்படிப் பதிலளிப்பது என்ற சொற்பொழிவு"),
    [
        block("accident-response-lecture", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 272,
            source_note="Printed audio track 305; no playable recording was supplied or found. The speaker is a single lecturer addressing a class.",
            illustration=illustration("conversation/accident-response-lecture.webp", "Printed page 272 lecture by 강연자 to seated workers about what to do when an accident or fire occurs, with a photo of a lecturer pointing at a screen listing reporting steps."),
            audio=unavailable_audio(305),
            dialogue=[
                turn("강연자", "Lecturer", "여러분, 일하다가 혹시 사고가 발생할 뻔한 적이 있습니까? 사고가 발생하면 어떻게 해야 할까요?", "Has anyone ever almost had an accident occur while working? What should we do when an accident occurs?", "அனைவரே, வேலை செய்யும்போது விபத்து ஏற்பட இருந்த அனுபவம் உண்டா? விபத்து ஏற்பட்டால் என்ன செய்ய வேண்டும்?"),
                turn("강연자", "Lecturer", "사고가 발생하자마자 바로 작업을 중지하고, 관리자나 작업반장에게 보고해야 합니다.", "As soon as an accident occurs, we should stop work immediately and report it to the supervisor or team leader.", "விபத்து ஏற்பட்டவுடனே உடனடியாக வேலையை நிறுத்தி, மேற்பார்வையாளரிடமோ குழுத் தலைவரிடமோ அறிவிக்க வேண்டும்."),
                turn("강연자", "Lecturer", "만약 화재가 발생하면 빨리 119에 신고하고 다른 사람들에게도 알려야 합니다. 그리고 소화기로 불을 꺼야 합니다.", "If a fire breaks out, we should quickly report to 119 and inform others as well. Then, use a fire extinguisher to put out the fire.", "தீ பிடித்தால் விரைவாக 119-க்கு அறிவித்து மற்றவர்களுக்கும் தெரிவிக்க வேண்டும். அதோடு, தீயணைப்பானால் தீயை அணைக்க வேண்டும்."),
                turn("강연자", "Lecturer", "다친 사람이 있으면 응급 처치를 해야 합니다.", "We should administer first aid if someone gets injured.", "காயமடைந்தவர் இருந்தால் முதலுதவி செய்ய வேண்டும்."),
                turn("강연자", "Lecturer", "그리고 중요한 것이 하나 더 있습니다. 사고 원인을 조사해야 하니까 사고 현장을 정리하지 말고 그대로 두어야 합니다.", "And there's one more important thing. Since the cause of the accident needs to be investigated, you shouldn't clean up the site of the accident and instead leave it as it is.", "அதோடு முக்கியமானது ஒன்று உண்டு. விபத்துக் காரணத்தை ஆய்வு செய்ய வேண்டும் என்பதால், விபத்து இடத்தைச் சுத்தம் செய்யாமல் அப்படியே வைத்திருக்க வேண்டும்."),
            ]),
        block("accident-response-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 272,
            illustration=illustration("practice/accident-response-answer-me.webp", "Printed page 272 two unanswered comprehension questions about responding to a fire and about not cleaning up the accident site."),
            activities=[activity("accident-response-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("accident-response-question-1", text("화재가 발생하면 어떻게 해야 돼요?", "What should someone do if a fire occurs?", learnerTamil="தீ பிடித்தால் என்ன செய்ய வேண்டும்?")),
                    question("accident-response-question-2", text("왜 사고 현장을 정리하면 안 돼요?", "Why shouldn't someone clean up the site of the accident?", learnerTamil="விபத்து இடத்தை ஏன் சுத்தம் செய்யக்கூடாது?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("fire-emergency-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 272,
            illustration=illustration("practice/fire-emergency-speaking.webp", "Printed page 272 drawing of a worker in a hard hat phoning beside a burning building, two speaking cue sets, and a completed sample dialogue."),
            examples=[text("가: 불이 나면 어떻게 해야 돼요?\n나: 불이 나자마자 119에 신고해야 돼요. 그리고 서둘러 대피해야 돼요.\n가: 맞아요. 꼭 그렇게 해야 돼요.", learnerEnglish="A: What should we do if a fire breaks out?\nB: As soon as a fire breaks out, we have to report it to 119. And we have to evacuate quickly.\nA: That's right. We must do exactly that.", learnerTamil="அ: தீ பிடித்தால் என்ன செய்ய வேண்டும்?\nஆ: தீ பிடித்தவுடனே 119-க்கு அறிவிக்க வேண்டும். அதோடு, விரைந்து வெளியேற வேண்டும்.\nஅ: சரிதான். கண்டிப்பாக அப்படித்தான் செய்ய வேண்டும்.")],
            activities=[activity("fire-emergency-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("불이 나다, 119에 신고하다, 대피하다", learnerEnglish="a fire breaks out, report to 119, evacuate", learnerTamil="தீ பிடித்தல், 119-க்கு அறிவித்தல், வெளியேறுதல்"),
                    text("다친 사람을 보다, 주변에 도움을 요청하다, 응급 처치를 하다", learnerEnglish="see an injured person, ask people nearby for help, administer first aid", learnerTamil="காயமடைந்தவரைப் பார்த்தல், அருகிலுள்ளோரிடம் உதவி கேட்குதல், முதலுதவி செய்தல்"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-understaffed", "useful-expression", text("일손이 부족해요.", "We're understaffed.", learnerTamil="ஆள் பற்றாக்குறையாக உள்ளது."), 7, 272,
            source_note="Printed audio track 306; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/understaffed.webp", "Printed page 272 useful expression 일손이 부족해요., meaning ‘We're understaffed.’, with a short exchange about having many orders."),
            audio=unavailable_audio(306),
            examples=[
                text("가: 요즘은 주문이 많네요. 바쁘지요?", "There are a lot of orders lately. It's busy, isn't it?", learnerTamil="அ: சமீபத்தில் ஆர்டர்கள் அதிகம். பிஸியாக இருக்கிறீர்கள் அல்லவா?"),
                text("나: 네, 일손이 부족해요.", "Yes, we're understaffed.", learnerTamil="ஆ: சரி, ஆள் பற்றாக்குறையாக உள்ளது."),
            ]),
    ]))


pages.append(page(8, 273,
    text("문화와 정보 · 비상 상황 표지", "CULTURE & INFORMATION · Emergency Situation Signs", learnerTamil="கலாச்சாரமும் தகவலும் · அவசர நிலை அடையாளங்கள்"),
    [
        block("emergency-situation-signs-culture", "culture", text("비상 상황 표지", "Emergency Situation Signs", learnerTamil="அவசர நிலை அடையாளங்கள்"), 8, 273,
            source_note="All ten signs have an explanation box, transcribed under the title of its sign.",
            illustration=illustration("culture/emergency-situation-signs.webp", "Printed page 273 ten green emergency situation signs in three rows, each with a Korean and English title and a beige explanation box."),
            paragraphs=[STANDARD_NOTE],
            examples=[
                text("응급처치\n응급 상황 시 취하는 임시 의료 조치", "first aid\ntemporary medical measures taken in an emergency", learnerTamil="முதலுதவி\nஅவசர நிலையில் எடுக்கும் தற்காலிக மருத்துவ நடவடிக்கை"),
                text("비상 전화\n응급 상황에서 사용할 수 있도록 마련된 전화", "emergency telephone\ntelephone for emergency use", learnerTamil="அவசரத் தொலைபேசி\nஅவசர நிலையில் பயன்படுத்தத் தயாராக உள்ள தொலைபேசி"),
                text("자동 심장 박동기\n심장의 정상적인 리듬을 유지하기 위해 사용되는 의료 기기", "automated external defibrillator\nmedical device to maintain normal heart rhythm", learnerTamil="தானியங்கி இதயத் துடிப்புச் சாதனம்\nஇதயத்தின் இயல்பான தாளத்தைப் பராமரிக்கப் பயன்படும் மருத்துவச் சாதனம்"),
                text("들것\n환자를 옮길 때 사용하는 기구", "stretcher\nequipment used to move a patient", learnerTamil="ஸ்ட்ரெச்சர்\nநோயாளியை நகர்த்தப் பயன்படும் கருவி"),
                text("음용수\n마실 수 있는 물", "drinking water\nwater that is drinkable", learnerTamil="குடிநீர்\nகுடிக்கத்தக்க நீர்"),
                text("구급 가방\n응급 처치에 필요한 물품이 들어 있는 가방", "medical grab bag\nkit containing first aid supplies", learnerTamil="முதலுதவிப் பை\nமுதலுதவிக்குத் தேவையான பொருட்கள் உள்ள பை"),
                text("산소 호흡기\n숨을 쉴 수 있도록 산소를 공급하는 장치", "oxygen resuscitator\ndevice that supplies air so one can breath", learnerTamil="ஆக்ஸிஜன் சுவாசக் கருவி\nசுவாசிக்க ஆக்ஸிஜன் வழங்கும் சாதனம்"),
                text("비상 탈출용 호흡기\n갑작스러운 비상 상황에서 벗어날 때 사용하는 호흡 장치", "emergency escape breathing device\nbreathing device used in the escape of a sudden emergency", learnerTamil="அவசர வெளியேற்ற சுவாசக் கருவி\nதிடீர் அவசர நிலையிலிருந்து தப்பப் பயன்படும் சுவாசச் சாதனம்"),
                text("구명 부이\n물에 빠진 사람을 구하기 위해 사용되는 도구", "lifebuoy\ndevice used to save a person stuck in water", learnerTamil="உயிர்காப்பு மிதவை\nநீரில் விழுந்தவரைக் காப்பாற்றப் பயன்படும் கருவி"),
                text("구명 조끼\n물에 빠졌을 때 생명을 지키기 위해 입는 조끼", "lifejacket\nvest worn to save one's life when stuck in water", learnerTamil="உயிர்காப்பு அங்கி\nநீரில் விழுந்தபோது உயிரைக் காக்க அணியும் அங்கி"),
            ]),
        block("accident-response-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 273,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 273 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["accident-response-guidelines", "almost-happened-expression", "immediately-after-expression"],
            paragraphs=[
                text("사고 상황별 대응 요령에 대해 말할 수 있다.", "I can talk about the response guidelines for different types of accidents.", learnerTamil="விபத்து வகைக்கேற்ப 대처 வழிமுறைகள் பற்றி என்னால் சொல்ல முடியும்."),
                text("어떤 상황이 일어날 가능성이 매우 높았음을 표현할 수 있다.", "I can express when something was highly likely to happen.", learnerTamil="ஒரு செயல் நடக்க வாய்ப்பு மிகவும் அதிகமாக இருந்ததை என்னால் சொல்ல முடியும்."),
                text("어떤 상황이 일어나고 곧바로 다른 상황이 일어남을 표현할 수 있다.", "I can express when one event happens immediately after another.", learnerTamil="ஒரு செயல் நடந்தவுடனே மற்றொரு செயல் நடந்ததை என்னால் சொல்ல முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following text.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the text and choose the statement that matches it.", "பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What is the following an explanation of?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("산소 호흡기입니다.", learnerEnglish="It is an oxygen resuscitator.", learnerTamil="இது ஆக்ஸிஜன் சுவாசக் கருவி ஆகும்.")],
        options=[
            option("reading-question-1-option-1", english="① Green square sign: a person lying on a stretcher.", tamil="① பச்சைச் சதுர அடையாளம்: ஸ்ட்ரெச்சரில் படுத்திருக்கும் நபர்."),
            option("reading-question-1-option-2", english="② Green square sign: a heart with a lightning bolt.", tamil="② பச்சைச் சதுர அடையாளம்: மின்னல் குறியுடன் இதயம்."),
            option("reading-question-1-option-3", english="③ Green square sign: an oxygen bottle with a breathing mask.", tamil="③ பச்சைச் சதுர அடையாளம்: சுவாச முகக்கவசத்துடன் ஆக்ஸிஜன் பாட்டில்."),
            option("reading-question-1-option-4", english="④ Green square sign: a lifebuoy ring.", tamil="④ பச்சைச் சதுர அடையாளம்: உயிர்காப்பு வளையம்."),
        ]),
    question("reading-question-2", READING_HEADINGS[0],
        stimulus=[text("소방장비입니다.", learnerEnglish="It is firefighting equipment.", learnerTamil="இது தீயணைப்பு உபகரணம் ஆகும்.")],
        options=[
            option("reading-question-2-option-1", english="① Red square sign: a ladder.", tamil="① சிவப்புச் சதுர அடையாளம்: ஏணி."),
            option("reading-question-2-option-2", english="② Red square sign: a coiled hose.", tamil="② சிவப்புச் சதுர அடையாளம்: சுருட்டிய குழாய்."),
            option("reading-question-2-option-3", english="③ Red square sign: a hand pressing a button.", tamil="③ சிவப்புச் சதுர அடையாளம்: பொத்தானை அழுத்தும் கை."),
            option("reading-question-2-option-4", english="④ Red square sign: a firefighter's helmet.", tamil="④ சிவப்புச் சதுர அடையாளம்: தீயணைப்பு வீரரின் தலைக்கவசம்."),
        ]),
    question("reading-question-3", READING_HEADINGS[1],
        stimulus=[text(f"오늘 작업장에 불이 나서 119에 {BLANK}을/를 했습니다. 다행히 큰 피해는 없었습니다.", learnerEnglish=f"Today a fire broke out at the workplace and I {BLANK} to 119. Fortunately there was no great damage.", learnerTamil=f"இன்று பணியிடத்தில் தீ பிடித்ததால் 119-க்கு நான் {BLANK} செய்தேன். அதிர்ஷ்டவசமாகப் பெரிய சேதம் இல்லை.")],
        options=[
            option("reading-question-3-option-1", "① 신고", "① report", "① அறிவித்தல் (புகார்)"),
            option("reading-question-3-option-2", "② 교환", "② exchange", "② பரிமாற்றம்"),
            option("reading-question-3-option-3", "③ 안내", "③ guidance", "③ வழிகாட்டுதல்"),
            option("reading-question-3-option-4", "④ 신청", "④ application", "④ விண்ணப்பம்"),
        ]),
    question("reading-question-4", READING_HEADINGS[2],
        stimulus=[text("화재 예방 교육 안내\n다음 주에 화재 예방 교육이 있습니다. 신입 사원 여러분은 반드시 참석해 주십시오.\n• 일시: 9월 23일(월) 10:00~11:00\n• 장소: 회의실(2층 사무실 옆)\n• 대상: 신입 사원", learnerEnglish="Fire Prevention Training Notice\nFire prevention training will be held next week. All new employees must attend.\n• Date/time: Monday, September 23, 10:00–11:00\n• Place: meeting room (next to the office on the 2nd floor)\n• For: new employees", learnerTamil="தீ தடுப்புப் பயிற்சி அறிவிப்பு\nஅடுத்த வாரம் தீ தடுப்புப் பயிற்சி உள்ளது. புதிய ஊழியர்கள் அனைவரும் கண்டிப்பாகக் கலந்துகொள்ளுங்கள்.\n• நாள்/நேரம்: செப்டம்பர் 23, திங்கள், காலை 10:00–11:00\n• இடம்: கூட்ட அறை (2-ஆம் தள அலுவலகத்தின் அருகில்)\n• யாருக்கு: புதிய ஊழியர்கள்")],
        options=[
            option("reading-question-4-option-1", "① 화재 예방 교육은 주말에 있습니다.", "① The fire prevention training is on the weekend.", "① தீ தடுப்புப் பயிற்சி வார இறுதியில் உள்ளது."),
            option("reading-question-4-option-2", "② 화재 예방 교육은 11시에 시작합니다.", "② The fire prevention training starts at 11 o'clock.", "② தீ தடுப்புப் பயிற்சி 11 மணிக்குத் தொடங்குகிறது."),
            option("reading-question-4-option-3", "③ 신입 사원은 교육을 듣지 않아도 됩니다.", "③ New employees do not have to take the training.", "③ புதிய ஊழியர்கள் பயிற்சியில் கலந்துகொள்ளாவிட்டாலும் பரவாயில்லை."),
            option("reading-question-4-option-4", "④ 2층 회의실에서 화재 예방 교육을 합니다.", "④ The fire prevention training is held in the meeting room on the 2nd floor.", "④ தீ தடுப்புப் பயிற்சி 2-ஆம் தளக் கூட்ட அறையில் நடக்கிறது."),
        ]),
    question("reading-question-5", READING_HEADINGS[3],
        stimulus=[text("불을 끌 때 사용하는 기구로 쉽게 불을 끌 수 있는 화학물질이 채워져 있습니다.", learnerEnglish="It is a device used to put out a fire, filled with a chemical substance that can easily put out a fire.", learnerTamil="தீயை அணைக்கப் பயன்படும் கருவி; எளிதில் தீயை அணைக்கக்கூடிய இரசாயனப் பொருள் நிரப்பப்பட்டுள்ளது.")],
        options=[
            option("reading-question-5-option-1", "① 소화기", "① fire extinguisher", "① தீயணைப்பான்"),
            option("reading-question-5-option-2", "② 방화문", "② fire door", "② தீ தடுப்புக் கதவு"),
            option("reading-question-5-option-3", "③ 소방 호스 릴", "③ fire hose reel", "③ தீயணைப்புக் குழாய் சுருள்"),
            option("reading-question-5-option-4", "④ 화재 경보기", "④ fire alarm", "④ தீ எச்சரிக்கை மணி"),
        ]),
]
pages.append(page(9, 274,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 274,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 274 EPS-TOPIK reading section with five questions, including green and red sign picture choices and a fire prevention training notice, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The picture choices in questions 1 and 2 are described for accessibility. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("여자가 이어서 할 행동은 무엇입니까?", "What will the woman do next?", "பெண் தொடர்ந்து என்ன செய்வார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 소화기예요.", "① Yes, it is a fire extinguisher.", "① ஆம், அது தீயணைப்பான்."),
            option("listening-question-1-option-2", "② 네, 많이 있어요.", "② Yes, there are many.", "② ஆம், நிறைய உள்ளன."),
            option("listening-question-1-option-3", "③ 아니요, 소화기가 없어요.", "③ No, there is no fire extinguisher.", "③ இல்லை, தீயணைப்பான் இல்லை."),
            option("listening-question-1-option-4", "④ 아니요, 사용법을 몰라요.", "④ No, I don't know how to use it.", "④ இல்லை, பயன்படுத்தும் முறை தெரியாது."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 어제 다쳤어요.", "① I got hurt yesterday.", "① நேற்று காயமடைந்தேன்."),
            option("listening-question-2-option-2", "② 마두 씨가 다쳤어요.", "② Madhu got hurt.", "② மாது அவர்கள் காயமடைந்தார்."),
            option("listening-question-2-option-3", "③ 작업장에서 다쳤어요.", "③ I got hurt at the workplace.", "③ பணியிடத்தில் காயமடைந்தேன்."),
            option("listening-question-2-option-4", "④ 파편이 튀어서 다쳤어요.", "④ I got hurt because a shard flew off.", "④ துண்டு பறந்ததால் காயமடைந்தேன்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 작업 시 주의 사항", "① precautions when working", "① வேலை செய்யும்போதான எச்சரிக்கைகள்"),
            option("listening-question-3-option-2", "② 작업장의 정돈 상태", "② the tidiness of the workplace", "② பணியிடத்தின் ஒழுங்கு நிலை"),
            option("listening-question-3-option-3", "③ 응급 상황 대처 요령", "③ emergency response guidelines", "③ அவசர நிலை 대처 வழிமுறைகள்"),
            option("listening-question-3-option-4", "④ 작업 도구 사용 방법", "④ how to use work tools", "④ வேலைக் கருவிகளைப் பயன்படுத்தும் முறை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 바닥에 내려놓으세요.", "① Put it down on the floor.", "① தரையில் வையுங்கள்."),
            option("listening-question-4-option-2", "② 철근을 빨리 가져오세요.", "② Bring the iron bars quickly.", "② இரும்புக் கம்பிகளைச் சீக்கிரம் கொண்டு வாருங்கள்."),
            option("listening-question-4-option-3", "③ 빨리 발견해서 다행이에요.", "③ It is fortunate it was found quickly.", "③ சீக்கிரம் கண்டுபிடித்தது நல்லது."),
            option("listening-question-4-option-4", "④ 현장에서는 항상 조심하세요.", "④ Always be careful at the site.", "④ இடத்தில் எப்போதும் கவனமாக இருங்கள்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 불을 끄러 갑니다.", "① She goes to put out the fire.", "① தீயை அணைக்கச் செல்கிறார்."),
            option("listening-question-5-option-2", "② 용접기를 끄러 갑니다.", "② She goes to turn off the welder.", "② வெல்டிங் இயந்திரத்தை அணைக்கச் செல்கிறார்."),
            option("listening-question-5-option-3", "③ 반장님을 부르러 갑니다.", "③ She goes to call the foreman.", "③ மேற்பார்வையாளரை அழைக்கச் செல்கிறார்."),
            option("listening-question-5-option-4", "④ 소화기를 가지러 갑니다.", "④ She goes to get a fire extinguisher.", "④ தீயணைப்பானை எடுக்கச் செல்கிறார்."),
        ]),
]

listening_script = [
    text("1. 남: 소화기 사용법을 알아요?", learnerEnglish="1. Man: Do you know how to use a fire extinguisher?", learnerTamil="1. ஆண்: தீயணைப்பானைப் பயன்படுத்தும் முறை தெரியுமா?"),
    text("2. 여: 왜 손을 다쳤어요?", learnerEnglish="2. Woman: Why did you hurt your hand?", learnerTamil="2. பெண்: ஏன் கையில் காயமடைந்தீர்கள்?"),
    text("3. 여: 가스 냄새가 나는 것 같아요.\n남: 정말 냄새가 나네요. 빨리 밸브를 잠그고 창문을 엽시다.", learnerEnglish="3. Woman: I think I smell gas.\nMan: It really does smell. Let's quickly close the valve and open the windows.", learnerTamil="3. பெண்: வாயு வாசனை வருவதாகத் தெரிகிறது.\nஆண்: உண்மையிலேயே வாசனை வருகிறது. சீக்கிரம் அடைப்பானை மூடி ஜன்னல்களைத் திறப்போம்."),
    text("4. 남: 철근에 걸려서 넘어질 뻔했어요.", learnerEnglish="4. Man: I almost fell after tripping over the iron bars.", learnerTamil="4. ஆண்: இரும்புக் கம்பிகளில் சிக்கி விழுந்திருக்கும்."),
    text("5. 남: 자하라 씨, 큰일 났어요. 용접하다가 불꽃이 상자에 튀었어요.\n여: 용접기부터 끄세요. 어, 저기 불이 붙은 것 같아요. 소화기 가져와서 얼른 불을 끄세요.\n남: 네, 빨리 가져올게요.\n여: 저는 반장님을 불러올게요.", learnerEnglish="5. Man: Zahara, something terrible happened. While welding, a spark flew onto a box.\nWoman: Turn off the welder first. Oh, I think a fire has started over there. Bring a fire extinguisher and put out the fire quickly.\nMan: Yes, I'll bring it quickly.\nWoman: I'll go call the foreman.", learnerTamil="5. ஆண்: ஜஹாரா அவர்களே, பெரிய பிரச்சினை. வெல்டிங் செய்யும்போது தீப்பொறி பெட்டியில் பறந்தது.\nபெண்: முதலில் வெல்டிங் இயந்திரத்தை அணையுங்கள். ஓ, அங்கே தீ பிடித்ததாகத் தெரிகிறது. தீயணைப்பானைக் கொண்டுவந்து சீக்கிரம் தீயை அணையுங்கள்.\nஆண்: சரி, சீக்கிரம் கொண்டு வருகிறேன்.\nபெண்: நான் மேற்பார்வையாளரை அழைத்து வருகிறேன்."),
]
pages.append(page(10, 275,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 275,
            source_note="Printed audio track 307; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 275 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(307),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 275,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 275 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 56,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 266–275. The sidecar preserves the opener and objectives, the seven fire safety equipment signs and the seven accident types with their printed first responses on page 267, the unanswered sign-connection exercise and related-word strip, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the page 270 accident response flow, fire steps, emergency steps, and 119 reporting method with their unanswered picture-text exercise, the useful expression, the ten emergency situation signs on the page 273 culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 303–307 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-56.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-56-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-56.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-56-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
