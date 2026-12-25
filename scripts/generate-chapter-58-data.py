"""Generate Chapter 58 learner data and its verified source-book sidecar.

Run generate-chapter-58-assets.py against the supplied 58.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-58/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-58"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "58.pdf (user-provided source)"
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
            "src": "/images/chapter-58/" + rel,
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
    image_path = f"/images/chapter-58/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 287 and 290.
# Tamil meanings, romanization, and the example sentences are supplementary learner support.
WORKING_CONDITIONS = "Working Conditions"
WORKING_WORDS = "Working Conditions Related Words"
PAY_STUB = "Pay Stub Items"
PAY_STUB_WORDS = "Pay Stub Related Words"

vocabulary_source = [
    vocab("근로 조건", "geunro jogeon", "வேலை நிலைமைகள்.", "working conditions", WORKING_CONDITIONS, 287,
          "표준근로계약서에서 근로 조건을 확인하세요.", "Pyojun geunro gyeyakseoeseo geunro jogeoneul hwaginhaeseyo.", "நிலையான தொழிலாளர் ஒப்பந்தத்தில் வேலை நிலைமைகளைப் பாருங்கள்.", "Check the working conditions in the standard labor contract."),
    vocab("근로 계약 기간", "geunro gyeyak gigan", "வேலை ஒப்பந்தக் காலம்.", "period of employment", WORKING_CONDITIONS, 287,
          "근로 계약 기간이 3년이에요?", "Geunro gyeyak gigani samnyeonieyo?", "வேலை ஒப்பந்தக் காலம் 3 ஆண்டுகளா?", "Is the employment period three years?"),
    vocab("수습 기간", "suseup gigan", "பயிற்சிக் காலம் (வேலை பழகும் காலம்).", "probationary period", WORKING_CONDITIONS, 287,
          "수습 기간에는 월급의 90%를 받아요.", "Suseup giganeun wolgeubui 90%reul badayo.", "பயிற்சிக் காலத்தில் மாதச் சம்பளத்தின் 90% பெறுகிறேன்.", "During the probationary period, I receive 90% of my salary."),
    vocab("근로 시간", "geunro sigan", "வேலை நேரம்.", "working hours", WORKING_CONDITIONS, 287,
          "제 근로 시간은 9시부터 6시까지예요.", "Je geunro siganeun ahopsi buteo yeoseosi kkajiyeyo.", "என் வேலை நேரம் காலை 9 மணி முதல் மாலை 6 மணி வரை.", "My working hours are from 9 to 6."),
    vocab("휴게 시간", "hyuge sigan", "இடைவேளை நேரம்.", "recess hours", WORKING_CONDITIONS, 287,
          "휴게 시간에 잠깐 쉬어요.", "Hyuge sigane jamkkan swieoyo.", "இடைவேளை நேரத்தில் சிறிது ஓய்வெடுக்கிறேன்.", "I rest briefly during recess hours."),
    vocab("임금", "imgeum", "ஊதியம்.", "payment", WORKING_CONDITIONS, 287,
          "임금은 매달 통장으로 들어와요.", "Imgeumeun maedal tongjangeuro deureowayo.", "ஊதியம் ஒவ்வொரு மாதமும் வங்கிக் கணக்கில் வருகிறது.", "The payment comes into my bank account every month."),
    vocab("임금 지급일", "imgeum jigyeoil", "ஊதியம் வழங்கும் நாள்.", "payday", WORKING_CONDITIONS, 287,
          "임금 지급일에 월급이 들어와요.", "Imgeum jigyeoire wolgeubi deureowayo.", "ஊதியம் வழங்கும் நாளில் மாதச் சம்பளம் வருகிறது.", "My salary comes in on payday."),
    vocab("지급 방법", "jigeup bangbeop", "வழங்கும் முறை.", "payment method", WORKING_CONDITIONS, 287,
          "임금은 통장으로 지급돼요.", "Imgeumeun tongjangeuro jigeup dwaeyo.", "ஊதியம் வங்கிக் கணக்கில் வழங்கப்படுகிறது.", "The payment is made into my bank account."),
    vocab("업무 내용", "eopmu naeyong", "வேலை விவரம்.", "job duties", WORKING_CONDITIONS, 287,
          "업무 내용과 임금 모두 마음에 들어요.", "Eopmu naeyonggwa imgeum modu maeume deureoyo.", "வேலை விவரமும் ஊதியமும் இரண்டுமே பிடித்திருக்கிறது.", "I like both the job duties and the payment."),
    vocab("숙식", "sungsik", "தங்குமிடம் மற்றும் உணவு.", "room and board", WORKING_CONDITIONS, 287,
          "회사에서 숙식을 제공해요.", "Hoesaeseo sungsigeul jegonghaeyo.", "நிறுவனம் தங்குமிடமும் உணவும் வழங்குகிறது.", "The company provides room and board."),
    vocab("제공하다", "jegonghada", "வழங்குதல்.", "to provide", WORKING_CONDITIONS, 287,
          "회사에서 기숙사를 제공해요.", "Hoesaeseo gisuksareul jegonghaeyo.", "நிறுவனம் தங்கும் விடுதியை வழங்குகிறது.", "The company provides a dormitory."),
    vocab("부담하다", "budamhada", "செலவை ஏற்றல்.", "to bear a responsibility", WORKING_CONDITIONS, 287,
          "숙박비를 근로자가 부담해요.", "Sukbakbireul geunrojaga budamhaeyo.", "தங்குமிடச் செலவைத் தொழிலாளர் ஏற்கிறார்.", "The worker bears the accommodation cost."),
    vocab("월급이 들어오다", "wolgeubi deureooda", "மாதச் சம்பளம் வருதல்.", "to receive one's monthly salary", WORKING_WORDS, 287,
          "이번 달 월급이 많이 들어왔어요.", "Ibeon dal wolgeubi mani deureowasseoyo.", "இந்த மாதம் மாதச் சம்பளம் நிறைய வந்துவிட்டது.", "A lot of salary came in this month."),
    vocab("야간", "yagan", "இரவு நேரம்.", "night-time", WORKING_WORDS, 287,
          "야간에도 일할 수 있어요.", "Yaganeo do ilhal su isseoyo.", "இரவு நேரத்திலும் வேலை செய்யலாம்.", "I can also work at night."),
    vocab("휴일", "hyuil", "விடுமுறை நாள்.", "holiday", WORKING_WORDS, 287,
          "휴일에도 일하면 수당을 받아요.", "Hyuiledo ilhamyeon sudangeul badayo.", "விடுமுறை நாளிலும் வேலை செய்தால் படி கிடைக்கும்.", "If I work on a holiday, I receive extra pay."),
    vocab("궁금하다", "gunggeumhada", "தெரிந்துகொள்ள ஆவலாக இருத்தல்.", "to be curious", WORKING_WORDS, 287,
          "근로 조건에 대해 궁금한 게 있어요.", "Geunro jogeone daehae gunggeumhan ge isseoyo.", "வேலை நிலைமைகள் பற்றித் தெரிந்துகொள்ள விரும்புவது உள்ளது.", "I have something I'm curious about regarding the working conditions."),
    vocab("기본", "gibon", "அடிப்படை.", "basic", WORKING_WORDS, 287,
          "기본 근로 시간은 8시간이에요.", "Gibon geunro siganeun yeodeo siganieyo.", "அடிப்படை வேலை நேரம் 8 மணி நேரம்.", "Basic working hours are eight hours."),
    vocab("수당", "sudang", "கூடுதல் கொடுப்பனவு (படி).", "extra pay", WORKING_WORDS, 287,
          "야간에 일하면 수당을 받아요.", "Yagane ilhamyeon sudangeul badayo.", "இரவில் வேலை செய்தால் படி கிடைக்கும்.", "If I work at night, I receive extra pay."),
    vocab("기본급", "gibongeup", "அடிப்படைச் சம்பளம்.", "base pay", PAY_STUB, 290,
          "기본급이 2,060,740원이에요.", "Gibongeubi 2,060,740 wonieyo.", "அடிப்படைச் சம்பளம் 2,060,740 வோன்.", "The base pay is 2,060,740 won.", "medium"),
    vocab("연장 근로 수당", "yeonjang geunro sudang", "மிகை நேரப் படி.", "overtime pay", PAY_STUB, 290,
          "연장 근로 수당이 추가됐어요.", "Yeonjang geunro sudangi chugadwaesseoyo.", "மிகை நேரப் படி சேர்க்கப்பட்டது.", "Overtime pay was added.", "medium"),
    vocab("야간 근로 수당", "yagan geunro sudang", "இரவு நேரப் படி.", "night work allowance", PAY_STUB, 290,
          "야간 근로 수당이 266,220원이에요.", "Yagan geunro sudangi 266,220 wonieyo.", "இரவு நேரப் படி 266,220 வோன்.", "The night work allowance is 266,220 won.", "medium"),
    vocab("휴일 근로 수당", "hyuil geunro sudang", "விடுமுறை நாள் படி.", "holiday pay", PAY_STUB, 290,
          "휴일에 일해서 휴일 근로 수당을 받았어요.", "Hyuile ilhaeseo hyuil geunro sudangeul badasseoyo.", "விடுமுறை நாளில் வேலை செய்ததால் விடுமுறை நாள் படி கிடைத்தது.", "I worked on a holiday and received holiday pay.", "medium"),
    vocab("식대", "sikdae", "உணவுப் படி.", "meal expense", PAY_STUB, 290,
          "식대는 따로 나와요.", "Sikdae-neun ttaro nawayo.", "உணவுப் படி தனியாக வருகிறது.", "The meal expense comes separately."),
    vocab("상여금", "sangyeogeum", "போனஸ் (வெகுமதித் தொகை).", "bonus", PAY_STUB, 290,
          "설날에 상여금을 받았어요.", "Seollare sangyeogeumeul badasseoyo.", "சந்திரன் புத்தாண்டில் போனஸ் கிடைத்தது.", "I received a bonus at Lunar New Year."),
    vocab("지급액 합계", "jigeupaek hapgye", "வழங்கப்பட்ட மொத்தத் தொகை.", "total payment", PAY_STUB, 290,
          "지급액 합계가 2,961,560원이에요.", "Jigeupaek hapgyega 2,961,560 wonieyo.", "வழங்கப்பட்ட மொத்தத் தொகை 2,961,560 வோன்.", "The total payment is 2,961,560 won.", "medium"),
    vocab("소득세", "sodeukse", "வருமான வரி.", "income tax", PAY_STUB, 290,
          "소득세가 급여에서 빠져요.", "Sodeuksaga geubyeoeseo ppajyeoyo.", "வருமான வரி சம்பளத்தில் பிடிக்கப்படுகிறது.", "Income tax is deducted from my salary."),
    vocab("주민세", "juminsae", "குடியிருப்பு வரி.", "resident tax", PAY_STUB, 290,
          "주민세가 2,140원이에요.", "Juminsaga 2,140 wonieyo.", "குடியிருப்பு வரி 2,140 வோன்.", "The resident tax is 2,140 won.", "medium"),
    vocab("국민연금", "gungminyeongeum", "தேசிய ஓய்வூதியம்.", "national pension", PAY_STUB, 290,
          "국민연금이 급여에서 빠져요.", "Gungminyeongeumi geubyeoeseo ppajyeoyo.", "தேசிய ஓய்வூதியம் சம்பளத்தில் பிடிக்கப்படுகிறது.", "The national pension is deducted from my salary.", "medium"),
    vocab("건강보험", "geongangboheom", "உடல்நலக் காப்பீடு.", "health insurance", PAY_STUB, 290,
          "건강보험을 내야 해요.", "Geongangboheomeul naeya haeyo.", "உடல்நலக் காப்பீட்டைச் செலுத்த வேண்டும்.", "I have to pay health insurance.", "medium"),
    vocab("고용보험", "goyongboheom", "வேலைவாய்ப்புக் காப்பீடு.", "employment insurance", PAY_STUB, 290,
          "고용보험에 가입했어요.", "Goyongboheome gaiphaesseoyo.", "வேலைவாய்ப்புக் காப்பீட்டில் சேர்ந்துவிட்டேன்.", "I joined employment insurance.", "medium"),
    vocab("연말정산 환급", "yeonmaljeongsan hwangeup", "ஆண்டு இறுதி வரி திருப்பம்.", "year-end tax refund", PAY_STUB, 290,
          "2월에 연말정산 환급금을 받아요.", "Iwore yeonmaljeongsan hwangeumgeum badayo.", "பிப்ரவரியில் ஆண்டு இறுதி வரி திருப்பம் கிடைக்கும்.", "I receive the year-end tax refund in February.", "medium"),
    vocab("공제액 합계", "gongjeaek hapgye", "பிடித்தம் செய்யப்பட்ட மொத்தத் தொகை.", "total deductible", PAY_STUB, 290,
          "공제액 합계가 65,240원이에요.", "Gongjeaek hapgyega 65,240 wonieyo.", "பிடித்தம் செய்யப்பட்ட மொத்தத் தொகை 65,240 வோன்.", "The total deductible is 65,240 won.", "medium"),
    vocab("실수령액", "silsuryeongaek", "உண்மையில் பெறும் தொகை (நிகரச் சம்பளம்).", "net pay", PAY_STUB, 290,
          "실수령액이 2,896,320원이에요.", "Silsuryeongaeki 2,896,320 wonieyo.", "உண்மையில் பெறும் தொகை 2,896,320 வோன்.", "The net pay is 2,896,320 won.", "medium"),
    vocab("실제로", "sillo", "உண்மையில்.", "in reality", PAY_STUB_WORDS, 290,
          "실제로 받는 금액이 적어요.", "Sillo badneun geumaegi jeogeoyo.", "உண்மையில் பெறும் தொகை குறைவாக உள்ளது.", "The amount actually received is small."),
    vocab("세금", "segeum", "வரி.", "tax", PAY_STUB_WORDS, 290,
          "세금은 급여에서 빠져요.", "Segeumeun geubyeoeseo ppajyeoyo.", "வரி சம்பளத்தில் பிடிக்கப்படுகிறது.", "Tax is deducted from my salary."),
    vocab("보험", "boheom", "காப்பீடு.", "insurance", PAY_STUB_WORDS, 290,
          "보험료는 매달 빠져요.", "Boheomnyoneun maedal ppajyeoyo.", "காப்பீட்டுத் தொகை ஒவ்வொரு மாதமும் பிடிக்கப்படுகிறது.", "The insurance fee is deducted every month."),
    vocab("금액", "geumaek", "தொகை.", "amount", PAY_STUB_WORDS, 290,
          "표준근로계약서에서 본 금액과 달랐어요.", "Pyojun geunro gyeyakseoeseo bon geumaekgwa dallasseoyo.", "நிலையான தொழிலாளர் ஒப்பந்தத்தில் பார்த்த தொகையிலிருந்து வேறுபட்டது.", "It was different from the amount in the standard labor contract."),
    vocab("떨어지다", "tteoreojida", "குறைந்துவிடுதல் (தீர்ந்துபோதல்).", "to run out (of)", PAY_STUB_WORDS, 290,
          "생활비가 떨어졌어요.", "Saenghwalbiga tteoreojyeosseoyo.", "வாழ்க்கைச் செலவு குறைந்துவிட்டது.", "My living expenses ran out."),
]

category_descriptions = {
    WORKING_CONDITIONS: "Twelve working-condition words pictured on page 287.",
    WORKING_WORDS: "Six related words from the strip on page 287.",
    PAY_STUB: "Fifteen items from the pay stub table on page 290.",
    PAY_STUB_WORDS: "Five related words from the strip on page 290.",
}
categories = list(category_descriptions)
category_tags = {
    WORKING_CONDITIONS: "working-conditions",
    WORKING_WORDS: "working-conditions-related-words",
    PAY_STUB: "pay-stub-items",
    PAY_STUB_WORDS: "pay-stub-related-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch58-v{item_index:03d}",
        "chapter": 58,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-58/vocabulary/items/ch58-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-58", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "ppunman-anira",
        "koreanPattern": "뿐만 아니라",
        "tamilTitle": "‘…மட்டுமல்லாமல்…’: ‘뿐만 아니라’",
        "beginnerSummaryTamil": "ஒரு விஷயத்துடன் மட்டும் நிற்காமல், அதனுடன் வேறு பலவும் உள்ளன என்று சொல்ல, பெயர்ச்சொல்லுடன் 뿐만 아니라 சேர்க்கப்படுகிறது: ‘A뿐만 아니라 B도…’. வினைச்சொல் அல்லது பண்புச்சொல்லுடன் சேர்க்கும்போது -(으)ㄹ 뿐만 아니라 என்று ஆகும்.",
        "rules": [
            {
                "titleTamil": "பெயர்ச்சொல்லுடன் 그대로",
                "formula": "명사 → 명사뿐만 아니라 · 임금뿐만 아니라 업무 내용도",
                "explanationTamil": "பெயர்ச்சொல்லுக்குப் பிறகு நேராக 뿐만 아니라 சேர்க்கவும்; இரண்டாவது பகுதிக்கு 도 சேர்த்துச் சொல்லுவது இயல்பு.",
            },
            {
                "titleTamil": "வினைச்சொல், பண்புச்சொல்லுடன்: -(으)ㄹ 뿐만 아니라",
                "formula": "동사/형용사 → -(으)ㄹ 뿐만 아니라 · 시설이 좋을 뿐만 아니라 깨끗해요",
                "explanationTamil": "வினைச்சொல் அல்லது பண்புச்சொல்லுடன் சேர்க்கும்போது -(으)ㄹ 뿐만 아니라: 받침이 있으면 -을, 없거나 ㄹ이면 -ㄹ.",
            },
        ],
        "examples": [
            {
                "korean": "표준근로계약서를 쓸 때 임금뿐만 아니라 업무 내용도 잘 확인해야 돼요.",
                "romanization": "Pyojun geunro gyeyakseoreul sseul ttae imgumppunman anira eopmu naeyongdo jal hwaginhaeya dwaeyo.",
                "tamilMeaning": "நிலையான தொழிலாளர் ஒப்பந்தத்தை எழுதும்போது ஊதியம் மட்டுமல்லாமல் வேலை விவரத்தையும் நன்றாகப் பார்க்க வேண்டும்.",
                "source": "textbook",
                "sourcePage": 288,
            },
            {
                "korean": "저는 호텔에서뿐만 아니라 자동차 부품 공장에서도 일한 적이 있어요.",
                "romanization": "Jeoneun hoteleseoppunman anira jadongcha bupum gongjangeseo do ilhan jeogi isseoyo.",
                "tamilMeaning": "நான் ஹோட்டலில் மட்டுமல்லாமல் வாகன உதிரிபாகத் தொழிற்சாலையிலும் வேலை செய்த அனுபவம் உள்ளது.",
                "source": "textbook",
                "sourcePage": 288,
            },
            {
                "korean": "외국인 근로자들은 제조업뿐만 아니라 건설업, 농·축산업 등 다양한 업종에서 일하고 있어요.",
                "romanization": "Oegugin geunrojadeureun jejoyeopppunman anira geonseoreop, nong·chuksaneop deung dayanghan eopjongeseo ilhago isseoyo.",
                "tamilMeaning": "வெளிநாட்டுத் தொழிலாளர்கள் உற்பத்தி மட்டுமல்லாமல் கட்டுமானம், விவசாயம்·கால்நடை உட்படப் பல்வேறு தொழில் வகைகளில் வேலை செய்கிறார்கள்.",
                "source": "textbook",
                "sourcePage": 288,
            },
            {
                "korean": "우리 회사 기숙사는 시설이 좋을 뿐만 아니라 깨끗해요.",
                "romanization": "Uri hoesa gisuksaneun siseori joeul ppunman anira kkaekkeuthaeyo.",
                "tamilMeaning": "எங்கள் நிறுவன விடுதி வசதிகள் நன்றாக இருப்பதுமட்டுமல்லாமல் சுத்தமாகவும் உள்ளது.",
                "source": "textbook",
                "sourcePage": 288,
            },
        ],
        "tipTamil": "‘A뿐만 아니라 B도…’ என்று இணைப்பது இயல்பு. 두 번째 부분은 보통 도가 붙습니다. சாதாரண வாக்கியத்தின் தொடக்கத்திலும் ‘…뿐만 아니라, …’ என்று பயன்படுத்தலாம்.",
        "sourcePages": [288],
    },
    {
        "id": "eumyeon-joketda",
        "koreanPattern": "-(으)면 좋겠다",
        "tamilTitle": "அப்படி ஆனால் நன்றாக இருக்கும்: ‘-(으)면 좋겠다’",
        "beginnerSummaryTamil": "ஒரு செயல் நடக்க வேண்டும் என்றோ, ஒரு நிலை ஏற்பட வேண்டும் என்றோ விருப்பத்தைச் சொல்ல, வினைச்சொல் அல்லது பண்புச்சொல்லுடன் -(으)면 좋겠다 சேர்க்கப்படுகிறது. வேர் மெய்யெழுத்தில் முடிந்தால் -으면, இல்லாவிட்டால் அல்லது ㄹ-இல் முடிந்தால் -면 சேர்க்கவும்.",
        "rules": [
            {
                "titleTamil": "받침 ○: -으면 좋겠다 (மெய்யெழுத்தில் முடிந்தால்)",
                "formula": "받침 ○ → -으면 좋겠다 · 다듬다 → 다듬으면 좋겠다",
                "explanationTamil": "வேர் மெய்யெழுத்தில் (받침) முடிந்தால் -으면 좋겠다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "받침 × அல்லது ㄹ: -면 좋겠다 (மெய்யெழுத்து இல்லாவிட்டால் அல்லது ㄹ)",
                "formula": "받침 ×, 받침 ‘ㄹ’ → -면 좋겠다 · 고치다 → 고치면 좋겠다 · 만들다 → 만들면 좋겠다",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -면 좋겠다; ㄹ-இல் முடிந்தால் ㄹ ஒருமுறை மட்டும்: 만들다 → 만들면 좋겠다.",
            },
        ],
        "examples": [
            {
                "korean": "이번 주말에는 휴일 근무가 없으면 좋겠어요.",
                "romanization": "Ibeon jumalineun hyuil geunmuga eopseumyeon jokesseoyo.",
                "tamilMeaning": "இந்த வார இறுதியில் விடுமுறை நாள் வேலை இல்லாவிட்டால் நன்றாக இருக்கும்.",
                "source": "textbook",
                "sourcePage": 291,
            },
            {
                "korean": "한국 회사에 취업하면 좋겠어요.",
                "romanization": "Hanguk hoesae chwieophamyeon jokesseoyo.",
                "tamilMeaning": "கொரிய நிறுவனத்தில் வேலை கிடைத்தால் நன்றாக இருக்கும்.",
                "source": "textbook",
                "sourcePage": 291,
            },
            {
                "korean": "가: 다라 씨는 올해 소원이 뭐예요? 나: 저는 돈을 많이 벌면 좋겠어요.",
                "romanization": "Ga: Dara ssineun olhae sowoni mwoyeyo? Na: Jeoneun doneul mani beolmyeon jokesseoyo.",
                "tamilMeaning": "அ: தாரா அவர்களே, இந்த ஆண்டு விருப்பம் என்ன? ஆ: நான் பணம் நிறையச் சம்பாதித்தால் நன்றாக இருக்கும்.",
                "source": "textbook",
                "sourcePage": 291,
            },
        ],
        "tipTamil": "‘-(으)면 좋겠다’는 விருப்பத்தைச் சொல்லும் polite வடிவம்; 일상 உரையாடலில் ‘-(으)면 좋겠어요’ என்று அடிக்கடிப் பயன்படும். ‘இந்த ஆண்டு விருப்பம் என்ன?’ என்ற கேள்விக்குப் பதிலாகவும் இந்த வடிவத்தைப் பயன்படுத்தலாம்.",
        "sourcePages": [291],
    },
]

source_limitations = [
    "Tracks 313, 314, 315, 316, and 317 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. The conversation completions, sentence and conversation completions, the pay stub matching exercise, the conversation questions, the speaking prompts, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Related words in the blue strips on pages 287 and 290 are printed without pictures, so their flashcards show the printed lines.",
    "Printed English is kept exactly as printed, including ‘Can read and understand read pay stubs.’ in the objectives on page 286, ‘total deductible’ for 공제액 합계 on the page 290 pay stub, and the Tip box wording on page 290.",
    "The pay stub table in Reading question 3 on page 294 differs from the page 290 pay stub above it, for example 휴일 근로 수당 179,640 and 지급액 합계 2,606,600. Each table is transcribed as printed on its own page.",
    "In Reading question 1, the underlined parts differ by option. The sentences are transcribed as printed; the underlining is visible in the source scan.",
    "The names 칼로, 직원, 닛차난, and 마두 are printed in Korean only. The English forms ‘Carlo’, ‘official’, ‘Nichanan’, and ‘Madhu’ used for the dialogue speakers are learner support, although Madhu and Nichanan also appear in the printed English.",
    "The Tip box on page 290 introduces 에 대해서; its Korean sentence and printed English are transcribed in the source-book sidecar but it is not added as a separate grammar lesson.",
    "Tamil translations, romanization, grammar explanations, and all flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 58,
    "slug": "chapter-58",
    "title": "근로기준법",
    "englishTitle": "Labor Standards Act",
    "description": "Learn working-condition words from the standard labor contract and pay stub words, how to say ‘not only … but also …’ with 뿐만 아니라, how to say ‘I hope …’ with -(으)면 좋겠다, and what the standard labor contract covers.",
    "heroImage": "/images/chapter-58/hero-labor-standards-act.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "일이 많을 때는 기본 근무시간뿐만 아니라 야간이나 휴일에도 일할 수 있어요.",
        "romanization": "Iri maneul ttaeneun gibon geunmusiganppunman anira yaganna hyuiledo ilhal su isseoyo.",
        "tamilMeaning": "வேலை அதிகமாகும்போது அடிப்படை வேலை நேரம் மட்டுமல்லாமல் இரவிலோ விடுமுறை நாளிலோ கூட வேலை செய்யலாம்.",
        "englishMeaning": "When there is a lot of work, I can work not only during basic working hours but also at night or on holidays.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 286–295",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 286–295. The source-book sidecar preserves the opener and objectives, the twelve working-condition pictures and related-word strip with their unanswered conversation exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the page 290 pay stub table with its related-word strip, the 에 대해서 tip box, and its unanswered matching exercise, the useful expression, the standard labor contract culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(286, 296)),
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
COMPLETE_AS_EXAMPLE = text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_COMPLETE_AS_EXAMPLE = text("그림을 보고 [보기]와 같이 대화를 완성하세요.", "Look at the pictures and complete the conversations as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch58-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 286,
    text("근로기준법", "Labor Standards Act", learnerTamil="தொழிலாளர் தரநிலைச் சட்டம்"),
    [
        block("chapter-opening", "chapter-intro", text("근로기준법", "Labor Standards Act", learnerTamil="தொழிலாளர் தரநிலைச் சட்டம்"), 1, 286,
            illustration=illustration("hero-labor-standards-act.webp", "Printed page 286 Chapter 58 opener showing two construction workers in hard hats and safety vests looking at a tablet, plus two speech bubbles about working hours beyond the standard labor contract."),
            paragraphs=[
                text("문법: 뿐만 아니라 · -(으)면 좋겠다", learnerEnglish="Grammar: 뿐만 아니라 · -(으)면 좋겠다", learnerTamil="இலக்கணம்: 뿐만 아니라 · -(으)면 좋겠다"),
                text("근로 조건 관련 어휘", "Vocabulary Related to Working Conditions", learnerTamil="வேலை நிலைமைகள் தொடர்பான சொற்கள்"),
                text("급여 명세서 관련 어휘", "Vocabulary Related to Pay Stubs", learnerTamil="சம்பளச் சீட்டு தொடர்பான சொற்கள்"),
                text("문화와 정보: 표준근로계약서", "Culture & Information: Standard Labor Contract", learnerTamil="கலாச்சாரமும் தகவலும்: நிலையான தொழிலாளர் ஒப்பந்தம்"),
            ],
            examples=[
                text("표준근로계약서에 있는 근무시간에만 일을 하면 돼요?", learnerEnglish="Do I only need to work during the working hours in the standard labor contract?", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்தின் வேலை நேரத்தில் மட்டும் வேலை செய்தால் போதுமா?"),
                text("일이 많을 때는 기본 근무시간뿐만 아니라 야간이나 휴일에도 일할 수 있어요.", learnerEnglish="When there is a lot of work, I can work not only during basic working hours but also at night or on holidays.", learnerTamil="வேலை அதிகமாகும்போது அடிப்படை வேலை நேரம் மட்டுமல்லாமல் இரவிலோ விடுமுறை நாளிலோ கூட வேலை செய்யலாம்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 286,
            paragraphs=[
                text("표준근로계약서의 근로 조건에 대해 묻고 대답할 수 있다.", "Can ask and answer questions related to working conditions of the standard labor contract.", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்தின் வேலை நிலைமைகள் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
                text("급여 명세서를 보고 이해할 수 있다.", "Can read and understand read pay stubs.", learnerTamil="சம்பளச் சீட்டைப் பார்த்து விளங்கிக்கொள்ள முடியும்."),
            ]),
    ]))

pages.append(page(2, 287,
    text("어휘 1 · 근로 조건 관련 어휘", "VOCABULARY 1 · Working Conditions", learnerTamil="சொற்கள் 1 · வேலை நிலைமைகள்"),
    [
        block("working-conditions", "vocabulary", text("근로 조건 관련 어휘", "Working Conditions", learnerTamil="வேலை நிலைமைகள் தொடர்பான சொற்கள்"), 2, 287,
            illustration=illustration("vocabulary/working-conditions.webp", "Printed page 287 twelve pictured working-condition words, from a standard labor contract and a 9:00–6:00 clock to room and board and bearing a cost."),
            vocabularyIds=vocabulary_ids(1, 12)),
        block("working-conditions-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 287,
            source_note="The blue strip below the pictures contains six related words in two lines.",
            vocabularyIds=vocabulary_ids(13, 18)),
        block("working-conditions-conversations-practice", "activity", text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 2, 287,
            illustration=illustration("practice/working-conditions-conversations.webp", "Printed page 287 word bank of 근로 조건, 수습 기간, 계약 기간, 임금 지급일, and four unanswered conversations."),
            activities=[activity("working-conditions-conversations", "open-response",
                text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("근로 조건 · 수습 기간 · 계약 기간 · 임금 지급일", learnerEnglish="working conditions · probationary period · contract period · payday", learnerTamil="வேலை நிலைமைகள் · பயிற்சிக் காலம் · ஒப்பந்தக் காலம் · ஊதியம் வழங்கும் நாள்"),
                ],
                questions=[
                    question("working-conditions-conversation-1", text(f"가: 월급이 언제 들어와요?\n나: 표준근로계약서에서 {BLANK}을 확인해 보세요.", learnerEnglish=f"A: When does the salary come in?\nB: Check {BLANK} in the standard labor contract.", learnerTamil=f"அ: மாதச் சம்பளம் எப்போது வரும்?\nஆ: நிலையான தொழிலாளர் ஒப்பந்தத்தில் {BLANK}-ஐப் பாருங்கள்.")),
                    question("working-conditions-conversation-2", text(f"가: 언제까지 이 회사에서 일할 수 있어요?\n나: 표준근로계약서에 있는 {BLANK}까지 할 수 있어요.", learnerEnglish=f"A: Until when can I work at this company?\nB: I can work until the {BLANK} in the standard labor contract.", learnerTamil=f"அ: இந்த நிறுவனத்தில் எதுவரை வேலை செய்யலாம்?\nஆ: நிலையான தொழிலாளர் ஒப்பந்தத்திலுள்ள {BLANK} வரை வேலை செய்யலாம்.")),
                    question("working-conditions-conversation-3", text(f"가: 표준근로계약서에 있는 것보다 월급이 적게 들어온 것 같아요.\n나: 지금 일을 배우는 {BLANK}이라서 그래요.", learnerEnglish=f"A: I think less salary came in than in the standard labor contract.\nB: That's because it's the {BLANK} while learning the job now.", learnerTamil=f"அ: நிலையான தொழிலாளர் ஒப்பந்தத்திலுள்ளதைவிட மாதச் சம்பளம் குறைவாக வந்ததுபோலத் தெரிகிறது.\nஆ: இப்போது வேலை கற்றுக்கொள்ளும் {BLANK} என்பதால் அப்படி.")),
                    question("working-conditions-conversation-4", text(f"가: 표준근로계약서를 잘 확인해 봤어요?\n나: 네, {BLANK}이 좋아요. 업무 내용과 임금 모두 마음에 들어요.", learnerEnglish=f"A: Did you check the standard labor contract carefully?\nB: Yes, the {BLANK} is good. I like both the job duties and the payment.", learnerTamil=f"அ: நிலையான தொழிலாளர் ஒப்பந்தத்தை நன்றாகப் பார்த்தீர்களா?\nஆ: ஆம், {BLANK} நன்றாக உள்ளது. வேலை விவரமும் ஊதியமும் இரண்டுமே பிடித்திருக்கிறது.")),
                ],
                note="All four printed answer lines remain empty.")]),
    ]))

pages.append(page(3, 288,
    text("문법 1 · 뿐만 아니라", "GRAMMAR 1 · 뿐만 아니라", learnerTamil="இலக்கணம் 1 · 뿐만 아니라"),
    [
        block("ppunman-anira-grammar", "grammar", text(korean="뿐만 아니라", learnerEnglish="Grammar: 뿐만 아니라", learnerTamil="‘…மட்டுமல்லாமல்…’ என்ற 뿐만 아니라"), 3, 288,
            illustration=illustration("grammar/ppunman-anira-pattern.webp", "Printed page 288 explanation of 뿐만 아니라 in Korean and English with four examples and two unanswered exercises."),
            paragraphs=[
                text("‘뿐만 아니라’는 명사와 결합하여 앞의 말에 제한되지 않고 그것에 더하여 다른 것이 또 있음을 나타낸다.", "‘뿐만 아니라’ is combined with a noun to indicate that something isn't limited to that single noun, but also goes beyond to include other things.", learnerTamil="‘뿐만 아니라’ பெயர்ச்சொல்லுடன் சேர்ந்து, முந்தைய சொல்லுடன் மட்டும் நிற்காமல், அதனுடன் வேறும் உள்ளது என்று காட்டுகிறது."),
                text("※ 동사, 형용사와 함께 사용할 때에는 ‘-(으)ㄹ 뿐만 아니라’를 붙인다.", "When used with verbs and adjectives it takes the form ‘-(으)ㄹ 뿐만 아니라’.", learnerTamil="※ வினைச்சொல், பண்புச்சொல்லுடன் பயன்படுத்தும்போது ‘-(으)ㄹ 뿐만 아니라’ என்ற வடிவம் சேர்க்கப்படுகிறது."),
            ],
            examples=[
                text("표준근로계약서를 쓸 때 임금뿐만 아니라 업무 내용도 잘 확인해야 돼요.", learnerEnglish="When writing the standard labor contract, you must check not only the payment but also the job duties carefully.", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்தை எழுதும்போது ஊதியம் மட்டுமல்லாமல் வேலை விவரத்தையும் நன்றாகப் பார்க்க வேண்டும்."),
                text("저는 호텔에서뿐만 아니라 자동차 부품 공장에서도 일한 적이 있어요.", learnerEnglish="I have worked not only at a hotel but also at an auto parts factory.", learnerTamil="நான் ஹோட்டலில் மட்டுமல்லாமல் வாகன உதிரிபாகத் தொழிற்சாலையிலும் வேலை செய்த அனுபவம் உள்ளது."),
                text("외국인 근로자들은 제조업뿐만 아니라 건설업, 농·축산업 등 다양한 업종에서 일하고 있어요.", learnerEnglish="Foreign workers work in various industries, not only manufacturing but also construction, agriculture, and livestock farming.", learnerTamil="வெளிநாட்டுத் தொழிலாளர்கள் உற்பத்தி மட்டுமல்லாமல் கட்டுமானம், விவசாயம்·கால்நடை உட்படப் பல்வேறு தொழில் வகைகளில் வேலை செய்கிறார்கள்."),
                text("우리 회사 기숙사는 시설이 좋을 뿐만 아니라 깨끗해요.", learnerEnglish="Our company's dormitory not only has good facilities but is also clean.", learnerTamil="எங்கள் நிறுவன விடுதி வசதிகள் நன்றாக இருப்பதுமட்டுமல்லாமல் சுத்தமாகவும் உள்ளது."),
            ]),
        block("ppunman-anira-sentences-practice", "activity", COMPLETE_AS_EXAMPLE, 3, 288,
            illustration=illustration("practice/ppunman-anira-sentences.webp", "Printed page 288 completed example sentence about 업종 and 업무 내용, and four unanswered sentence completions with paired options."),
            examples=[
                text("표준근로계약서를 보면 하게 될 일의 업종뿐만 아니라 업무 내용도 알 수 있어요. (업종 / 업무 내용)", learnerEnglish="If you look at the standard labor contract, you can know not only the industry of the work you'll do but also the job duties. (industry / job duties)", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்தைப் பார்த்தால் செய்யும் வேலையின் தொழில் வகை மட்டுமல்லாமல் வேலை விவரமும் தெரியும். (தொழில் வகை / வேலை விவரம்)"),
            ],
            activities=[activity("ppunman-anira-sentence-completion", "open-response", COMPLETE_AS_EXAMPLE,
                questions=[
                    question("ppunman-anira-sentence-1", text(f"(1) 일이 많아서 {BLANK}도 해야 될 것 같아요. (야간 근무 / 휴일 근무)", learnerEnglish=f"(1) There's a lot of work, so I think I have to do {BLANK} too. (night work / holiday work)", learnerTamil=f"(1) வேலை அதிகமாக இருப்பதால் {BLANK} கூடச் செய்ய வேண்டியிருக்கும். (இரவு வேலை / விடுமுறை நாள் வேலை)")),
                    question("ppunman-anira-sentence-2", text(f"(2) 고용허가제로 취업하기 위해서는 {BLANK}도 봐야 돼요. (한국어능력시험(EPS-TOPIK) / 기능 시험)", learnerEnglish=f"(2) To get a job through the Employment Permit System, I have to take {BLANK} too. (EPS-TOPIK / skills test)", learnerTamil=f"(2) EPS மூலம் வேலை பெற, {BLANK} கூட எழுத வேண்டும். (EPS-TOPIK / திறன் தேர்வு)")),
                    question("ppunman-anira-sentence-3", text(f"(3) 회사에서 직원들에게 {BLANK}도 제공해 준다고 해요. (기숙사 / 점심 식사)", learnerEnglish=f"(3) The company says it will also provide employees with {BLANK}. (dormitory / lunch)", learnerTamil=f"(3) நிறுவனம் ஊழியர்களுக்கு {BLANK} கூட வழங்கும் என்று சொல்கிறார்கள். (விடுதி / மதிய உணவு)")),
                    question("ppunman-anira-sentence-4", text(f"(4) 사전 취업 교육에서 {BLANK}도 받아요. (한국어 교육 / 산업안전 교육)", learnerEnglish=f"(4) In pre-employment training, I also receive {BLANK}. (Korean language training / industrial safety training)", learnerTamil=f"(4) வேலைக்கு முந்தைய பயிற்சியில் {BLANK} கூடப் பெறுகிறேன். (கொரிய மொழிப் பயிற்சி / தொழில் பாதுகாப்புப் பயிற்சி)")),
                ],
                note="The printed example sentence is complete; the other four answer lines remain empty.")]),
        block("ppunman-anira-conversations-practice", "activity", PICTURE_COMPLETE_AS_EXAMPLE, 3, 288,
            illustration=illustration("practice/ppunman-anira-conversations.webp", "Printed page 288 completed example conversation about colleagues and bosses liking 아궁 씨, and three picture conversations to complete."),
            examples=[
                text("가: 동료들이 아궁 씨를 좋아하지요?\n나: 동료들뿐만 아니라 상사들도 아궁 씨를 좋아해요.", learnerEnglish="A: Your colleagues like you, right?\nB: Not only your colleagues, your bosses like you too.", learnerTamil="அ: சக ஊழியர்கள் அகுங் அவர்களை விரும்புகிறார்கள் அல்லவா?\nஆ: சக ஊழியர்கள் மட்டுமல்லாமல் மேலாளர்களும் அகுங் அவர்களை விரும்புகிறார்கள்."),
            ],
            activities=[activity("ppunman-anira-conversation-completion", "open-response", PICTURE_COMPLETE_AS_EXAMPLE,
                questions=[
                    question("ppunman-anira-conversation-1", text(f"가: 니퍼만 가져오면 될까요?\n나: {BLANK}.", learnerEnglish=f"A: Is it okay to bring only the nippers?\nB: {BLANK}.", learnerTamil=f"அ: இடுக்கியை மட்டும் கொண்டுவந்தால் போதுமா?\nஆ: {BLANK}.")),
                    question("ppunman-anira-conversation-2", text(f"가: 작업장의 냄새가 심하지요?\n나: {BLANK}.", learnerEnglish=f"A: The smell at the workplace is strong, isn't it?\nB: {BLANK}.", learnerTamil=f"அ: பணியிடத்தின் வாசனை கடுமையாக உள்ளது அல்லவா?\nஆ: {BLANK}.")),
                    question("ppunman-anira-conversation-3", text(f"가: 위생모를 꼭 써야 돼요?\n나: {BLANK}.", learnerEnglish=f"A: Do I have to wear a hygiene cap?\nB: {BLANK}.", learnerTamil=f"அ: சுகாதாரத் தொப்பியைக் கண்டிப்பாக அணிய வேண்டுமா?\nஆ: {BLANK}.")),
                ],
                note="The printed example conversation is complete; the other three answer lines remain empty. The pictures show nippers and a wrench, a smelly workplace, and a hygiene cap and mask.")]),
    ]))

pages.append(page(4, 289,
    text("대화 1 · 발음", "CONVERSATION 1 · PRONUNCIATION", learnerTamil="உரையாடல் 1 · உச்சரிப்பு"),
    [
        block("probationary-period", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 289,
            source_note="Printed audio track 313; no playable recording was supplied or found.",
            illustration=illustration("conversation/probationary-period.webp", "Printed page 289 phone conversation between Carlo and an official about the probationary period and working hours, with a photo of a worker on the phone."),
            audio=unavailable_audio(313),
            dialogue=[
                turn("칼로", "Carlo", "여보세요? 제가 어제 표준근로계약서를 받았는데 궁금한 게 있어요. ‘수습 기간’이 뭐예요?", "Hello? I received the standard labor contract yesterday, but I have some questions. What is the probationary period?", "வணக்கம்? நேற்று நிலையான தொழிலாளர் ஒப்பந்தத்தைப் பெற்றேன், ஆனால் கேள்விகள் உள்ளன. ‘பயிற்சிக் காலம்’ என்றால் என்ன?"),
                turn("직원", "official", "수습 기간은 일이 익숙해질 때까지 일을 배우는 기간이에요. 그 기간 동안에는 월급의 90%를 받게 돼요.", "The probationary period is the time in which you are learning how to do your job until you become accustomed to it. During this time, you'll receive 90% of your salary.", "பயிற்சிக் காலம் என்பது வேலை பழகும் வரை வேலையைக் கற்கும் காலம். அந்தக் காலத்தில் மாதச் சம்பளத்தின் 90% கிடைக்கும்."),
                turn("칼로", "Carlo", "그렇군요. 궁금한 게 하나 더 있는데요. 표준근로계약서에 있는 근로 시간에만 일을 하면 되는 거예요?", "I see. I have another question. Do I only need to work during the hours specified in the standard labor contract?", "அப்படியா. இன்னொரு கேள்வி உள்ளது. நிலையான தொழிலாளர் ஒப்பந்தத்திலுள்ள வேலை நேரத்தில் மட்டும் வேலை செய்தால் போதுமா?"),
                turn("직원", "official", "네. 그런데 일이 많으면 기본 근로 시간뿐만 아니라 야간이나 휴일에도 일할 수 있어요.", "Yes, but if there's a lot of work, you may have to work not only during regular working hours but also at night or on holidays.", "ஆம். ஆனால் வேலை அதிகமானால் அடிப்படை வேலை நேரம் மட்டுமல்லாமல் இரவிலோ விடுமுறை நாளிலோ கூட வேலை செய்யலாம்."),
                turn("칼로", "Carlo", "아, 그래요? 야간 근무나 휴일 근무가 많아요?", "Oh, really? Is there often work at nights or on holidays?", "ஓ, அப்படியா? இரவு வேலையோ விடுமுறை நாள் வேலையோ அடிக்கடி உண்டா?"),
                turn("직원", "official", "그건 사업장마다 달라요. 야간이나 휴일에 일하면 추가로 수당을 받을 수 있어요.", "That depends on the workplace. If you work at night or on holidays, you'll receive extra pay.", "அது பணியிடத்தைப் பொறுத்தது. இரவிலோ விடுமுறை நாளிலோ வேலை செய்தால் கூடுதல் படி கிடைக்கும்."),
            ]),
        block("probationary-period-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 289,
            illustration=illustration("practice/probationary-period-answer-me.webp", "Printed page 289 two unanswered comprehension questions about the probationary period and working hours."),
            activities=[activity("probationary-period-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("probationary-period-question-1", text("수습 기간이 뭐예요?", "What is the probationary period?", learnerTamil="பயிற்சிக் காலம் என்றால் என்ன?")),
                    question("probationary-period-question-2", text("표준근로계약서에 있는 근로 시간에만 일을 해요?", "Do workers only work during the hours specified in the standard labor contract?", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்திலுள்ள வேலை நேரத்தில் மட்டுமே வேலை செய்கிறார்களா?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("workplace-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 289,
            illustration=illustration("practice/workplace-speaking.webp", "Printed page 289 drawing of signing a contract, two speaking cue sets, and a completed sample dialogue about the workplace and job duties in the contract."),
            examples=[text("가: 어디에서 무슨 일을 하게 됩니까?\n나: 표준근로계약서에 근로 장소뿐만 아니라 업무 내용도 나와 있으니 잘 읽어 보세요.\n가: 네, 알겠습니다.", learnerEnglish="A: Where will you work and what will you do there?\nB: The standard labor contract lists not only the workplace but also the job duties, so please read it carefully.\nA: Yes, I understand.", learnerTamil="அ: எங்கே என்ன வேலை செய்யும்படி ஆகும்?\nஆ: நிலையான தொழிலாளர் ஒப்பந்தத்தில் பணியிடம் மட்டுமல்லாமல் வேலை விவரமும் உள்ளது, நன்றாகப் படித்துப் பாருங்கள்.\nஅ: சரி, புரிந்தது.")],
            activities=[activity("workplace-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("어디에서 무슨 일을 하게 되다, 근로 장소, 업무 내용", learnerEnglish="come to work somewhere doing something, workplace, job duties", learnerTamil="எங்கே என்ன வேலை செய்யும்படி ஆதல், பணியிடம், வேலை விவரம்"),
                    text("임금은 언제 어떻게 지급되다, 임금 지급일, 지급 방법", learnerEnglish="when and how the payment is made, payday, payment method", learnerTamil="ஊதியம் எப்போது எப்படி வழங்கப்படுதல், ஊதியம் வழங்கும் நாள், வழங்கும் முறை"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("sai-siot-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 289,
            source_note="Printed audio track 314; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/sai-siot-tensing.webp", "Printed page 289 pronunciation rule for tense consonants when a 사이시옷 is followed by a word beginning with ㄱ, ㄷ, ㅂ, ㅅ, or ㅈ, with four example words."),
            audio=unavailable_audio(314),
            paragraphs=[
                text("‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’로 시작하는 낱말 앞에 사이시옷이 올 때는 이들 자음을 된소리로 발음한다.", "When the inserted ‘ㅅ’ is followed by a word beginning with ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ,’ they are pronounced as tense consonants.", learnerTamil="‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ என்று தொடங்கும் சொல்லுக்கு முன் 사이시옷(ㅅ)이 வரும்போது, இந்த மெய்கள் வலிமையான (된소리) ஒலியாக உச்சரிக்கப்படுகின்றன."),
            ],
            examples=[
                text("(1) 넷가[내까/낸까] · 콧등[코똥/콜똥]", learnerEnglish="(1) 넷가 [naekka/naenkka] · bridge of the nose [kottong/koltong]", learnerTamil="(1) 넷가 [내까/낸까] · மூக்குப் பாலம் [코똥/콜똥]"),
                text("(2) 햇살[해쌀/핸쌀] · 벳속[배쏙/밴쏙]", learnerEnglish="(2) sunlight [haessal/haenssal] · inside [baessok/baenssok]", learnerTamil="(2) 햇살[해쌀/핸쌀] · உள்புறம் [배쏙/밴쏙]"),
            ]),
    ]))

pages.append(page(5, 290,
    text("어휘 2 · 급여 명세서 관련 어휘", "VOCABULARY 2 · Pay Stubs", learnerTamil="சொற்கள் 2 · சம்பளச் சீட்டு"),
    [
        block("pay-stub", "vocabulary", text("급여 명세서 관련 어휘", "Pay Stubs", learnerTamil="சம்பளச் சீட்டு தொடர்பான சொற்கள்"), 5, 290,
            illustration=illustration("vocabulary/pay-stub.webp", "Printed page 290 a sample pay stub for 마두 dated 2025-02-15, listing base pay, overtime, night and holiday allowances, a bonus, and tax, pension, and insurance deductions, ending with net pay."),
            paragraphs=[
                text("급여 명세서 (pay stub) · 지급일: 2025-02-15 · 성명: 마두 · 사번/직급: 2361/사원 · 부서: 생산부 · 은행: 한국은행 · 계좌 번호: 123-4567-8989890", learnerEnglish="pay stub · payday: 2025-02-15 · name: Madhu · employee no./position: 2361/employee · department: production · bank: Bank of Korea · account number: 123-4567-8989890", learnerTamil="சம்பளச் சீட்டு · வழங்கிய நாள்: 2025-02-15 · பெயர்: மாது · ஊழியர் எண்/பதவி: 2361/ஊழியர் · துறை: உற்பத்தி · வங்கி: கொரிய வங்கி · கணக்கு எண்: 123-4567-8989890"),
                text("지급 내역 (details of payment) · 지급액 (payment amount) · 공제 내역 (deduction details) · 공제액 (deduction amount)", learnerEnglish="details of payment · payment amount · deduction details · deduction amount", learnerTamil="வழங்கல் விவரம் · வழங்கிய தொகை · பிடித்த விவரம் · பிடித்த தொகை"),
                text("기본급 (base pay): 2,060,740 · 소득세 (income tax): 21,450", learnerEnglish="base pay: 2,060,740 · income tax: 21,450", learnerTamil="அடிப்படைச் சம்பளம்: 2,060,740 · வருமான வரி: 21,450"),
                text("연장 근로 수당 (overtime pay): 179,640 · 주민세 (resident tax): 2,140", learnerEnglish="overtime pay: 179,640 · resident tax: 2,140", learnerTamil="மிகை நேரப் படி: 179,640 · குடியிருப்பு வரி: 2,140"),
                text("야간 근로 수당 (night work allowance): 266,220 · 국민연금 (national pension): 92,730", learnerEnglish="night work allowance: 266,220 · national pension: 92,730", learnerTamil="இரவு நேரப் படி: 266,220 · தேசிய ஓய்வூதியம்: 92,730"),
                text("휴일 근로 수당 (holiday pay): 354,960 · 건강보험 (health insurance): 73,050", learnerEnglish="holiday pay: 354,960 · health insurance: 73,050", learnerTamil="விடுமுறை நாள் படி: 354,960 · உடல்நலக் காப்பீடு: 73,050"),
                text("식대 (meal expense): (blank) · 고용보험 (employment insurance): 18,540", learnerEnglish="meal expense: (blank) · employment insurance: 18,540", learnerTamil="உணவுப் படி: (வெற்றிடம்) · வேலைவாய்ப்புக் காப்பீடு: 18,540"),
                text("상여금 (bonus): 100,000 · 연말정산 환급 (year-end tax refund): -142,670", learnerEnglish="bonus: 100,000 · year-end tax refund: -142,670", learnerTamil="போனஸ்: 100,000 · ஆண்டு இறுதி வரி திருப்பம்: -142,670"),
                text("지급액 합계 (total payment): 2,961,560 · 공제액 합계 (total deductible): 65,240 · 실수령액 (net pay): 2,896,320", learnerEnglish="total payment: 2,961,560 · total deductible: 65,240 · net pay: 2,896,320", learnerTamil="வழங்கப்பட்ட மொத்தம்: 2,961,560 · பிடித்த மொத்தம்: 65,240 · உண்மையில் பெறுவது: 2,896,320"),
            ],
            vocabularyIds=vocabulary_ids(19, 33)),
        block("pay-stub-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 290,
            source_note="The blue strip beside the Tip box contains five related words in two lines. The Tip box introduces 에 대해서.",
            illustration=illustration("vocabulary/pay-stub-related-words.webp", "Printed page 290 blue strip with five related words and the Tip box explaining 에 대해서."),
            paragraphs=[
                text("에 대해서: 명사에 붙어 그 명사가 가리키는 대상을 말하거나 생각하는 대상으로 삼음을 나타낸다.", "‘에 대해서’ is used with a noun to indicate that the noun refers to an action is being done similar to ‘about’.", learnerTamil="에 대해서: பெயர்ச்சொல்லுடன் சேர்ந்து, அந்தப் பெயர் குறிக்கும் இலக்கைச் சொல்லவோ சிந்திக்கவோ பயன்படுவதைக் காட்டுகிறது."),
                text("예 근로 조건에 대해서 궁금한 게 있어요.", learnerEnglish="Example: I have something I'm curious about regarding the working conditions.", learnerTamil="எ.கா.: வேலை நிலைமைகள் பற்றித் தெரிந்துகொள்ள விரும்புவது உள்ளது."),
            ],
            vocabularyIds=vocabulary_ids(34, 38)),
        block("pay-stub-matching-practice", "activity", CONNECT_RELATED, 5, 290,
            illustration=illustration("practice/pay-stub-matching.webp", "Printed page 290 matching exercise connecting 소득세, 공제액, 실수령액, and 휴일 근로 수당 to description sentences, with no lines drawn."),
            activities=[activity("pay-stub-matching", "open-response", CONNECT_RELATED,
                prompt_items=[
                    text("(1) 소득세", learnerEnglish="(1) income tax", learnerTamil="(1) வருமான வரி"),
                    text("(2) 공제액", learnerEnglish="(2) deduction amount", learnerTamil="(2) பிடித்த தொகை"),
                    text("(3) 실수령액", learnerEnglish="(3) net pay", learnerTamil="(3) உண்மையில் பெறும் தொகை"),
                    text("(4) 휴일 근로 수당", learnerEnglish="(4) holiday pay", learnerTamil="(4) விடுமுறை நாள் படி"),
                ],
                questions=[
                    question("pay-stub-matching-a", text("급여에서 실제로 받는 금액", learnerEnglish="the amount actually received from the salary", learnerTamil="சம்பளத்தில் உண்மையில் பெறும் தொகை")),
                    question("pay-stub-matching-b", text("세금, 보험 등 급여에서 빼는 금액", learnerEnglish="amounts deducted from the salary, such as tax and insurance", learnerTamil="வரி, காப்பீடு போலச் சம்பளத்தில் பிடிக்கும் தொகை")),
                    question("pay-stub-matching-c", text("쉬는 날 일한 데 대해 추가로 지급되는 돈", learnerEnglish="money additionally paid for working on a day off", learnerTamil="விடுமுறை நாளில் வேலை செய்ததற்காகக் கூடுதலாக வழங்கப்படும் பணம்")),
                    question("pay-stub-matching-d", text("번 돈에 대해 내야 하는 세금", learnerEnglish="tax that must be paid on money earned", learnerTamil="சம்பாதித்த பணத்திற்குச் செலுத்த வேண்டிய வரி")),
                ],
                note="Connect each pay stub item on the left with its related sentence. No connections are marked in the source.")]),
    ]))

pages.append(page(6, 291,
    text("문법 2 · -(으)면 좋겠다", "GRAMMAR 2 · -(으)면 좋겠다", learnerTamil="இலக்கணம் 2 · -(으)면 좋겠다"),
    [
        block("eumyeon-joketda-grammar", "grammar", text(korean="-(으)면 좋겠다", learnerEnglish="Grammar: -(으)면 좋겠다", learnerTamil="‘…ஆனால் நன்றாக இருக்கும்’ என்ற -(으)면 좋겠다"), 6, 291,
            illustration=illustration("grammar/eumyeon-joketda-pattern.webp", "Printed page 291 explanation of -(으)면 좋겠다 in Korean and English with a final-consonant table, three examples, and two unanswered exercises."),
            paragraphs=[
                text("‘-(으)면 좋겠다’는 동사, 형용사에 붙여 어떤 일이 일어나거나 어떤 상태가 되기를 바랄 때 사용한다.", "‘-(으)면 좋겠다’ is attached to verbs and adjectives to express a hope or wish for something to happen or for a state to occur.", learnerTamil="‘-(으)면 좋겠다’ வினைச்சொல், பண்புச்சொல்லுடன் சேர்ந்து, ஒரு செயல் நடக்கவோ ஒரு நிலை ஏற்படவோ விரும்பும்போது பயன்படுத்தப்படுகிறது."),
                text("받침 ○ → -으면 좋겠다 (다듬다 → 다듬으면 좋겠다)", learnerEnglish="with final consonant → -으면 좋겠다 (다듬다 → 다듬으면 좋겠다)", learnerTamil="받침 ○ → -으면 좋겠다 (다듬다 → 다듬으면 좋겠다) — வேர் மெய்யெழுத்தில் முடிந்தால் -으면 좋겠다 சேர்க்கவும்."),
                text("받침 ×, 받침 ‘ㄹ’ → -면 좋겠다 (고치다 → 고치면 좋겠다 · 만들다 → 만들면 좋겠다)", learnerEnglish="without final consonant or with ‘ㄹ’ → -면 좋겠다 (고치다 → 고치면 좋겠다 · 만들다 → 만들면 좋겠다)", learnerTamil="받침 ×, 받침 ‘ㄹ’ → -면 좋겠다 (고치다 → 고치면 좋겠다 · 만들다 → 만들면 좋겠다) — வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -면 좋겠다 சேர்க்கவும்."),
            ],
            examples=[
                text("이번 주말에는 휴일 근무가 없으면 좋겠어요.", learnerEnglish="I hope there's no holiday work this weekend.", learnerTamil="இந்த வார இறுதியில் விடுமுறை நாள் வேலை இல்லாவிட்டால் நன்றாக இருக்கும்."),
                text("한국 회사에 취업하면 좋겠어요.", learnerEnglish="I hope I get a job at a Korean company.", learnerTamil="கொரிய நிறுவனத்தில் வேலை கிடைத்தால் நன்றாக இருக்கும்."),
                text("가: 다라 씨는 올해 소원이 뭐예요? 나: 저는 돈을 많이 벌면 좋겠어요.", learnerEnglish="A: Dara, what's your wish this year?\nB: I hope I earn a lot of money.", learnerTamil="அ: தாரா அவர்களே, இந்த ஆண்டு விருப்பம் என்ன?\nஆ: நான் பணம் நிறையச் சம்பாதித்தால் நன்றாக இருக்கும்."),
            ]),
        block("eumyeon-joketda-sentences-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 6, 291,
            illustration=illustration("practice/eumyeon-joketda-sentences.webp", "Printed page 291 word bank of 오다, 맑다, 가깝다, 합격하다, 건강해지다, a completed example sentence, and four unanswered completions."),
            examples=[
                text("사장님이 편찮으세요. 사장님이 건강해지시면 좋겠어요.", learnerEnglish="The boss is ill. I hope the boss gets healthy.", learnerTamil="முதலாளி உடல் நலமில்லாமல் உள்ளார். முதலாளி குணமடைந்தால் நன்றாக இருக்கும்."),
            ],
            activities=[activity("eumyeon-joketda-sentence-completion", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("오다 · 맑다 · 가깝다 · 합격하다 · 건강해지다", learnerEnglish="come · be clear (weather) · be close · pass · become healthy", learnerTamil="வருதல் · தெளிவாக இருத்தல் · அருகில் இருத்தல் · தேறுதல் · குணமடைதல்"),
                ],
                questions=[
                    question("eumyeon-joketda-sentence-1", text(f"(1) 생활비가 떨어졌어요. 월급날이 빨리 {BLANK}.", learnerEnglish=f"(1) My living expenses ran out. I hope payday comes quickly.", learnerTamil=f"(1) வாழ்க்கைச் செலவு தீர்ந்துவிட்டது. சம்பள நாள் சீக்கிரம் {BLANK}.")),
                    question("eumyeon-joketda-sentence-2", text(f"(2) 다음 달에 한국어능력시험(EPS-TOPIK)이 있어요. 시험에 {BLANK}.", learnerEnglish=f"(2) There's an EPS-TOPIK next month. I hope I pass the test.", learnerTamil=f"(2) அடுத்த மாதம் EPS-TOPIK உள்ளது. தேர்வில் {BLANK}.")),
                    question("eumyeon-joketda-sentence-3", text(f"(3) 집이 회사에서 멀어서 불편해요. 집이 회사에서 {BLANK}.", learnerEnglish=f"(3) My home is far from the company, so it's inconvenient. I hope my home is close to the company.", learnerTamil=f"(3) வீடு நிறுவனத்திலிருந்து தொலைவில் இருப்பதால் சிரமம். வீடு நிறுவனத்திற்கு {BLANK}.")),
                    question("eumyeon-joketda-sentence-4", text(f"(4) 이번 주에 콘크리트 타설 작업을 해야 돼요. 날씨가 {BLANK}.", learnerEnglish=f"(4) I have to do concrete pouring work this week. I hope the weather is clear.", learnerTamil=f"(4) இந்த வாரம் கான்கிரீட் ஊற்றும் வேலை செய்ய வேண்டும். வானிலை {BLANK}.")),
                ],
                note="The printed example sentence is complete; the other four answer lines remain empty.")]),
        block("eumyeon-joketda-conversations-practice", "activity", COMPLETE_AS_EXAMPLE, 6, 291,
            illustration=illustration("practice/eumyeon-joketda-conversations.webp", "Printed page 291 completed example conversation about working at a furniture company, and four unanswered conversations to complete."),
            examples=[
                text("가: 한국에 가면 어디에서 일하고 싶어요?\n나: 고향에서 가구 만드는 일을 했으니까 가구 회사에서 일하면 좋겠어요.", learnerEnglish="A: If you go to Korea, where do you want to work?\nB: I made furniture back home, so I hope I can work at a furniture company.", learnerTamil="அ: கொரியாவுக்குப் போனால் எங்கே வேலை செய்ய விரும்புகிறீர்கள்?\nஆ: சொந்த ஊரில் தளபாடம் செய்யும் வேலை செய்ததால் தளபாட நிறுவனத்தில் வேலை செய்தால் நன்றாக இருக்கும்."),
            ],
            activities=[activity("eumyeon-joketda-conversation-completion", "open-response", COMPLETE_AS_EXAMPLE,
                questions=[
                    question("eumyeon-joketda-conversation-1", text(f"가: 월급이 올라서 고향에 돈을 더 보낼 수 있게 됐어요.\n나: 좋겠어요. 저도 {BLANK}.", learnerEnglish=f"A: My salary went up, so I can send more money home.\nB: That would be nice. I hope {BLANK} too.", learnerTamil=f"அ: சம்பளம் உயர்ந்ததால் சொந்த ஊருக்குப் பணம் அதிகம் அனுப்ப முடியும்.\nஆ: நன்றாக இருக்கும். நானும் {BLANK}.")),
                    question("eumyeon-joketda-conversation-2", text(f"가: 휴가 때 하고 싶은 일이 있어요?\n나: 가족을 만나러 고향에 {BLANK}.", learnerEnglish=f"A: Is there something you want to do during your vacation?\nB: I hope to go home to meet my family.", learnerTamil=f"அ: விடுமுறையில் செய்ய விரும்புவது உண்டா?\nஆ: குடும்பத்தைச் சந்திக்கச் சொந்த ஊருக்கு {BLANK}.")),
                    question("eumyeon-joketda-conversation-3", text(f"가: 회사와 계약을 연장해서 한국에서 계속 일할 수 있을 것 같아요.\n나: 그래요? 축하해요. 저도 한국에서 {BLANK}.", learnerEnglish=f"A: I think I can extend my contract with the company and keep working in Korea.\nB: Really? Congratulations. I hope I can {BLANK} in Korea too.", learnerTamil=f"அ: நிறுவனத்துடன் ஒப்பந்தத்தை நீட்டித்துக் கொரியாவில் தொடர்ந்து வேலை செய்யலாம் என்று தெரிகிறது.\nஆ: அப்படியா? வாழ்த்துக்கள். நானும் கொரியாவில் {BLANK}.")),
                    question("eumyeon-joketda-conversation-4", text(f"가: 이제 회사 일에 익숙해졌어요?\n나: 아니요, 아직 실수를 많이 해요. 빨리 회사 일에 {BLANK}.", learnerEnglish=f"A: Are you used to the company work now?\nB: No, I still make many mistakes. I hope to get used to the company work quickly.", learnerTamil=f"அ: இப்போது நிறுவன வேலைக்குப் பழகிவிட்டீர்களா?\nஆ: இல்லை, இன்னும் தவறுகள் அதிகம் செய்கிறேன். நிறுவன வேலைக்குச் சீக்கிரம் {BLANK}.")),
                ],
                note="The printed example conversation is complete; the other four answer lines remain empty.")]),
    ]))

pages.append(page(7, 292,
    text("대화 2 · 유용한 표현", "CONVERSATION 2 · USEFUL EXPRESSION", learnerTamil="உரையாடல் 2 · பயனுள்ள சொற்றொடர்"),
    [
        block("more-salary-this-month", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 292,
            source_note="Printed audio track 315; no playable recording was supplied or found.",
            illustration=illustration("conversation/more-salary-this-month.webp", "Printed page 292 conversation between Nichanan and Madhu about a higher salary this month, with a photo of a worker receiving an envelope."),
            audio=unavailable_audio(315),
            dialogue=[
                turn("닛차난", "Nichanan", "마두 씨, 통장 확인해 봤어요? 저는 이번 달 월급이 조금 많이 들어온 것 같아요.", "Madhu, did you check your bank account? It seems I got a bit more salary this month.", "மாது அவர்களே, வங்கிக் கணக்கைப் பார்த்தீர்களா? இந்த மாதம் எனக்குச் சம்பளம் கொஞ்சம் அதிகமாக வந்ததுபோலத் தெரிகிறது."),
                turn("마두", "Madhu", "표준근로계약서에서 본 금액과 달랐지요? 곧 설날이라서 상여금이 나와서 그래요.", "Was the amount different from what you saw in the standard labor contract? It's because you received a holiday bonus with the Lunar New Year coming up.", "நிலையான தொழிலாளர் ஒப்பந்தத்தில் பார்த்த தொகையிலிருந்து வேறுபட்டதா? விரைவில் சந்திரன் புத்தாண்டு என்பதால் போனஸ் வந்ததால் அப்படி."),
                turn("닛차난", "Nichanan", "아, 그렇군요. 전 갑자기 월급이 많이 들어와서 놀랐어요.", "Oh, I see. I was surprised because my salary suddenly increased.", "ஓ, அப்படியா. திடீரெனச் சம்பளம் அதிகம் வந்ததால் ஆச்சரியமாக இருந்தது."),
                turn("마두", "Madhu", "그리고 다음 달에도 월급이 많을 거예요. 보통 2월에 연말정산 환급금이 들어오거든요.", "And next month, your salary will also be higher. We usually get the year-end tax refund in February.", "மேலும் அடுத்த மாதமும் சம்பளம் அதிகமாக இருக்கும். பொதுவாக பிப்ரவரியில் ஆண்டு இறுதி வரி திருப்பம் வரும்."),
                turn("닛차난", "Nichanan", "그래요? 그럼 고향에 돈을 더 많이 보낼 수 있겠네요. 항상 월급이 많이 들어오면 좋겠어요.", "Really? Then I'll be able to send more money back home. I wish my salary was always this high.", "அப்படியா? அப்படியானால் சொந்த ஊருக்குப் பணம் அதிகம் அனுப்பலாம். எப்போதும் சம்பளம் இவ்வளவு அதிகமாக வந்தால் நன்றாக இருக்கும்."),
            ]),
        block("more-salary-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 292,
            illustration=illustration("practice/more-salary-answer-me.webp", "Printed page 292 two unanswered comprehension questions about why Nichanan's salary was higher and when the year-end refund comes."),
            activities=[activity("more-salary-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("more-salary-question-1", text("이번 달에 왜 닛차난 씨의 월급이 많이 들어왔어요?", "Why did Nichanan receive more salary this month?", learnerTamil="இந்த மாதம் ஏன் நிச்சானன் அவர்களின் சம்பளம் அதிகமாக வந்தது?")),
                    question("more-salary-question-2", text("연말정산 환급금은 언제 받을 수 있어요?", "When might workers receive the year-end tax refund?", learnerTamil="ஆண்டு இறுதி வரி திருப்பத்தை எப்போது பெறலாம்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("salary-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 292,
            illustration=illustration("practice/salary-speaking.webp", "Printed page 292 photo of two men talking, two speaking cue sets, and a completed sample dialogue about receiving more salary this month."),
            examples=[text("가: 기분이 좋아 보이는데 좋은 일 있어요?\n나: 이번 달에 월급이 많이 들어왔거든요.\n가: 좋겠어요. 나도 월급을 많이 받으면 좋겠어요.", learnerEnglish="A: You look happy. Is there good news?\nB: A lot of salary came in this month.\nA: That would be nice. I hope I receive a lot of salary too.", learnerTamil="அ: மகிழ்ச்சியாகத் தெரிகிறீர்கள், நல்ல விஷயம் உண்டா?\nஆ: இந்த மாதம் சம்பளம் நிறைய வந்துவிட்டது.\nஅ: நன்றாக இருக்கும். நானும் சம்பளம் அதிகம் பெற்றால் நன்றாக இருக்கும்.")],
            activities=[activity("salary-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("이번 달에 월급이 많이 들어왔다, 월급을 많이 받다", learnerEnglish="a lot of salary came in this month, receive a lot of salary", learnerTamil="இந்த மாதம் சம்பளம் நிறைய வந்தது, சம்பளம் அதிகம் பெறுதல்"),
                    text("한국에 일하러 가게 되었다, 한국에서 일할 수 있다", learnerEnglish="came to go to Korea to work, can work in Korea", learnerTamil="கொரியாவில் வேலை செய்யப் போகும்படி ஆதல், கொரியாவில் வேலை செய்ய முடிதல்"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-stay-alert", "useful-expression", text("정신 바짝 차려야 돼요.", "You need to stay alert.", learnerTamil="மிகக் கவனமாக இருக்க வேண்டும்."), 7, 292,
            source_note="Printed audio track 316; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/stay-alert.webp", "Printed page 292 useful expression 정신 바짝 차려야 돼요., meaning ‘You need to stay alert.’, with a short exchange about using a machine carefully."),
            audio=unavailable_audio(316),
            examples=[
                text("가: 이 기계 사용할 때는 정신 바짝 차려야 돼요. 안 그러면 큰일 나요.", "You need to stay alert when using this machine. If you're not careful, there could be serious trouble.", learnerTamil="அ: இந்த இயந்திரத்தைப் பயன்படுத்தும்போது மிகக் கவனமாக இருக்க வேண்டும். இல்லாவிட்டால் பெரிய பிரச்சினை."),
                text("나: 네, 조심하겠습니다.", "Yes, I'll be careful.", learnerTamil="ஆ: சரி, கவனமாக இருப்பேன்."),
            ]),
    ]))


pages.append(page(8, 293,
    text("문화와 정보 · 표준근로계약서", "CULTURE & INFORMATION · Standard Labor Contract", learnerTamil="கலாச்சாரமும் தகவலும் · நிலையான தொழிலாளர் ஒப்பந்தம்"),
    [
        block("standard-labor-contract-culture", "culture", text("표준근로계약서", "Standard Labor Contract", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தம்"), 8, 293,
            source_note="The culture page explains the standard labor contract in five Korean paragraphs with printed English translations, printed in two columns over a background photo of signing a contract.",
            illustration=illustration("culture/standard-labor-contract-explained.webp", "Printed page 293 culture page explaining what the standard labor contract must include: working conditions, contract period, job duties, wages, and room and board."),
            paragraphs=[
                text("표준근로계약서는 한국에서 고용허가제로 일하는 외국인 근로자와 고용주 모두의 권익을 보호하기 위한 법적 계약서입니다. 이 계약서는 근로기준법에 따라 작성되며 사용자와 근로자에 대한 정보와 근로 계약 기간, 근로 장소, 업무 내용, 근로 및 휴게 시간, 휴일, 임금, 숙식 제공 여부 등 근로 조건에 대한 정보를 포함합니다.", "The standard labor contract is a legal document designed to protect the rights of both foreign workers in Korea employed under the Employment Permit System and their employers. This contract is drafted in accordance with the Labor Standards Act and includes information about the employer and the foreign worker, as well as details on the employment period, workplace, job duties, working hours and recess hours, holidays, payment, and whether accommodation and meals are provided.", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தம் என்பது கொரியாவில் EPS மூலம் வேலை செய்யும் வெளிநாட்டுத் தொழிலாளர்கள் மற்றும் முதலாளிகள் இருவரின் உரிமைகளையும் பாதுகாக்க வடிவமைக்கப்பட்ட சட்ட ஆவணம். இது தொழிலாளர் தரநிலைச் சட்டத்தின்படி எழுதப்படுகிறது; முதலாளி மற்றும் தொழிலாளர் தகவல்களுடன் ஒப்பந்தக் காலம், பணியிடம், வேலை விவரம், வேலை மற்றும் இடைவேளை நேரம், விடுமுறைகள், ஊதியம், தங்குமிடம்·உணவு வழங்கல் போன்ற வேலை நிலைமைத் தகவல்களையும் உள்ளடக்கும்."),
                text("근로 계약 기간은 개월 수로 나타내며, 수습 기간의 적용 여부도 표시해야 합니다. 또한 근로 장소와 함께 업종, 사업 내용, 직무 내용 등 외국인 근로자가 해야 할 구체적인 업무 내용을 명시합니다. 1일 근로 시간과 함께 1일 평균 시간 외 근로 시간이 얼마인지도 표시합니다. 또한 휴게 시간이 하루에 몇 분인지도 적어야 합니다. 일요일과 공휴일의 휴무 여부와 함께 휴무일의 임금 지급 여부, 토요일의 근무 여부도 표시해야 합니다.", "The employment contract period is stated in months, and it must also indicate whether a probation period applies to the contract. Additionally it should specify in-depth job details including the place of work, industry, the business description, and a description of what duties the foreign worker must do. Along with daily working hours, the average daily overtime hours must be indicated. The recess time per day should also be noted in minutes. Furthermore, the contract should indicate whether there is time off on Sundays and holidays, whether wages will be paid for those days off, and whether there is work on Saturdays.", learnerTamil="ஒப்பந்தக் காலம் மாதங்களில் காட்டப்படும்; பயிற்சிக் காலம் பொருந்துமா என்பதையும் குறிக்க வேண்டும். பணியிடத்துடன் தொழில் வகை, வணிக விவரம், வேலை விவரம் உட்பட வெளிநாட்டுத் தொழிலாளர் செய்ய வேண்டிய குறிப்பிட்ட வேலைகளையும் தெளிவாகக் குறிக்க வேண்டும். நாள் வேலை நேரத்துடன் சராசரி மிகை நேரமும் காட்டப்படும். ஒரு நாள் இடைவேளை நிமிடங்கள் எத்தனை என்பதையும் எழுத வேண்டும். ஞாயிறு மற்றும் பொது விடுமுறைகளில் விடுமுறை உண்டா, அந்த நாட்களுக்கு ஊதியம் உண்டா, சனிக்கிழமை வேலை உண்டா என்பதையும் குறிக்க வேண்டும்."),
                text("임금은 월 통상 임금을 적되 기본급, 고정적 수당, 상여금의 세부 내역을 포함해야 합니다. 임금 지급일을 적어야 하고, 임금을 직접 지급할지 통장으로 입금할지도 적어야 합니다.", "Payment should specify the typical monthly wage, including details of the base pay, fixed extra pay, and bonuses. The payment date of the salary must be stated, as well as whether the salary will be given in cash or paid through direct-deposit into a bank account.", learnerTamil="ஊதியத்தில் மாத வழக்கமான ஊதியத்தை எழுத வேண்டும்; அடிப்படைச் சம்பளம், நிலையான படி, போனஸ் விவரங்களையும் சேர்க்க வேண்டும். ஊதியம் வழங்கும் நாளையும், ஊதியம் நேரடியாக வழங்கப்படுமா அல்லது வங்கிக் கணக்கில் செலுத்தப்படுமா என்பதையும் எழுத வேண்டும்."),
                text("숙식 제공 여부도 중요한 기재 사항입니다. 숙박을 제공하는 경우 숙박 시설의 유형과 근로자의 부담액을 기재해야 합니다. 식사를 제공하는 경우에는 조식, 중식, 석식으로 나누어 표시하고, 근로자의 부담액을 적습니다.", "Another important detail that is included is whether accommodation and meals are provided. If accommodation is provided, the type of accommodation and the worker's share of the cost must be stated. If meals are provided, it should be specified separately as breakfast, lunch, and dinner, along with the worker's share of the cost for each.", learnerTamil="தங்குமிடம்·உணவு வழங்கலும் முக்கியமான விவரம். தங்குமிடம் வழங்கினால் அதன் வகை மற்றும் தொழிலாளர் பங்குத் தொகையை எழுத வேண்டும். உணவு வழங்கினால் காலை, மதியம், இரவு என்று தனித்தனியாகக் காட்டி, ஒவ்வொன்றிற்கும் தொழிலாளர் பங்குத் தொகையை எழுத வேண்டும்."),
                text("사용자와 근로자는 표준근로계약서를 작성한 후 마지막으로 계약일을 적고 서명합니다.", "After the employer and the employee complete the standard labor contract, the contract date is set, and both parties sign.", learnerTamil="முதலாளியும் தொழிலாளரும் ஒப்பந்தத்தை எழுதிய பிறகு இறுதியாக ஒப்பந்த நாளை எழுதிக் கையெழுத்திடுகிறார்கள்."),
            ]),
        block("labor-standards-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 293,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 293 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["working-conditions-questions", "standard-contract-contents", "read-pay-stub"],
            paragraphs=[
                text("근로 조건에 대해 궁금한 것을 묻고 답할 수 있다.", "I can ask and answer questions about working conditions.", learnerTamil="வேலை நிலைமைகள் பற்றி அறிய விரும்புவதைக் கேட்டுப் பதிலளிக்க என்னால் முடியும்."),
                text("표준근로계약서의 주요 내용을 파악할 수 있다.", "I can understand the main contents of the standard labor contract.", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்தின் முக்கிய உள்ளடக்கத்தை என்னால் விளங்கிக்கொள்ள முடியும்."),
                text("급여 명세서를 보고 이해할 수 있다.", "I can read and understand a pay stub.", learnerTamil="சம்பளச் சீட்டைப் பார்த்து விளங்கிக்கொள்ள என்னால் முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence whose underlined part is correct.", "பின்வருவனவற்றில் அடிக்கோடிட்ட பகுதி சரியான வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable item for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the text and choose the statement that matches it.", "பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What is the following an explanation of?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        options=[
            option("reading-question-1-option-1", "① 수당과 상여금이 공제돼요.", "① The allowance and bonus are deducted.", "① படியும் போனஸும் பிடிக்கப்படுகிறது."),
            option("reading-question-1-option-2", "② 고향으로 돈을 더 받았어요.", "② I received more money to my hometown.", "② சொந்த ஊருக்குப் பணம் அதிகம் கிடைத்தது."),
            option("reading-question-1-option-3", "③ 오늘 회사와 계약을 설치해요.", "③ Today I install a contract with the company.", "③ இன்று நிறுவனத்துடன் ஒப்பந்தத்தை நிறுவுகிறேன்."),
            option("reading-question-1-option-4", "④ 이번 달에 월급이 더 들어왔어요.", "④ More salary came in this month.", "④ இந்த மாதம் சம்பளம் அதிகம் வந்துவிட்டது."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        stimulus=[text(f"세 달 동안 {BLANK}을 갖기로 했습니다. 그동안 일을 배우면서 회사에 적응할 수 있을 것 같습니다.", learnerEnglish=f"I decided to have {BLANK} for three months. In the meantime, I think I can learn the job and adapt to the company.", learnerTamil=f"மூன்று மாதங்களுக்கு {BLANK} கொள்ள முடிவு செய்தேன். இடையில் வேலையைக் கற்றுக்கொண்டு நிறுவனத்திற்குப் பழக முடியும் என்று நினைக்கிறேன்.")],
        options=[
            option("reading-question-2-option-1", "① 모집 기간", "① recruitment period", "① ஆட்சேர்ப்புக் காலம்"),
            option("reading-question-2-option-2", "② 수습 기간", "② probationary period", "② பயிற்சிக் காலம்"),
            option("reading-question-2-option-3", "③ 휴게 시간", "③ recess hours", "③ இடைவேளை நேரம்"),
            option("reading-question-2-option-4", "④ 근로 시간", "④ working hours", "④ வேலை நேரம்"),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text("성명: 마두 · 부서: 생산부\n은행: 한국은행 · 계좌 번호: 123-4567-898890\n지급 내역 | 공제 내역\n기본급 2,060,740 | 소득세 21,450\n휴일 근로 수당 179,640 | 주민세 2,140\n야간 근로 수당 266,220 | 국민연금 92,730\n상여금 100,000 | 건강보험 73,050\n식비 (blank) | 고용보험 18,540\n지급액 합계 2,606,600 | 공제액 합계 207,910", learnerEnglish="Name: Madhu · Department: production\nBank: Bank of Korea · Account number: 123-4567-898890\ndetails of payment | deduction details\nbase pay 2,060,740 | income tax 21,450\nholiday pay 179,640 | resident tax 2,140\nnight work allowance 266,220 | national pension 92,730\nbonus 100,000 | health insurance 73,050\nmeal expense (blank) | employment insurance 18,540\ntotal payment 2,606,600 | total deductible 207,910", learnerTamil="பெயர்: மாது · துறை: உற்பத்தி\nவங்கி: கொரிய வங்கி · கணக்கு எண்: 123-4567-898890\nவழங்கல் விவரம் | பிடித்த விவரம்\nஅடிப்படைச் சம்பளம் 2,060,740 | வருமான வரி 21,450\nவிடுமுறை நாள் படி 179,640 | குடியிருப்பு வரி 2,140\nஇரவு நேரப் படி 266,220 | தேசிய ஓய்வூதியம் 92,730\nபோனஸ் 100,000 | உடல்நலக் காப்பீடு 73,050\nஉணவுப் படி (வெற்றிடம்) | வேலைவாய்ப்புக் காப்பீடு 18,540\nவழங்கப்பட்ட மொத்தம் 2,606,600 | பிடித்த மொத்தம் 207,910")],
        options=[
            option("reading-question-3-option-1", "① 마두 씨의 표준근로계약서입니다.", "① It is Madhu's standard labor contract.", "① இது மாது அவர்களின் நிலையான தொழிலாளர் ஒப்பந்தம்."),
            option("reading-question-3-option-2", "② 마두 씨는 고용보험에 가입하지 않았습니다.", "② Madhu did not join employment insurance.", "② மாது அவர்கள் வேலைவாய்ப்புக் காப்பீட்டில் சேரவில்லை."),
            option("reading-question-3-option-3", "③ 마두 씨의 이번 달 월급은 207,910원입니다.", "③ Madhu's salary this month is 207,910 won.", "③ மாது அவர்களின் இந்த மாதச் சம்பளம் 207,910 வோன்."),
            option("reading-question-3-option-4", "④ 마두 씨는 법정 근로 시간 외에 일을 했습니다.", "④ Madhu worked beyond the legal working hours.", "④ மாது அவர்கள் சட்ட வேலை நேரத்திற்கு வெளியே வேலை செய்தார்."),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("기본급이나 수당과 같이 근로자들이 일을 하거나 서비스를 제공한 대가로 받는 돈입니다.", learnerEnglish="It is the money workers receive as payment for working or providing services, such as base pay or allowances.", learnerTamil="அடிப்படைச் சம்பளம் அல்லது படி போல, தொழிலாளர்கள் வேலை செய்ததற்கோ சேவை வழங்கியதற்கோ பெறும் பணம்.")],
        options=[
            option("reading-question-4-option-1", "① 벌금", "① fine", "① அபராதம்"),
            option("reading-question-4-option-2", "② 임금", "② payment (wages)", "② ஊதியம்"),
            option("reading-question-4-option-3", "③ 세금", "③ tax", "③ வரி"),
            option("reading-question-4-option-4", "④ 연금", "④ pension", "④ ஓய்வூதியம்"),
        ]),
    question("reading-question-5", READING_HEADINGS[2],
        stimulus=[text("표준근로계약서의 근로 시간은 1일 평균 근로 시간과 평균 시간 외 근로 시간으로 나누어 표시합니다. 그러나 농업, 축산업, 어업 분야의 경우에는 월 근로 시간으로 표시할 수 있습니다. 임금은 월 통상 임금을 적되 기본급, 고정적 수당, 상여금의 세부 내역을 포함해야 합니다. 임금 지급일을 적어야 하고, 임금을 직접 지급할지 통장으로 입금할지도 적어야 합니다.", learnerEnglish="Working hours in the standard labor contract are shown divided into average daily working hours and average overtime hours. However, in agriculture, livestock, and fishery, they can be shown as monthly working hours. For wages, the typical monthly wage must be written, including details of the base pay, fixed allowances, and bonuses. The payday must be written, as well as whether wages are paid directly or deposited into a bank account.", learnerTamil="நிலையான தொழிலாளர் ஒப்பந்தத்தில் வேலை நேரம் சராசரி நாள் வேலை நேரம் மற்றும் சராசரி மிகை நேரம் என்று பிரித்துக் காட்டப்படும். ஆனால் விவசாயம், கால்நடை, மீன்பிடித் துறைகளில் மாத வேலை நேரமாகக் காட்டலாம். ஊதியத்தில் மாத வழக்கமான ஊதியத்தை எழுத வேண்டும்; அடிப்படைச் சம்பளம், நிலையான படி, போனஸ் விவரங்களையும் சேர்க்க வேண்டும். ஊதியம் வழங்கும் நாளையும், நேரடியாக வழங்கப்படுமா அல்லது வங்கிக் கணக்கில் செலுத்தப்படுமா என்பதையும் எழுத வேண்டும்.")],
        options=[
            option("reading-question-5-option-1", "① 표준근로계약서에는 1일 평균 근로 시간이 제시되지 않습니다.", "① The standard labor contract does not show average daily working hours.", "① நிலையான தொழிலாளர் ஒப்பந்தத்தில் சராசரி நாள் வேலை நேரம் காட்டப்படவில்லை."),
            option("reading-question-5-option-2", "② 표준근로계약서에는 임금의 지급 방법은 포함되지 않습니다.", "② The standard labor contract does not include the payment method for wages.", "② நிலையான தொழிலாளர் ஒப்பந்தத்தில் ஊதியம் வழங்கும் முறை சேர்க்கப்படவில்லை."),
            option("reading-question-5-option-3", "③ 표준근로계약서에는 업종과 상관없이 월 평균 근로 시간이 나와 있습니다.", "③ The standard labor contract shows monthly average working hours regardless of industry.", "③ நிலையான தொழிலாளர் ஒப்பந்தத்தில் தொழில் வகையைப் பொருட்படுத்தாமல் மாதச் சராசரி வேலை நேரம் உள்ளது."),
            option("reading-question-5-option-4", "④ 표준근로계약서에는 기본급, 수당, 상여금 등이 명시되어 있습니다.", "④ The standard labor contract specifies base pay, allowances, bonuses, and so on.", "④ நிலையான தொழிலாளர் ஒப்பந்தத்தில் அடிப்படைச் சம்பளம், படி, போனஸ் போன்றவை குறிப்பிடப்பட்டுள்ளன."),
        ]),
]
pages.append(page(9, 294,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 294,
            illustration=illustration("reading/labor-standards-reading.webp", "Printed page 294 EPS-TOPIK reading section with five questions, including a pay stub table for Madhu, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. In question 1 the underlined parts differ by option, as visible in the source scan. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("[1~2] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen to [1–2] and choose the answer that fits the question.", "[1~2] கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றில் கேட்டதுடன் பொருந்துவது எது?"),
    heading("여자는 왜 월급을 많이 받았습니까?", "Why did the woman receive a lot of salary?", "பெண் ஏன் சம்பளம் அதிகம் பெற்றார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 6시에 퇴근했어요.", "① Yes, I left work at 6 o'clock.", "① ஆம், மாலை 6 மணிக்கு வேலை முடித்தேன்."),
            option("listening-question-1-option-2", "② 네, 근무시간이 아니에요.", "② Yes, it is not working hours.", "② ஆம், அது வேலை நேரம் அல்ல."),
            option("listening-question-1-option-3", "③ 아니요, 9시부터 근무해요.", "③ No, I work from 9 o'clock.", "③ இல்லை, காலை 9 மணி முதல் வேலை செய்கிறேன்."),
            option("listening-question-1-option-4", "④ 아니요, 근무시간을 몰라요.", "④ No, I don't know the working hours.", "④ இல்லை, வேலை நேரம் தெரியாது."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 3년 동안 일을 해요.", "① I work for three years.", "① மூன்று ஆண்டுகள் வேலை செய்கிறேன்."),
            option("listening-question-2-option-2", "② 가구 만드는 일을 해요.", "② I do furniture-making work.", "② தளபாடம் செய்யும் வேலை செய்கிறேன்."),
            option("listening-question-2-option-3", "③ 돈을 벌려고 일을 해요.", "③ I work to earn money.", "③ பணம் சம்பாதிக்க வேலை செய்கிறேன்."),
            option("listening-question-2-option-4", "④ 프엉 씨와 같이 일을 해요.", "④ I work together with Phuong.", "④ புவோங் அவர்களுடன் சேர்ந்து வேலை செய்கிறேன்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 법정 근로 시간", "① legal working hours", "① சட்ட வேலை நேரம்"),
            option("listening-question-3-option-2", "② 휴일 근로 시간", "② holiday working hours", "② விடுமுறை நாள் வேலை நேரம்"),
            option("listening-question-3-option-3", "③ 연장 근로 시간", "③ overtime hours", "③ மிகை நேரம்"),
            option("listening-question-3-option-4", "④ 야간 근로 시간", "④ night working hours", "④ இரவு வேலை நேரம்"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 여자는 표준근로계약서를 작성했습니다.", "① The woman wrote the standard labor contract.", "① பெண் நிலையான தொழிலாளர் ஒப்பந்தத்தை எழுதினார்."),
            option("listening-question-4-option-2", "② 여자는 근로 조건을 마음에 들어 합니다.", "② The woman likes the working conditions.", "② பெண் வேலை நிலைமைகளை விரும்புகிறார்."),
            option("listening-question-4-option-3", "③ 남자는 임금을 적게 받을까 봐 걱정하고 있습니다.", "③ The man is worried he might receive less payment.", "③ ஆண் ஊதியம் குறைவாகக் கிடைக்குமோ என்று கவலைப்படுகிறார்."),
            option("listening-question-4-option-4", "④ 남자가 계약한 회사에서 기숙사를 제공해 주지 않습니다.", "④ The company the man contracted with does not provide a dormitory.", "④ ஆண் ஒப்பந்தம் செய்த நிறுவனம் விடுதியை வழங்கவில்லை."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 세금이 줄어서", "① because the tax decreased", "① வரி குறைந்ததால்"),
            option("listening-question-5-option-2", "② 상여금을 받아서", "② because she received a bonus", "② போனஸ் கிடைத்ததால்"),
            option("listening-question-5-option-3", "③ 수당이 들어와서", "③ because allowances came in", "③ படி வந்ததால்"),
            option("listening-question-5-option-4", "④ 기본급이 올라서", "④ because the base pay went up", "④ அடிப்படைச் சம்பளம் உயர்ந்ததால்"),
        ]),
]

listening_script = [
    text("1. 여: 지금 근무시간이에요?", learnerEnglish="1. Woman: Is it working hours now?", learnerTamil="1. பெண்: இப்போது வேலை நேரமா?"),
    text("2. 남: 한국에 가면 무슨 일을 해요?", learnerEnglish="2. Man: What work will you do if you go to Korea?", learnerTamil="2. ஆண்: கொரியாவுக்குப் போனால் என்ன வேலை செய்வீர்கள்?"),
    text("3. 여: 어젯밤에 몇 시까지 일했어요?\n남: 조금 늦게까지 했는데 10시 전에는 퇴근했어요.", learnerEnglish="3. Woman: Until what time did you work last night?\nMan: I worked a little late, but I left before 10 o'clock.", learnerTamil="3. பெண்: நேற்றிரவு மணி வரை வேலை செய்தீர்கள்?\nஆண்: சிறிது தாமதமாக வேலை செய்தேன், ஆனால் 10 மணிக்கு முன் வேலை முடித்தேன்."),
    text("4. 여: 표준근로계약서는 잘 확인해 봤어요?\n남: 네, 근로 조건이 좋은 것 같아요. 업무 내용과 임금 모두 마음에 들어요.\n여: 기숙사도 제공해 준다고 해요?\n남: 아니요. 그래서 좀 걱정이에요.", learnerEnglish="4. Woman: Did you check the standard labor contract carefully?\nMan: Yes, the working conditions seem good. I like both the job duties and the payment.\nWoman: They say they also provide a dormitory?\nMan: No. So I'm a bit worried.", learnerTamil="4. பெண்: நிலையான தொழிலாளர் ஒப்பந்தத்தை நன்றாகப் பார்த்தீர்களா?\nஆண்: ஆம், வேலை நிலைமைகள் நல்லதுபோலத் தெரிகிறது. வேலை விவரமும் ஊதியமும் இரண்டுமே பிடித்திருக்கிறது.\nபெண்: விடுதியும் வழங்குவார்கள் என்று சொல்கிறார்களா?\nஆண்: இல்லை. அதனால்தான் கொஞ்சம் கவலையாக உள்ளது."),
    text("5. 남: 이번 달 월급 들어왔지요?\n여: 네. 그런데 지난달보다 많이 들어왔어요.\n남: 곧 추석이라 상여금이 나와서 그럴 거예요.\n여: 그래요? 저는 수당하고 기본급이 오른 줄 알았어요.", learnerEnglish="5. Man: Your salary came in this month, right?\nWoman: Yes. But more came in than last month.\nMan: It must be because a bonus came out for Chuseok soon.\nWoman: Really? I thought the allowance and base pay had gone up.", learnerTamil="5. ஆண்: இந்த மாதச் சம்பளம் வந்துவிட்டதா?\nபெண்: ஆம். ஆனால் கடந்த மாதத்தைவிட அதிகம் வந்துவிட்டது.\nஆண்: விரைவில் சூசோக் என்பதால் போனஸ் வந்ததால் அப்படி இருக்கும்.\nபெண்: அப்படியா? படியும் அடிப்படைச் சம்பளமும் உயர்ந்தது என்று நினைத்தேன்."),
]
pages.append(page(10, 295,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 295,
            source_note="Printed audio track 317; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/labor-standards-listening.webp", "Printed page 295 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(317),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 295,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 295 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 58,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 286–295. The sidecar preserves the opener and objectives, the twelve working-condition pictures and the six related words on page 287 with their unanswered conversation exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the 사이시옷 pronunciation rule and examples, the page 290 pay stub table with its printed amounts, the five related words, the 에 대해서 Tip box, and its unanswered matching exercise, the useful expression, the standard labor contract culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 313–317 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-58.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-58-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-58.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-58-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
