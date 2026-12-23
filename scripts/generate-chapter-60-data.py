"""Generate Chapter 60 learner data and its verified source-book sidecar.

Run generate-chapter-60-assets.py against the supplied 60.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-60/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-60"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"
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
            "src": "/images/chapter-60/" + rel,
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
        "image": f"/images/chapter-60/source-pages/page-{printed}.webp",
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


# Korean terms and English glosses are transcribed from printed pages 307 and 310.
# Tamil meanings, romanization, and example sentences are supplementary learner support.
vocabulary_source = [
    # Page 307: Insurance and Insurance Benefits.
    ("보험에 가입하다", "boheome gaiphada", "காப்பீட்டில் சேருதல்.", "to sign up for insurance", "Insurance and Insurance Benefits", 307,
     "사업주는 근로자를 위해 보험에 가입해요.", "Saeopjuneun geunrojarul wihae boheome gaiphaeyo.",
     "வேலை வழங்குபவர் பணியாளருக்காகக் காப்பீட்டில் சேர்கிறார்.", "The employer signs up for insurance on behalf of the worker.", "easy"),
    ("보험료를 내다/납입하다", "boheomnyoreul naeda/napiphada", "காப்பீட்டுக் கட்டணத்தைச் செலுத்துதல்.", "to pay insurance premiums", "Insurance and Insurance Benefits", 307,
     "보험료를 세 번으로 나누어서 낼 수 있어요.", "Boheomnyoreul se beoneuro nanueoseo nael su isseoyo.",
     "காப்பீட்டுக் கட்டணத்தை மூன்று தவணைகளாகப் பிரித்துச் செலுத்தலாம்.", "You can pay the insurance premium in three installments.", "easy"),
    ("보험금을 청구하다", "boheomgeumeul cheongguhada", "காப்பீட்டுத் தொகையைக் கோருதல்.", "to claim insurance benefits", "Insurance and Insurance Benefits", 307,
     "필요한 서류를 준비해서 보험금을 청구하세요.", "Piryohan seoryureul junbihaeseo boheomgeumeul cheongguhaseyo.",
     "தேவையான ஆவணங்களைத் தயார் செய்து காப்பீட்டுத் தொகையைக் கோருங்கள்.", "Prepare the required documents and claim the insurance benefits.", "easy"),
    ("지급 심사를 받다", "jigeup simsareul batda", "கட்டண வழங்கல் மதிப்பாய்வுக்கு உட்படுதல்.", "to go through review", "Insurance and Insurance Benefits", 307,
     "보험금을 받으려면 먼저 지급 심사를 받아야 해요.", "Boheomgeumeul badeuryeomyeon meonjeo jigeup simsareul badaya haeyo.",
     "காப்பீட்டுத் தொகையைப் பெற முதலில் வழங்கல் மதிப்பாய்வுக்கு உட்பட வேண்டும்.", "You must go through a review before receiving insurance benefits.", "medium"),
    ("보험금을 받다/타다", "boheomgeumeul batda/tada", "காப்பீட்டுத் தொகையைப் பெறுதல்.", "to receive/collect insurance benefits", "Insurance and Insurance Benefits", 307,
     "서류를 제출한 후 보험금을 받았어요.", "Seoryureul jechulhan hu boheomgeumeul badasseoyo.",
     "ஆவணங்களைச் சமர்ப்பித்த பிறகு காப்பீட்டுத் தொகையைப் பெற்றேன்.", "I received the insurance benefits after submitting the documents.", "easy"),
    ("휴업 급여", "hyueop geubyeo", "வேலைநிறுத்தக் காலப் பயன்தொகை.", "temporary layoff benefits", "Insurance and Insurance Benefits", 307,
     "일을 못 해서 휴업 급여를 신청했어요.", "Ireul mot haeseo hyueop geubyeoreul sincheonghaesseoyo.",
     "வேலை செய்ய முடியாததால் தற்காலிக வேலைநிறுத்தப் பயன்தொகைக்கு விண்ணப்பித்தேன்.", "I applied for temporary layoff benefits because I could not work.", "medium"),
    ("장애 보상금", "jangae bosanggeum", "மாற்றுத்திறனுக்கான இழப்பீடு.", "disability compensation", "Insurance and Insurance Benefits", 307,
     "장애 보상금을 신청하려면 서류를 제출해야 해요.", "Jangae bosanggeumeul sincheongharyeomyeon seoryureul jechulhaeya haeyo.",
     "மாற்றுத்திறனுக்கான இழப்பீட்டுக்கு விண்ணப்பிக்க ஆவணங்களைச் சமர்ப்பிக்க வேண்டும்.", "You need to submit documents to apply for disability compensation.", "medium"),
    # Page 307: the Four Major Social Insurances.
    ("국민연금", "gungminyeongeum", "தேசிய ஓய்வூதியம்.", "National Pension", "Four Major Social Insurances", 307,
     "국민연금은 노후의 소득을 보장해요.", "Gungminyeongeumeun nohuui soddeugeul bojanghaeyo.",
     "தேசிய ஓய்வூதியம் முதுமைக்கால வருமானத்தை உறுதிசெய்கிறது.", "The National Pension guarantees income in old age.", "medium"),
    ("건강보험", "geongangboheom", "சுகாதாரக் காப்பீடு.", "Health Insurance", "Four Major Social Insurances", 307,
     "건강보험은 질병이나 부상으로 인한 의료비를 지원해요.", "Geongangboheomeun jilbyeongina busangeuro inan uiryobireul jiwonhaeyo.",
     "நோய் அல்லது காயத்தால் ஏற்படும் மருத்துவச் செலவுகளுக்கு சுகாதாரக் காப்பீடு உதவுகிறது.", "Health Insurance supports medical expenses caused by illness or injury.", "medium"),
    ("고용보험", "goyongboheom", "வேலைவாய்ப்புக் காப்பீடு.", "Employment Insurance", "Four Major Social Insurances", 307,
     "고용보험은 실직 등으로 소득이 없을 때 생활을 지원해요.", "Goyongboheomeun siljik deungeuro soddeugi eopseul ttae saenghwareul jiwonhaeyo.",
     "வேலையிழப்பால் வருமானம் இல்லாதபோது வாழ்க்கைச் செலவுகளுக்கு வேலைவாய்ப்புக் காப்பீடு உதவுகிறது.", "Employment Insurance supports living expenses when income is unavailable due to unemployment.", "medium"),
    ("산재보험", "sanjaeboheom", "தொழிலிட விபத்துக் காப்பீடு.", "Industrial Accident Compensation Insurance", "Four Major Social Insurances", 307,
     "일을 하다가 다치면 산재보험금을 받을 수 있어요.", "Ireul hadaga dachimyeon sanjaeboheomgeumeul badeul su isseoyo.",
     "வேலை செய்யும்போது காயமடைந்தால் தொழிலிட விபத்துக் காப்பீட்டுத் தொகையைப் பெறலாம்.", "If you are injured at work, you can receive industrial accident compensation benefits.", "medium"),
    # Page 307: printed related words.
    ("입증", "ipjeung", "நிரூபித்தல்.", "proof", "Insurance-Related Words", 307,
     "사고 입증 서류를 제출하세요.", "Sago ipjeung seoryureul jechulhaseyo.",
     "விபத்தை நிரூபிக்கும் ஆவணங்களைச் சமர்ப்பியுங்கள்.", "Submit the accident proof documents.", "medium"),
    ("의료비", "uiryobi", "மருத்துவச் செலவுகள்.", "medical expenses", "Insurance-Related Words", 307,
     "의료비 혜택을 받을 수 있어요.", "Uiryobi hyetaegeul badeul su isseoyo.",
     "மருத்துவச் செலவுத் தள்ளுபடியைப் பெறலாம்.", "You can receive medical expense benefits.", "easy"),
    ("누구나", "nuguna", "யாராக இருந்தாலும்.", "anyone", "Insurance-Related Words", 307,
     "누구나 보험 혜택을 받을 수 있어요.", "Nuguna boheom hyetaegeul badeul su isseoyo.",
     "யாராக இருந்தாலும் காப்பீட்டுப் பயனைப் பெறலாம்.", "Anyone can receive insurance benefits.", "easy"),
    ("혜택", "hyetaek", "பயன்; நன்மை.", "benefit", "Insurance-Related Words", 307,
     "보험 혜택을 받을 수 있다고 친구에게 알려 주세요.", "Boheom hyetaegeul badeul su itdago chinguege allyeo juseyo.",
     "காப்பீட்டுப் பயனைப் பெறலாம் என்று நண்பரிடம் சொல்லுங்கள்.", "Tell your friend that they can receive insurance benefits.", "easy"),
    ("병원비", "byeongwonbi", "மருத்துவமனைச் செலவு.", "medical bills", "Insurance-Related Words", 307,
     "병원비가 많이 나올까 봐 걱정돼요.", "Byeongwonbiga mani naolkkabwa geokjeongdwaeyo.",
     "மருத்துவமனைச் செலவு அதிகமாகுமோ என்று கவலைப்படுகிறேன்.", "I am worried the medical bills may be high.", "easy"),
    ("사업주", "saeopju", "வேலை வழங்குபவர்.", "employer", "Insurance-Related Words", 307,
     "사업주는 산재보험에 가입해야 해요.", "Saeopjuneun sanjaeboheome gaiphaeya haeyo.",
     "வேலை வழங்குபவர் தொழிலிட விபத்துக் காப்பீட்டில் சேர வேண்டும்.", "The employer must sign up for industrial accident compensation insurance.", "easy"),
    ("체하다", "chehada", "அஜீரணமாகுதல்.", "to feel indigestion", "Insurance-Related Words", 307,
     "밥을 너무 빨리 먹어서 체했어요.", "Babeul neomu ppalli meogeoseo chehaesseoyo.",
     "மிக விரைவாகச் சாப்பிட்டதால் அஜீரணமானது.", "I ate too quickly and got indigestion.", "easy"),
    ("입원하다", "ibwonhada", "மருத்துவமனையில் அனுமதிக்கப்படுதல்.", "to be hospitalized", "Insurance-Related Words", 307,
     "다리를 다쳐서 한 달 동안 입원했어요.", "Darireul dachyeoseo han dal dongan ibwonhaesseoyo.",
     "காலில் காயம் ஏற்பட்டதால் ஒரு மாதம் மருத்துவமனையில் இருந்தேன்.", "I was hospitalized for a month because I injured my leg.", "easy"),
    # Page 310: illness, injury, and employment-related risks.
    ("질병", "jilbyeong", "நோய்.", "illness", "Illness, Injury, and Employment-Related Events", 310,
     "질병에 걸리면 병원에 가세요.", "Jilbyeonge geollimyeon byeongwone gaseyo.",
     "நோய் ஏற்பட்டால் மருத்துவமனைக்குச் செல்லுங்கள்.", "Go to the hospital if you become ill.", "easy"),
    ("상해", "sanghae", "காயம்.", "injury", "Illness, Injury, and Employment-Related Events", 310,
     "일을 하다가 상해를 입었어요.", "Ireul hadaga sanghaereul ibeosseoyo.",
     "வேலை செய்யும்போது காயமடைந்தேன்.", "I was injured while working.", "easy"),
    ("장애", "jangae", "மாற்றுத்திறன்.", "disability", "Illness, Injury, and Employment-Related Events", 310,
     "장애 보상금에 대해 상담을 받았어요.", "Jangae bosanggeume daehae sangdameul badasseoyo.",
     "மாற்றுத்திறனுக்கான இழப்பீடு குறித்து ஆலோசனை பெற்றேன்.", "I received counseling about disability compensation.", "easy"),
    ("사망", "samang", "மரணம்.", "death", "Illness, Injury, and Employment-Related Events", 310,
     "보험은 사망이나 질병에 대비하기 위한 제도예요.", "Boheomeun samangina jilbyeonge daebihagi wihan jedoyeyo.",
     "காப்பீடு என்பது மரணம் அல்லது நோய்க்கு எதிராகத் தயாராகும் திட்டமாகும்.", "Insurance is a system to prepare for death or illness.", "easy"),
    ("재해", "jaehae", "பேரிடர்; விபத்து.", "disaster", "Illness, Injury, and Employment-Related Events", 310,
     "재해로 일을 못 하면 보험 혜택을 확인하세요.", "Jaehaero ireul mot hamyeon boheom hyetaegeul hwaginhaseyo.",
     "பேரிடரால் வேலை செய்ய முடியாவிட்டால் காப்பீட்டுப் பயனைச் சரிபாருங்கள்.", "Check your insurance benefits if a disaster prevents you from working.", "easy"),
    ("체불 임금", "chebul imgeum", "நிலுவையில் உள்ள ஊதியம்.", "unpaid wages", "Illness, Injury, and Employment-Related Events", 310,
     "체불 임금이 있으면 고용노동부에 신고하세요.", "Chebul imgeumi isseumyeon goyongnodongbue singohaseyo.",
     "நிலுவை ஊதியம் இருந்தால் வேலைவாய்ப்பு மற்றும் தொழிலாளர் அமைச்சகத்தில் புகார் அளியுங்கள்.", "Report unpaid wages to the Ministry of Employment and Labor.", "medium"),
    ("퇴직금", "toejikgeum", "பணிநிறைவு கொடுப்பனவு.", "severance pay", "Illness, Injury, and Employment-Related Events", 310,
     "외국인 근로자도 퇴직금을 받을 수 있어요.", "Oegugin geunrojado toejikgeumeul badeul su isseoyo.",
     "வெளிநாட்டுப் பணியாளர்களும் பணிநிறைவு கொடுப்பனவைப் பெறலாம்.", "Foreign workers can also receive severance pay.", "easy"),
    ("벌금", "beolgeum", "அபராதம்.", "fine", "Illness, Injury, and Employment-Related Events", 310,
     "교통 규칙을 어기면 벌금을 낼 수 있어요.", "Gyotong gyuchigeul eogimyeon beolgeumeul nael su isseoyo.",
     "போக்குவரத்து விதியை மீறினால் அபராதம் செலுத்த வேண்டியிருக்கும்.", "You may have to pay a fine if you break a traffic rule.", "easy"),
    # Page 310: insurance exclusive to foreign workers.
    ("출국만기보험", "chulgukmangi boheom", "புறப்படும் கால நிறைவுக் காப்பீடு.", "Departure Guarantee Insurance", "Insurance Exclusive to Foreign Workers", 310,
     "출국 전에 출국만기보험금을 신청하고 싶어요.", "Chulguk jeone chulgukmangi boheomgeumeul sincheonghago sipeoyo.",
     "புறப்படுவதற்கு முன் Departure Guarantee காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்க விரும்புகிறேன்.", "I want to apply for the Departure Guarantee Insurance benefits before leaving.", "medium"),
    ("귀국비용보험", "gwiguk biyong boheom", "தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீடு.", "Return Cost Insurance", "Insurance Exclusive to Foreign Workers", 310,
     "외국인 근로자는 귀국비용보험에 가입해야 해요.", "Oegugin geunrojaneun gwiguk biyong boheome gaiphaeya haeyo.",
     "வெளிநாட்டுப் பணியாளர்கள் தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீட்டில் சேர வேண்டும்.", "Foreign workers should sign up for Return Cost Insurance.", "medium"),
    ("임금체불보증보험", "imgeum chebul bojeung boheom", "நிலுவை ஊதிய உத்தரவாதக் காப்பீடு.", "Pay Guarantee Insurance", "Insurance Exclusive to Foreign Workers", 310,
     "회사에서 임금체불보증보험에 가입해 두었어요.", "Hoesaeseo imgeum chebul bojeung boheome gaiphae dueosseoyo.",
     "நிறுவனம் ஊதிய உத்தரவாதக் காப்பீட்டில் ஏற்கெனவே சேர்ந்துள்ளது.", "The company has signed up for Pay Guarantee Insurance.", "medium"),
    ("상해보험", "sanghae boheom", "காயத்திற்கான காப்பீடு.", "Personal Injury Insurance", "Insurance Exclusive to Foreign Workers", 310,
     "상해보험에 가입하면 사고에 대비할 수 있어요.", "Sanghae boheome gaiphamyeon sago-e daebihal su isseoyo.",
     "காயக் காப்பீட்டில் சேர்ந்தால் விபத்துக்கு எதிராகத் தயாராக இருக்கலாம்.", "You can prepare for accidents by signing up for Personal Injury Insurance.", "medium"),
    # Page 310: printed related words.
    ("일시금", "ilsigeum", "மொத்தத் தொகை.", "lump sum", "Foreign Worker Insurance-Related Words", 310,
     "보험료를 일시금으로 내거나 나누어 낼 수 있어요.", "Boheomnyoreul ilsigeumeuro naegeona nanueo nael su isseoyo.",
     "காப்பீட்டுத் தவணையை மொத்தமாகவோ பிரித்தோ செலுத்தலாம்.", "You can pay the premium in a lump sum or in installments.", "easy"),
    ("진단서", "jindanseo", "மருத்துவச் சான்றிதழ்.", "medical certificate", "Foreign Worker Insurance-Related Words", 310,
     "보험금을 신청하려면 병원 진단서가 필요해요.", "Boheomgeumeul sincheongharyeomyeon byeongwon jindanseoga piryohaeyo.",
     "காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்க மருத்துவமனைச் சான்றிதழ் தேவை.", "You need a hospital medical certificate to apply for insurance benefits.", "easy"),
    ("보험 약정", "boheom yakjeong", "காப்பீட்டு ஒப்பந்தம்.", "insurance contract", "Foreign Worker Insurance-Related Words", 310,
     "취업 교육을 받을 때 보험 약정을 체결할 수 있어요.", "Chwieop gyoyugeul badeul ttae boheom yakjeongeul chegyeolhal su isseoyo.",
     "வேலைவாய்ப்புப் பயிற்சி பெறும்போது காப்பீட்டு ஒப்பந்தத்தை மேற்கொள்ளலாம்.", "You can conclude an insurance contract during employment training.", "medium"),
    ("부담없다", "budameopda", "சுமையில்லாத; பாரமில்லாத.", "to be burden-free", "Foreign Worker Insurance-Related Words", 310,
     "부담없이 고향에 돌아가려면 보험에 가입하세요.", "Budameopsi gohyange doragaryeomyeon boheome gaiphaseyo.",
     "சுமையின்றித் தாய்நாட்டிற்குத் திரும்பக் காப்பீட்டில் சேருங்கள்.", "Sign up for insurance if you want to return home without a financial burden.", "medium"),
    ("체결하다", "chegyeolhada", "ஒப்பந்தம் செய்தல்.", "to conclude", "Foreign Worker Insurance-Related Words", 310,
     "보험 약정을 체결했어요.", "Boheom yakjeongeul chegyeolhaesseoyo.",
     "காப்பீட்டு ஒப்பந்தத்தை மேற்கொண்டேன்.", "I concluded the insurance contract.", "medium"),
    ("사고 입증 서류", "sago ipjeung seoryu", "விபத்தை நிரூபிக்கும் ஆவணம்.", "accident proof document", "Foreign Worker Insurance-Related Words", 310,
     "사고 입증 서류를 준비해서 제출하세요.", "Sago ipjeung seoryureul junbihaeseo jechulhaseyo.",
     "விபத்தை நிரூபிக்கும் ஆவணங்களைத் தயார் செய்து சமர்ப்பியுங்கள்.", "Prepare and submit the accident proof documents.", "medium"),
    ("출국예정사실 확인서", "chulguk yejeong sasil hwag-inseo", "எதிர்பார்க்கப்படும் புறப்பாட்டுச் சான்றிதழ்.", "certificate of expected departure", "Foreign Worker Insurance-Related Words", 310,
     "출국예정사실 확인서를 보험사에 제출하세요.", "Chulguk yejeong sasil hwag-inseoreul boheomsae jechulhaseyo.",
     "எதிர்பார்க்கப்படும் புறப்பாட்டுச் சான்றிதழை காப்பீட்டு நிறுவனத்தில் சமர்ப்பியுங்கள்.", "Submit the certificate of expected departure to the insurance company.", "medium"),
]

category_tags = {
    "Insurance and Insurance Benefits": "insurance-benefits",
    "Four Major Social Insurances": "four-major-social-insurances",
    "Insurance-Related Words": "insurance-related-words",
    "Illness, Injury, and Employment-Related Events": "illness-injury-employment-events",
    "Insurance Exclusive to Foreign Workers": "foreign-worker-insurance",
    "Foreign Worker Insurance-Related Words": "foreign-worker-insurance-related",
}
vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    item_id = f"ch60-v{index:03d}"
    image_path = ASSETS / "vocabulary" / "items" / f"{item_id}.webp"
    if not image_path.is_file():
        raise FileNotFoundError(f"Missing source vocabulary crop: {image_path}")
    vocabulary.append({
        "id": item_id,
        "chapter": 60,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-60/vocabulary/items/{item_id}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-60", category_tags[category]],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 60,
    "slug": "chapter-60",
    "title": "근로자 보험",
    "englishTitle": "Employment Insurance",
    "description": "Learn insurance and benefit vocabulary, use -는 바람에 and -(으)려면, discuss industrial accident compensation and insurance for foreign workers, and understand the Four Major Social Insurances.",
    "heroImage": "/images/chapter-60/hero-employment-insurance.webp",
    "categoryDescriptions": {
        "Insurance and Insurance Benefits": "Seven illustrated insurance and benefit expressions printed on page 307.",
        "Four Major Social Insurances": "National Pension, Health Insurance, Employment Insurance, and Industrial Accident Compensation Insurance shown on page 307.",
        "Insurance-Related Words": "Eight related words printed in the page 307 vocabulary panel.",
        "Illness, Injury, and Employment-Related Events": "Eight illustrated illness, injury, employment, and compensation terms printed on page 310.",
        "Insurance Exclusive to Foreign Workers": "Four types of insurance for foreign workers shown on page 310.",
        "Foreign Worker Insurance-Related Words": "Seven related terms printed in the page 310 vocabulary panel.",
    },
    "practicePattern": {
        "korean": "보험금을 신청하려면 병원 진단서가 필요합니다.",
        "romanization": "Boheomgeumeul sincheongharyeomyeon byeongwon jindanseoga piryo-hamnida.",
        "tamilMeaning": "காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்க மருத்துவமனைச் சான்றிதழ் தேவை.",
        "englishMeaning": "You need a hospital medical certificate to apply for insurance benefits.",
        "note": "The two Korean lines appear in the chapter-opening speech bubbles. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": [
        {
            "id": "cause-neun-baramye",
            "koreanPattern": "-는 바람에",
            "tamilTitle": "எதிர்பாராத அல்லது எதிர்மறை விளைவுக்கான காரணத்தைக் குறிக்கும் -는 바람에",
            "beginnerSummaryTamil": "எதிர்பாராத அல்லது விரும்பத்தகாத விளைவுக்கான காரணத்தைச் சொல்ல வினைச்சொல் வேருடன் ‘-는 바람에’ சேர்க்கப்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "வினைச்சொல்லுடன் -는 바람에",
                    "formula": "동사 어간 + -는 바람에 · 오다 → 오는 바람에 · 다치다 → 다치는 바람에",
                    "explanationTamil": "முதல் வாக்கியத்தில் கூறப்படும் செயல், எதிர்பாராத அல்லது எதிர்மறையான முடிவை ஏற்படுத்திய காரணம் என்பதைச் சொல்ல -는 바람에 பயன்படுத்துங்கள்.",
                },
            ],
            "examples": [
                {
                    "korean": "안전화를 안 신는 바람에 바닥에 미끄러졌어요.",
                    "romanization": "Anjeonhwareul an sinneun barame badage mikkeureojyeosseoyo.",
                    "tamilMeaning": "பாதுகாப்புக் காலணியை அணியாததால் தரையில் வழுக்கிவிட்டேன்.",
                    "source": "textbook",
                    "sourcePage": 308,
                },
                {
                    "korean": "비가 너무 많이 오는 바람에 오후 작업을 못 했어요.",
                    "romanization": "Biga neomu mani oneun barame ohu jageobeul mot haesseoyo.",
                    "tamilMeaning": "மிக அதிகமாக மழை பெய்ததால் பிற்பகல் வேலையைச் செய்ய முடியவில்லை.",
                    "source": "textbook",
                    "sourcePage": 308,
                },
                {
                    "korean": "가: 왜 여행을 못 갔어요?\n나: 감기에 걸리는 바람에 못 갔어요.",
                    "romanization": "Ga: Wae yeohaengeul mot gasseoyo? Na: Gamgie geollineun barame mot gasseoyo.",
                    "tamilMeaning": "அ: ஏன் பயணம் செல்ல முடியவில்லை? ஆ: சளி பிடித்ததால் செல்ல முடியவில்லை.",
                    "source": "textbook",
                    "sourcePage": 308,
                },
            ],
            "tipTamil": "-는 바람에-க்கு முன் வரும் வினைச்சொல், அடுத்த பகுதியில் வரும் விரும்பத்தகாத விளைவுக்கான காரணமாக இருக்கும்.",
            "sourcePages": [308],
        },
        {
            "id": "purpose-or-condition-(eu)ryeomyeon",
            "koreanPattern": "-(으)려면",
            "tamilTitle": "ஒரு செயலைச் செய்ய நிபந்தனை அல்லது தேவையைச் சொல்லும் -(으)려면",
            "beginnerSummaryTamil": "முதல் பகுதியில் கூறிய செயலைச் செய்ய விரும்பினால் அல்லது அது நிகழ வேண்டும் என்றால், இரண்டாம் பகுதியில் தேவையான செயலைக் கூற -(으)려면 பயன்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "받침 உள்ள வினைச்சொற்கள்",
                    "formula": "받침 O → -으려면 · 먹다 → 먹으려면",
                    "explanationTamil": "வினைச்சொல் வேரில் இறுதி மெய் இருந்தால் -으려면 சேர்க்கவும்.",
                },
                {
                    "titleTamil": "உயிரெழுத்து அல்லது ㄹ-இல் முடியும் வினைச்சொற்கள்",
                    "formula": "받침 X, ㄹ → -려면 · 가다 → 가려면 · 놀다 → 놀려면",
                    "explanationTamil": "வினைச்சொல் வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -려면 சேர்க்கவும்.",
                },
            ],
            "examples": [
                {
                    "korean": "점심을 먹으려면 구내식당으로 가면 돼요.",
                    "romanization": "Jeomsimeul meogeuryeomyeon gunaesikdang-euro gamyeon dwaeyo.",
                    "tamilMeaning": "மதிய உணவு சாப்பிட வேண்டுமென்றால் நிறுவன உணவகத்திற்குச் செல்லலாம்.",
                    "source": "textbook",
                    "sourcePage": 311,
                },
                {
                    "korean": "쉽게 잡초를 없애려면 예초기를 사용하세요.",
                    "romanization": "Swipge japchoreul eopsaeryeomyeon yecho-gireul sayonghaseyo.",
                    "tamilMeaning": "களைகளை எளிதாக அகற்ற வேண்டுமென்றால் புல்வெட்டும் கருவியைப் பயன்படுத்துங்கள்.",
                    "source": "textbook",
                    "sourcePage": 311,
                },
                {
                    "korean": "불고기를 만들려면 고기와 채소를 사야 돼요.",
                    "romanization": "Bulgogireul mandeullyeomyeon gogiwa chaesoreul saya dwaeyo.",
                    "tamilMeaning": "புல்கோகி செய்ய வேண்டுமென்றால் இறைச்சியும் காய்கறிகளும் வாங்க வேண்டும்.",
                    "source": "textbook",
                    "sourcePage": 311,
                },
            ],
            "tipTamil": "받침 உள்ள வினைச்சொற்களுக்கு -으려면; உயிரெழுத்து அல்லது ㄹ-இல் முடியும் வினைச்சொற்களுக்கு -려면 சேர்க்கவும்.",
            "sourcePages": [311],
        },
    ],
    "source": {
        "file": "60.pdf (user-provided source)",
        "pages": "Printed pages 306–315",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 306–315. The chapter opener and objectives, all 38 vocabulary entries and both unanswered word-bank exercises, both grammar explanations and exercises, the industrial-accident and return-cost-insurance conversations, speaking prompts, pronunciation rule, useful expression, two foreign-worker-insurance tables, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items are represented in the source-book sidecar.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(306, 316)),
        "limitations": [
            "Tracks 323, 324, 325, 326, and 327 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. Both word-bank exercises, grammar exercises, speaking prompts, reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
            "Tamil meanings and translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Insurance and Insurance Benefits",
        "Four Major Social Insurances",
        "Insurance-Related Words",
        "Illness, Injury, and Employment-Related Events",
        "Insurance Exclusive to Foreign Workers",
        "Foreign Worker Insurance-Related Words",
    ],
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 306,
    text("근로자 보험", "Employment Insurance", learnerTamil="பணியாளர் காப்பீடு"),
    [
        block("chapter-opening", "chapter-intro", text("근로자 보험", "Employment Insurance", learnerTamil="பணியாளர் காப்பீடு"), 1, 306,
            illustration=illustration("hero-employment-insurance.webp", "Printed page 306 chapter opener with the Employment Insurance title, workers, and the two insurance speech bubbles."),
            paragraphs=[
                text("문법: -는 바람에 · -(으)려면", learnerEnglish="Grammar: -는 바람에 · -(으)려면"),
                text("보험 및 보험금 관련 어휘", "Vocabulary Related to Insurance and Insurance Benefits"),
                text("외국인 근로자 전용 보험 관련 어휘", "Vocabulary Related to Insurance Exclusive to Foreign Workers"),
                text("문화와 정보: 외국인 근로자 관련 보험", "Culture & Information: Insurance for Foreign Workers"),
            ],
            examples=[
                text("상해 보험금을 신청하고 싶어요.", learnerEnglish="I want to apply for personal injury insurance benefits.", learnerTamil="காயக் காப்பீட்டுப் பயனுக்கு விண்ணப்பிக்க விரும்புகிறேன்."),
                text("보험금을 신청하려면 병원 진단서가 필요합니다.", learnerEnglish="You need a hospital medical certificate to apply for insurance benefits.", learnerTamil="காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்க மருத்துவமனைச் சான்றிதழ் தேவை."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 306,
            paragraphs=[
                text("가입한 보험의 보험금에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the insurance benefits of an insurance policy one has signed up for.", learnerTamil="சேர்ந்துள்ள காப்பீட்டின் பயன்கள் குறித்து கேட்டு பதிலளிக்க முடியும்."),
                text("외국인 근로자 관련 보험에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about insurance for foreign workers.", learnerTamil="வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடு குறித்து கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 307,
    text("어휘 1 · 보험 및 보험금", "Vocabulary 1 · Insurance and Insurance Benefits", learnerTamil="சொற்கள் 1 · காப்பீடும் காப்பீட்டுப் பயன்களும்"),
    [
        block("insurance-benefits-vocabulary", "vocabulary", text("보험 및 보험금 관련 어휘", "Insurance and Insurance Benefits", learnerTamil="காப்பீடும் காப்பீட்டுப் பயன்களும்"), 2, 307,
            illustration=illustration("vocabulary/insurance-benefits.webp", "Printed page 307 illustrated insurance expressions, including paying premiums, claiming benefits, and receiving compensation."),
            vocabularyIds=[f"ch60-v{index:03d}" for index in range(1, 8)]),
        block("four-major-social-insurances", "related-words", text("4대 사회보험", "Four Major Social Insurances", learnerTamil="நான்கு முக்கிய சமூகக் காப்பீடுகள்"), 2, 307,
            source_note="The four insurance names are shown in the central diagram on printed page 307.",
            illustration=illustration("vocabulary/four-major-social-insurances.webp", "Printed page 307 diagram naming National Pension, Health Insurance, Employment Insurance, and Industrial Accident Compensation Insurance."),
            vocabularyIds=[f"ch60-v{index:03d}" for index in range(8, 12)]),
        block("insurance-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 307,
            source_note="The eight Korean terms and English glosses appear in the blue vocabulary panel.",
            illustration=illustration("vocabulary/insurance-related-words.webp", "Printed page 307 related-word panel with proof, medical expenses, anyone, benefit, medical bills, employer, indigestion, and hospitalization."),
            vocabularyIds=[f"ch60-v{index:03d}" for index in range(12, 20)]),
        block("insurance-benefits-word-bank-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 2, 307,
            illustration=illustration("practice/insurance-benefits-word-bank.webp", "Printed page 307 insurance word-bank exercise; the hospitalization example is complete and three blanks remain unanswered."),
            examples=[text("[보기] 일을 하다가 넘어져서 다리를 다쳤습니다. 그래서 수술을 받고 한 달 동안 병원에 [보기] 입원했습니다.", learnerEnglish="[Example] I fell while working and injured my leg. I had surgery and was hospitalized for a month.", learnerTamil="[எடுத்துக்காட்டு] வேலையின்போது கீழே விழுந்து காலில் காயமடைந்தேன். அறுவைச் சிகிச்சைக்குப் பிறகு ஒரு மாதம் மருத்துவமனையில் இருந்தேன்.")],
            activities=[activity("insurance-benefits-word-bank", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("입원하다", learnerEnglish="to be hospitalized", learnerTamil="மருத்துவமனையில் அனுமதிக்கப்படுதல்"),
                    text("청구하다", learnerEnglish="to claim", learnerTamil="கோருதல்"),
                    text("휴업 급여", learnerEnglish="temporary layoff benefits", learnerTamil="தற்காலிக வேலைநிறுத்தப் பயன்தொகை"),
                    text("산재보험", learnerEnglish="Industrial Accident Compensation Insurance", learnerTamil="தொழிலிட விபத்துக் காப்பீடு"),
                ],
                questions=[question("insurance-benefits-word-bank-passage", text(
                    "일을 못 했지만 (1) ______________________________에 가입돼 있어서 (2) ______________________________을/를 받을 수 있다고 합니다. 그래서 필요한 서류를 준비해서 보험금을 (3) ______________________________(으)려고 합니다.",
                    learnerEnglish="Although I could not work, I am signed up for (1) ____________________, so I was told I can receive (2) ____________________. I will prepare the required documents and (3) ____________________ the insurance benefits.",
                    learnerTamil="வேலை செய்ய முடியாவிட்டாலும் (1) ____________________ காப்பீட்டில் சேர்ந்துள்ளதால் (2) ____________________ பெறலாம் என்று கூறுகிறார்கள். தேவையான ஆவணங்களைத் தயார் செய்து காப்பீட்டுத் தொகையை (3) ____________________ விரும்புகிறேன்."))],
                note="The printed hospitalization example is complete; all three remaining word-bank blanks are unanswered.")]),
    ]))

pages.append(page(3, 308,
    text("문법 1 · -는 바람에", "Grammar 1 · -는 바람에", learnerTamil="இலக்கணம் 1 · -는 바람에"),
    [
        block("cause-neun-baramye-grammar", "grammar", text("-는 바람에", learnerEnglish="-는 바람에", learnerTamil="எதிர்பாராத விளைவுக்கான காரணத்தைக் குறிக்கும் -는 바람에"), 3, 308,
            illustration=illustration("grammar/cause-neun-baramye-pattern.webp", "Printed page 308 -는 바람에 grammar explanation and three usage examples."),
            paragraphs=[
                text("‘-는 바람에’는 동사에 붙어 앞의 내용이 예상하지 못한 결과나 부정적인 결과의 이유나 원인이 됨을 나타낸다.", "‘-는 바람에’ is attached to verbs and indicates that the content of the first clause is the reason or cause of an unexpected or negative outcome.", learnerTamil="‘-는 바람에’ வினைச்சொல்லுடன் சேர்ந்து, முதல் பகுதியில் கூறியது எதிர்பாராத அல்லது எதிர்மறை விளைவுக்கான காரணம் என்பதைச் சொல்கிறது."),
            ],
            examples=[
                text("안전화를 안 신는 바람에 바닥에 미끄러졌어요.", learnerEnglish="I slipped on the floor because I was not wearing safety shoes.", learnerTamil="பாதுகாப்புக் காலணியை அணியாததால் தரையில் வழுக்கிவிட்டேன்."),
                text("비가 너무 많이 오는 바람에 오후 작업을 못 했어요.", learnerEnglish="I could not work in the afternoon because it rained so much.", learnerTamil="மிக அதிகமாக மழை பெய்ததால் பிற்பகல் வேலையைச் செய்ய முடியவில்லை."),
                text("가: 왜 여행을 못 갔어요?\n나: 감기에 걸리는 바람에 못 갔어요.", learnerEnglish="A: Why couldn't you go on the trip?\nB: I caught a cold, so I couldn't go.", learnerTamil="அ: ஏன் பயணம் செல்ல முடியவில்லை?\nஆ: சளி பிடித்ததால் செல்ல முடியவில்லை."),
            ]),
        block("cause-neun-baramye-picture-sentences", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 308,
            illustration=illustration("practice/cause-neun-baramye-picture-sentences.webp", "Printed page 308 picture exercise with a completed hand-injury example and four unanswered sentences."),
            examples=[text("[보기] 작업을 하다가 손을 다치는 바람에 치료를 받았어요. (다치다)", learnerTamil="[எடுத்துக்காட்டு] வேலை செய்துகொண்டிருந்தபோது கையில் காயமடைந்ததால் சிகிச்சை பெற்றேன். (காயமடைதல்)")],
            activities=[activity("cause-neun-baramye-picture-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("cause-neun-baramye-picture-1", text("(1) 밥을 너무 빨리 ______________________________ 체한 것 같아요. (먹다)", learnerEnglish="(1) I think I got indigestion because I ____________________ the meal too quickly. (eat)", learnerTamil="(1) உணவை மிக விரைவாக ____________________தால் அஜீரணமானது போலிருக்கிறது. (சாப்பிடுதல்)")),
                    question("cause-neun-baramye-picture-2", text("(2) 원목에 구멍을 잘못 ______________________________ 다시 작업해야 돼요. (뚫다)", learnerEnglish="(2) I made the hole in the wood incorrectly, so I have to do the work again. (drill)", learnerTamil="(2) மரத்தில் துளையைத் தவறாக ____________________தால் மீண்டும் வேலை செய்ய வேண்டும். (துளையிடுதல்)")),
                    question("cause-neun-baramye-picture-3", text("(3) 계단에서 ______________________________ 다리를 다쳤어요. (넘어지다)", learnerEnglish="(3) I injured my leg because I ____________________ on the stairs. (fall)", learnerTamil="(3) படிக்கட்டில் ____________________தால் காலில் காயமடைந்தேன். (விழுதல்)")),
                    question("cause-neun-baramye-picture-4", text("(4) 페인트를 잘못 ______________________________ 다시 작업해야 돼요. (칠하다)", learnerEnglish="(4) I painted it incorrectly, so I have to do the work again. (paint)", learnerTamil="(4) வண்ணத்தைத் தவறாக ____________________தால் மீண்டும் வேலை செய்ய வேண்டும். (வண்ணம் பூசுதல்)")),
                ],
                note="The printed hand-injury example is complete; the four picture-based sentences remain unanswered.")]),
        block("cause-neun-baramye-conversation-completion", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 308,
            illustration=illustration("practice/cause-neun-baramye-conversation-completion.webp", "Printed page 308 conversation word bank, one completed example, and three unanswered conversation blanks."),
            examples=[text("[보기] 가: 어제 병원에 왜 갔어요?\n나: 친구가 작업하다가 사고를 당하는 바람에 병원에 입원했거든요.", learnerEnglish="[Example] A: Why did you go to the hospital yesterday?\nB: My friend had an accident at work and was hospitalized.", learnerTamil="[எடுத்துக்காட்டு] அ: நேற்று ஏன் மருத்துவமனைக்குச் சென்றீர்கள்?\nஆ: என் நண்பருக்கு வேலையில் விபத்து ஏற்பட்டதால் மருத்துவமனையில் அனுமதிக்கப்பட்டார்.")],
            activities=[activity("cause-neun-baramye-conversations", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", learnerEnglish="Complete the conversations with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("떨어지다", learnerEnglish="to fall", learnerTamil="விழுதல்"),
                    text("사고를 당하다", learnerEnglish="to have an accident", learnerTamil="விபத்துக்குள்ளாகுதல்"),
                    text("고장이 나다", learnerEnglish="to break down", learnerTamil="பழுதடைதல்"),
                    text("놓고 가다", learnerEnglish="to leave behind", learnerTamil="விட்டுச் செல்லுதல்"),
                ],
                questions=[
                    question("cause-neun-baramye-conversation-1", text("(1) 가: 왜 오늘 보험 가입을 못 했어요?\n나: 외국인 등록증을 기숙사에 ______________________________ 못 했어요. 그래서 내일 하기로 했어요.", learnerTamil="(1) அ: இன்று ஏன் காப்பீட்டில் சேர முடியவில்லை?\nஆ: வெளிநாட்டவர் பதிவுச் சான்றிதழை விடுதியில் ____________________ முடியவில்லை. அதனால் நாளை செய்ய முடிவு செய்தேன்.")),
                    question("cause-neun-baramye-conversation-2", text("(2) 가: 지금 산재보험금을 받고 있어요?\n나: 네, 일을 하다 사다리에서 ______________________________ 허리를 다쳤거든요.", learnerTamil="(2) அ: இப்போது தொழிலிட விபத்துக் காப்பீட்டுத் தொகை பெறுகிறீர்களா?\nஆ: ஆம், வேலை செய்யும்போது ஏணியிலிருந்து ____________________தால் முதுகில் காயமடைந்தேன்.")),
                    question("cause-neun-baramye-conversation-3", text("(3) 가: 왜 어제 늦게 퇴근했어요?\n나: 기계가 갑자기 ______________________________ 늦게 퇴근했어요.", learnerTamil="(3) அ: நேற்று ஏன் தாமதமாக வேலை முடித்துச் சென்றீர்கள்?\nஆ: இயந்திரம் திடீரென்று ____________________தால் தாமதமாகச் சென்றேன்.")),
                ],
                note="The printed accident example is complete; the three conversation blanks remain unanswered.")]),
    ]))

pages.append(page(4, 309,
    text("대화 1 · 산업 재해 보험", "Conversation 1 · Industrial Accident Compensation Insurance", learnerTamil="உரையாடல் 1 · தொழிலிட விபத்துக் காப்பீடு"),
    [
        block("industrial-accident-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 309,
            illustration=illustration("conversation/industrial-accident-insurance-dialogue.webp", "Printed page 309 conversation about an injured worker receiving industrial accident compensation and medical benefits."),
            audio={"track": 323, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("진수 씨, 고용허가제로 한국에 온 외국인 근로자도 산재보험금을 받을 수 있어요?", "Jinsu, can foreign workers who came to Korea through the Employment Permit System also receive industrial accident compensation insurance benefits?")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("산재보험은 고용주가 반드시 가입해야 되니까 누구나 보험금을 받을 수 있어요. 무슨 일이 있어요?", "Since employers must sign up for industrial accident compensation insurance, anyone is able to receive insurance benefits. Is something wrong?")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("친구가 작업을 하다가 다리를 다치는 바람에 입원을 했거든요. 그런데 병원비가 많이 나올까 봐 걱정하고 있어요.", "A friend injured his leg while working and was hospitalized as a result. But he's worried the hospital expenses will be too high.")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("일을 하다가 다쳤으면 산재보험금을 받을 수 있어요. 그리고 직장인이면 건강보험에 가입이 되어 있을 테니까 의료비 혜택도 받을 수 있고요.", "If he was injured while working, he can receive industrial accident compensation insurance benefits. And if he’s an employee, he should be signed up for health insurance, so he can also receive medical benefits.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("그래요? 친구한테 보험 혜택을 받을 수 있다고 빨리 알려 줘야겠어요.", "Really? I have to quickly let my friend know that he can receive insurance benefits.")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("네. 마두 씨도 작업할 때 조심하세요.", "Yes. You, too, should be careful while working, Madhu.")]},
            ]),
        block("industrial-accident-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 309,
            illustration=illustration("practice/industrial-accident-insurance-answer-me.webp", "Printed page 309 Answer Me box with two unanswered comprehension questions."),
            activities=[activity("industrial-accident-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("industrial-accident-question-1", text("마두 씨 친구는 지금 어디에 있어요?", "Where is Madhu's friend right now?", learnerTamil="மாதுவின் நண்பர் இப்போது எங்கே இருக்கிறார்?")),
                    question("industrial-accident-question-2", text("직장에서 일하다가 다치면 무슨 보험금을 받을 수 있어요?", "What insurance benefits can a worker receive if injured at work?", learnerTamil="வேலையின்போது காயமடைந்தால் எந்தக் காப்பீட்டுப் பயனைப் பெறலாம்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("industrial-accident-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 309,
            illustration=illustration("practice/industrial-accident-insurance-speaking.webp", "Printed page 309 speaking activity with a completed hospital example and two injury-insurance cue sets."),
            examples=[text("가: 무슨 일로 오셨어요?\n나: 허리 수술을 받는 바람에 일을 못 하고 있어요. 의료비 혜택을 받을 수 있을까요?\n가: 먼저 지급 심사를 받아야 하니까 서류를 제출하세요.", learnerTamil="அ: என்ன காரணமாக வந்தீர்கள்?\nஆ: முதுகு அறுவைச் சிகிச்சை செய்ததால் வேலை செய்ய முடியவில்லை. மருத்துவச் செலவுப் பயனைப் பெற முடியுமா?\nஅ: முதலில் வழங்கல் மதிப்பாய்வுக்கு உட்பட வேண்டும்; எனவே ஆவணங்களைச் சமர்ப்பியுங்கள்.")],
            activities=[activity("industrial-accident-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", learnerEnglish="Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("허리 수술을 받다, 의료비 혜택", learnerEnglish="have back surgery; medical expense benefits", learnerTamil="முதுகு அறுவைச் சிகிச்சை பெறுதல்; மருத்துவச் செலவுப் பயன்"),
                    text("공장에서 손을 다치다, 산재보험금", learnerEnglish="injure a hand at a factory; industrial accident compensation benefits", learnerTamil="தொழிற்சாலையில் கையில் காயமடைதல்; தொழிலிட விபத்துக் காப்பீட்டுத் தொகை"),
                ],
                note="The printed hospital dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("inserted-s-pronunciation", "pronunciation", text("발음 · 사이시옷 뒤의 ㄴ 첨가", "PRONUNCIATION", learnerTamil="உச்சரிப்பு · 사이시옷-க்கு பின் ㄴ சேர்த்தல்"), 4, 309,
            illustration=illustration("pronunciation/siot-i-pronunciation.webp", "Printed page 309 pronunciation rule for an inserted ㅅ followed by 이, with 깻잎, 나뭇잎, and 베갯잇 examples."),
            audio={"track": 324, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[text("사이시옷 뒤에 ‘이’ 소리가 결합되는 경우에는 [ㄴㄴ]으로 발음한다.", "When an ‘inserted ㅅ’ is followed by ‘이’, the resulting pronunciation is [ㄴㄴ].", learnerTamil="சேர்க்கப்பட்ட ㅅ-ஐத் தொடர்ந்து ‘이’ ஒலி வந்தால், அது [ㄴㄴ] என உச்சரிக்கப்படுகிறது.")],
            examples=[
                text("(1) 깻잎[깬닙 → 깬닙] · 나뭇잎[나문닙 → 나문닙]"),
                text("(2) 베갯잇[베갠닙 → 베갠닐]"),
            ]),
    ]))

pages.append(page(5, 310,
    text("어휘 2 · 외국인 근로자 전용 보험", "Vocabulary 2 · Insurance Exclusive to Foreign Workers", learnerTamil="சொற்கள் 2 · வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடு"),
    [
        block("foreign-worker-insurance-vocabulary", "vocabulary", text("외국인 근로자 전용 보험 관련 어휘", "Insurance Exclusive to Foreign Workers", learnerTamil="வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடு"), 5, 310,
            illustration=illustration("vocabulary/foreign-worker-insurance-terms.webp", "Printed page 310 illustrated terms for illness, injury, disability, death, disaster, unpaid wages, severance pay, and fines."),
            vocabularyIds=[f"ch60-v{index:03d}" for index in range(20, 28)]),
        block("foreign-worker-insurance-types", "related-words", text("외국인 근로자 전용 보험", "Insurance Exclusive to Foreign Workers", learnerTamil="வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடு"), 5, 310,
            source_note="The four insurance types are shown in the central diagram on printed page 310.",
            illustration=illustration("vocabulary/foreign-worker-insurance-types.webp", "Printed page 310 diagram naming Departure Guarantee, Return Cost, Pay Guarantee, and Personal Injury Insurance."),
            vocabularyIds=[f"ch60-v{index:03d}" for index in range(28, 32)]),
        block("foreign-worker-insurance-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 310,
            source_note="The seven Korean terms and printed English glosses appear in the blue vocabulary panel.",
            illustration=illustration("vocabulary/foreign-worker-insurance-related-words.webp", "Printed page 310 related-word panel with lump sum, medical certificate, insurance contract, burden-free, conclude, accident proof document, and certificate of expected departure."),
            vocabularyIds=[f"ch60-v{index:03d}" for index in range(32, 39)]),
        block("foreign-worker-insurance-word-bank-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 5, 310,
            illustration=illustration("practice/foreign-worker-insurance-word-bank.webp", "Printed page 310 insurance word-bank exercise; the Pay Guarantee Insurance example is complete and three blanks remain unanswered."),
            examples=[text("[보기] 지난번 회사에서 못 받은 월급이 있어서 임금체불보증보험금을 신청하고 왔습니다. 그동안 못 받은 월급을 다 받을 수 있다고 합니다.", learnerEnglish="[Example] I applied for Pay Guarantee Insurance because I had wages that I did not receive from my previous company. I heard I can receive all the unpaid wages.", learnerTamil="[எடுத்துக்காட்டு] முந்தைய நிறுவனத்திடமிருந்து கிடைக்காத ஊதியம் இருந்ததால் ஊதிய உத்தரவாதக் காப்பீட்டுத் தொகைக்கு விண்ணப்பித்தேன். நிலுவையில் உள்ள ஊதியம் முழுவதையும் பெறலாம் என்று கூறுகிறார்கள்.")],
            activities=[activity("foreign-worker-insurance-word-bank", "open-response",
                text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", learnerEnglish="Complete the sentences with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("출국만기보험금", learnerEnglish="Departure Guarantee Insurance benefits", learnerTamil="புறப்படும் கால நிறைவுக் காப்பீட்டுத் தொகை"),
                    text("귀국비용보험", learnerEnglish="Return Cost Insurance", learnerTamil="தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீடு"),
                    text("임금체불보증보험금", learnerEnglish="Pay Guarantee Insurance benefits", learnerTamil="நிலுவை ஊதிய உத்தரவாதக் காப்பீட்டுத் தொகை"),
                    text("상해보험", learnerEnglish="Personal Injury Insurance", learnerTamil="காயத்திற்கான காப்பீடு"),
                ],
                questions=[
                    question("foreign-worker-insurance-word-bank-1", text("(1) 일을 마치고 집으로 돌아갈 때 필요한 비용을 준비하기 위해서 ______________________________에 가입했습니다. 보험료는 세 번으로 나누어서 내도 된다고 합니다.", learnerTamil="(1) வேலையை முடித்துவிட்டு வீட்டிற்குத் திரும்புவதற்குத் தேவையான செலவுக்காக ____________________ காப்பீட்டில் சேர்ந்தேன். தவணையை மூன்று முறை பிரித்துச் செலுத்தலாம் என்கிறார்கள்.")),
                    question("foreign-worker-insurance-word-bank-2", text("(2) 주말에 축구를 하다가 다리를 다쳤습니다. 다행히 ______________________________에 가입해 놓아서 병원비 걱정은 안 해도 됩니다.", learnerTamil="(2) வார இறுதியில் கால்பந்து விளையாடும்போது காலில் காயமடைந்தேன். அதிர்ஷ்டவசமாக ____________________ காப்பீட்டில் சேர்ந்துள்ளதால் மருத்துவமனைச் செலவைப் பற்றி கவலைப்பட வேண்டியதில்லை.")),
                    question("foreign-worker-insurance-word-bank-3", text("(3) 한국에서 3년 동안 일하고 미얀마로 돌아갑니다. 퇴직금을 정산하기 전에 ______________________________ 금액을 알고 싶어서 보험사에 확인을 요청해 두었습니다.", learnerTamil="(3) கொரியாவில் மூன்று ஆண்டுகள் வேலை செய்து மியான்மருக்குத் திரும்புகிறேன். பணிநிறைவு தொகையை முடிப்பதற்கு முன் ____________________ தொகையை அறிய காப்பீட்டு நிறுவனத்திடம் கேட்டுள்ளேன்.")),
                ],
                note="The printed Pay Guarantee Insurance example is complete; the three remaining word-bank sentences remain unanswered.")]),
    ]))

pages.append(page(6, 311,
    text("문법 2 · -(으)려면", "Grammar 2 · -(으)려면", learnerTamil="இலக்கணம் 2 · -(으)려면"),
    [
        block("purpose-or-condition-grammar", "grammar", text("-(으)려면", learnerEnglish="-(으)려면", learnerTamil="செய்ய வேண்டிய நிபந்தனை அல்லது தேவையைக் குறிக்கும் -(으)려면"), 6, 311,
            illustration=illustration("grammar/-(eu)ryeomyeon-pattern.webp", "Printed page 311 -(으)려면 grammar explanation, conjugation table, and three examples."),
            paragraphs=[
                text("‘-(으)려면’은 동사에 붙어 앞 절의 행위를 하고 싶거나 앞 절의 상황이 이루어지기를 희망한다면 뒤 절의 행위가 필요함을 나타낸다.", "‘-(으)려면’ is attached to verbs and indicates that if one wants to perform the action in the first clause or hopes for the situation in the first clause to come true, the action in the second clause is necessary.", learnerTamil="முதல் பகுதியில் கூறிய செயலைச் செய்ய விரும்பினால் அல்லது அந்தச் சூழல் நிகழ வேண்டும் என்றால், இரண்டாம் பகுதியில் கூறும் செயல் தேவை என்பதை ‘-(으)려면’ குறிக்கிறது."),
                text("받침 O: -으려면 · 받침 X, 받침 ‘ㄹ’: -려면", learnerTamil="받침 உள்ள வினைச்சொற்கள்: -으려면 · 받침 இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்கள்: -려면"),
            ],
            examples=[
                text("점심을 먹으려면 구내식당으로 가면 돼요.", learnerEnglish="If you want to eat lunch, you can go to the cafeteria.", learnerTamil="மதிய உணவு சாப்பிட வேண்டுமென்றால் நிறுவன உணவகத்திற்குச் செல்லலாம்."),
                text("쉽게 잡초를 없애려면 예초기를 사용하세요.", learnerEnglish="If you want to remove weeds easily, use a weed cutter.", learnerTamil="களைகளை எளிதாக அகற்ற வேண்டுமென்றால் புல்வெட்டும் கருவியைப் பயன்படுத்துங்கள்."),
                text("불고기를 만들려면 고기와 채소를 사야 돼요.", learnerEnglish="If you want to make bulgogi, you have to buy meat and vegetables.", learnerTamil="புல்கோகி செய்ய வேண்டுமென்றால் இறைச்சியும் காய்கறிகளும் வாங்க வேண்டும்."),
            ]),
        block("purpose-or-condition-sentence-completion", "activity", text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."), 6, 311,
            illustration=illustration("practice/-(eu)ryeomyeon-sentences.webp", "Printed page 311 -(으)려면 sentence exercise with one completed example and four unanswered sentences."),
            examples=[text("[보기] 한국어를 잘하려면 매일 연습하면 돼요. (잘하다)", learnerTamil="[எடுத்துக்காட்டு] கொரிய மொழியை நன்றாகப் பேச விரும்பினால் தினமும் பயிற்சி செய்தால் போதும். (நன்றாகச் செய்தல்)")],
            activities=[activity("purpose-or-condition-sentences", "open-response",
                text("[보기]와 같이 문장을 완성하세요.", learnerEnglish="Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("purpose-or-condition-sentence-1", text("(1) 통역 서비스를 ______________________________ 외국인력상담센터에 전화하면 돼요. (이용하다)", learnerTamil="(1) மொழிபெயர்ப்பு சேவையை ____________________ வெளிநாட்டவர் ஆலோசனை மையத்துக்கு அழைத்தால் போதும். (பயன்படுத்துதல்)")),
                    question("purpose-or-condition-sentence-2", text("(2) 상해보험을 ______________________________ 사고를 입증할 수 있는 서류가 필요해요. (청구하다)", learnerTamil="(2) காயக் காப்பீட்டைக் ____________________ விபத்தை நிரூபிக்கும் ஆவணங்கள் தேவை. (கோருதல்)")),
                    question("purpose-or-condition-sentence-3", text("(3) 귀국비용보험금을 ______________________________ 출국예정사실 확인서를 제출해야 돼요. (받다)", learnerTamil="(3) தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீட்டுத் தொகையை ____________________ எதிர்பார்க்கப்படும் புறப்பாட்டுச் சான்றிதழைச் சமர்ப்பிக்க வேண்டும். (பெறுதல்)")),
                    question("purpose-or-condition-sentence-4", text("(4) E-9 비자로 한국에서 ______________________________ 한국어능력시험(EPS-TOPIK)에 합격해야 돼요. (취업하다)", learnerTamil="(4) E-9 விசாவில் கொரியாவில் ____________________ கொரிய மொழித் திறன் தேர்வில் (EPS-TOPIK) தேர்ச்சி பெற வேண்டும். (வேலை செய்தல்)")),
                ],
                note="The printed Korean-study example is complete; all four sentence blanks remain unanswered.")]),
        block("purpose-or-condition-speaking", "activity", text("알맞은 것을 골라 [보기]와 같이 대화해 보세요.", "Practice speaking with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடிப் பயிற்சி செய்யுங்கள்."), 6, 311,
            illustration=illustration("practice/-(eu)ryeomyeon-speaking.webp", "Printed page 311 speaking exercise with a completed workplace-change example, three picture prompts, and four cue phrases."),
            examples=[text("[보기] 가: 작업장을 옮기고 싶어요.\n나: 작업장을 옮기려면 같은 업종에서 새 회사를 찾아야 돼요.", learnerEnglish="[Example] A: I want to change workplaces.\nB: If you want to change workplaces, you need to find a new company in the same industry.", learnerTamil="[எடுத்துக்காட்டு] அ: வேலை இடத்தை மாற்ற விரும்புகிறேன்.\nஆ: வேலை இடத்தை மாற்ற வேண்டுமென்றால் அதே துறையில் புதிய நிறுவனத்தைக் கண்டுபிடிக்க வேண்டும்.")],
            activities=[activity("purpose-or-condition-speaking-cues", "speaking",
                text("알맞은 것을 골라 [보기]와 같이 대화해 보세요.", learnerEnglish="Practice speaking with the correct options as shown in the example.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து எடுத்துக்காட்டைப் போல உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("진단서를 제출하다", learnerEnglish="to submit a medical certificate", learnerTamil="மருத்துவச் சான்றிதழைச் சமர்ப்பித்தல்"),
                    text("귀국비용보험에 가입하다", learnerEnglish="to sign up for Return Cost Insurance", learnerTamil="தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீட்டில் சேருதல்"),
                    text("같은 업종에서 새 회사를 찾다", learnerEnglish="to find a new company in the same industry", learnerTamil="அதே துறையில் புதிய நிறுவனத்தைக் கண்டுபிடித்தல்"),
                    text("출국예정신고를 하다", learnerEnglish="to report expected departure", learnerTamil="எதிர்பார்க்கப்படும் புறப்பாட்டைப் பதிவு செய்தல்"),
                ],
                questions=[
                    question("purpose-or-condition-speaking-1", text("(1) 가: 장애 보상금을 받고 싶어요.\n나: ______________________________", learnerTamil="(1) அ: மாற்றுத்திறனுக்கான இழப்பீட்டைப் பெற விரும்புகிறேன்.\nஆ: ____________________")),
                    question("purpose-or-condition-speaking-2", text("(2) 가: 일을 마치고 돌아갈 때 필요한 비용을 미리 준비하고 싶어요.\n나: ______________________________", learnerTamil="(2) அ: வேலையை முடித்துவிட்டு திரும்பும்போது தேவைப்படும் செலவை முன்கூட்டியே தயார் செய்ய விரும்புகிறேன்.\nஆ: ____________________")),
                    question("purpose-or-condition-speaking-3", text("(3) 가: 출국 전에 출국만기보험금을 신청하고 싶어요.\n나: ______________________________", learnerTamil="(3) அ: புறப்படுவதற்கு முன் Departure Guarantee காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்க விரும்புகிறேன்.\nஆ: ____________________")),
                ],
                note="The printed workplace-change example is complete; the three picture-based speaking prompts remain unanswered.")]),
    ]))

pages.append(page(7, 312,
    text("대화 2 · 귀국비용보험", "Conversation 2 · Return Cost Insurance", learnerTamil="உரையாடல் 2 · தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீடு"),
    [
        block("return-cost-insurance-conversation", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 312,
            illustration=illustration("conversation/return-cost-insurance-dialogue.webp", "Printed page 312 conversation explaining Return Cost Insurance and Personal Injury Insurance for foreign workers."),
            audio={"track": 325, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "칼로", "speakerEnglish": "Carlo", "lines": [text("E-9 비자로 한국에 온 근로자인데 출국만기보험에 가입하고 싶어요.", "I am a worker who came to Korea on an E-9 visa, and I want to sign up for the Departure Guarantee Insurance.")]},
                {"speaker": "직원", "speakerEnglish": "Staff member", "lines": [text("그러세요? 그런데 출국만기보험은 사업주가 근로자를 위해 가입하는 보험이에요. 외국인 근로자는 귀국비용보험과 상해보험에 가입하시면 돼요.", "Is that so? But Departure Guarantee Insurance is insurance that the employer signs up for on behalf of the worker. Foreign workers should sign up for the Return Cost Insurance and Personal Injury Insurance.")]},
                {"speaker": "칼로", "speakerEnglish": "Carlo", "lines": [text("상해보험은 아는데 귀국비용보험은 처음 들어요. 어떤 보험이에요?", "I know about Personal Injury Insurance, but this is the first time I'm hearing about Return Cost Insurance. What kind of insurance is it?")]},
                {"speaker": "직원", "speakerEnglish": "Staff member", "lines": [text("귀국에 필요한 비용을 준비하기 위한 보험이에요. 근로계약이 끝나고 부담없이 고향에 돌아가려면 반드시 가입해야 돼요.", "It's insurance to prepare for the costs needed to return home. If you want to return to your hometown after your work contract finishes without any burden, you must sign up for it.")]},
                {"speaker": "칼로", "speakerEnglish": "Carlo", "lines": [text("네, 알겠습니다. 그런데 보험금은 얼마예요?", "Okay, I see. But how much is the insurance premium?")]},
                {"speaker": "직원", "speakerEnglish": "Staff member", "lines": [text("국가별로 내야 하는 금액이 다른데 일시금으로 내거나 3회 이내로 나누어 내시면 돼요.", "The amount you need to pay varies depending on the country, but you can pay it in a lump sum or in up to three installments.")]},
            ]),
        block("return-cost-insurance-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 312,
            illustration=illustration("practice/return-cost-insurance-answer-me.webp", "Printed page 312 Answer Me box with two unanswered comprehension questions."),
            activities=[activity("return-cost-insurance-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", learnerEnglish="Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("return-cost-insurance-question-1", text("칼로 씨는 왜 여기에 왔어요?", "Why did Carlo come here?", learnerTamil="கார்லோ ஏன் இங்கே வந்தார்?")),
                    question("return-cost-insurance-question-2", text("외국인 근로자가 들어야 하는 보험은 뭐예요?", "What insurance should foreign workers sign up for?", learnerTamil="வெளிநாட்டுப் பணியாளர்கள் எந்தக் காப்பீட்டில் சேர வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("return-cost-insurance-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 312,
            illustration=illustration("practice/return-cost-insurance-speaking.webp", "Printed page 312 speaking activity with a completed insurance-enrollment example and a second insurance-claim cue set."),
            examples=[text("가: 외국인 근로자는 무슨 보험에 가입해야 돼요?\n나: 귀국비용보험에 가입해야 돼요.\n가: 보험에 가입하려면 어떻게 해야 돼요?\n나: 취업 교육을 받을 때 약정을 체결하거나 별도로 보험사에 가서 가입하면 돼요.", learnerTamil="அ: வெளிநாட்டுப் பணியாளர்கள் எந்தக் காப்பீட்டில் சேர வேண்டும்?\nஆ: தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீட்டில் சேர வேண்டும்.\nஅ: காப்பீட்டில் சேர என்ன செய்ய வேண்டும்?\nஆ: வேலைவாய்ப்புப் பயிற்சியின்போது ஒப்பந்தம் செய்யலாம் அல்லது காப்பீட்டு நிறுவனத்திற்குச் சென்று சேரலாம்.")],
            activities=[activity("return-cost-insurance-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", learnerEnglish="Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("귀국비용보험, 보험에 가입하다, 취업 교육을 받을 때 약정을 체결하거나 별도로 보험사에 가서 가입하다", learnerTamil="தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீடு; காப்பீட்டில் சேருதல்; வேலைவாய்ப்புப் பயிற்சியின்போது ஒப்பந்தம் செய்தல் அல்லது காப்பீட்டு நிறுவனத்தில் சேருதல்"),
                    text("상해보험, 나중에 보험금을 신청하다, 신청서와 신분증, 진단서를 제출하다", learnerTamil="காயக் காப்பீடு; பின்னர் காப்பீட்டுத் தொகைக்கு விண்ணப்பித்தல்; விண்ணப்பம், அடையாள அட்டை, மருத்துவச் சான்றிதழ் சமர்ப்பித்தல்"),
                ],
                note="The printed Return Cost Insurance dialogue is a completed example; the Personal Injury Insurance cue set remains a speaking prompt.")]),
        block("useful-expression-look-pleased", "useful-expression", text("얼굴이 좋아 보여요.", "You look pleased.", learnerTamil="உங்கள் முகம் மகிழ்ச்சியாகத் தெரிகிறது."), 7, 312,
            source_note="Audio track 326 accompanies the useful expression; the printed two-line dialogue is preserved here.",
            illustration=illustration("useful-expression/you-look-pleased.webp", "Printed page 312 useful expression 얼굴이 좋아 보여요 and its short dialogue."),
            audio={"track": 326, "status": "unavailable", "note": AUDIO_NOTE},
            examples=[
                text("가: 얼굴이 좋아 보여요. 좋은 일 있어요?", "A: You look pleased. Is there something good going on?", learnerTamil="அ: உங்கள் முகம் மகிழ்ச்சியாகத் தெரிகிறது. நல்ல செய்தி ஏதாவது இருக்கிறதா?"),
                text("나: 네, 다음 휴가 때 가족들이 한국에 오기로 했어요.", "B: Yes, my family is coming to Korea during the next holiday.", learnerTamil="ஆ: ஆம், அடுத்த விடுமுறையில் என் குடும்பத்தினர் கொரியாவுக்கு வர முடிவு செய்துள்ளனர்."),
            ]),
    ]))

pages.append(page(8, 313,
    text("외국인 근로자 관련 보험", "Insurance Related to Foreign Workers", learnerTamil="வெளிநாட்டுப் பணியாளர்கள் தொடர்பான காப்பீடு"),
    [
        block("foreign-worker-insurance-culture", "culture", text("외국인 근로자 관련 보험", "Insurance Related to Foreign Workers", learnerTamil="வெளிநாட்டுப் பணியாளர்கள் தொடர்பான காப்பீடு"), 8, 313,
            illustration=illustration("culture/insurance-related-to-foreign-workers.webp", "Printed page 313 overview and two tables describing Korea's Four Major Social Insurances and insurance exclusive to foreign workers."),
            paragraphs=[
                text("고용허가제(Employment Permit System)로 입국한 외국인 근로자는 한국의 모든 근로자가 가입하는 4대 사회보험과 외국인 근로자 전용 보험에 가입해야 합니다.", "Foreign workers who enter Korea under the Employment Permit System must be enrolled in Korea’s Four Major Social Insurances, as well as Insurance Exclusive to Foreign Workers."),
                text("보험의 종류 · 보험의 목적 · 가입 주체", "Types of Insurance · Purpose of Insurance · Purchaser"),
                text("국민연금 · 나이가 들어 소득이 줄거나 없어졌을 때 국가가 최소한의 소득 보장 · 사업주, 외국인 근로자", "National Pension — guaranteed minimum income by the state when one's income has decreased or is no longer available — employer, foreign worker"),
                text("건강보험 · 질병이나 부상으로 인해 발생하는 의료비 지원 · 사업주, 외국인 근로자", "Health Insurance — medical expenses support for illnesses or injuries — employer, foreign worker"),
                text("고용보험 · 실직 등으로 소득이 일시적으로 없을 때 생활 유지 지원 · 사업주, 외국인 근로자", "Employment Insurance — support for maintaining living when income is temporarily unavailable due to unemployment or other reasons — employer, foreign worker"),
                text("산재보험 · 근로 중 발생한 상해나 질병에 대해 국가가 산업재해 근로자와 그 가족의 생활 보장 · 사업주", "Industrial Accident Compensation Insurance — guaranteed compensation by the state for the livelihood of workers and their families affected by injuries or illnesses that occur due to an industrial accident while working — employer"),
                text("외국인 근로자 전용 보험 · 보험의 종류 · 보험의 목적 · 가입 주체", "Insurance Exclusive to Foreign Workers · Types of Insurance · Purpose of Insurance · Purchaser"),
                text("출국만기보험 · 외국인 근로자의 퇴직금 지급 · 사업주", "Departure Guarantee Insurance — payment of severance pay for foreign workers — employer"),
                text("임금체불보증보험 · 회사에서 미지급한 외국인 근로자의 체불 임금 보증 · 사업주", "Pay Guarantee Insurance — guarantee of unpaid wages for foreign workers that are owed by their company — employer"),
                text("귀국비용보험 · 외국인 근로자의 귀국 시 필요한 비용 충당 · 외국인 근로자", "Return Cost Insurance — coverage of the costs necessary for repatriation of foreign workers upon return to their home country — foreign worker"),
                text("상해보험 · 외국인 근로자가 업무상 재해 이외의 사고로 인해 당한 상해, 질병, 사망 등의 손해에 대한 보상 · 외국인 근로자", "Personal Injury Insurance — compensation for damages such as injuries, illnesses, or death incurred by foreign workers due to non-work-related accidents — foreign worker"),
            ]),
        block("employment-insurance-self-assessment", "self-assessment", text("확인해요", "self assessment", learnerTamil="சுய மதிப்பீடு"), 8, 313,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 313 self-assessment panel with all three checkboxes unmarked."),
            selfAssessmentIds=["talk-about-insurance-benefits", "claim-insurance-benefits", "ask-about-foreign-worker-insurance"],
            paragraphs=[
                text("가입한 보험금에 대해 이야기할 수 있다.", "I can talk about insurance benefits.", learnerTamil="சேர்ந்துள்ள காப்பீட்டுப் பயன்கள் குறித்து பேச முடியும்."),
                text("가입한 보험의 보험금을 청구할 수 있다.", "I can claim insurance benefits from the insurance I signed up for.", learnerTamil="சேர்ந்துள்ள காப்பீட்டிலிருந்து பயன்தொகையைக் கோர முடியும்."),
                text("외국인 근로자 보험에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about insurance for foreign workers.", learnerTamil="வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடு குறித்து கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-1-option-1", "① 벼를 베으려면 낫이 있어야 돼요.", "① If you want to harvest rice, you need a sickle.", "① நெல் அறுக்க வேண்டுமென்றால் அரிவாள் தேவை."),
            option("reading-question-1-option-2", "② 철사를 펴으려면 플라이어가 필요해요.", "② If you want to straighten wire, you need pliers.", "② கம்பியை நேராக்க வேண்டுமென்றால் இடுக்கி தேவை."),
            option("reading-question-1-option-3", "③ 체류 기간을 연장하려면 신청서를 내야 돼요.", "③ If you want to extend your period of stay, you must submit an application.", "③ தங்கும் காலத்தை நீட்டிக்க விண்ணப்பம் சமர்ப்பிக்க வேண்டும்."),
            option("reading-question-1-option-4", "④ 보험금을 받으려면 통장 사본을 주셔야 해요.", "④ If you want to receive insurance benefits, you must provide a copy of your bankbook.", "④ காப்பீட்டுத் தொகையைப் பெற வங்கிப் புத்தக நகலை வழங்க வேண்டும்."),
        ]),
    question("reading-question-2",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate option for the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("일을 하다가 허리를 다쳐서 지난달부터 회사에 나가지 못하고 있습니다. 일을 못 하고 있지만 산재보험에 가입돼 있어서 ____________________을/를 받을 수 있다고 합니다.", learnerEnglish="I injured my back while working and have been unable to go to the company since last month. Although I cannot work, I was told I can receive ____________________ because I am signed up for Industrial Accident Compensation Insurance.", learnerTamil="வேலையின்போது முதுகில் காயமடைந்து கடந்த மாதத்திலிருந்து நிறுவனத்திற்குச் செல்ல முடியவில்லை. வேலை செய்ய முடியாவிட்டாலும் தொழிலிட விபத்துக் காப்பீட்டில் சேர்ந்துள்ளதால் ____________________ பெறலாம் என்று கூறுகிறார்கள்.")],
        options=[
            option("reading-question-2-option-1", "① 퇴직금", "① severance pay", "① பணிநிறைவு கொடுப்பனவு"),
            option("reading-question-2-option-2", "② 휴업 급여", "② temporary layoff benefits", "② தற்காலிக வேலைநிறுத்தப் பயன்தொகை"),
            option("reading-question-2-option-3", "③ 실업 급여", "③ unemployment benefits", "③ வேலையின்மை உதவித்தொகை"),
            option("reading-question-2-option-4", "④ 체불 임금", "④ unpaid wages", "④ நிலுவை ஊதியம்"),
        ]),
    question("reading-question-3",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the text and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("자야 씨는 지금 고향에 있습니다.\n자야: 귀국하기 전에 보험금 신청을 해야 한다면서? 내일 나랑 보험사에 같이 가자.\n아궁: 어제 출국예정신고를 했다고 했지? 그럼 내일 출국예정사실 확인서하고 보험금 신청서 꼭 가지고 와.", learnerEnglish="Jaya is currently in her hometown.\nJaya: You said you have to apply for insurance benefits before returning home, right? Come with me to the insurance company tomorrow.\nAgung: You said you filed the expected-departure report yesterday, right? Then be sure to bring the certificate of expected departure and the insurance claim form tomorrow.", learnerTamil="ஜயா இப்போது தனது சொந்த ஊரில் இருக்கிறார்.\nஜயா: திரும்பிச் செல்லும் முன் காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்க வேண்டும் என்று சொன்னீர்கள் அல்லவா? நாளை என்னுடன் காப்பீட்டு நிறுவனத்துக்கு வாருங்கள்.\nஅகுங்: நேற்று புறப்பாட்டு அறிவிப்பைச் செய்ததாகச் சொன்னீர்கள் அல்லவா? அப்படியானால் நாளை எதிர்பார்க்கப்படும் புறப்பாட்டுச் சான்றிதழையும் காப்பீட்டு விண்ணப்பத்தையும் கண்டிப்பாகக் கொண்டு வாருங்கள்.")],
        options=[
            option("reading-question-3-option-1", "① 자야 씨는 지금 고향에 있습니다.", "① Jaya is currently in her hometown.", "① ஜயா இப்போது தனது சொந்த ஊரில் இருக்கிறார்."),
            option("reading-question-3-option-2", "② 아궁 씨는 출국예정신고를 해야 합니다.", "② Agung has to file an expected-departure report.", "② அகுங் எதிர்பார்க்கப்படும் புறப்பாட்டு அறிவிப்பைச் செய்ய வேண்டும்."),
            option("reading-question-3-option-3", "③ 자야 씨는 보험금 신청서를 준비해야 합니다.", "③ Jaya has to prepare the insurance claim form.", "③ ஜயா காப்பீட்டு விண்ணப்பத்தைத் தயார் செய்ய வேண்டும்."),
            option("reading-question-3-option-4", "④ 아궁 씨는 출국예정사실 확인서를 가지고 올 겁니다.", "④ Agung will bring the certificate of expected departure.", "④ அகுங் எதிர்பார்க்கப்படும் புறப்பாட்டுச் சான்றிதழைக் கொண்டு வருவார்."),
        ]),
    question("reading-question-4",
        text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What is the following an explanation of?", learnerTamil="பின்வருவது எதைப் பற்றிய விளக்கம்?"),
        stimulus=[text("사고가 나거나 질병에 걸렸을 때를 대비해 매달 보험사에 내는 돈입니다.", learnerEnglish="Money paid to an insurance company every month in preparation for an accident or illness.", learnerTamil="விபத்து அல்லது நோய் ஏற்பட்டால் சமாளிக்க ஒவ்வொரு மாதமும் காப்பீட்டு நிறுவனத்துக்குச் செலுத்தும் பணம்." )],
        options=[
            option("reading-question-4-option-1", "① 보상금", "① compensation", "① இழப்பீட்டுத் தொகை"),
            option("reading-question-4-option-2", "② 보험료", "② insurance premium", "② காப்பீட்டுத் தவணை"),
            option("reading-question-4-option-3", "③ 의료비", "③ medical expenses", "③ மருத்துவச் செலவுகள்"),
            option("reading-question-4-option-4", "④ 퇴직금", "④ severance pay", "④ பணிநிறைவு கொடுப்பனவு"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the text and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("고용허가제로 입국하는 모든 외국인 근로자는 4대 사회보험과 외국인 근로자 전용 보험에 가입해야 합니다. 4대 사회보험 중 산재보험은 사업주만 가입하면 되지만 국민연금, 건강보험, 고용보험은 사업주와 근로자가 같이 가입해야 합니다. 그리고 외국인 근로자 전용 보험 중 귀국비용보험과 상해보험은 외국인 근로자만 가입할 수 있습니다.", learnerEnglish="All foreign workers entering Korea under the Employment Permit System must sign up for the Four Major Social Insurances and Insurance Exclusive to Foreign Workers. Of the Four Major Social Insurances, only employers need to sign up for Industrial Accident Compensation Insurance, but both employers and workers must sign up for the National Pension, Health Insurance, and Employment Insurance. Of the insurance exclusive to foreign workers, only foreign workers can sign up for Return Cost Insurance and Personal Injury Insurance.", learnerTamil="வேலை அனுமதி முறையில் கொரியாவுக்கு வரும் அனைத்து வெளிநாட்டுப் பணியாளர்களும் நான்கு முக்கிய சமூகக் காப்பீடுகளிலும் வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடுகளிலும் சேர வேண்டும். நான்கு முக்கிய காப்பீடுகளில் தொழிலிட விபத்துக் காப்பீட்டில் வேலை வழங்குபவர் மட்டுமே சேர வேண்டும்; தேசிய ஓய்வூதியம், சுகாதாரக் காப்பீடு, வேலைவாய்ப்புக் காப்பீடு ஆகியவற்றில் வேலை வழங்குபவரும் பணியாளரும் சேர வேண்டும். வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடுகளில் தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீடு மற்றும் காயக் காப்பீட்டில் வெளிநாட்டுப் பணியாளர்கள் மட்டுமே சேரலாம்.")],
        options=[
            option("reading-question-5-option-1", "① 산재보험은 근로자도 가입할 수 있습니다.", "① Workers can also sign up for Industrial Accident Compensation Insurance.", "① பணியாளர்களும் தொழிலிட விபத்துக் காப்பீட்டில் சேரலாம்."),
            option("reading-question-5-option-2", "② 사업주는 4대 사회보험 모두 가입해야 합니다.", "② Employers must sign up for all four major social insurances.", "② வேலை வழங்குபவர்கள் நான்கு முக்கிய சமூகக் காப்பீடுகள் அனைத்திலும் சேர வேண்டும்."),
            option("reading-question-5-option-3", "③ 근로자는 외국인 근로자 전용 보험만 가입하면 됩니다.", "③ Workers only need to sign up for insurance exclusive to foreign workers.", "③ பணியாளர்கள் வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீட்டில் மட்டும் சேர்ந்தால் போதும்."),
            option("reading-question-5-option-4", "④ 고용보험과 상해보험은 외국인 근로자 전용 보험입니다.", "④ Employment Insurance and Personal Injury Insurance are exclusive to foreign workers.", "④ வேலைவாய்ப்புக் காப்பீடும் காயக் காப்பீடும் வெளிநாட்டுப் பணியாளர்களுக்கான காப்பீடுகள்."),
        ]),
]
pages.append(page(9, 314,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 314,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 314 EPS-TOPIK reading section with five unanswered questions and all printed choices."),
            paragraphs=[text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்.")],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The underlining in question 1 is preserved in the source illustration; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", "① 네, 보험금을 안 냈어요.", "① Yes, I did not pay the insurance premium.", "① ஆம், காப்பீட்டுத் தவணையைச் செலுத்தவில்லை."),
            option("listening-question-1-option-2", "② 네, 보험금을 신청할 거예요.", "② Yes, I am going to apply for insurance benefits.", "② ஆம், காப்பீட்டுத் தொகைக்கு விண்ணப்பிக்கப் போகிறேன்."),
            option("listening-question-1-option-3", "③ 아니요, 보험금을 못 받았어요.", "③ No, I did not receive the insurance benefits.", "③ இல்லை, காப்பீட்டுத் தொகையைப் பெறவில்லை."),
            option("listening-question-1-option-4", "④ 아니요, 보험금이 많지 않아요.", "④ No, the insurance benefits are not much.", "④ இல்லை, காப்பீட்டுத் தொகை அதிகமில்லை."),
        ]),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 집에서 했어요.", "① I did it at home.", "① வீட்டில் செய்தேன்."),
            option("listening-question-2-option-2", "② 칼로 씨가 했어요.", "② Carlo did it.", "② கார்லோ செய்தார்."),
            option("listening-question-2-option-3", "③ 퇴근 후에 했어요.", "③ I did it after work.", "③ வேலை முடிந்த பிறகு செய்தேன்."),
            option("listening-question-2-option-4", "④ 인터넷으로 했어요.", "④ I did it online.", "④ இணையம் வழியாகச் செய்தேன்."),
        ]),
    question("listening-question-3",
        text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
        options=[
            option("listening-question-3-option-1", "① 납입 장소", "① place of payment", "① செலுத்தும் இடம்"),
            option("listening-question-3-option-2", "② 납입 날짜", "② payment date", "② செலுத்தும் தேதி"),
            option("listening-question-3-option-3", "③ 납입 금액", "③ payment amount", "③ செலுத்தும் தொகை"),
            option("listening-question-3-option-4", "④ 납입 횟수", "④ number of payments", "④ செலுத்தும் தவணைகளின் எண்ணிக்கை"),
        ]),
    question("listening-question-4",
        text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which of the following matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்துவது எது?"),
        options=[
            option("listening-question-4-option-1", "① 여자는 고용노동부에 갈 것입니다.", "① The woman will go to the Ministry of Employment and Labor.", "① பெண் வேலைவாய்ப்பு மற்றும் தொழிலாளர் அமைச்சகத்திற்குச் செல்வார்."),
            option("listening-question-4-option-2", "② 여자는 회사에서 일한 적이 없습니다.", "② The woman has never worked at the company.", "② பெண் நிறுவனத்தில் ஒருபோதும் வேலை செய்ததில்லை."),
            option("listening-question-4-option-3", "③ 여자는 신고를 하고 월급을 받았습니다.", "③ The woman filed a report and received her wages.", "③ பெண் புகார் அளித்து ஊதியத்தைப் பெற்றார்."),
            option("listening-question-4-option-4", "④ 여자는 임금체불보증보험에 가입했습니다.", "④ The woman signed up for Pay Guarantee Insurance.", "④ பெண் ஊதிய உத்தரவாதக் காப்பீட்டில் சேர்ந்துள்ளார்."),
        ]),
    question("listening-question-5",
        text("남자가 여자를 찾아온 이유는 무엇입니까?", learnerEnglish="Why did the man come to see the woman?", learnerTamil="ஆண் பெண்ணைச் சந்திக்க வந்ததற்கான காரணம் என்ன?"),
        options=[
            option("listening-question-5-option-1", "① 회사를 옮기고 싶어서", "① Because he wants to change companies.", "① நிறுவனத்தை மாற்ற விரும்புவதால்."),
            option("listening-question-5-option-2", "② 보험에 가입하고 싶어서", "② Because he wants to sign up for insurance.", "② காப்பீட்டில் சேர விரும்புவதால்."),
            option("listening-question-5-option-3", "③ 퇴직금을 신청하고 싶어서", "③ Because he wants to apply for severance pay.", "③ பணிநிறைவு கொடுப்பனவுக்கு விண்ணப்பிக்க விரும்புவதால்."),
            option("listening-question-5-option-4", "④ 보험금 납입 방법을 알고 싶어서", "④ Because he wants to know how to pay insurance premiums.", "④ காப்பீட்டுத் தவணையை எப்படிச் செலுத்துவது என்று அறிய விரும்புவதால்."),
        ]),
]

listening_script = [
    text("1. 여: 보험금은 받았어요?", learnerEnglish="1. Woman: Did you receive the insurance benefits?", learnerTamil="1. பெண்: காப்பீட்டுத் தொகையைப் பெற்றீர்களா?"),
    text("2. 남: 누가 보험금을 청구했어요?", learnerEnglish="2. Man: Who claimed the insurance benefits?", learnerTamil="2. ஆண்: காப்பீட்டுத் தொகையை யார் கோரினார்?"),
    text("3. 남: 귀국비용보험에 가입하고 싶은데 몇 번을 내야 돼요?\n여: 세 번에 나눠서 내거나 한꺼번에 낼 수도 있어요.", learnerEnglish="3. Man: I want to sign up for Return Cost Insurance. How many times do I have to pay?\nWoman: You can pay in three installments or all at once.", learnerTamil="3. ஆண்: தாய்நாட்டிற்குத் திரும்பும் செலவுக் காப்பீட்டில் சேர விரும்புகிறேன். எத்தனை முறை செலுத்த வேண்டும்?\nபெண்: மூன்று தவணைகளாகவோ ஒரே முறையாகவோ செலுத்தலாம்."),
    text("4. 여: 회사 사정이 어려워져서 문을 닫았어요. 그래서 두 달째 월급을 못 받고 있어요.\n남: 그럼 고용노동부에 가서 신고 접수부터 하세요. 회사에서 임금체불보증보험에 가입해 두었으면 밀린 월급을 받을 수 있을 거예요.", learnerEnglish="4. Woman: The company ran into financial difficulty and closed. I have not received my wages for two months.\nMan: Then go to the Ministry of Employment and Labor and file a report first. If the company signed up for Pay Guarantee Insurance, you may be able to receive the unpaid wages.", learnerTamil="4. பெண்: நிறுவனத்தின் நிலைமை மோசமானதால் அது மூடப்பட்டது. இரண்டு மாதங்களாக ஊதியம் கிடைக்கவில்லை.\nஆண்: அப்படியானால் முதலில் வேலைவாய்ப்பு மற்றும் தொழிலாளர் அமைச்சகத்திற்குச் சென்று புகார் பதிவு செய்யுங்கள். நிறுவனம் ஊதிய உத்தரவாதக் காப்பீட்டில் சேர்ந்திருந்தால் நிலுவை ஊதியத்தைப் பெறலாம்."),
    text("5. 남: 외국인 근로자도 한 회사에서 일 년 이상 일하면 퇴직금을 받을 수 있어요?\n여: 그럼요. 외국인 근로자라도 퇴직금을 받을 수 있어요.\n남: 제가 지난달에 회사를 옮겼는데 어떻게 신청하면 돼요?\n여: 일하던 회사에 가서 직접 요청하셔야 돼요.", learnerEnglish="5. Man: Can foreign workers also receive severance pay if they work at one company for more than a year?\nWoman: Of course. Foreign workers can receive severance pay too.\nMan: I changed companies last month. How should I apply?\nWoman: You have to go to the company where you worked and request it directly.", learnerTamil="5. ஆண்: வெளிநாட்டுப் பணியாளர்களும் ஒரே நிறுவனத்தில் ஓராண்டுக்கும் மேலாக வேலை செய்தால் பணிநிறைவு கொடுப்பனவைப் பெற முடியுமா?\nபெண்: நிச்சயமாக. வெளிநாட்டுப் பணியாளர்களும் அதைப் பெறலாம்.\nஆண்: கடந்த மாதம் நிறுவனத்தை மாற்றினேன். எப்படி விண்ணப்பிப்பது?\nபெண்: முன்பு வேலை செய்த நிறுவனத்திற்குச் சென்று நேரடியாகக் கோர வேண்டும்."),
]
pages.append(page(10, 315,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 315,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 315 EPS-TOPIK listening section with five unanswered multiple-choice questions and all printed choices."),
            audio={"track": 327, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[
                text("[1~2] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="[1–2] Listen and choose the answer that fits the question.", learnerTamil="[1–2] கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?"),
                text("다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which of the following matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்துவது எது?"),
                text("남자가 여자를 찾아온 이유는 무엇입니까?", learnerEnglish="Why did the man come to see the woman?", learnerTamil="ஆண் பெண்ணைச் சந்திக்க வந்ததற்கான காரணம் என்ன?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. The source listening track is unavailable; the printed script is transcribed separately below.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 315,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 315 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 60,
    "sourceFile": "60.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 306–315. The sidecar preserves the opener and objectives, all page 307 and 310 vocabulary entries, both unanswered word-bank exercises, both grammar explanations and exercises, the industrial-accident and return-cost-insurance conversations, the pronunciation rule and examples, the useful expression, both foreign-worker-insurance tables, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 323–327 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": chapter_content["source"]["limitations"],
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-60.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-60-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-60.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-60-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
