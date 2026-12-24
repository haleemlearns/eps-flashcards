"""Generate Chapter 54 learner data and its verified source-book sidecar.

Run generate-chapter-54-assets.py against the supplied 54.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-54/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-54"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-24"
SOURCE_FILE = "54.pdf (user-provided source)"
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
            "src": "/images/chapter-54/" + rel,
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
    image_path = f"/images/chapter-54/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 247 and 250.
# Tamil meanings, romanization, and the example sentences are supplementary learner support, except
# for the entries in PRINTED_EXAMPLES, whose example is the full line printed on p. 250.
# When the last argument of vocab() is given, it holds the printed English gloss.
HAZARDS = "Health Hazards"
RULES = "Safety Rules"
PREVENTION = "Accident Prevention"
SAFETY_RELATED = "Safety Words"
PRINTED_EXAMPLES = {"안전모", "안전대", "안전화"}

vocabulary_source = [
    vocab("화학물질", "hwahangmuljil", "இரசாயனப் பொருட்கள்.", "chemical substances", HAZARDS, 247,
          "화학물질을 만질 때는 장갑을 끼세요.", "Hwahangmuljireul manjil ttaeneun janggabeul kkiseyo.", "இரசாயனப் பொருட்களைத் தொடும்போது கையுறை அணியுங்கள்.", "Wear gloves when you touch chemicals.", "medium"),
    vocab("석면", "seongmyeon", "கல்நார் (ஆஸ்பெஸ்டாஸ்).", "asbestos", HAZARDS, 247,
          "석면은 폐에 아주 해로워요.", "Seongmyeoneun pyee aju haerowoyo.", "கல்நார் நுரையீரலுக்கு மிகவும் தீங்கானது.", "Asbestos is very harmful to the lungs.", "hard"),
    vocab("소음", "soeum", "இரைச்சல்; அதிகச் சத்தம்.", "noise", HAZARDS, 247,
          "이 작업장은 소음이 심해요.", "I jageopjangeun soeumi simhaeyo.", "இந்தப் பணியிடத்தில் இரைச்சல் அதிகமாக இருக்கிறது.", "This workplace is very noisy."),
    vocab("밀폐공간", "milpyegonggan", "காற்றோட்டம் இல்லாத மூடிய இடம்.", "confined spaces", HAZARDS, 247,
          "밀폐공간에 혼자 들어가지 마세요.", "Milpyegonggane honja deureogaji maseyo.", "மூடிய இடத்திற்குள் தனியாகப் போகாதீர்கள்.", "Do not go into a confined space alone.", "hard"),
    vocab("흡연이나 음식물 섭취를 하지 않다", "heubyeonina eumsingmul seopchwireul haji anta", "புகைபிடிக்காமலும் உணவு உட்கொள்ளாமலும் இருத்தல்.", "to not smoke or eat", RULES, 247,
          "작업장에서는 흡연이나 음식물 섭취를 하지 않아요.", "Jageopjangeseoneun heubyeonina eumsingmul seopchwireul haji anayo.", "பணியிடத்தில் நாங்கள் புகைபிடிப்பதோ உணவு உட்கொள்வதோ இல்லை.", "We do not smoke or eat in the workplace.", "hard"),
    vocab("환기 장치를 켜다", "hwangi jangchireul kyeoda", "காற்றோட்டச் சாதனத்தை இயக்குதல்.", "to turn on the ventilation system", RULES, 247,
          "냄새가 나서 환기 장치를 켰어요.", "Naemsaega naseo hwangi jangchireul kyeosseoyo.", "வாசனை வந்ததால் காற்றோட்டச் சாதனத்தை இயக்கினேன்.", "There was a smell, so I turned on the ventilation system.", "medium"),
    vocab("작업 후에 샤워하다", "jageop hue syawohada", "வேலைக்குப் பிறகு குளித்தல்.", "to shower after work", RULES, 247,
          "저는 매일 작업 후에 샤워해요.", "Jeoneun maeil jageop hue syawohaeyo.", "நான் தினமும் வேலைக்குப் பிறகு குளிக்கிறேன்.", "I shower after work every day."),
    vocab("개인 보호구를 착용하다", "gaein bohogureul chagyonghada", "தனிநபர் பாதுகாப்பு உபகரணங்களை அணிதல்.", "to wear personal protective equipment", RULES, 247,
          "모두 개인 보호구를 착용했어요.", "Modu gaein bohogureul chagyonghaesseoyo.", "எல்லோரும் தனிநபர் பாதுகாப்பு உபகரணங்களை அணிந்தார்கள்.", "Everyone put on personal protective equipment.", "medium"),
    vocab("출입 금지 장소에 들어가지 않다", "churip geumji jangsoe deureogaji anta", "நுழையத் தடை செய்யப்பட்ட இடத்திற்குள் போகாமல் இருத்தல்.", "to not enter restricted areas", RULES, 247,
          "위험하니까 출입 금지 장소에 들어가지 마세요.", "Wiheomhanikka churip geumji jangsoe deureogaji maseyo.", "ஆபத்து என்பதால் நுழையத் தடை செய்யப்பட்ட இடத்திற்குள் போகாதீர்கள்.", "It is dangerous, so do not enter restricted areas.", "medium"),
    vocab("귀마개를 착용하다", "gwimagaereul chagyonghada", "காதடைப்பான் அணிதல்.", "to wear earplugs", RULES, 247,
          "기계 소리가 커서 귀마개를 착용했어요.", "Gigye soriga keoseo gwimagaereul chagyonghaesseoyo.", "இயந்திரச் சத்தம் அதிகமாக இருந்ததால் காதடைப்பான் அணிந்தேன்.", "The machine was loud, so I wore earplugs."),
    vocab("산소 부족 시 작업을 중단하고 대피하다", "sanso bujok si jageobeul jungdanhago daepihada", "ஆக்ஸிஜன் குறைவாக இருந்தால் வேலையை நிறுத்திவிட்டுப் பாதுகாப்பான இடத்திற்கு வெளியேறுதல்.", "to stop work and evacuate in the case of insufficient oxygen", RULES, 247,
          "산소 부족 시 바로 작업을 중단하고 대피하세요.", "Sanso bujok si baro jageobeul jungdanhago daepihaseyo.", "ஆக்ஸிஜன் குறைவாக இருந்தால் உடனே வேலையை நிறுத்திவிட்டுப் பாதுகாப்பான இடத்திற்கு வெளியேறுங்கள்.", "If there is not enough oxygen, stop work and evacuate right away.", "hard"),
    vocab("수칙을 지키다", "suchigeul jikida", "விதிகளைப் பின்பற்றுதல்.", "to follow the rules", SAFETY_RELATED, 247,
          "우리는 항상 안전 수칙을 지켜요.", "Urineun hangsang anjeon suchigeul jikyeoyo.", "நாங்கள் எப்போதும் பாதுகாப்பு விதிகளைப் பின்பற்றுகிறோம்.", "We always follow the safety rules."),
    vocab("수칙을 어기다", "suchigeul eogida", "விதிகளை மீறுதல்.", "to break the rules", SAFETY_RELATED, 247,
          "수칙을 어기면 사고가 날 수 있어요.", "Suchigeul eogimyeon sagoga nal su isseoyo.", "விதிகளை மீறினால் விபத்து நடக்கலாம்.", "If you break the rules, an accident can happen.", "medium"),
    vocab("정비, 수리, 교체 작업", "jeongbi, suri, gyoche jageop", "பராமரிப்பு, பழுதுபார்ப்பு, மாற்றும் வேலைகள்.", "maintenance, repairs, and replacements", PREVENTION, 250,
          "오늘은 정비, 수리, 교체 작업을 해요.", "Oneureun jeongbi, suri, gyoche jageobeul haeyo.", "இன்று பராமரிப்பு, பழுதுபார்ப்பு, மாற்றும் வேலைகளைச் செய்கிறோம்.", "Today we are doing maintenance, repairs, and replacements.", "medium"),
    vocab("안전보건교육 실시", "anjeonbogeongyoyuk silsi", "பாதுகாப்பு மற்றும் சுகாதாரப் பயிற்சி நடத்துதல்.", "giving safety and health training", PREVENTION, 250,
          "내일 안전보건교육을 실시합니다.", "Naeil anjeonbogeongyoyugeul silsihamnida.", "நாளை பாதுகாப்பு மற்றும் சுகாதாரப் பயிற்சி நடத்துகிறோம்.", "We are giving safety and health training tomorrow.", "hard", "implementation of safety and health prevention education"),
    vocab("점검 수리 중 전원 차단", "jeomgeom suri jung jeonwon chadan", "ஆய்வு அல்லது பழுதுபார்ப்பின்போது மின்சாரத்தைத் துண்டித்தல்.", "power cut-off during inspection or repair", PREVENTION, 250,
          "수리 중이라서 전원을 차단했어요.", "Suri jungiraseo jeonwoneul chadanhaesseoyo.", "பழுதுபார்ப்பு நடப்பதால் மின்சாரத்தைத் துண்டித்தேன்.", "It is being repaired, so I cut off the power.", "hard"),
    vocab("스위치 잠금장치 설치", "seuwichi jamgeumjangchi seolchi", "சுவிட்சுக்குப் பூட்டும் சாதனம் பொருத்துதல்.", "installation of switch locking device", PREVENTION, 250,
          "스위치에 잠금장치를 설치했어요.", "Seuwichie jamgeumjangchireul seolchihaesseoyo.", "சுவிட்சில் பூட்டும் சாதனத்தைப் பொருத்தினேன்.", "I installed a locking device on the switch.", "hard"),
    vocab("안전보건표지판 설치 등 작업 수칙 준수", "anjeonbogeonpyojipan seolchi deung jageop suchik junsu", "பாதுகாப்பு மற்றும் சுகாதார அடையாளப் பலகை வைத்தல் போன்ற வேலை விதிமுறைகளைக் கடைப்பிடித்தல்.", "following work rules, such as putting up safety signs", PREVENTION, 250,
          "모두 작업 수칙을 준수합시다.", "Modu jageop suchigeul junsuhapsida.", "எல்லோரும் வேலை விதிமுறைகளைக் கடைப்பிடிப்போம்.", "Let's all follow the work rules.", "hard", "adherence to work regulations such as the installation of safety sign"),
    vocab("끼일 수 있는 곳", "kkiil su inneun got", "கை அல்லது கால் சிக்கிக்கொள்ளக்கூடிய இடங்கள்.", "places where hands or feet could be trapped", PREVENTION, 250,
          "끼일 수 있는 곳에 손을 넣지 마세요.", "Kkiil su inneun gose soneul neochi maseyo.", "சிக்கிக்கொள்ளக்கூடிய இடத்தில் கையை விடாதீர்கள்.", "Do not put your hand where it could get trapped.", "medium"),
    vocab("방호덮개 설치", "banghodeopgae seolchi", "பாதுகாப்பு மூடி பொருத்துதல்.", "installation of protective covers", PREVENTION, 250,
          "이 기계에는 방호덮개가 있어요.", "I gigyeeneun banghodeopgaega isseoyo.", "இந்த இயந்திரத்தில் பாதுகாப்பு மூடி இருக்கிறது.", "This machine has a protective cover.", "medium"),
    vocab("방호장치 해체 금지", "banghojangchi haeche geumji", "பாதுகாப்புச் சாதனத்தைக் கழற்றத் தடை.", "dismantling of safety devices prohibited", PREVENTION, 250,
          "방호장치를 해체하지 마세요.", "Banghojangchireul haechehaji maseyo.", "பாதுகாப்புச் சாதனத்தைக் கழற்றாதீர்கள்.", "Do not take the safety device apart.", "hard"),
    vocab("동작 중인 기계에 접촉 금지", "dongjak jungin gigyee jeopchok geumji", "இயங்கிக்கொண்டிருக்கும் இயந்திரத்தைத் தொடத் தடை.", "no touching running machinery", PREVENTION, 250,
          "동작 중인 기계를 만지지 마세요.", "Dongjak jungin gigyereul manjiji maseyo.", "இயங்கிக்கொண்டிருக்கும் இயந்திரத்தைத் தொடாதீர்கள்.", "Do not touch a machine that is running.", "hard", "approaching running machinery prohibited"),
    vocab("떨어질 수 있는 곳", "tteoreojil su inneun got", "உயரத்திலிருந்து விழக்கூடிய இடங்கள்.", "places one could fall", PREVENTION, 250,
          "떨어질 수 있는 곳에서는 조심하세요.", "Tteoreojil su inneun goseseoneun josimhaseyo.", "விழக்கூடிய இடங்களில் கவனமாக இருங்கள்.", "Be careful in places where you could fall.", "medium"),
    vocab("작업 발판, 안전 난간 설치", "jageop balpan, anjeon nangan seolchi", "வேலை மேடையும் பாதுகாப்புத் தடுப்புக் கம்பியும் பொருத்துதல்.", "installation of work platforms, safety rails", PREVENTION, 250,
          "높은 곳에 작업 발판과 안전 난간을 설치했어요.", "Nopeun gose jageop balpangwa anjeon nanganeul seolchihaesseoyo.", "உயரமான இடத்தில் வேலை மேடையையும் பாதுகாப்புத் தடுப்புக் கம்பியையும் பொருத்தினோம்.", "We installed a work platform and safety rails in a high place.", "hard"),
    vocab("개구부 방호덮개 설치", "gaegubu banghodeopgae seolchi", "தரை போன்றவற்றில் உள்ள திறப்புகளுக்குப் பாதுகாப்பு மூடி பொருத்துதல்.", "installation of protective covers on openings", PREVENTION, 250,
          "개구부에 방호덮개를 설치하세요.", "Gaegubue banghodeopgaereul seolchihaseyo.", "திறப்பின் மேல் பாதுகாப்பு மூடியைப் பொருத்துங்கள்.", "Install a protective cover on the opening.", "hard"),
    vocab("안전대 착용", "anjeondae chagyong", "பாதுகாப்புப் பட்டை அணிதல்.", "wearing a safety harness", PREVENTION, 250,
          "지붕에서 일할 때는 안전대를 착용해요.", "Jibungeseo ilhal ttaeneun anjeondaereul chagyonghaeyo.", "கூரையில் வேலை செய்யும்போது பாதுகாப்புப் பட்டை அணிகிறோம்.", "We wear a safety harness when we work on a roof.", "medium", "safety harness use"),
    vocab("개인 보호구 착용", "gaein bohogu chagyong", "தனிநபர் பாதுகாப்பு உபகரணங்கள் அணிதல்.", "wearing personal protective equipment", PREVENTION, 250,
          "개인 보호구 착용을 잊지 마세요.", "Gaein bohogu chagyongeul itji maseyo.", "தனிநபர் பாதுகாப்பு உபகரணங்கள் அணிவதை மறக்காதீர்கள்.", "Do not forget to wear personal protective equipment.", "medium"),
    vocab("안전모", "anjeonmo", "பாதுகாப்புத் தலைக்கவசம்.", "safety helmet", PREVENTION, 250,
          "안전모: 추락, 물체 낙하 등 위험 작업", "Anjeonmo: churak, mulche nakha deung wiheom jageop", "பாதுகாப்புத் தலைக்கவசம்: உயரத்திலிருந்து விழுதல், பொருள் மேலே விழுதல் போன்ற ஆபத்து உள்ள வேலைக்கு", "safety helmet: for work with risk of fall or falling objects"),
    vocab("안전대", "anjeondae", "பாதுகாப்புப் பட்டை (உயரத்தில் வேலை செய்யும்போது உடலில் கட்டுவது).", "safety harness", PREVENTION, 250,
          "안전대: 추락할 위험이 있는 작업", "Anjeondae: churakhal wiheomi inneun jageop", "பாதுகாப்புப் பட்டை: உயரத்திலிருந்து விழும் ஆபத்து உள்ள வேலைக்கு", "safety harness: for work with fall hazards", "medium"),
    vocab("안전화", "anjeonhwa", "பாதுகாப்புக் காலணி.", "safety shoes", PREVENTION, 250,
          "안전화: 물체의 낙하, 물체에 끼임 등 위험 작업", "Anjeonhwa: mulcheui nakha, mulchee kkiim deung wiheom jageop", "பாதுகாப்புக் காலணி: பொருள் மேலே விழுதல், பொருளில் சிக்கிக்கொள்ளுதல் போன்ற ஆபத்து உள்ள வேலைக்கு", "safety shoes: for work with risk of falling objects or trapping hazards"),
    vocab("사고를 막다", "sagoreul makda", "விபத்தைத் தடுத்தல்.", "to prevent accidents", SAFETY_RELATED, 250,
          "조심하면 사고를 막을 수 있어요.", "Josimhamyeon sagoreul mageul su isseoyo.", "கவனமாக இருந்தால் விபத்தைத் தடுக்க முடியும்.", "If you are careful, you can prevent accidents."),
    vocab("사고를 줄이다", "sagoreul jurida", "விபத்துகளைக் குறைத்தல்.", "to reduce accidents", SAFETY_RELATED, 250,
          "안전 교육으로 사고를 줄였어요.", "Anjeon gyoyugeuro sagoreul juryeosseoyo.", "பாதுகாப்புப் பயிற்சியால் விபத்துகளைக் குறைத்தோம்.", "We reduced accidents through safety training."),
    vocab("조작하다", "jojakhada", "இயந்திரத்தை இயக்குதல்; கையாளுதல்.", "to operate", SAFETY_RELATED, 250,
          "이 기계는 제가 조작할게요.", "I gigyeneun jega jojakhalgeyo.", "இந்த இயந்திரத்தை நான் இயக்குகிறேன்.", "I will operate this machine.", "medium"),
    vocab("반드시", "bandeusi", "கட்டாயமாக; கண்டிப்பாக.", "absolutely", SAFETY_RELATED, 250,
          "작업장에서는 반드시 안전화를 신으세요.", "Jageopjangeseoneun bandeusi anjeonhwareul sineuseyo.", "பணியிடத்தில் கண்டிப்பாகப் பாதுகாப்புக் காலணி அணியுங்கள்.", "Be sure to wear safety shoes in the workplace."),
]

category_descriptions = {
    HAZARDS: "The four hazards printed as colored labels on page 247: chemicals, asbestos, noise, and confined spaces.",
    RULES: "Seven rules from the page 247 drawings for staying safe around those hazards.",
    PREVENTION: "Seventeen terms from the four boxes on page 250 about preventing industrial accidents, including protective gear.",
    SAFETY_RELATED: "Six useful words printed in the blue strips on pages 247 and 250.",
}
categories = list(category_descriptions)
category_tags = {
    HAZARDS: "health-hazards",
    RULES: "safety-and-health-rules",
    PREVENTION: "accident-prevention",
    SAFETY_RELATED: "safety-related-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch54-v{item_index:03d}",
        "chapter": 54,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-54/vocabulary/items/ch54-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "textbook" if korean in PRINTED_EXAMPLES else "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-54", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "instruct-dorok-hada",
        "koreanPattern": "-도록 하다",
        "tamilTitle": "ஒருவரை ஒன்றைச் செய்யச் சொல்லுதல்: ‘…செய்யுங்கள்; …செய்துவிடுங்கள்’",
        "beginnerSummaryTamil": "மற்றவரை ஒரு செயலைச் செய்யச் சொல்ல வினைச்சொல்லுடன் -도록 하다 சேர்க்கப்படுகிறது. பணியிடத்தில் மேலாளர் அறிவுறுத்தல் கொடுக்கும்போது -도록 하세요 என்ற வடிவம் அடிக்கடி வரும்.",
        "rules": [
            {
                "titleTamil": "எல்லா வினைகளுக்கும் ஒரே வடிவம்",
                "formula": "받침 ○, × → -도록 하다 · 지키다 → 지키도록 하다, 신청하다 → 신청하도록 하다",
                "explanationTamil": "வேர் மெய்யெழுத்தில் முடிந்தாலும் உயிரெழுத்தில் முடிந்தாலும் -도록 하다 மாறாது.",
            },
            {
                "titleTamil": "செய்ய வேண்டாம் என்று சொல்ல",
                "formula": "-지 않도록 하다 · 늦다 → 늦지 않도록 하다",
                "explanationTamil": "‘தாமதமாக வராமல் பார்த்துக்கொள்ளுங்கள்’ போன்ற எதிர்மறை அறிவுறுத்தலுக்கு வேருடன் -지 않도록 하다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "பேசுபவரே செய்வதாகச் சொல்ல",
                "formula": "-도록 하겠습니다 · 가 보다 → 가 보도록 하겠습니다",
                "explanationTamil": "யாரைச் செய்யச் சொல்கிறோம் என்று குறிப்பிடாவிட்டால் ‘செய்ய வைத்தல்’ என்ற பொருள் இருக்காது. -도록 하겠습니다 ‘நான் செய்கிறேன்’ என்று பணிவாக உறுதி கொடுக்கும் வடிவம்.",
            },
        ],
        "examples": [
            {
                "korean": "작업을 할 때는 개인 보호구를 착용하도록 하세요.",
                "romanization": "Jageobeul hal ttaeneun gaein bohogureul chagyonghadorok haseyo.",
                "tamilMeaning": "வேலை செய்யும்போது தனிநபர் பாதுகாப்பு உபகரணங்களை அணியுங்கள்.",
                "source": "textbook",
                "sourcePage": 248,
            },
            {
                "korean": "10일까지 휴가를 신청하도록 하세요.",
                "romanization": "Sibilkkaji hyugareul sincheonghadorok haseyo.",
                "tamilMeaning": "10-ஆம் தேதிக்குள் விடுமுறைக்கு விண்ணப்பியுங்கள்.",
                "source": "textbook",
                "sourcePage": 248,
            },
            {
                "korean": "출근 시간에 늦지 않도록 하세요.",
                "romanization": "Chulgeun sigane neutji antorok haseyo.",
                "tamilMeaning": "வேலைக்கு வரும் நேரத்தில் தாமதமாகாமல் பார்த்துக்கொள்ளுங்கள்.",
                "source": "textbook",
                "sourcePage": 248,
            },
        ],
        "tipTamil": "44-ஆம் பாடத்தின் -도록 இரண்டு செயல்களை இணைத்து ‘…செய்யும்படி’ என்று நோக்கத்தைச் சொல்கிறது. இங்கே -도록 하다 வாக்கியத்தை முடித்து, மற்றவரை ஒன்றைச் செய்யச் சொல்கிறது.",
        "sourcePages": [248],
    },
    {
        "id": "purpose-gi-wihae",
        "koreanPattern": "-기 위해",
        "tamilTitle": "நோக்கத்தைச் சொல்லுதல்: ‘…செய்வதற்காக’",
        "beginnerSummaryTamil": "ஒரு செயலை எதற்காகச் செய்கிறோம் என்று சொல்ல வினைச்சொல்லுடன் -기 위해 சேர்க்கப்படுகிறது. முன்னால் வருவது நோக்கம்; பின்னால் வருவது அதற்காகச் செய்யும் செயல்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல்லுடன்",
                "formula": "받침 ○, × → -기 위해 · 벌다 → 벌기 위해, 만들다 → 만들기 위해",
                "explanationTamil": "வேர் எப்படி முடிந்தாலும் -기 위해 மாறாது.",
            },
            {
                "titleTamil": "பெயர்ச்சொல்லுடன்",
                "formula": "받침 ○ → 을 위해 · 건강을 위해 / 받침 × → 를 위해 · 친구를 위해",
                "explanationTamil": "பெயர்ச்சொல் மெய்யெழுத்தில் முடிந்தால் 을 위해, உயிரெழுத்தில் முடிந்தால் 를 위해. ‘…க்காக’ என்று பொருள்.",
            },
            {
                "titleTamil": "இந்தப் பாடத்தில் வரும் மற்ற வடிவங்கள்",
                "formula": "-기 위해서 · -기 위한 + 명사 · 예방하다 → 예방하기 위한 것",
                "explanationTamil": "-기 위해서 என்பதற்கும் அதே பொருள்தான். பின்னால் பெயர்ச்சொல் வந்தால் -기 위한 என்று மாறும்.",
            },
        ],
        "examples": [
            {
                "korean": "돈을 벌기 위해 한국에 가려고 해요.",
                "romanization": "Doneul beolgi wihae Hanguge garyeogo haeyo.",
                "tamilMeaning": "பணம் சம்பாதிப்பதற்காகக் கொரியாவுக்குப் போக நினைக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 251,
            },
            {
                "korean": "음식을 만들기 위해 장을 봤어요.",
                "romanization": "Eumsigeul mandeulgi wihae jangeul bwasseoyo.",
                "tamilMeaning": "உணவு செய்வதற்காகக் கடைக்குப் போய்ப் பொருட்கள் வாங்கினேன்.",
                "source": "textbook",
                "sourcePage": 251,
            },
            {
                "korean": "아버지는 가족을 위해 일하십니다.",
                "romanization": "Abeojineun gajogeul wihae ilhasimnida.",
                "tamilMeaning": "அப்பா குடும்பத்திற்காக வேலை செய்கிறார்.",
                "source": "textbook",
                "sourcePage": 251,
            },
        ],
        "tipTamil": "25-ஆம் பாடத்தின் -(으)러 போகும், வரும் வினைகளுடன் மட்டுமே வரும். -기 위해 எல்லா வினைகளுடனும் வரலாம்; அறிவிப்பு, பாதுகாப்புப் பயிற்சி போன்ற முறையான பேச்சில் அதிகம் பயன்படுகிறது.",
        "sourcePages": [251],
    },
]

source_limitations = [
    "Tracks 293, 294, 295, 296, and 297 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Conversation-completion, sentence-completion, and matching exercises, the conversation questions, the speaking prompts, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Several entries on pages 247 and 250 are printed as text without a picture of their own, so their flashcards show the printed words instead of a photo.",
    "Phrases printed under more than one hazard on page 247, such as 환기 장치를 켜다, are added to the flashcards once.",
    "The page 250 English for 동작 중인 기계에 접촉 금지 says ‘approaching running machinery prohibited’, but 접촉 means touching. The printed English is kept, and the clearer meaning is added as learner support. ‘Safety and health prevention education’, ‘adherence to work regulations such as the installation of safety sign’, and ‘safety harness use’ are treated the same way.",
    "The names 반장님 and 김진수 are printed without an English form, so ‘Foreman’ and ‘Kim Jinsu’ are learner support.",
    "The fourteen evacuation signs on page 253 belong to the Culture & Information page. They appear in the source book and are not added to the flashcards.",
    "Tamil translations, romanization, grammar explanations, and most flashcard example sentences are supplementary learner support, not printed textbook content. The Korean and English lines on the 안전모, 안전대, and 안전화 cards are printed on page 250.",
]

chapter_content = {
    "chapter": 54,
    "slug": "chapter-54",
    "title": "산업 안전 및 보건 수칙",
    "englishTitle": "Industrial Safety and Health Regulations",
    "description": "Learn the rules for working safely around chemicals, asbestos, noise, and confined spaces, the terms for preventing industrial accidents, how to tell someone what to do with -도록 하다, how to give a purpose with -기 위해, and what fourteen evacuation route signs mean.",
    "heroImage": "/images/chapter-54/hero-industrial-safety-and-health-regulations.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "폐 질환 등을 예방하기 위한 것이니까 꼭 착용하세요.",
        "romanization": "Pye jilhwan deungeul yebanghagi wihan geosinikka kkok chagyonghaseyo.",
        "tamilMeaning": "இது நுரையீரல் நோய் போன்றவற்றைத் தடுப்பதற்கானது என்பதால் கண்டிப்பாக அணியுங்கள்.",
        "englishMeaning": "It is to prevent lung disease and similar illnesses, so be sure to wear it.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 246–255",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 246–255. The source-book sidecar preserves the opener and objectives, the four page 247 hazard drawings with their rules and the unanswered picture conversations, the four page 250 accident prevention boxes with their unanswered sentence exercise, both related-word strips, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the fourteen evacuation route signs on the page 253 culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(246, 256)),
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
PICTURE_CONVERSATIONS = text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")
CHOOSE_AND_COMPLETE = text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_SENTENCES = text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the picture and complete the sentences as shown in the example.", learnerTamil="படத்தைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
CONNECT_AND_COMPLETE = text("관계있는 것끼리 연결하고 [보기]와 같이 대화를 완성하세요.", "Connect the related items and complete the conversations as shown in the example.", learnerTamil="தொடர்புடையவற்றை இணைத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")
STANDARD_NOTE = text("※ 산업표준심의회의 KS S ISO 7010:2019를 따라 제시하였습니다.", learnerEnglish="The signs are shown according to KS S ISO 7010:2019 of the Korean Industrial Standards Council.", learnerTamil="இந்த அடையாளங்கள் கொரியத் தொழில்துறைத் தர மன்றத்தின் KS S ISO 7010:2019 தரத்தின்படி காட்டப்பட்டுள்ளன.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch54-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 246,
    text("산업 안전 및 보건 수칙", "Industrial Safety and Health Regulations", learnerTamil="தொழில் பாதுகாப்பு மற்றும் சுகாதார விதிகள்"),
    [
        block("chapter-opening", "chapter-intro", text("산업 안전 및 보건 수칙", "Industrial Safety and Health Regulations", learnerTamil="தொழில் பாதுகாப்பு மற்றும் சுகாதார விதிகள்"), 1, 246,
            illustration=illustration("hero-industrial-safety-and-health-regulations.webp", "Printed page 246 Chapter 54 opener showing two workers in yellow hard hats and masks looking at a tablet and a clipboard, plus two speech bubbles about wearing protective gear."),
            paragraphs=[
                text("문법: -도록 하다 · -기 위해", learnerEnglish="Grammar: -도록 하다 · -기 위해", learnerTamil="இலக்கணம்: -도록 하다 · -기 위해"),
                text("안전 및 보건 수칙", "Safety and Health Preservation Regulations", learnerTamil="பாதுகாப்பு மற்றும் சுகாதார விதிகள்"),
                text("산업 재해 예방을 위한 준수 사항", "Terms of Compliance for Industrial Accident Prevention", learnerTamil="தொழிலிட விபத்துகளைத் தடுக்கக் கடைப்பிடிக்க வேண்டியவை"),
                text("문화와 정보: 대피로 표지", "Culture & Information: Evacuation Route Signs", learnerTamil="கலாச்சாரமும் தகவலும்: அவசரகால வெளியேறும் வழி அடையாளங்கள்"),
            ],
            examples=[
                text("보호구를 착용하니까 좀 답답해요.", learnerEnglish="It feels a bit stuffy when I wear the protective gear.", learnerTamil="பாதுகாப்பு உபகரணங்களை அணிந்தால் கொஞ்சம் மூச்சுத்திணறலாக இருக்கிறது."),
                text("폐 질환 등을 예방하기 위한 것이니까 꼭 착용하세요.", learnerEnglish="It is to prevent lung disease and similar illnesses, so be sure to wear it.", learnerTamil="இது நுரையீரல் நோய் போன்றவற்றைத் தடுப்பதற்கானது என்பதால் கண்டிப்பாக அணியுங்கள்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 246,
            paragraphs=[
                text("안전 및 보건 수칙에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about safety and health preservation regulations.", learnerTamil="பாதுகாப்பு மற்றும் சுகாதார விதிகள் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
                text("산업 재해 예방을 위한 준수 사항을 말할 수 있다.", "Can talk about terms of compliance for preventing industrial accidents.", learnerTamil="தொழிலிட விபத்துகளைத் தடுக்கக் கடைப்பிடிக்க வேண்டியவற்றைச் சொல்ல முடியும்."),
            ]),
    ]))

pages.append(page(2, 247,
    text("어휘 1 · 안전 및 보건 수칙", "VOCABULARY 1 · Safety and Health Preservation Regulations", learnerTamil="சொற்கள் 1 · பாதுகாப்பு மற்றும் சுகாதார விதிகள்"),
    [
        block("safety-and-health-rules-vocabulary", "vocabulary", text("안전 및 보건 수칙", "Safety and Health Preservation Regulations", learnerTamil="பாதுகாப்பு மற்றும் சுகாதார விதிகள்"), 2, 247,
            source_note="The four hazard labels are listed first, then the seven rules. Rules printed under more than one hazard are listed once.",
            illustration=illustration("vocabulary/safety-and-health-rules.webp", "Printed page 247 four colored panels for chemical substances, asbestos, noise, and confined spaces, each with drawings of workers and captions of the safety rules, above a strip of two related phrases."),
            paragraphs=[
                text("화학물질: 흡연이나 음식물 섭취를 하지 않다 · 환기 장치를 켜다 · 작업 후에 샤워하다", "chemical substances: to not smoke or eat · to turn on the ventilation system · to shower after work", learnerTamil="இரசாயனப் பொருட்கள்: புகைபிடிக்காமலும் உணவு உட்கொள்ளாமலும் இருத்தல் · காற்றோட்டச் சாதனத்தை இயக்குதல் · வேலைக்குப் பிறகு குளித்தல்"),
                text("석면: 개인 보호구를 착용하다 · 출입 금지 장소에 들어가지 않다 · 흡연이나 음식물 섭취를 하지 않다", "asbestos: to wear personal protective equipment · to not enter restricted areas · to not smoke or eat", learnerTamil="கல்நார்: தனிநபர் பாதுகாப்பு உபகரணங்களை அணிதல் · நுழையத் தடை செய்யப்பட்ட இடத்திற்குள் போகாமல் இருத்தல் · புகைபிடிக்காமலும் உணவு உட்கொள்ளாமலும் இருத்தல்"),
                text("소음: 귀마개를 착용하다", "noise: to wear earplugs", learnerTamil="இரைச்சல்: காதடைப்பான் அணிதல்"),
                text("밀폐공간: 출입 금지 장소에 들어가지 않다 · 환기 장치를 켜다 · 산소 부족 시 작업을 중단하고 대피하다", "confined spaces: to not enter restricted areas · to turn on the ventilation system · to stop work and evacuate in the case of insufficient oxygen", learnerTamil="காற்றோட்டம் இல்லாத மூடிய இடம்: நுழையத் தடை செய்யப்பட்ட இடத்திற்குள் போகாமல் இருத்தல் · காற்றோட்டச் சாதனத்தை இயக்குதல் · ஆக்ஸிஜன் குறைவாக இருந்தால் வேலையை நிறுத்திவிட்டுப் பாதுகாப்பான இடத்திற்கு வெளியேறுதல்"),
            ],
            vocabularyIds=vocabulary_ids(1, 11)),
        block("safety-rules-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 247,
            source_note="The blue strip below the drawings contains two related phrases.",
            vocabularyIds=vocabulary_ids(12, 13)),
        block("safety-rule-conversation-practice", "activity", PICTURE_CONVERSATIONS, 2, 247,
            illustration=illustration("practice/safety-rule-conversations.webp", "Printed page 247 one completed example and four drawings of workers, each beside a short conversation with one unanswered blank."),
            examples=[text("가: 작업을 시작할까요?\n나: 작업을 하기 전에 먼저 환기 장치를 켜세요.", learnerEnglish="A: Shall we start working?\nB: Before you work, turn on the ventilation system first.", learnerTamil="அ: வேலையைத் தொடங்கலாமா?\nஆ: வேலை செய்வதற்கு முன் முதலில் காற்றோட்டச் சாதனத்தை இயக்குங்கள்.")],
            activities=[activity("safety-rule-conversation-completion", "open-response", PICTURE_CONVERSATIONS,
                questions=[
                    question("safety-rule-conversation-1", text(f"(1) 가: 작업장이 너무 시끄러워요.\n나: 그럼 {BLANK}.", learnerEnglish=f"(1) A: The workplace is too noisy.\nB: Then {BLANK}.", learnerTamil=f"(1) அ: பணியிடம் மிகவும் சத்தமாக இருக்கிறது.\nஆ: அப்படியானால் {BLANK}.")),
                    question("safety-rule-conversation-2", text(f"(2) 가: 석면 제거 작업을 할 거예요.\n나: 그럼 {BLANK}.", learnerEnglish=f"(2) A: I am going to do asbestos removal work.\nB: Then {BLANK}.", learnerTamil=f"(2) அ: கல்நாரை அகற்றும் வேலையைச் செய்யப் போகிறேன்.\nஆ: அப்படியானால் {BLANK}.")),
                    question("safety-rule-conversation-3", text(f"(3) 가: 작업이 끝났어요.\n나: 그럼 {BLANK}.", learnerEnglish=f"(3) A: The work is finished.\nB: Then {BLANK}.", learnerTamil=f"(3) அ: வேலை முடிந்துவிட்டது.\nஆ: அப்படியானால் {BLANK}.")),
                    question("safety-rule-conversation-4", text(f"(4) 가: 산소가 부족한 것 같아요.\n나: 그럼 {BLANK}.", learnerEnglish=f"(4) A: I think there isn't enough oxygen.\nB: Then {BLANK}.", learnerTamil=f"(4) அ: ஆக்ஸிஜன் குறைவாக இருப்பது போலத் தெரிகிறது.\nஆ: அப்படியானால் {BLANK}.")),
                ],
                note="Only the printed example is complete; the other four blanks remain unanswered.")]),
    ]))

pages.append(page(3, 248,
    text("문법 1 · -도록 하다", "GRAMMAR 1 · -도록 하다", learnerTamil="இலக்கணம் 1 · -도록 하다"),
    [
        block("dorok-hada-grammar", "grammar", text(korean="-도록 하다", learnerEnglish="Grammar: -도록 하다", learnerTamil="ஒருவரை ஒன்றைச் செய்யச் சொல்லும் -도록 하다"), 3, 248,
            illustration=illustration("grammar/dorok-hada-pattern.webp", "Printed page 248 explanation of -도록 하다 in Korean and English, with three examples, a note on -지 않도록 하다 with two examples, and a tip box."),
            paragraphs=[
                text("‘-도록 하다’는 동사에 붙어 다른 사람에게 어떤 일을 하게 함을 나타낸다.", "‘-도록 하다’ is attached to verbs to indicate making another person do something.", learnerTamil="‘-도록 하다’ வினைச்சொல்லுடன் சேர்ந்து, மற்றவரை ஒரு செயலைச் செய்ய வைப்பதைக் காட்டுகிறது."),
                text("※ 부정적인 내용을 서술할 때에는 ‘-지 않도록 하다’를 사용한다.", "To state negative contents, it takes the form ‘-지 않도록 하다’.", learnerTamil="※ எதிர்மறையாகச் சொல்லும்போது ‘-지 않도록 하다’ பயன்படுத்தப்படுகிறது."),
                text("Tip: 시킴을 당하는 사람이 드러나지 않으면 사동의 의미가 없어진다.", "If the person being directed isn't specified, the causative meaning disappears.", learnerTamil="குறிப்பு: யாரைச் செய்யச் சொல்கிறோம் என்று குறிப்பிடாவிட்டால், ‘செய்ய வைத்தல்’ என்ற பொருள் இருக்காது."),
            ],
            examples=[
                text("작업을 할 때는 개인 보호구를 착용하도록 하세요.", learnerEnglish="Make sure to wear personal protective equipment when you work.", learnerTamil="வேலை செய்யும்போது தனிநபர் பாதுகாப்பு உபகரணங்களை அணியுங்கள்."),
                text("10일까지 휴가를 신청하도록 하세요.", learnerEnglish="Make sure to apply for leave by the 10th.", learnerTamil="10-ஆம் தேதிக்குள் விடுமுறைக்கு விண்ணப்பியுங்கள்."),
                text("안전 규칙을 지키도록 하세요.", learnerEnglish="Make sure to follow the safety rules.", learnerTamil="பாதுகாப்பு விதிகளைப் பின்பற்றுங்கள்."),
                text("이곳에는 들어가지 않도록 하세요.", learnerEnglish="Make sure not to go in here.", learnerTamil="இந்த இடத்திற்குள் போகாமல் பார்த்துக்கொள்ளுங்கள்."),
                text("출근 시간에 늦지 않도록 하세요.", learnerEnglish="Make sure not to be late for work.", learnerTamil="வேலைக்கு வரும் நேரத்தில் தாமதமாகாமல் பார்த்துக்கொள்ளுங்கள்."),
                text("제가 현장에 가 보도록 하겠습니다.", learnerEnglish="Tip example: I will go and check the site.", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: நான் பணித்தளத்திற்குப் போய்ப் பார்க்கிறேன்."),
            ]),
        block("dorok-hada-phrase-practice", "activity", CHOOSE_AND_COMPLETE, 3, 248,
            illustration=illustration("practice/dorok-hada-phrases.webp", "Printed page 248 five-item phrase bank, one completed example, and four sentences, each with one unanswered blank."),
            paragraphs=[text("귀마개를 착용하다 · 창문을 열다 · 서둘러 샤워를 하다 · 바로 정리하다 · 냉장고에 보관하다", learnerEnglish="Phrase bank: wear earplugs · open the window · hurry and take a shower · tidy up right away · keep in the fridge", learnerTamil="சொற்றொடர்கள்: காதடைப்பான் அணிதல் · ஜன்னலைத் திறத்தல் · விரைவாகக் குளித்தல் · உடனே ஒழுங்குபடுத்துதல் · குளிர்சாதனப் பெட்டியில் வைத்தல்")],
            examples=[text("소음이 심하면 귀마개를 착용하도록 하세요.", learnerEnglish="If the noise is severe, make sure to wear earplugs.", learnerTamil="இரைச்சல் அதிகமாக இருந்தால் காதடைப்பான் அணியுங்கள்.")],
            activities=[activity("dorok-hada-phrase-completion", "open-response", CHOOSE_AND_COMPLETE,
                questions=[
                    question("dorok-hada-phrase-1", text(f"(1) 남은 음식은 {BLANK}.", learnerEnglish=f"(1) The leftover food: {BLANK}.", learnerTamil=f"(1) மீதி உணவை {BLANK}.")),
                    question("dorok-hada-phrase-2", text(f"(2) 청소할 때에는 {BLANK}.", learnerEnglish=f"(2) When you clean, {BLANK}.", learnerTamil=f"(2) சுத்தம் செய்யும்போது {BLANK}.")),
                    question("dorok-hada-phrase-3", text(f"(3) 작업 도구는 사용하고 나서 {BLANK}.", learnerEnglish=f"(3) After using the work tools, {BLANK}.", learnerTamil=f"(3) வேலைக் கருவிகளைப் பயன்படுத்திய பிறகு {BLANK}.")),
                    question("dorok-hada-phrase-4", text(f"(4) 화학물질 작업을 한 후에는 {BLANK}.", learnerEnglish=f"(4) After working with chemicals, {BLANK}.", learnerTamil=f"(4) இரசாயனப் பொருட்களுடன் வேலை செய்த பிறகு {BLANK}.")),
                ],
                note="Only the printed example is complete; the other four blanks remain unanswered.")]),
        block("suffocation-sign-practice", "activity", PICTURE_SENTENCES, 3, 248,
            source_note="The red danger sign beside the exercise is transcribed first; its small print has no printed English.",
            illustration=illustration("practice/suffocation-sign-sentences.webp", "Printed page 248 red danger sign for a space with a suffocation risk, one completed example, and three sentences, each with one unanswered blank."),
            paragraphs=[text("질식 위험 공간\n“관계자 외 출입 금지”\n위험\n출입 전 산소 및 유해가스 농도 측정\n작업전·작업중 지속적인 환기\n구조작업 시 공기호흡기 또는 송기마스크 착용", learnerEnglish="Suffocation hazard area\n“No entry except for authorized personnel”\nDanger\nMeasure oxygen and harmful gas levels before entering\nContinuous ventilation before and during work\nWear an air respirator or a supplied-air mask during rescue work", learnerTamil="மூச்சுத்திணறல் ஆபத்து உள்ள இடம்\n“தொடர்புடையவர்களைத் தவிர மற்றவர்கள் நுழையத் தடை”\nஆபத்து\nஉள்ளே செல்வதற்கு முன் ஆக்ஸிஜன் மற்றும் தீங்கான வாயுக்களின் செறிவை அளவிடுதல்\nவேலைக்கு முன்பும் வேலையின்போதும் தொடர்ச்சியான காற்றோட்டம்\nமீட்பு வேலையின்போது சுவாசக் கருவி அல்லது காற்று வழங்கும் முகக்கவசம் அணிதல்")],
            examples=[text("질식 위험 공간에서 작업할 때에는 관계자 외에는 출입을 금하도록 하세요.", learnerEnglish="When work is done in a suffocation hazard area, make sure that no one except authorized personnel enters.", learnerTamil="மூச்சுத்திணறல் ஆபத்து உள்ள இடத்தில் வேலை நடக்கும்போது, தொடர்புடையவர்களைத் தவிர மற்றவர்கள் நுழைவதைத் தடை செய்யுங்கள்.")],
            activities=[activity("suffocation-sign-completion", "open-response", PICTURE_SENTENCES,
                questions=[
                    question("suffocation-sign-1", text(f"(1) 출입 전에 산소 농도를 {BLANK}.", learnerEnglish=f"(1) The oxygen level, before entering: {BLANK}.", learnerTamil=f"(1) உள்ளே செல்வதற்கு முன் ஆக்ஸிஜன் செறிவை {BLANK}.")),
                    question("suffocation-sign-2", text(f"(2) 작업을 할 때 지속적으로 {BLANK}.", learnerEnglish=f"(2) Continuously, while you work, {BLANK}.", learnerTamil=f"(2) வேலை செய்யும்போது தொடர்ச்சியாக {BLANK}.")),
                    question("suffocation-sign-3", text(f"(3) 구조 작업을 할 때 공기호흡기를 {BLANK}.", learnerEnglish=f"(3) The air respirator, during rescue work: {BLANK}.", learnerTamil=f"(3) மீட்பு வேலை செய்யும்போது சுவாசக் கருவியை {BLANK}.")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
    ]))

pages.append(page(4, 249,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Getting ready to mix chemicals", learnerTamil="உரையாடல் 1 · இரசாயனப் பொருட்களைக் கலக்கத் தயாராகுதல்"),
    [
        block("mixing-chemicals-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 249,
            source_note="Printed audio track 293; no playable recording was supplied or found.",
            illustration=illustration("conversation/mixing-chemicals-dialogue.webp", "Printed page 249 conversation between 반장님 and 마두 about working with chemicals, with a photo of two workers in yellow protective suits pouring liquid from a red container."),
            audio=unavailable_audio(293),
            dialogue=[
                turn("반장님", "Foreman", "마두 씨, 오늘은 화학물질을 혼합하는 작업을 할 거예요. 개인 보호구는 다 착용했지요?", "Madhu, today you’ll be mixing chemicals. Have you put on all your protective gear?", "மாது, இன்று இரசாயனப் பொருட்களைக் கலக்கும் வேலையைச் செய்யப் போகிறோம். தனிநபர் பாதுகாப்பு உபகரணங்கள் எல்லாவற்றையும் அணிந்துவிட்டீர்கள்தானே?"),
                turn("마두", "Madhu", "네, 모두 착용했습니다.", "Yes, I’ve put it all on.", "ஆம், எல்லாவற்றையும் அணிந்துவிட்டேன்."),
                turn("반장님", "Foreman", "잘했어요. 작업을 시작하기 전에 먼저 환기 장치를 켜도록 하세요.", "Good. Before you start, turn on the ventilator first.", "நல்லது. வேலையைத் தொடங்குவதற்கு முன் முதலில் காற்றோட்டச் சாதனத்தை இயக்குங்கள்."),
                turn("마두", "Madhu", "네, 알겠습니다.", "Yes, got it.", "சரி, புரிந்தது."),
                turn("반장님", "Foreman", "여기는 화학물질이 많으니까 절대 담배를 피우면 안 돼요. 음식도 먹으면 안 되고요.", "There are a lot of chemicals here, so never smoke. Also don’t eat anything.", "இங்கே இரசாயனப் பொருட்கள் நிறைய இருப்பதால் ஒருபோதும் சிகரெட் புகைக்கக் கூடாது. உணவும் சாப்பிடக் கூடாது."),
                turn("마두", "Madhu", "네, 주의하도록 하겠습니다.", "Yes, I’ll be careful.", "சரி, கவனமாக இருக்கிறேன்."),
            ]),
        block("mixing-chemicals-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 249,
            illustration=illustration("practice/mixing-chemicals-answer-me.webp", "Printed page 249 two unanswered comprehension questions about Madhu's work today and the first thing to do in the workplace."),
            activities=[activity("mixing-chemicals-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("mixing-chemicals-question-1", text("마두 씨는 오늘 무슨 작업을 해요?", "What kind of work is Madhu doing today?", learnerTamil="மாது இன்று என்ன வேலை செய்கிறார்?")),
                    question("mixing-chemicals-question-2", text("작업장에서 가장 먼저 해야 할 일은 뭐예요?", "What is the first thing they must do in the workplace?", learnerTamil="பணியிடத்தில் முதலில் செய்ய வேண்டிய வேலை என்ன?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("before-work-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 249,
            illustration=illustration("practice/before-work-speaking.webp", "Printed page 249 completed sample dialogue and two speaking cue sets, beside a photo of a worker tying a black safety shoe next to a white hard hat."),
            examples=[text("가: 작업을 하기 전에 먼저 개인 보호구를 착용하도록 하세요.\n나: 네, 알겠습니다.\n가: 그리고 출입 금지 장소에 들어가지 않도록 하세요.\n나: 네, 주의하겠습니다.", learnerEnglish="A: Before you work, make sure to put on your personal protective equipment first.\nB: Yes, I understand.\nA: And make sure not to enter restricted areas.\nB: Yes, I will be careful.", learnerTamil="அ: வேலை செய்வதற்கு முன் முதலில் தனிநபர் பாதுகாப்பு உபகரணங்களை அணியுங்கள்.\nஆ: சரி, புரிந்தது.\nஅ: அதோடு, நுழையத் தடை செய்யப்பட்ட இடத்திற்குள் போகாமல் பார்த்துக்கொள்ளுங்கள்.\nஆ: சரி, கவனமாக இருக்கிறேன்.")],
            activities=[activity("before-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("개인 보호구를 착용하다, 출입 금지 장소에 들어가지 않다", learnerEnglish="wear personal protective equipment, not enter restricted areas", learnerTamil="தனிநபர் பாதுகாப்பு உபகரணங்களை அணிதல், நுழையத் தடை செய்யப்பட்ட இடத்திற்குள் போகாமல் இருத்தல்"),
                    text("산소 농도를 확인하다, 산소가 부족하면 밖으로 대피하다", learnerEnglish="check the oxygen level, evacuate outside if there is not enough oxygen", learnerTamil="ஆக்ஸிஜன் செறிவைச் சரிபார்த்தல், ஆக்ஸிஜன் குறைவாக இருந்தால் வெளியே பாதுகாப்பான இடத்திற்குப் போதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("n-insertion-after-nasal-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 249,
            source_note="Printed audio track 294; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/n-insertion-after-nasal.webp", "Printed page 249 pronunciation rule for adding ㄴ after a nasal final consonant, with five example words and their pronunciation in brackets."),
            audio=unavailable_audio(294),
            paragraphs=[text("합성어 및 파생어에서, 앞 낱말이나 접두사의 끝이 비음(ㄴ, ㅁ, ㅇ)이고 뒤 낱말이나 접미사의 첫음절이 ‘이, 야, 여, 요, 유’인 경우에는, ‘ㄴ’ 소리를 첨가하여 [니, 냐, 녀, 뇨, 뉴]로 발음한다.", "In compound and derived words, when the final consonant of the first word or prefix is a nasal sound (ㄴ, ㅁ, ㅇ) and the first syllable of the next word or suffix begins with ‘이, 야, 여, 요, 유’, ‘ㄴ’ is inserted and pronounced as [니, 냐, 녀, 뇨, 뉴].", learnerTamil="கூட்டுச் சொற்களிலும் முன்னொட்டு அல்லது பின்னொட்டுச் சேர்ந்த சொற்களிலும், முதல் பகுதி மூக்கொலியில் (ㄴ, ㅁ, ㅇ) முடிந்து அடுத்த பகுதி ‘이, 야, 여, 요, 유’ என்று தொடங்கினால், ‘ㄴ’ ஒலி சேர்ந்து [니, 냐, 녀, 뇨, 뉴] என்று உச்சரிக்கப்படுகிறது.")],
            examples=[
                text("(1) 맨-입[맨닙], 한-여름[한녀름], 눈-요기[눈뇨기]", learnerEnglish="empty mouth (without eating anything), midsummer, a treat for the eyes", learnerTamil="ஒன்றும் சாப்பிடாத வாய், கோடையின் உச்சம், கண்ணுக்கு விருந்து"),
                text("(2) 솜-이불[솜니불], 식용-유[시굥뉴]", learnerEnglish="cotton-filled quilt, cooking oil", learnerTamil="பஞ்சுப் போர்வை, சமையல் எண்ணெய்"),
            ]),
    ]))

pages.append(page(5, 250,
    text("어휘 2 · 산업 재해 예방을 위한 준수 사항", "VOCABULARY 2 · Terms of Compliance for Industrial Accident Prevention", learnerTamil="சொற்கள் 2 · தொழிலிட விபத்துகளைத் தடுக்கக் கடைப்பிடிக்க வேண்டியவை"),
    [
        block("accident-prevention-vocabulary", "vocabulary", text("산업 재해 예방을 위한 준수 사항", "Terms of Compliance for Industrial Accident Prevention", learnerTamil="தொழிலிட விபத்துகளைத் தடுக்கக் கடைப்பிடிக்க வேண்டியவை"), 5, 250,
            source_note="Each of the four boxes has a heading followed by its numbered items; the cards keep that order. 접촉 means touching, although the printed English says ‘approaching’.",
            illustration=illustration("vocabulary/accident-prevention.webp", "Printed page 250 four boxes about maintenance work, places where hands or feet could be trapped, places one could fall, and personal protective equipment, each with a numbered list and a drawing of workers, above a strip of four related words."),
            vocabularyIds=vocabulary_ids(14, 30)),
        block("accident-prevention-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 250,
            source_note="The blue strip below the boxes contains four related words.",
            vocabularyIds=vocabulary_ids(31, 34)),
        block("accident-prevention-sentence-practice", "activity", CHOOSE_AND_COMPLETE, 5, 250,
            illustration=illustration("practice/accident-prevention-sentences.webp", "Printed page 250 four-item word bank, one completed example, and three sentences, each with one unanswered blank."),
            paragraphs=[text("전원 차단 · 방호덮개 설치 · 안전대 착용 · 안전보건표지판 설치", learnerEnglish="Word bank: power cut-off · installing a protective cover · wearing a safety harness · putting up a safety and health sign", learnerTamil="சொற்கள்: மின்சாரத்தைத் துண்டித்தல் · பாதுகாப்பு மூடி பொருத்துதல் · பாதுகாப்புப் பட்டை அணிதல் · பாதுகாப்பு மற்றும் சுகாதார அடையாளப் பலகை வைத்தல்")],
            examples=[text("기계를 점검할 때에는 반드시 전원을 차단해야 합니다.", learnerEnglish="When you inspect a machine, you must cut off the power.", learnerTamil="இயந்திரத்தை ஆய்வு செய்யும்போது கண்டிப்பாக மின்சாரத்தைத் துண்டிக்க வேண்டும்.")],
            activities=[activity("accident-prevention-sentence-completion", "open-response", CHOOSE_AND_COMPLETE,
                questions=[
                    question("accident-prevention-sentence-1", text(f"(1) 높은 곳에서 작업할 때에는 반드시 {BLANK}.", learnerEnglish=f"(1) When you work in a high place, you must {BLANK}.", learnerTamil=f"(1) உயரமான இடத்தில் வேலை செய்யும்போது கண்டிப்பாக {BLANK}.")),
                    question("accident-prevention-sentence-2", text(f"(2) 끼임 위험이 있는 기계에는 반드시 {BLANK}.", learnerEnglish=f"(2) On a machine with a trapping hazard, you must {BLANK}.", learnerTamil=f"(2) சிக்கிக்கொள்ளும் ஆபத்து உள்ள இயந்திரத்தில் கண்டிப்பாக {BLANK}.")),
                    question("accident-prevention-sentence-3", text(f"(3) 정비 작업을 할 때에는 다른 사람이 기계를 조작하지 못하도록 {BLANK}.", learnerEnglish=f"(3) During maintenance work, so that other people cannot operate the machine, {BLANK}.", learnerTamil=f"(3) பராமரிப்பு வேலை செய்யும்போது, மற்றவர்கள் இயந்திரத்தை இயக்க முடியாதபடி {BLANK}.")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
    ]))

pages.append(page(6, 251,
    text("문법 2 · -기 위해", "GRAMMAR 2 · -기 위해", learnerTamil="இலக்கணம் 2 · -기 위해"),
    [
        block("gi-wihae-grammar", "grammar", text(korean="-기 위해", learnerEnglish="Grammar: -기 위해", learnerTamil="நோக்கத்தைச் சொல்லும் -기 위해"), 6, 251,
            illustration=illustration("grammar/gi-wihae-pattern.webp", "Printed page 251 explanation of -기 위해 in Korean and English, with three examples and a note on 을/를 위해 with two examples."),
            paragraphs=[
                text("‘-기 위해’는 동사에 붙어 앞의 내용이 뒤의 내용의 목적임을 나타낸다.", "‘-기 위해’ is attached to verbs to indicate that the preceding content is the purpose of the following content.", learnerTamil="‘-기 위해’ வினைச்சொல்லுடன் சேர்ந்து, முன்னால் வருவது பின்னால் வருவதன் நோக்கம் என்பதைக் காட்டுகிறது."),
                text("※ 명사와 함께 사용할 때는 ‘명사+을/를 위해’의 구성으로 사용한다.", "When used with nouns it takes the form ‘noun+을/를 위해’.", learnerTamil="※ பெயர்ச்சொல்லுடன் வரும்போது ‘பெயர்ச்சொல்+을/를 위해’ என்ற அமைப்பில் பயன்படுத்தப்படுகிறது."),
            ],
            examples=[
                text("돈을 벌기 위해 한국에 가려고 해요.", learnerEnglish="I plan to go to Korea to earn money.", learnerTamil="பணம் சம்பாதிப்பதற்காகக் கொரியாவுக்குப் போக நினைக்கிறேன்."),
                text("음식을 만들기 위해 장을 봤어요.", learnerEnglish="I went grocery shopping to make food.", learnerTamil="உணவு செய்வதற்காகக் கடைக்குப் போய்ப் பொருட்கள் வாங்கினேன்."),
                text("혼합 작업을 하기 위해 기계를 켰어요.", learnerEnglish="I turned on the machine to do the mixing work.", learnerTamil="கலக்கும் வேலையைச் செய்வதற்காக இயந்திரத்தை இயக்கினேன்."),
                text("부모님의 건강을 위해 인삼을 사 드렸어요.", learnerEnglish="Noun example: I bought ginseng for my parents' health.", learnerTamil="பெயர்ச்சொல் எடுத்துக்காட்டு: பெற்றோரின் ஆரோக்கியத்திற்காக ஜின்செங் வாங்கிக் கொடுத்தேன்."),
                text("아버지는 가족을 위해 일하십니다.", learnerEnglish="Noun example: My father works for his family.", learnerTamil="பெயர்ச்சொல் எடுத்துக்காட்டு: அப்பா குடும்பத்திற்காக வேலை செய்கிறார்."),
            ]),
        block("gi-wihae-phrase-practice", "activity", CHOOSE_AND_COMPLETE, 6, 251,
            illustration=illustration("practice/gi-wihae-phrases.webp", "Printed page 251 four-item phrase bank, one completed example, and three sentences, each starting with an unanswered blank."),
            paragraphs=[text("환기를 하다 · 병원에 가다 · 제품을 납품하다 · 고향으로 송금하다", learnerEnglish="Phrase bank: ventilate · go to the hospital · deliver the products · send money home", learnerTamil="சொற்றொடர்கள்: காற்றோட்டம் செய்தல் · மருத்துவமனைக்குப் போதல் · தயாரிப்புகளை வழங்குதல் · சொந்த ஊருக்குப் பணம் அனுப்புதல்")],
            examples=[text("환기를 하기 위해 창문을 열었습니다.", learnerEnglish="I opened the window to let in fresh air.", learnerTamil="காற்றோட்டத்திற்காக ஜன்னலைத் திறந்தேன்.")],
            activities=[activity("gi-wihae-phrase-completion", "open-response", CHOOSE_AND_COMPLETE,
                questions=[
                    question("gi-wihae-phrase-1", text(f"(1) {BLANK} 포장을 했습니다.", learnerEnglish=f"(1) {BLANK}, I did the packing.", learnerTamil=f"(1) {BLANK} பொதியிட்டேன்.")),
                    question("gi-wihae-phrase-2", text(f"(2) {BLANK} 은행에 갈 겁니다.", learnerEnglish=f"(2) {BLANK}, I am going to go to the bank.", learnerTamil=f"(2) {BLANK} வங்கிக்குப் போகப் போகிறேன்.")),
                    question("gi-wihae-phrase-3", text(f"(3) {BLANK} 일찍 퇴근했습니다.", learnerEnglish=f"(3) {BLANK}, I left work early.", learnerTamil=f"(3) {BLANK} சீக்கிரமாக வேலை முடித்துச் சென்றேன்.")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
        block("gi-wihae-matching-practice", "activity", CONNECT_AND_COMPLETE, 6, 251,
            source_note="One matching line is printed as the example. It joins 재해 발생을 줄이다 and 안전보건교육을 실시하다.",
            illustration=illustration("practice/gi-wihae-matching-conversations.webp", "Printed page 251 four purposes and four safety measures with one example line drawn between them, one completed conversation, and three conversations, each with one unanswered blank."),
            examples=[
                text("재해 발생을 줄이다 – 안전보건교육을 실시하다", learnerEnglish="Printed example line: reduce the occurrence of accidents – give safety and health training", learnerTamil="அச்சிடப்பட்ட எடுத்துக்காட்டுக் கோடு: விபத்துகள் ஏற்படுவதைக் குறைத்தல் – பாதுகாப்பு மற்றும் சுகாதாரப் பயிற்சி நடத்துதல்"),
                text("가: 작업 수칙을 준수하지 않으면 재해가 발생할 위험이 있습니다.\n나: 그러면 재해 발생을 줄이기 위해 안전보건교육을 실시하겠습니다.", learnerEnglish="A: If the work rules are not followed, there is a risk of accidents.\nB: Then I will give safety and health training to reduce accidents.", learnerTamil="அ: வேலை விதிமுறைகளைக் கடைப்பிடிக்காவிட்டால் விபத்து ஏற்படும் ஆபத்து இருக்கிறது.\nஆ: அப்படியானால் விபத்துகளைக் குறைப்பதற்காகப் பாதுகாப்பு மற்றும் சுகாதாரப் பயிற்சி நடத்துகிறேன்."),
            ],
            activities=[
                activity("gi-wihae-matching", "matching", CONNECT_AND_COMPLETE,
                    prompt_items=[
                        text("재해 발생을 줄이다", learnerEnglish="reduce the occurrence of accidents", learnerTamil="விபத்துகள் ஏற்படுவதைக் குறைத்தல்"),
                        text("끼임 사고를 막다", learnerEnglish="prevent trapping accidents", learnerTamil="சிக்கிக்கொள்ளும் விபத்தைத் தடுத்தல்"),
                        text("추락 사고를 방지하다", learnerEnglish="prevent fall accidents", learnerTamil="உயரத்திலிருந்து விழும் விபத்தைத் தடுத்தல்"),
                        text("전원 스위치를 켜지 않도록 하다", learnerEnglish="make sure the power switch is not turned on", learnerTamil="மின் சுவிட்சைப் போடாமல் பார்த்துக்கொள்ளுதல்"),
                        text("방호덮개를 설치하다", learnerEnglish="install a protective cover", learnerTamil="பாதுகாப்பு மூடி பொருத்துதல்"),
                        text("안전보건표지판을 설치하다", learnerEnglish="put up a safety and health sign", learnerTamil="பாதுகாப்பு மற்றும் சுகாதார அடையாளப் பலகை வைத்தல்"),
                        text("안전보건교육을 실시하다", learnerEnglish="give safety and health training", learnerTamil="பாதுகாப்பு மற்றும் சுகாதாரப் பயிற்சி நடத்துதல்"),
                        text("안전 난간을 설치하다", learnerEnglish="install a safety rail", learnerTamil="பாதுகாப்புத் தடுப்புக் கம்பி பொருத்துதல்"),
                    ],
                    note="The four purposes and four safety measures are listed in source order. Only the printed example line is given; no other matches are assigned."),
                activity("gi-wihae-matching-conversation-completion", "open-response", CONNECT_AND_COMPLETE,
                    questions=[
                        question("gi-wihae-matching-conversation-1", text(f"(1) 가: 이 기계는 끼일 위험이 있습니다.\n나: 그러면 {BLANK}.", learnerEnglish=f"(1) A: There is a risk of getting trapped in this machine.\nB: Then {BLANK}.", learnerTamil=f"(1) அ: இந்த இயந்திரத்தில் சிக்கிக்கொள்ளும் ஆபத்து இருக்கிறது.\nஆ: அப்படியானால் {BLANK}.")),
                        question("gi-wihae-matching-conversation-2", text(f"(2) 가: 여기는 높아서 작업자가 떨어질 위험이 있습니다.\n나: 그러면 {BLANK}.", learnerEnglish=f"(2) A: It is high here, so there is a risk that workers will fall.\nB: Then {BLANK}.", learnerTamil=f"(2) அ: இந்த இடம் உயரமாக இருப்பதால் பணியாளர்கள் விழும் ஆபத்து இருக்கிறது.\nஆ: அப்படியானால் {BLANK}.")),
                        question("gi-wihae-matching-conversation-3", text(f"(3) 가: 점검 중에 다른 사람이 전원 스위치를 켤 위험이 있습니다.\n나: 그러면 {BLANK}.", learnerEnglish=f"(3) A: There is a risk that someone else will turn on the power switch during the inspection.\nB: Then {BLANK}.", learnerTamil=f"(3) அ: ஆய்வின்போது வேறு யாராவது மின் சுவிட்சைப் போடும் ஆபத்து இருக்கிறது.\nஆ: அப்படியானால் {BLANK}.")),
                    ],
                    note="Only the printed example conversation is complete; the other three blanks remain unanswered."),
            ]),
    ]))

SAFETY_TALK = [
    text("오늘은 사고 예방을 위한 안전보건교육을 실시하겠습니다.", "Today, we will be conducting safety and health preservation training for preventing accidents.", learnerTamil="இன்று விபத்துகளைத் தடுப்பதற்கான பாதுகாப்பு மற்றும் சுகாதாரப் பயிற்சியை நடத்துகிறேன்."),
    text("작업 중 사고가 나는 것을 막기 위해서는 반드시 작업안전보건 수칙을 준수해야 합니다.", "To prevent accidents during work, it is essential to follow safety and health preservation regulations.", learnerTamil="வேலையின்போது விபத்து நடப்பதைத் தடுக்க, பணிப் பாதுகாப்பு மற்றும் சுகாதார விதிகளைக் கண்டிப்பாகக் கடைப்பிடிக்க வேண்டும்."),
    text("먼저 손이나 발이 끼일 수 있는 곳에는 덮개를 설치해야 합니다.", "First, install covers in places where hands or feet might get trapped.", learnerTamil="முதலில், கை அல்லது கால் சிக்கிக்கொள்ளக்கூடிய இடங்களில் மூடி பொருத்த வேண்டும்."),
    text("그리고 동작 중인 기계에는 가까이 접근하지 않아야 합니다.", "Also, you should not approach machinery that is in operation.", learnerTamil="அதோடு, இயங்கிக்கொண்டிருக்கும் இயந்திரத்தின் அருகே செல்லக் கூடாது."),
    text("떨어질 위험이 있는 장소에는 안전 난간을 설치해야 합니다.", "Safety rails must be installed in areas where there is a risk of falling.", learnerTamil="விழும் ஆபத்து உள்ள இடங்களில் பாதுகாப்புத் தடுப்புக் கம்பி பொருத்த வேண்டும்."),
    text("그리고 작업자는 반드시 안전대를 착용해야 합니다.", "Additionally, workers must wear safety harnesses.", learnerTamil="மேலும், பணியாளர்கள் கண்டிப்பாகப் பாதுகாப்புப் பட்டை அணிய வேண்டும்."),
    text("우리 모두 작업안전보건 수칙을 준수하여 사고를 예방하도록 합시다.", "Let’s all follow the safety and health preservation regulations to prevent accidents.", learnerTamil="நாம் எல்லோரும் பணிப் பாதுகாப்பு மற்றும் சுகாதார விதிகளைக் கடைப்பிடித்து விபத்துகளைத் தடுப்போம்."),
]
pages.append(page(7, 252,
    text("대화 2", "CONVERSATION 2", learnerEnglish="A safety training talk", learnerTamil="உரையாடல் 2 · பாதுகாப்புப் பயிற்சி உரை"),
    [
        block("safety-training-talk", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 252,
            source_note="Printed audio track 295; no playable recording was supplied or found. This conversation is one talk given by a single speaker.",
            illustration=illustration("conversation/safety-training-talk.webp", "Printed page 252 safety training talk by 김진수, with a photo of a machine inside a metal mesh cover and a photo of two workers in hard hats and harnesses on a roof."),
            audio=unavailable_audio(295),
            dialogue=[{"speaker": "김진수", "speakerEnglish": "Kim Jinsu", "lines": SAFETY_TALK}]),
        block("safety-training-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 252,
            illustration=illustration("practice/safety-training-answer-me.webp", "Printed page 252 two unanswered comprehension questions about places with trapping hazards and fall hazards."),
            activities=[activity("safety-training-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("safety-training-question-1", text("끼임 사고가 발생할 수 있는 곳에는 무엇을 설치해야 돼요?", "What should be installed in places where hands or feet could get trapped?", learnerTamil="சிக்கிக்கொள்ளும் விபத்து நடக்கக்கூடிய இடங்களில் எதைப் பொருத்த வேண்டும்?")),
                    question("safety-training-question-2", text("추락 위험이 있는 곳에서는 작업자가 무엇을 착용해야 돼요?", "What should the worker wear in places with fall hazards?", learnerTamil="உயரத்திலிருந்து விழும் ஆபத்து உள்ள இடங்களில் பணியாளர் எதை அணிய வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("why-install-this-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 252,
            illustration=illustration("practice/why-install-this-speaking.webp", "Printed page 252 completed sample dialogue and two speaking cue sets, beside a drawing of one worker on a raised platform and another below next to a gray cover."),
            examples=[text("가: 개구부에 방호덮개를 설치했어요?\n나: 네, 했어요. 그런데 이건 왜 설치해요?\n가: 추락 사고를 예방하기 위해서 설치하는 거예요.\n나: 아, 우리의 안전을 위한 거네요.", learnerEnglish="A: Did you install the protective cover on the opening?\nB: Yes, I did. But why do we install this?\nA: We install it to prevent fall accidents.\nB: Oh, so it is for our safety.", learnerTamil="அ: திறப்பின் மேல் பாதுகாப்பு மூடியைப் பொருத்தினீர்களா?\nஆ: ஆம், பொருத்தினேன். ஆனால் இதை ஏன் பொருத்துகிறோம்?\nஅ: உயரத்திலிருந்து விழும் விபத்தைத் தடுப்பதற்காகப் பொருத்துகிறோம்.\nஆ: ஓ, இது நம்முடைய பாதுகாப்பிற்காகத்தான்.")],
            activities=[activity("why-install-this-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("개구부, 방호덮개, 추락 사고를 예방하다", learnerEnglish="opening, protective cover, prevent fall accidents", learnerTamil="திறப்பு, பாதுகாப்பு மூடி, உயரத்திலிருந்து விழும் விபத்தைத் தடுத்தல்"),
                    text("기계, 방호장치, 위험한 기계를 만지지 못하게 하다", learnerEnglish="machine, safety device, keep people from touching a dangerous machine", learnerTamil="இயந்திரம், பாதுகாப்புச் சாதனம், ஆபத்தான இயந்திரத்தைத் தொட முடியாதபடி செய்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-a-fast-worker", "useful-expression", text("손이 빨라요.", "(Someone) is a fast worker.", learnerTamil="வேகமாக வேலை செய்பவர்."), 7, 252,
            source_note="Printed audio track 296; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/a-fast-worker.webp", "Printed page 252 useful expression 손이 빨라요., meaning ‘(Someone) is a fast worker.’, with a short exchange about urgent packing work."),
            audio=unavailable_audio(296),
            examples=[
                text("가: 포장 작업이 급한데 누가 좋을까요?", "The packing work is urgent. Who would be good for it?", learnerTamil="அ: பொதியிடும் வேலை அவசரமாக முடிக்க வேண்டும். யாரைச் செய்யச் சொன்னால் நல்லது?"),
                text("나: 민수 씨가 손이 빨라요.", "Minsu is a fast worker.", learnerTamil="ஆ: மின்சு வேகமாக வேலை செய்பவர்."),
            ]),
    ]))

pages.append(page(8, 253,
    text("문화와 정보 · 대피로 표지", "CULTURE & INFORMATION · Evacuation Route Signs", learnerTamil="கலாச்சாரமும் தகவலும் · அவசரகால வெளியேறும் வழி அடையாளங்கள்"),
    [
        block("evacuation-route-signs-culture", "culture", text("대피로 표지", "Evacuation Route Signs", learnerTamil="அவசரகால வெளியேறும் வழி அடையாளங்கள்"), 8, 253,
            source_note="Four of the fourteen signs also have an explanation box: 비상구, 구조 창문, 비상 망치, and 탈출 사다리. The box text is transcribed under the title of its sign.",
            illustration=illustration("culture/evacuation-route-signs.webp", "Printed page 253 fourteen green evacuation route signs in four rows, each with a Korean and English title, and four blue explanation boxes."),
            paragraphs=[STANDARD_NOTE],
            examples=[
                text("비상구(왼쪽)\n사고가 났을 때 밖으로 나갈 수 있는 문", "emergency exit (left)\ndoor used to exit in the case of an accident", learnerTamil="அவசரகால வெளியேறும் வழி (இடது)\nவிபத்து நடக்கும்போது வெளியே செல்லக்கூடிய கதவு"),
                text("비상구(오른쪽)", "emergency exit (right)", learnerTamil="அவசரகால வெளியேறும் வழி (வலது)"),
                text("탈출 사다리가 있는 비상 창문", "emergency window with escape ladder", learnerTamil="தப்பிக்கும் ஏணி உள்ள அவசரகால ஜன்னல்"),
                text("구조 창문\n건물 안에 있는 사람을 구조하기 위해 구조대가 접근할 수 있도록 만든 창문", "rescue window\na window designed for rescue teams to access people inside", learnerTamil="மீட்பு ஜன்னல்\nகட்டிடத்திற்குள் இருப்பவர்களை மீட்பதற்காக மீட்புக் குழு நெருங்கும்படி அமைக்கப்பட்ட ஜன்னல்"),
                text("시계 반대 방향으로 돌리면 열림", "turn counterclockwise to open", learnerTamil="கடிகாரத்தின் எதிர்த்திசையில் திருப்பினால் திறக்கும்"),
                text("시계 방향으로 돌리면 열림", "turn clockwise to open", learnerTamil="கடிகாரத் திசையில் திருப்பினால் திறக்கும்"),
                text("왼쪽을 밀면 열리는 문", "door that opens by pushing on the left side", learnerTamil="இடது பக்கத்தைத் தள்ளினால் திறக்கும் கதவு"),
                text("오른쪽을 밀면 열리는 문", "door that opens by pushing on the right side", learnerTamil="வலது பக்கத்தைத் தள்ளினால் திறக்கும் கதவு"),
                text("오른쪽으로 미끄러져 열리는 문/오른쪽 미닫이 문", "door that opens by sliding to the right", learnerTamil="வலது பக்கமாக நகர்ந்து திறக்கும் கதவு"),
                text("왼쪽으로 미끄러져 열리는 문/왼쪽 미닫이 문", "door that opens by sliding to the left", learnerTamil="இடது பக்கமாக நகர்ந்து திறக்கும் கதவு"),
                text("왼쪽을 당기면 열리는 문", "door that opens by pulling on the left side", learnerTamil="இடது பக்கத்தை இழுத்தால் திறக்கும் கதவு"),
                text("오른쪽을 당기면 열리는 문", "door that opens by pulling on the right side", learnerTamil="வலது பக்கத்தை இழுத்தால் திறக்கும் கதவு"),
                text("비상 망치\n유리창을 깨고 밖으로 나갈 때 사용하는 망치", "emergency hammer\nhammer used for breaking windows to escape", learnerTamil="அவசரகால சுத்தியல்\nகண்ணாடி ஜன்னலை உடைத்து வெளியே செல்லும்போது பயன்படுத்தும் சுத்தியல்"),
                text("탈출 사다리\n위험할 때 밖으로 나갈 수 있는 사다리", "escape ladder\nladder used to exit in emergencies", learnerTamil="தப்பிக்கும் ஏணி\nஆபத்தான நேரத்தில் வெளியே செல்லக்கூடிய ஏணி"),
            ]),
        block("safety-regulations-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 253,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 253 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["safety-and-health-rules", "actions-to-prevent-industrial-accidents", "workplace-safety-compliance"],
            paragraphs=[
                text("안전 및 보건과 관련된 수칙에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about safety and health preservation regulations.", learnerTamil="பாதுகாப்பு மற்றும் சுகாதாரம் தொடர்பான விதிகள் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("산업 재해를 예방하기 위해 지켜야 할 행동을 말할 수 있다.", "I can say what actions must be taken to prevent industrial accidents.", learnerTamil="தொழிலிட விபத்துகளைத் தடுக்கப் பின்பற்ற வேண்டிய செயல்களை என்னால் சொல்ல முடியும்."),
                text("작업장의 안전을 위한 준수 사항에 대해 말할 수 있다.", "I can talk about safety compliance in the workplace.", learnerTamil="பணியிடப் பாதுகாப்பிற்காகக் கடைப்பிடிக்க வேண்டியவை பற்றி என்னால் பேச முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following text.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the text and choose the statement that matches it.", "பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("음식물을 먹지 마십시오.", learnerEnglish="Do not eat food.", learnerTamil="உணவு சாப்பிடாதீர்கள்.")],
        options=[
            option("reading-question-1-option-1", english="① Red circle with a line: a lit cigarette.", tamil="① குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: புகையும் சிகரெட்."),
            option("reading-question-1-option-2", english="② Red circle with a line: the letter P.", tamil="② குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: P என்ற எழுத்து."),
            option("reading-question-1-option-3", english="③ Red circle with a line: a camera.", tamil="③ குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: ஒரு கேமரா."),
            option("reading-question-1-option-4", english="④ Red circle with a line: a burger and a cup with a straw.", tamil="④ குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: ஒரு பர்கரும் உறிஞ்சுகுழல் உள்ள கோப்பையும்."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        options=[
            option("reading-question-2-option-1", "① 안전을 위해 수칙을 지키세요.", "① Something to do with rules, for safety.", "① பாதுகாப்பிற்காக விதிகள் தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
            option("reading-question-2-option-2", "② 이상이 있으면 기계를 예방하세요.", "② Something to do with a machine when there is a problem.", "② கோளாறு இருந்தால் இயந்திரம் தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
            option("reading-question-2-option-3", "③ 소음이 심하면 귀마개를 켜세요.", "③ Something to do with earplugs when the noise is severe.", "③ இரைச்சல் அதிகமாக இருந்தால் காதடைப்பான் தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
            option("reading-question-2-option-4", "④ 작업 전에 환기 장치를 착용하세요.", "④ Something to do with the ventilation system before work.", "④ வேலைக்கு முன் காற்றோட்டச் சாதனம் தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"이 작업장은 소음이 심합니다. {BLANK}를 반드시 착용하도록 하십시오.", learnerEnglish=f"This workplace is very noisy. Be sure to wear {BLANK}.", learnerTamil=f"இந்தப் பணியிடத்தில் இரைச்சல் அதிகமாக இருக்கிறது. {BLANK} கண்டிப்பாக அணியுங்கள்.")],
        options=[
            option("reading-question-3-option-1", "① 마스크", "① mask", "① முகக்கவசம்"),
            option("reading-question-3-option-2", "② 귀마개", "② earplugs", "② காதடைப்பான்"),
            option("reading-question-3-option-3", "③ 보호대", "③ protective brace", "③ மூட்டுகளைப் பாதுகாக்கும் பட்டை"),
            option("reading-question-3-option-4", "④ 안전대", "④ safety harness", "④ பாதுகாப்புப் பட்டை"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("안전 수칙\n• 안전모 착용\n• 흡연 금지\n• 관계자 외 출입 금지\n• 작업 중 반드시 환기", learnerEnglish="Safety Rules\n• Wear a safety helmet\n• No smoking\n• No entry except for authorized personnel\n• Always ventilate during work", learnerTamil="பாதுகாப்பு விதிகள்\n• பாதுகாப்புத் தலைக்கவசம் அணிதல்\n• புகைபிடிக்கத் தடை\n• தொடர்புடையவர்களைத் தவிர மற்றவர்கள் நுழையத் தடை\n• வேலையின்போது கண்டிப்பாகக் காற்றோட்டம்")],
        options=[
            option("reading-question-4-option-1", "① 여기에서는 담배를 피워도 됩니다.", "① You may smoke here.", "① இங்கே சிகரெட் புகைக்கலாம்."),
            option("reading-question-4-option-2", "② 보호구를 반드시 착용해야 합니다.", "② You must wear protective gear.", "② பாதுகாப்பு உபகரணங்களைக் கண்டிப்பாக அணிய வேண்டும்."),
            option("reading-question-4-option-3", "③ 누구든지 작업장에 들어갈 수 있습니다.", "③ Anyone can enter the workplace.", "③ யார் வேண்டுமானாலும் பணியிடத்திற்குள் செல்லலாம்."),
            option("reading-question-4-option-4", "④ 작업이 끝나면 환기 장치를 켜야 합니다.", "④ You must turn on the ventilation system when the work is finished.", "④ வேலை முடிந்ததும் காற்றோட்டச் சாதனத்தை இயக்க வேண்டும்."),
        ]),
    question("reading-question-5", READING_HEADINGS[3],
        stimulus=[text("비상구는 갑작스러운 사고가 생겼을 때 빨리 밖으로 나갈 수 있도록 만들어 놓은 출입구입니다. 비상구를 나타내는 표지판은 녹색입니다. 만약 건물에 화재가 발생하면 엘리베이터를 타지 말고 비상구를 통해 밖으로 나가야 합니다. 평소에 비상구가 어디에 있는지 알아 두면 긴급 상황에서 시간을 절약할 수 있습니다.", learnerEnglish="An emergency exit is a doorway made so that people can get outside quickly when a sudden accident happens. The sign that shows an emergency exit is green. If a fire breaks out in a building, you should not take the elevator but go outside through the emergency exit. If you learn in advance where the emergency exit is, you can save time in an emergency.", learnerTamil="அவசரகால வெளியேறும் வழி என்பது, திடீரென விபத்து நடக்கும்போது விரைவாக வெளியே செல்ல அமைக்கப்பட்ட வாயில். அதைக் காட்டும் அடையாளப் பலகை பச்சை நிறத்தில் இருக்கும். கட்டிடத்தில் தீ விபத்து ஏற்பட்டால், மின்தூக்கியில் ஏறாமல் அவசரகால வெளியேறும் வழியாக வெளியே செல்ல வேண்டும். அந்த வழி எங்கே இருக்கிறது என்று முன்கூட்டியே தெரிந்து வைத்திருந்தால், அவசர நேரத்தில் நேரத்தை மிச்சப்படுத்தலாம்.")],
        options=[
            option("reading-question-5-option-1", "① 화재가 발생하면 엘리베이터로 이동해야 합니다.", "① If a fire breaks out, you must move by elevator.", "① தீ விபத்து ஏற்பட்டால் மின்தூக்கியில் செல்ல வேண்டும்."),
            option("reading-question-5-option-2", "② 비상구를 나타내는 표지판의 색깔은 다양합니다.", "② The signs that show emergency exits come in various colors.", "② அவசரகால வெளியேறும் வழியைக் காட்டும் அடையாளப் பலகைகள் பல நிறங்களில் இருக்கும்."),
            option("reading-question-5-option-3", "③ 비상구는 사람들이 건물로 들어가는 출입구입니다.", "③ An emergency exit is a doorway through which people enter a building.", "③ அவசரகால வெளியேறும் வழி என்பது மக்கள் கட்டிடத்திற்குள் நுழையும் வாயில்."),
            option("reading-question-5-option-4", "④ 비상구의 위치를 알아 두면 빨리 나갈 수 있습니다.", "④ If you know where the emergency exit is, you can get out quickly.", "④ அவசரகால வெளியேறும் வழி இருக்கும் இடத்தைத் தெரிந்து வைத்திருந்தால் விரைவாக வெளியே செல்லலாம்."),
        ]),
]
pages.append(page(9, 254,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 254,
            source_note="Questions 4 and 5 print the same instruction. Question 2 underlines 지키세요, 예방하세요, 켜세요, and 착용하세요 in choices ① to ④; the choices are transcribed exactly as printed.",
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 254 EPS-TOPIK reading section with five questions, including four red circle picture choices, a red safety rules sign, and a passage about emergency exits, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The picture choices in question 1 are described for accessibility. Question 2's learner translations give only the topic of each choice, because the underlined verb is what the question tests. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("남자가 이어서 할 행동은 무엇입니까?", "What will the man do next?", "ஆண் அடுத்து என்ன செய்வார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 안전모를 쓰세요.", "① Yes, put on a safety helmet.", "① ஆம், பாதுகாப்புத் தலைக்கவசம் அணியுங்கள்."),
            option("listening-question-1-option-2", "② 네, 안전모를 벗으세요.", "② Yes, take off your safety helmet.", "② ஆம், பாதுகாப்புத் தலைக்கவசத்தைக் கழற்றுங்கள்."),
            option("listening-question-1-option-3", "③ 아니요, 안전모를 써야 해요.", "③ No, you have to wear a safety helmet.", "③ இல்லை, பாதுகாப்புத் தலைக்கவசம் அணிய வேண்டும்."),
            option("listening-question-1-option-4", "④ 아니요, 안전모를 벗지 마세요.", "④ No, do not take off your safety helmet.", "④ இல்லை, பாதுகாப்புத் தலைக்கவசத்தைக் கழற்றாதீர்கள்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 마두 씨가 직접 설치하세요.", "① Madhu, please install it yourself.", "① மாது, நீங்களே பொருத்துங்கள்."),
            option("listening-question-2-option-2", "② 잘 보이는 곳에 설치하세요.", "② Install it where it can be seen easily.", "② நன்றாகத் தெரியும் இடத்தில் பொருத்துங்கள்."),
            option("listening-question-2-option-3", "③ 수리가 끝날 때까지 설치하세요.", "③ Install it until the repair is finished.", "③ பழுதுபார்ப்பு முடியும் வரை பொருத்துங்கள்."),
            option("listening-question-2-option-4", "④ 작업을 시작하기 전에 설치하세요.", "④ Install it before you start working.", "④ வேலையைத் தொடங்குவதற்கு முன் பொருத்துங்கள்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 시설 관리", "① facility management", "① வசதி மேலாண்மை"),
            option("listening-question-3-option-2", "② 업무 평가", "② work evaluation", "② வேலை மதிப்பீடு"),
            option("listening-question-3-option-3", "③ 안전 수칙", "③ safety rules", "③ பாதுகாப்பு விதிகள்"),
            option("listening-question-3-option-4", "④ 작업 시간", "④ working hours", "④ வேலை நேரம்"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 그럼 빨리 치워야겠네요.", "① Then I'd better clear it away quickly.", "① அப்படியானால் சீக்கிரம் அப்புறப்படுத்த வேண்டும்."),
            option("listening-question-4-option-2", "② 그럼 나중에 다시 올게요.", "② Then I'll come back later.", "② அப்படியானால் பிறகு மீண்டும் வருகிறேன்."),
            option("listening-question-4-option-3", "③ 그럼 잠깐 쉬었다가 할게요.", "③ Then I'll rest for a moment and do it after that.", "③ அப்படியானால் கொஞ்சம் ஓய்வெடுத்துவிட்டுச் செய்கிறேன்."),
            option("listening-question-4-option-4", "④ 그럼 보호구를 착용해야겠네요.", "④ Then I'd better wear protective gear.", "④ அப்படியானால் பாதுகாப்பு உபகரணங்களை அணிய வேண்டும்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 커피를 마십니다.", "① He drinks coffee.", "① காபி குடிப்பார்."),
            option("listening-question-5-option-2", "② 환기 장치를 켭니다.", "② He turns on the ventilation system.", "② காற்றோட்டச் சாதனத்தை இயக்குவார்."),
            option("listening-question-5-option-3", "③ 혼합 작업을 시작합니다.", "③ He starts the mixing work.", "③ கலக்கும் வேலையைத் தொடங்குவார்."),
            option("listening-question-5-option-4", "④ 작업복으로 갈아입습니다.", "④ He changes into work clothes.", "④ வேலை உடைக்கு மாறுவார்."),
        ]),
]

listening_script = [
    text("1. 여: 안전모를 착용할까요?", learnerEnglish="1. Woman: Shall I wear a safety helmet?", learnerTamil="1. பெண்: பாதுகாப்புத் தலைக்கவசம் அணியட்டுமா?"),
    text("2. 남: 어디에 표지판을 설치할까요?", learnerEnglish="2. Man: Where shall I install the sign?", learnerTamil="2. ஆண்: அடையாளப் பலகையை எங்கே பொருத்தட்டும்?"),
    text("3. 남: 산소가 얼마나 있는지 자주 확인하도록 하세요.\n여: 알겠습니다. 산소가 부족하면 작업을 중단하도록 하겠습니다.", learnerEnglish="3. Man: Make sure to check often how much oxygen there is.\nWoman: I understand. If there is not enough oxygen, I will stop the work.", learnerTamil="3. ஆண்: ஆக்ஸிஜன் எவ்வளவு இருக்கிறது என்று அடிக்கடி சரிபாருங்கள்.\nபெண்: சரி. ஆக்ஸிஜன் குறைவாக இருந்தால் வேலையை நிறுத்துகிறேன்."),
    text("4. 남: 높은 곳에서 작업할 때는 떨어지는 사고가 날 수 있어요.", learnerEnglish="4. Man: When you work in a high place, a fall accident can happen.", learnerTamil="4. ஆண்: உயரமான இடத்தில் வேலை செய்யும்போது விழும் விபத்து நடக்கலாம்."),
    text("5. 여: 오늘은 화학물질을 혼합하는 작업을 할 거예요. 작업복으로 갈아입으셨지요?\n남: 네, 그런데 작업장에서 커피를 마셔도 돼요?\n여: 아니요, 음식물은 안 돼요. 그리고 작업 시작하기 전에 환기 장치부터 켜도록 하세요.\n남: 알겠습니다.", learnerEnglish="5. Woman: Today we are going to mix chemicals. You have changed into your work clothes, haven't you?\nMan: Yes. But may I drink coffee in the workplace?\nWoman: No, food and drinks are not allowed. And make sure to turn on the ventilation system first, before you start working.\nMan: I understand.", learnerTamil="5. பெண்: இன்று இரசாயனப் பொருட்களைக் கலக்கும் வேலையைச் செய்யப் போகிறோம். வேலை உடைக்கு மாறிவிட்டீர்கள்தானே?\nஆண்: ஆம். ஆனால் பணியிடத்தில் காபி குடிக்கலாமா?\nபெண்: இல்லை, உணவும் பானமும் கூடாது. அதோடு, வேலையைத் தொடங்குவதற்கு முன் முதலில் காற்றோட்டச் சாதனத்தை இயக்குங்கள்.\nஆண்: சரி, புரிந்தது."),
]
pages.append(page(10, 255,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 255,
            source_note="Printed audio track 297; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 255 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(297),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 255,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 255 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 54,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 246–255. The sidecar preserves the opener and objectives, all 34 vocabulary entries from pages 247 and 250, the unanswered picture conversations, sentence exercises, and matching exercise, both grammar explanations, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the fourteen evacuation route signs on the culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 293–297 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-54.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-54-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-54.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-54-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
