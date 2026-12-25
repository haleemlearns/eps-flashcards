"""Generate Chapter 59 learner data and its verified source-book sidecar.

Run generate-chapter-59-assets.py against the supplied 59.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-59/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-59"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "59.pdf (user-provided source)"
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
            "src": "/images/chapter-59/" + rel,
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
    image_path = f"/images/chapter-59/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 297 and 300.
# Tamil meanings, romanization, and the example sentences are supplementary learner support.
REGISTRATION_DOCUMENTS = "Foreigner Registration Documents"
REGISTRATION_PROCEDURE = "Foreigner Registration Procedure"
REGISTRATION_RELATED = "Foreigner Registration Related Words"
EXTENSION_OF_STAY = "Extension of Stay"
EXTENSION_RELATED = "Extension of Stay Related Words"

vocabulary_source = [
    vocab("통합신청서(신고서)", "Tonghap sincheongseo(singoseo)", "ஒருங்கிணைந்த விண்ணப்பப் படிவம் (அறிக்கைப் படிவம்).", "integrated application form (report form)", REGISTRATION_DOCUMENTS, 297,
          "통합신청서를 작성해서 제출하세요.", "Tonghap sincheongseoreul jakseonghaeseo jechulhaseyo.", "ஒருங்கிணைந்த விண்ணப்பப் படிவத்தை எழுதிச் சமர்ப்பிக்கவும்.", "Fill out the integrated application form and submit it.", source_english="(integrated) application form"),
    vocab("마약 검사 확인서", "Mayak geomsa hwaginseo", "போதைப்பொருள் பரிசோதனை உறுதிப்படுத்தல் படிவம்.", "drug test confirmation form", REGISTRATION_DOCUMENTS, 297,
          "법무부에서 지정한 병원에서 마약 검사를 받고 확인서를 제출해야 해요.", "Beombueseo jijeonghan byeongwoneunoseo mayak geomsareul batgo hwaginseoreul jechulhaeya haeyo.", "நீதி அமைச்சகம் நியமித்த மருத்துவமனையில் போதைப்பொருள் பரிசோதனை செய்து உறுதிப்படுத்தல் படிவத்தைச் சமர்ப்பிக்க வேண்டும்.", "You must take a drug test at a hospital designated by the Ministry of Justice and submit the confirmation form."),
    vocab("체류지 입증 서류", "Cheryuji ipjeung seoryu", "வசிப்பிட நிரூபண ஆவணம்.", "proof of residency", REGISTRATION_DOCUMENTS, 297,
          "기숙사에 사니까 숙소 제공 확인서를 제출하면 돼요.", "Gisuksae sanikka sukso jegong hwaginseoreul jechulhamyeon dwaeyo.", "விடுதியில் வசிப்பதால் தங்குமிட வழங்கல் உறுதிப்படுத்தலைச் சமர்ப்பித்தால் போதும்.", "Since I live in a dormitory, I can submit the accommodation confirmation form."),
    vocab("사업자등록증 사본", "Saeopja deungnokjeung sabon", "வணிகப் பதிவுச் சான்று நகல்.", "copy of business license", REGISTRATION_DOCUMENTS, 297,
          "고용주가 준비한 사업자등록증 사본도 내야 해요.", "Goyongjuga junbihan saeopja deungnokjeung sabondo naeya haeyo.", "முதலாளி தயாரித்த வணிகப் பதிவுச் சான்று நகலையும் சமர்ப்பிக்க வேண்டும்.", "I also have to submit a copy of the business license prepared by the employer."),
    vocab("여권", "Yeogwon", "கடவுச்சீட்டு (பாஸ்போர்ட்).", "passport", REGISTRATION_DOCUMENTS, 297,
          "여권과 사진도 챙겨 가세요.", "Yeogwongwa sajindo chaenggyeo gaseyo.", "கடவுச்சீட்டையும் புகைப்படத்தையும் எடுத்துச் செல்லுங்கள்.", "Take your passport and photo with you."),
    vocab("여권용 사진", "Yeogwonyong sajin", "கடவுச்சீட்டுக்கான புகைப்படம்.", "passport-sized photo", REGISTRATION_DOCUMENTS, 297,
          "여권용 사진 1장을 준비하세요.", "Yeogwonyong sajin hanjangeul junbihaseyo.", "கடவுச்சீட்டுப் புகைப்படம் ஒன்றைத் தயார் செய்யுங்கள்.", "Prepare one passport-sized photo."),
    vocab("수수료", "Susuryo", "செயலாக்கக் கட்டணம்.", "processing fees", REGISTRATION_DOCUMENTS, 297,
          "수수료를 내고 외국인 등록증을 받았어요.", "Susuryoreul naego oegugin deungnokjeungeul badasseoyo.", "கட்டணத்தைச் செலுத்தி வெளிநாட்டினர் பதிவு அட்டையைப் பெற்றேன்.", "I paid the processing fee and received the residence card."),
    vocab("서류를 작성하다", "Seoryureul jakseonghada", "ஆவணங்களை எழுதுதல்.", "to fill out the documents", REGISTRATION_PROCEDURE, 297,
          "먼저 서류를 작성해야 해요.", "Meonjeo seoryureul jakseonghaeya haeyo.", "முதலில் ஆவணங்களை எழுத வேண்டும்.", "First, you have to fill out the documents.", source_english="to fill out the form"),
    vocab("방문 예약을 신청하다", "Bangmun yeyageul sincheonghada", "வருகை முன்பதிவை விண்ணப்பித்தல்.", "to apply for a visit appointment", REGISTRATION_PROCEDURE, 297,
          "출입국 사무소에 가기 전에 방문 예약을 신청하세요.", "Churipguk samusoe gagi jeone bangmun yeyageul sincheonghaseyo.", "குடிவரவு அலுவலகத்திற்குச் செல்வதற்கு முன் வருகை முன்பதிவை விண்ணப்பிக்கவும்.", "Apply for a visit appointment before going to the immigration office.", source_english="to make an appointment for a visit"),
    vocab("출입국·외국인 사무소에 방문하다", "Churipguk·oegugin samusoe bangmunhada", "குடிவரவு·வெளிநாட்டினர் அலுவலகத்திற்குச் செல்லுதல்.", "to visit the immigration office", REGISTRATION_PROCEDURE, 297,
          "서류를 준비한 다음에 출입국·외국인 사무소에 방문했어요.", "Seoryureul junbihan daeume churipguk·oegugin samusoe bangmunhaesseoyo.", "ஆவணங்களைத் தயார் செய்த பிறகு குடிவரவு·வெளிநாட்டினர் அலுவலகத்திற்குச் சென்றேன்.", "After preparing the documents, I visited the immigration office."),
    vocab("서류를 제출하다", "Seoryureul jechulhada", "ஆவணங்களைச் சமர்ப்பித்தல்.", "to submit the documents", REGISTRATION_PROCEDURE, 297,
          "작성한 서류를 제출하면 됩니다.", "Jakseonghan seoryureul jechulhamyeon doemnida.", "எழுதிய ஆவணங்களைச் சமர்ப்பித்தால் போதும்.", "Just submit the documents you filled out."),
    vocab("체류허가 신청 확인서를 받다", "Cheryuheoga sincheong hwaginseoreul batda", "தங்குதல் அனுமதி விண்ணப்ப உறுதிப்படுத்தலைப் பெறுதல்.", "to receive the certificate of application for permit of stay", REGISTRATION_PROCEDURE, 297,
          "서류를 제출하고 체류허가 신청 확인서를 받았어요.", "Seoryureul jechulhago cheryuheoga sincheong hwaginseoreul badasseoyo.", "ஆவணங்களைச் சமர்ப்பித்து தங்குதல் அனுமதி விண்ணப்ப உறுதிப்படுத்தலைப் பெற்றேன்.", "I submitted the documents and received the certificate of application for permit of stay.", "medium"),
    vocab("외국인 등록증을 발급받다/수령하다", "Oegugin deungnokjeungeul balgeupbatda/suryeonghada", "வெளிநாட்டினர் பதிவு அட்டையைப் பெறுதல்.", "to be issued/receive the residence card", REGISTRATION_PROCEDURE, 297,
          "몇 주 후에 외국인 등록증을 발급받을 수 있어요.", "Myeot ju hue oegugin deungnokjeungeul balgeupbadeul su isseoyo.", "சில வாரங்களுக்குப் பிறகு வெளிநாட்டினர் பதிவு அட்டையைப் பெறலாம்.", "You can receive the residence card after a few weeks.", "medium"),
    vocab("반복하다", "Banbokhada", "மீண்டும் செய்தல்.", "to repeat", REGISTRATION_RELATED, 297,
          "처음에는 반복하면 곧 익숙해질 거예요.", "Cheoeumeuneun banbokhamyeon got iksukhaejil geoyeyo.", "முதலில் மீண்டும் மீண்டும் செய்தால் விரைவில் பழகிவிடலாம்.", "If you repeat it at first, you'll soon get used to it."),
    vocab("목록", "Mokrok", "பட்டியல்.", "list", REGISTRATION_RELATED, 297,
          "필요한 서류 목록을 문자 메시지로 보내 줄게요.", "Piryo han seoryu mokrogeul munja mesijiro bonae julgeyo.", "தேவையான ஆவணப் பட்டியலை குறுஞ்செய்தியாக அனுப்பித் தருவேன்.", "I'll send you the list of required documents by text message."),
    vocab("비회원", "Bihowon", "உறுப்பினர் அல்லாதவர்.", "non-member", REGISTRATION_RELATED, 297,
          "아이디가 없어도 비회원으로 신청할 수 있어요.", "Aidiga eopsedo bihowoneuro sincheonghal su isseoyo.", "ஐடி இல்லாவிட்டாலும் உறுப்பினர் அல்லாதவராக விண்ணப்பிக்கலாம்.", "Even without an ID, you can apply as a non-member."),
    vocab("이내", "Inae", "உள்ளே (காலக்கெடுவிற்குள்).", "within", REGISTRATION_RELATED, 297,
          "입국하고 90일 이내에는 등록을 해야 돼요.", "Ipgukhago 90il inaeneun deungrogeul haeya dwaeyo.", "நாட்டுக்குள் நுழைந்து 90 நாட்களுக்குள் பதிவு செய்ய வேண்டும்.", "You must register within 90 days of entering the country."),
    vocab("고치다", "Gochida", "திருத்துதல்.", "to revise", REGISTRATION_RELATED, 297,
          "잘못 쓴 곳이 있으면 정확히 고치세요.", "Jalmot sseun gosi isseumyeon jeonghwakhi gochiseyo.", "தவறாக எழுதிய இடம் இருந்தால் சரியாகத் திருத்துங்கள்.", "If there's a wrong part, revise it accurately."),
    vocab("정확히", "Jeonghwakhi", "சரியாக.", "accurately", REGISTRATION_RELATED, 297,
          "이름을 정확히 써야 해요.", "Ireumeul jeonghwakhi sseoya haeyo.", "பெயரைச் சரியாக எழுத வேண்டும்.", "You must write the name accurately."),
    vocab("체류하다", "Cheryuhada", "தங்கியிருத்தல்.", "to stay/sojourn", EXTENSION_OF_STAY, 300,
          "한국에서 계속 체류하고 싶어요.", "Hangukeseo gyesok cheryuhago sipeoyo.", "கொரியாவில் தொடர்ந்து தங்கியிருக்க விரும்புகிறேன்.", "I want to keep staying in Korea."),
    vocab("체류 기간", "Cheryu gigan", "தங்கியிருக்கும் காலம்.", "period of stay", EXTENSION_OF_STAY, 300,
          "제 체류 기간이 4개월 정도 남았어요.", "Je cheryu gigani 4gaewol jeongdo namasseoyo.", "எனது தங்கியிருக்கும் காலம் சுமார் 4 மாதங்கள் மீதமுள்ளது.", "I have about four months left on my period of stay."),
    vocab("체류 가능 기간", "Cheryu ganeung gigan", "தங்க அனுமதிக்கப்பட்ட காலம்.", "permitted length of stay", EXTENSION_OF_STAY, 300,
          "체류 가능 기간은 4년 10개월이에요.", "Cheryu ganeung giganeun 4nyeon 10gaewolieyo.", "தங்க அனுமதிக்கப்பட்ட காலம் 4 ஆண்டு 10 மாதங்கள்.", "The permitted length of stay is 4 years and 10 months.", "medium"),
    vocab("체류 기간 만료일", "Cheryu gigan mallyoil", "தங்கியிருக்கும் காலம் முடியும் நாள்.", "expiration date of period of stay", EXTENSION_OF_STAY, 300,
          "체류 기간 만료일이 언제예요?", "Cheryu gigan mallyo-iri eonjeyeyo?", "தங்கியிருக்கும் காலம் முடியும் நாள் எப்போது?", "When is the expiration date of the period of stay?", "medium"),
    vocab("구직자", "Gujikja", "வேலை தேடுபவர்.", "job seeker", EXTENSION_OF_STAY, 300,
          "지금 새 직장을 찾고 있는 구직자예요.", "Jigeum sae jigjangeul chatgo inneun gujikjayeyo.", "இப்போது புதிய வேலையைத் தேடிக்கொண்டிருக்கும் வேலை தேடுபவர்.", "I'm a job seeker looking for a new job now."),
    vocab("구직등록필증", "Gujik deungnokpiljeung", "வேலை தேடுவோர் பதிவுச் சான்று.", "job seeker registration certificate", EXTENSION_OF_STAY, 300,
          "구직등록필증을 발급받은 후 90일 안에 신청하면 돼요.", "Gujik deungnokpiljeungeul balgeupbadeun hu 90il ane sincheonghamyeon dwaeyo.", "வேலை தேடுவோர் பதிவுச் சான்றைப் பெற்ற பிறகு 90 நாட்களுக்குள் விண்ணப்பித்தால் போதும்.", "After receiving the job seeker registration certificate, apply within 90 days.", "medium"),
    vocab("자진 출국 각서", "Jajin chulguk gakseo", "தானாக நாடு திரும்பும் உறுதிமொழிப் படிவம்.", "voluntary departure form", EXTENSION_OF_STAY, 300,
          "일을 그만두면 자진 출국 각서를 써야 해요.", "Ireul geumandumyeon jajin chulguk gakseoreul sseoya haeyo.", "வேலையை விட்டால் தானாக நாடு திரும்பும் உறுதிமொழியை எழுத வேண்டும்.", "If you quit the job, you must write a voluntary departure form."),
    vocab("사업장 변경 가능 횟수", "Saeopjang byeongyeong ganeung hoetsu", "பணியிடத்தை மாற்ற அனுமதிக்கப்பட்ட முறைகள்.", "number of times permitted to change workplace", EXTENSION_OF_STAY, 300,
          "처음 3년 동안 사업장 변경 가능 횟수는 세 번이에요.", "Cheoeum 3nyeon dongan saeopjang byeongyeong ganeung hoetsuneun se beonieyo.", "முதல் 3 ஆண்டுகளில் பணியிடத்தை மாற்ற அனுமதிக்கப்பட்ட முறைகள் மூன்று.", "For the first three years, you may change workplaces three times.", "medium"),
    vocab("연장하다", "Yeonjanghada", "நீட்டித்தல் (காலத்தை நீட்டுதல்).", "to extend", EXTENSION_OF_STAY, 300,
          "체류 기간을 연장하고 싶어요.", "Cheryu giganeul yeonjanghago sipeoyo.", "தங்கியிருக்கும் காலத்தை நீட்ட விரும்புகிறேன்.", "I want to extend my period of stay."),
    vocab("허가를 받다", "Heogareul batda", "அனுமதி பெறுதல்.", "to receive permission", EXTENSION_OF_STAY, 300,
          "체류 기간 연장 허가를 받았어요.", "Cheryu gigan yeonjang heogareul badasseoyo.", "தங்கியிருக்கும் காலத்தை நீட்ட அனுமதி கிடைத்தது.", "I received permission to extend my period of stay."),
    vocab("이직하다", "Ijikhada", "வேலையை மாற்றுதல்.", "to change jobs", EXTENSION_RELATED, 300,
          "더 좋은 조건의 회사로 이직하고 싶어요.", "Deo joeun jogeonui hoesaro ijikhago sipeoyo.", "நல்ல நிபந்தனைகள் உள்ள நிறுவனத்திற்கு வேலை மாற விரும்புகிறேன்.", "I want to change jobs to a company with better conditions."),
    vocab("소식", "Sosik", "செய்தி.", "news", EXTENSION_RELATED, 300,
          "요즘 마두 씨 소식을 들었어요?", "Yojum Madu ssi sosigeul deureosseoyo?", "சமீபத்தில் மாது அவர்களின் செய்தி கேள்விப்பட்டீர்களா?", "Did you hear news of Madhu these days?"),
    vocab("차다", "Chada", "நிரம்பியிருத்தல்.", "to be full", EXTENSION_RELATED, 300,
          "다음 주까지 예약이 다 찼어요.", "Daeum jukkaji yeyagi da chasseoyo.", "அடுத்த வாரம் வரை முன்பதிவு முழுவதும் நிரம்பிவிட்டது.", "Reservations are full until next week."),
    vocab("연락", "Yeollak", "தொடர்பு.", "contact", EXTENSION_RELATED, 300,
          "친구가 바빠서 연락이 없어요.", "Chinguga bappaseo yeollagi eopseoyo.", "நண்பர் பிஸியாக இருப்பதால் தொடர்பு இல்லை.", "My friend is busy, so there's no contact."),
    vocab("만료되다", "Mallyodoeda", "முடிவடைதல் (காலக்கெடு முடிதல்).", "to expire", EXTENSION_RELATED, 300,
          "체류 기간이 곧 만료돼요.", "Cheryu gigani got mallyodwaeyo.", "தங்கியிருக்கும் காலம் விரைவில் முடிவடையும்.", "My period of stay expires soon."),
    vocab("여유", "Yeoyu", "ஓய்வு நேரம் (நேரம் இருத்தல்).", "spare time", EXTENSION_RELATED, 300,
          "아직 좀 여유가 있지만 빨리 신청하세요.", "Ajik jom yeoyuga itjiman ppalli sincheonghaseyo.", "இன்னும் கொஞ்சம் நேரம் இருக்கிறது, ஆனால் சீக்கிரம் விண்ணப்பிக்கவும்.", "You still have some spare time, but apply soon."),
    vocab("귀국하다", "Guigukhada", "சொந்த நாட்டிற்குத் திரும்புதல்.", "to return to one's home country", EXTENSION_RELATED, 300,
          "귀국할 날이 얼마 안 남았어요.", "Guigukhal nari eolma an namasseoyo.", "சொந்த நாட்டிற்குத் திரும்பும் நாள் அதிகம் இல்லை.", "There aren't many days left until I return home."),
    vocab("지방고용노동관서", "Jibang goyong nodonggwanseo", "பிராந்திய வேலைவாய்ப்பு மற்றும் தொழிலாளர் அலுவலகம்.", "regional employment and labor office", EXTENSION_RELATED, 300,
          "지방고용노동관서에서 구직등록필증을 받았어요.", "Jibang goyong nodonggwanseoeo gujik deungnokpiljeungeul badasseoyo.", "பிராந்திய வேலைவாய்ப்பு அலுவலகத்தில் வேலை தேடுவோர் பதிவுச் சான்றைப் பெற்றேன்.", "I received the job seeker registration certificate at the regional employment and labor office.", "medium"),
    vocab("물어보다", "Mureoboda", "கேட்டல்.", "to ask", EXTENSION_RELATED, 300,
          "동료에게 일하는 방법을 물어봤어요.", "Dongnyoege ilhaneun bangbeobeul mureobwasseoyo.", "சக ஊழியரிடம் வேலை செய்யும் முறையைக் கேட்டேன்.", "I asked a colleague how to do the work."),
    vocab("불만", "Bulman", "அதிருப்தி.", "discontentment", EXTENSION_RELATED, 300,
          "근로 조건에 불만이 없어요.", "Geunro jogeone bulmani eopseoyo.", "வேலை நிலைமைகள் மீது அதிருப்தி இல்லை.", "I have no discontentment with the working conditions."),
]

category_descriptions = {
    REGISTRATION_DOCUMENTS: "Seven documents needed for foreigner registration pictured on page 297.",
    REGISTRATION_PROCEDURE: "Six steps of the foreigner registration procedure pictured on page 297.",
    REGISTRATION_RELATED: "Six related words from the strip on page 297.",
    EXTENSION_OF_STAY: "Ten pictured words about extending a stay on page 300.",
    EXTENSION_RELATED: "Ten related words from the strip on page 300.",
}
categories = list(category_descriptions)
category_tags = {
    REGISTRATION_DOCUMENTS: "foreigner-registration-documents",
    REGISTRATION_PROCEDURE: "foreigner-registration-procedure",
    REGISTRATION_RELATED: "foreigner-registration-related-words",
    EXTENSION_OF_STAY: "extension-of-stay",
    EXTENSION_RELATED: "extension-of-stay-related-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch59-v{item_index:03d}",
        "chapter": 59,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-59/vocabulary/items/ch59-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-59", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "deorado",
        "koreanPattern": "-더라도",
        "tamilTitle": "எப்படியிருந்தாலும் (…ஆனாலும் …): ‘-더라도’",
        "beginnerSummaryTamil": "முதல் பகுதியின் நிலைமையை ஏற்றுக்கொண்டாலும், இரண்டாவது பகுதி நடப்பதில் மாற்றம் இல்லை என்று சொல்ல, வினைச்சொல் அல்லது பண்புச்சொல்லுடன் -더라도 சேர்க்கப்படுகிறது. ‘바쁘더라도…’ என்றால் ‘பிஸியாக இருந்தாலும்…’ என்று பொருள்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல், பண்புச்சொல்லுடன் 그대로: -더라도",
                "formula": "동사/형용사 어간 → -더라도 · 덥다 → 덥더라도 · 다르다 → 다르더라도",
                "explanationTamil": "வினைச்சொல் அல்லது பண்புச்சொல்லின் வேருடன் -더라도 சேர்க்கவும். முதல் பகுதியால் எதிர்பார்த்ததைப் பொருட்படுத்தாமல் இரண்டாவது பகுதி நடக்கும் என்று இது காட்டுகிறது.",
            },
        ],
        "examples": [
            {
                "korean": "작업장이 덥더라도 안전모를 꼭 쓰세요.",
                "romanization": "Jageopjangi deopdeorado anjeonmoreul kkok sseuseyo.",
                "tamilMeaning": "பணியிடம் வெப்பமாக இருந்தாலும் பாதுகாப்புத் தலைக்கவசத்தைக் கண்டிப்பாக அணியுங்கள்.",
                "source": "textbook",
                "sourcePage": 298,
            },
            {
                "korean": "서로 의견이 다르더라도 상대방을 존중해야 해요.",
                "romanization": "Seoro uigyeoni dareudeorado sangdaebangeul jonjunghaeya haeyo.",
                "tamilMeaning": "கருத்துகள் வேறுபட்டாலும் எதிராளியை மதிக்க வேண்டும்.",
                "source": "textbook",
                "sourcePage": 298,
            },
            {
                "korean": "출입국·외국인 사무소에 신청서를 접수하더라도 외국인 등록증을 바로 받을 수 없어요.",
                "romanization": "Churipguk·oegugin samusoe sincheongseoreul jeopsuhadeorado oegugin deungnokjeungeul baro badeul su eopseoyo.",
                "tamilMeaning": "குடிவரவு·வெளிநாட்டினர் அலுவலகத்தில் விண்ணப்பத்தைச் சமர்ப்பித்தாலும் வெளிநாட்டினர் பதிவு அட்டையை உடனே பெற முடியாது.",
                "source": "textbook",
                "sourcePage": 298,
            },
        ],
        "tipTamil": "‘-더라도’는 முதல் பகுதியின் நிலைமையை ஏற்றுக்கொண்டு, இரண்டாவது பகுதி அப்படியே நடக்கும் என்று காட்டுகிறது. ‘바쁘더라도’, ‘어렵더라도’ போல அடிக்கடிப் பயன்படும்; வேருடன் நேராகச் சேர்க்கலாம்.",
        "sourcePages": [298],
    },
    {
        "id": "neunji-eunji",
        "koreanPattern": "-는지/(으)ㄴ지",
        "tamilTitle": "‘…-ஆ’ என ஊகித்துக் காரணம் சொல்ல: ‘-는지/(으)ㄴ지’",
        "beginnerSummaryTamil": "முன் பகுதி உறுதியாகத் தெரியாவிட்டாலும், அது பின் பகுதிக்குக் காரணம் அல்லது அடிப்படை என்று ஊகித்துச் சொல்ல, வினைச்சொல் அல்லது பண்புச்சொல்லுடன் -는지/(으)ㄴ지 சேர்க்கப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல், 있다/없다: -는지",
                "formula": "동사, 있다/없다 → -는지 · 걸리다 → 걸리는지",
                "explanationTamil": "வினைச்சொல் அல்லது 있다/없다 뒤에는 -는지 சேர்க்கவும்.",
            },
            {
                "titleTamil": "형용사 받침○: -은지 (மெய்யெழுத்தில் முடிந்தால்)",
                "formula": "형용사 받침 ○ → -은지 · 넓다 → 넓은지",
                "explanationTamil": "வேர் மெய்யெழுத்தில் (받침) முடியும் பண்புச்சொல்லுடன் -은지 சேர்க்கவும்.",
            },
            {
                "titleTamil": "형용사 받침× 또는 받침 ‘ㄹ’: -ㄴ지 (மெய்யெழுத்து இல்லாவிட்டால் அல்லது ㄹ)",
                "formula": "형용사 받침 ×, 받침 ‘ㄹ’ → -ㄴ지 · 유명하다 → 유명한지 · 힘들다 → 힘든지",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -ㄴ지 சேர்க்கவும்; ㄹ-இல் முடிந்தால் ㄹ ஒருமுறை மட்டும்: 힘들다 → 힘든지.",
            },
        ],
        "examples": [
            {
                "korean": "아궁 씨가 지금 일하는지 전화를 안 받네요.",
                "romanization": "Agung ssiga jigeum ilhaneunji jeonhwareul an banneyo.",
                "tamilMeaning": "அகுங் அவர்கள் இப்போது வேலையில் இருக்கலாம், தொலைபேசி எடுக்கவில்லை.",
                "source": "textbook",
                "sourcePage": 301,
            },
            {
                "korean": "자하라 씨가 기분이 좋은지 표정이 밝아요.",
                "romanization": "Jahara ssiga gibuni joeunji pyojeongi balkayo.",
                "tamilMeaning": "ஜஹாரா அவர்களின் மனநிலை நன்றாக இருக்கலாம், முகம் மலர்ந்திருக்கிறது.",
                "source": "textbook",
                "sourcePage": 301,
            },
            {
                "korean": "가: 아궁 씨가 일을 금방 배우네요. 나: 그렇지요? 동티모르에서도 같은 일을 한 경험이 있는지 잘하네요.",
                "romanization": "Ga: Agung ssiga ireul geumbang baeuneyo. Na: Geureochijyo? Dongtimoreuseodo gateun ireul han gyeongheomi inneunji jalhaneyo.",
                "tamilMeaning": "அ: அகுங் அவர்கள் வேலையைச் சீக்கிரம் கற்றுக்கொள்கிறார்கள். ஆ: அப்படித்தானே? கிழக்கு திமோரிலும் இதே வேலை செய்த அனுபவம் இருக்கலாம், நன்றாகச் செய்கிறார்கள்.",
                "source": "textbook",
                "sourcePage": 301,
            },
        ],
        "tipTamil": "‘-는지/(으)ㄴ지’는 உறுதியாகத் தெரியாத காரணத்தை ஊகித்துச் சொல்லும் வடிவம். வினைச்சொல்லுடன் -는지, 받침 있는 형용사와 -은지, 받침 없는 형용사와 -ㄴ지 என்று பிரித்து நினைவில் வைக்கவும்.",
        "sourcePages": [301],
    },
]

source_limitations = [
    "Tracks 318, 319, 320, 321, and 322 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. The registration text completion, the page 300 conversation completions, both grammar conversation and sentence completions, the grammar speaking prompts, both conversation speaking prompts, the conversation questions, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Related words in the blue strips on pages 297 and 300 are printed without pictures, so their flashcards show the printed lines.",
    "Printed English is kept exactly as printed, including ‘Can ask and answer questions the foreigner registration procedure.’ in the objectives on page 296 (without ‘about’), the mismatched English line under 마두’s ‘다른 건 더 필요한 거 없어요?’ in Conversation 2 on page 302, and the swapped English sentence order in 자하라’s following turn.",
    "The four green note boxes on page 297 — about applying for an extension of stay or change of status with the integrated application form, the drug test at a Ministry of Justice-designated hospital, dormitory confirmation versus lease agreement, and documents the employer must prepare — are transcribed as paragraphs in the source-book sidecar but are not added as separate vocabulary cards.",
    "In the pronunciation box on page 299 the bracket forms are transcribed exactly as printed, including 아랫니[아랜니 → 아랜니] where both printed forms are identical, and 뱃머리[밴머리 → 뱃머리].",
    "In Reading question 1, the underlined parts differ by option. The sentences are transcribed as printed; the underlining is visible in the source scan.",
    "The names 마두, 아궁, 자하라, 유수프, and 디안 are printed in Korean only. The English forms ‘Madhu’, ‘Agung’, ‘Zahra’, ‘Yusuf’, and ‘Dian’ used for the dialogue speakers are learner support, although Madhu, Agung, and Zahra also appear in the printed English lines.",
    "Tamil translations, romanization, grammar explanations, and all flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 59,
    "slug": "chapter-59",
    "title": "출입국관리법",
    "englishTitle": "Immigration Act",
    "description": "Learn foreigner registration words and extension-of-stay words, how to say ‘even if …’ with -더라도, how to guess a reason with -는지/(으)ㄴ지, and how foreigner registration works in Korea.",
    "heroImage": "/images/chapter-59/hero-immigration-act.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "입국하고 90일 이내에는 해야 되니까 바쁘더라도 이번 달에 꼭 하세요.",
        "romanization": "Ipgukhago 90il inaeneun haeya doenikka bappeudeorado ibeon dare kkok haseyo.",
        "tamilMeaning": "நாட்டுக்குள் நுழைந்து 90 நாட்களுக்குள் செய்ய வேண்டும் என்பதால், பிஸியாக இருந்தாலும் இந்த மாதம் கண்டிப்பாகச் செய்யுங்கள்.",
        "englishMeaning": "You must do it within 90 days of entering the country, so even if you're busy, be sure to do it this month.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 296–305",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 296–305. The source-book sidecar preserves the opener and objectives, the seven registration documents, six procedure steps, and six related words on page 297 with their green note boxes and unanswered text completion, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the 사이시옷 pronunciation rule and examples, the ten extension-of-stay pictures and ten related words on page 300 with their unanswered conversation exercise, the useful expression, the foreigner registration culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(296, 306)),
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
COMPLETE_AS_EXAMPLE = text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")
COMPLETE_SENTENCES_AS_EXAMPLE = text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
SPEAKING_AS_EXAMPLE = text("[보기]와 같이 말해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch59-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 296,
    text("출입국관리법", "Immigration Act", learnerTamil="출입국관리법 (நுழைவு·வெளியேற்ற மேலாண்மைச் சட்டம்)"),
    [
        block("chapter-opening", "chapter-intro", text("출입국관리법", "Immigration Act", learnerTamil="출입국관리법 (நுழைவு·வெளியேற்ற மேலாண்மைச் சட்டம்)"), 1, 296,
            illustration=illustration("hero-immigration-act.webp", "Printed page 296 Chapter 59 opener showing two men with coffee cups talking, plus two speech bubbles about registering as a foreigner within 90 days of entry."),
            paragraphs=[
                text("문법: -더라도 · -는지/(으)ㄴ지", learnerEnglish="Grammar: -더라도 · -는지/(으)ㄴ지", learnerTamil="இலக்கணம்: -더라도 · -는지/(으)ㄴ지"),
                text("외국인 등록 관련 어휘", "Vocabulary Related to Foreigner Registration", learnerTamil="வெளிநாட்டினர் பதிவு தொடர்பான சொற்கள்"),
                text("체류 기간 연장 관련 어휘", "Vocabulary Related to Extension of Stay", learnerTamil="தங்கியிருக்கும் கால நீட்டிப்பு தொடர்பான சொற்கள்"),
                text("문화와 정보: 외국인 등록(증)", "Culture & Information: Foreigner Registration (Residence Card)", learnerTamil="கலாச்சாரமும் தகவலும்: வெளிநாட்டினர் பதிவு(அட்டை)"),
            ],
            examples=[
                text("제가 이번 달에는 바빠서 외국인 등록을 할 시간이 없는데 다음 달에 해도 돼요?", learnerEnglish="I'm busy this month and don't have time to register as a foreigner. Can I do it next month?", learnerTamil="இந்த மாதம் நான் பிஸியாக இருப்பதால் வெளிநாட்டினர் பதிவு செய்ய நேரம் இல்லை, அடுத்த மாதம் செய்தால் பரவாயில்லையா?"),
                text("입국하고 90일 이내에는 해야 되니까 바쁘더라도 이번 달에 꼭 하세요.", learnerEnglish="You must do it within 90 days of entering the country, so even if you're busy, be sure to do it this month.", learnerTamil="நாட்டுக்குள் நுழைந்து 90 நாட்களுக்குள் செய்ய வேண்டும் என்பதால், பிஸியாக இருந்தாலும் இந்த மாதம் கண்டிப்பாகச் செய்யுங்கள்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 296,
            paragraphs=[
                text("외국인 등록 절차에 대해 묻고 대답할 수 있다.", "Can ask and answer questions the foreigner registration procedure.", learnerTamil="வெளிநாட்டினர் பதிவு நடைமுறை பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
                text("체류 기간 연장 방법에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about how to extend the stay of one's residence.", learnerTamil="தங்கியிருக்கும் காலத்தை நீட்டும் முறை பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 297,
    text("어휘 1 · 외국인 등록 관련 어휘", "VOCABULARY 1 · Foreigner Registration", learnerTamil="சொற்கள் 1 · வெளிநாட்டினர் பதிவு"),
    [
        block("registration-documents", "vocabulary", text("외국인 등록에 필요한 서류", "documents needed for foreigner registration", learnerTamil="வெளிநாட்டினர் பதிவுக்குத் தேவையான ஆவணங்கள்"), 2, 297,
            illustration=illustration("vocabulary/foreigner-registration-documents-and-procedure.webp", "Printed page 297 documents needed for foreigner registration — integrated application form, drug test confirmation form, proof of residency, copy of business license, passport, passport-sized photo, and processing fees — followed by the six procedure steps and their green note boxes."),
            paragraphs=[
                text("외국인 등록뿐만 아니라 체류 기간 및 체류 자격 관련 신청도 할 수 있어요.", "In addition to foreigner registration, you can also apply for an extension of stay or change of status.", learnerTamil="வெளிநாட்டினர் பதிவு மட்டுமல்லாமல், தங்கியிருக்கும் காலம் மற்றும் தங்குதல் தகுதி தொடர்பான விண்ணப்பத்தையும் செய்யலாம்."),
                text("법무부에서 지정한 병원에서 마약 검사를 받고 확인서를 제출해야 해요.", "You must undergo a drug test at a hospital designated by the Ministry of Justice and submit the clearance form.", learnerTamil="நீதி அமைச்சகம் நியமித்த மருத்துவமனையில் போதைப்பொருள் பரிசோதனை செய்து உறுதிப்படுத்தல் படிவத்தைச் சமர்ப்பிக்க வேண்டும்."),
                text("회사에서 기숙사를 제공하는 경우 ‘거주/숙소 제공확인서’를, 직접 집을 구한 경우 ‘임대차 계약서’를 제출해야 해요.", "If the company provides a dormitory, submit the ‘confirmation of residency/accommodation,’ and if you found a place on your own, submit the ‘lease agreement’.", learnerTamil="நிறுவனம் விடுதியை வழங்கினால் ‘வசிப்பிட/தங்குமிட வழங்கல் உறுதிப்படுத்தலை’யும், நேரடியாக வீட்டைத் தேடினால் ‘வாடகை ஒப்பந்தத்தை’யும் சமர்ப்பிக்க வேண்டும்."),
                text("고용주가 준비해야 하는 서류예요.", "These are the documents that the employer must prepare.", learnerTamil="முதலாளி தயார் செய்ய வேண்டிய ஆவணங்கள் இவை."),
            ],
            vocabularyIds=vocabulary_ids(1, 7)),
        block("registration-procedure", "vocabulary", text("외국인 등록 절차", "foreigner registration procedure", learnerTamil="வெளிநாட்டினர் பதிவு நடைமுறை"), 2, 297,
            vocabularyIds=vocabulary_ids(8, 13)),
        block("registration-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 297,
            source_note="The blue strip below the procedure steps contains six related words in one line.",
            vocabularyIds=vocabulary_ids(14, 19)),
        block("registration-text-practice", "activity", text("알맞은 것을 골라 글을 완성하세요.", "Complete the text with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து உரையை நிறைவு செய்யுங்கள்."), 2, 297,
            illustration=illustration("practice/foreigner-registration-text.webp", "Printed page 297 word bank of 방문하다, 작성하다, 제출하다, and 발급받다, and an unanswered four-blank text about issuing a residence card."),
            activities=[activity("foreigner-registration-text-completion", "open-response",
                text("알맞은 것을 골라 글을 완성하세요.", "Complete the text with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து உரையை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("방문하다 · 작성하다 · 제출하다 · 발급받다", learnerEnglish="visit · fill out · submit · be issued", learnerTamil="செல்லுதல் · எழுதுதல் · சமர்ப்பித்தல் · வழங்கப்படுதல்"),
                ],
                questions=[
                    question("foreigner-registration-text", text(f"외국인 등록증을 발급받으려면 먼저 통합신청서를 (1){BLANK}아야/어야 합니다. 그런 다음 출입국·외국인 사무소에 (2){BLANK}아서/어서 작성한 통합신청서를 (3){BLANK}(스)비니다. 그러면 몇 주 후에 외국인 등록증을 (4){BLANK}(으)ㄹ 수 있습니다.", learnerEnglish=f"To be issued a residence card, first you must (1){BLANK} the integrated application form. Then (2){BLANK} the immigration office and (3){BLANK} the filled-out integrated application form. Then, after a few weeks, you can (4){BLANK} the residence card.", learnerTamil=f"வெளிநாட்டினர் பதிவு அட்டையைப் பெற, முதலில் ஒருங்கிணைந்த விண்ணப்பப் படிவத்தை (1){BLANK} வேண்டும். பின்னர் குடிவரவு·வெளிநாட்டினர் அலுவலகத்திற்கு (2){BLANK} எழுதிய ஒருங்கிணைந்த விண்ணப்பப் படிவத்தை (3){BLANK}. அப்போது சில வாரங்களுக்குப் பிறகு வெளிநாட்டினர் பதிவு அட்டையை (4){BLANK}லாம்.")),
                ],
                note="All four printed answer lines remain empty.")]),
    ]))

pages.append(page(3, 298,
    text("문법 1 · -더라도", "GRAMMAR 1 · -더라도", learnerTamil="இலக்கணம் 1 · -더라도"),
    [
        block("deorado-grammar", "grammar", text(korean="-더라도", learnerEnglish="Grammar: -더라도", learnerTamil="‘…ஆனாலும்…’ என்ற -더라도"), 3, 298,
            illustration=illustration("grammar/deorado-pattern.webp", "Printed page 298 explanation of -더라도 in Korean and English with three examples."),
            paragraphs=[
                text("‘-더라도’는 동사, 형용사에 붙어 앞 절의 가정된 상황을 인정하지만 뒤의 내용이 앞의 내용을 바탕으로 한 기대와 상관없이 이루어짐을 나타낸다.", "‘-더라도’ is attached to verbs and adjectives. It is used to acknowledge the assumed situation in the first clause but expresses that the content of the following clause is carried out regardless of the expectations of the content of the first clause.", learnerTamil="‘-더라도’ வினைச்சொல், பண்புச்சொல்லுடன் சேர்ந்து, முன் பகுதியின் கற்பனை நிலைமையை ஏற்றுக்கொண்டாலும், பின் பகுதி முன் பகுதியை அடிப்படையாகக் கொண்ட எதிர்பார்ப்பைப் பொருட்படுத்தாமல் நடக்கும் என்று காட்டுகிறது."),
            ],
            examples=[
                text("작업장이 덥더라도 안전모를 꼭 쓰세요.", learnerEnglish="Even if the workplace is hot, be sure to wear a safety helmet.", learnerTamil="பணியிடம் வெப்பமாக இருந்தாலும் பாதுகாப்புத் தலைக்கவசத்தைக் கண்டிப்பாக அணியுங்கள்."),
                text("서로 의견이 다르더라도 상대방을 존중해야 해요.", learnerEnglish="Even if your opinions differ, you must respect the other person.", learnerTamil="கருத்துகள் வேறுபட்டாலும் எதிராளியை மதிக்க வேண்டும்."),
                text("출입국·외국인 사무소에 신청서를 접수하더라도 외국인 등록증을 바로 받을 수 없어요.", learnerEnglish="Even if you submit an application at the immigration office, you cannot receive the residence card right away.", learnerTamil="குடிவரவு·வெளிநாட்டினர் அலுவலகத்தில் விண்ணப்பத்தைச் சமர்ப்பித்தாலும் வெளிநாட்டினர் பதிவு அட்டையை உடனே பெற முடியாது."),
            ]),
        block("deorado-conversations-practice", "activity", COMPLETE_AS_EXAMPLE, 3, 298,
            illustration=illustration("practice/deorado-conversations.webp", "Printed page 298 word bank of 늦다, 없다, 어렵다, 대신 가다, and 실수하다, a completed example conversation, and four unanswered conversations."),
            examples=[
                text("가: 제가 이 일은 처음인데 실수하면 어떡하지요?\n나: 처음에는 실수하더라도 다시 하면 되니까 걱정하지 마세요.", learnerEnglish="A: This is my first time doing this job. What if I make a mistake?\nB: Even if you make a mistake at first, you can do it again, so don't worry.", learnerTamil="அ: இந்த வேலை எனக்கு முதல் முறை, தவறு செய்தால் என்ன செய்வது?\\nஆ: முதலில் தவறு செய்தாலும் மீண்டும் செய்தால் போதும், கவலைப்படாதீர்கள்."),
            ],
            activities=[activity("deorado-conversation-completion", "open-response", COMPLETE_AS_EXAMPLE,
                prompt_items=[
                    text("늦다 · 없다 · 어렵다 · 대신 가다 · 실수하다", learnerEnglish="be late · not exist · be difficult · go instead · make a mistake", learnerTamil="தாமதமாகுதல் · இல்லாதிருத்தல் · கடினமாக இருத்தல் · பதிலாகச் செல்லுதல் · தவறு செய்தல்"),
                ],
                questions=[
                    question("deorado-conversation-1", text(f"가: 일이 쉽지 않네요. 힘들어요.\n나: 일이 처음에는 {BLANK} 반복하면 곧 익숙해질 거예요.", learnerEnglish=f"A: The work isn't easy. It's hard.\nB: If you {BLANK} work at first and repeat it, you'll soon get used to it.", learnerTamil=f"அ: வேலை எளிதல்ல. கடினமாக உள்ளது.\nஆ: வேலையை முதலில் {BLANK} மீண்டும் செய்தால் விரைவில் பழகிவிடலாம்.")),
                    question("deorado-conversation-2", text(f"가: 빨리 가야 되는데 다른 차들이 너무 느려서 답답해요.\n나: 너무 빨리 운전하지 마세요. 조금 {BLANK} 안전하게 갑시다.", learnerEnglish=f"A: I have to go quickly, but the other cars are too slow and it's frustrating.\nB: Don't drive too fast. Even if it's a bit {BLANK}, let's go safely.", learnerTamil=f"அ: சீக்கிரம் போக வேண்டும், ஆனால் மற்ற வாகனங்கள் மிகவும் மெதுவாக இருப்பதால் எரிச்சலாக உள்ளது.\nஆ: மிக வேகமாக ஓட்டாதீர்கள். சிறிது {BLANK} பாதுகாப்பாகச் செல்வோம்.")),
                    question("deorado-conversation-3", text(f"가: 하이코리아에 회원 가입을 안 했는데 방문 예약을 신청할 수 있어요?\n나: 네, 아이디가 {BLANK} 비회원으로 신청할 수 있어요.", learnerEnglish=f"A: I haven't registered as a member of HiKorea. Can I apply for a visit appointment?\nB: Yes, even if you don't have an ID, you can apply as a non-member.", learnerTamil=f"அ: ஹைகொரியாவில் உறுப்பினராகப் பதிவு செய்யவில்லை, வருகை முன்பதிவை விண்ணப்பிக்கலாமா?\nஆ: ஆம், ஐடி {BLANK} உறுப்பினர் அல்லாதவராக விண்ணப்பிக்கலாம்.")),
                    question("deorado-conversation-4", text(f"가: 제가 일이 생겨서 외국인 등록증을 받으러 못 가는데 다른 사람이 가도 돼요?\n나: 네, 외국인 등록증은 다른 사람이 {BLANK} 받을 수 있어요.", learnerEnglish=f"A: Something came up and I can't go to receive my residence card. Can someone else go?\nB: Yes, someone else can receive the residence card {BLANK}.", learnerTamil=f"அ: வேலை ஏற்பட்டு வெளிநாட்டினர் பதிவு அட்டையைப் பெறச் செல்ல முடியவில்லை, வேறு ஒருவர் சென்றால் பரவாயில்லையா?\nஆ: ஆம், வெளிநாட்டினர் பதிவு அட்டையை வேறு ஒருவர் {BLANK} பெறலாம்.")),
                ],
                note="The printed example conversation is complete; the other four answer lines remain empty.")]),
        block("deorado-speaking-practice", "activity", SPEAKING_AS_EXAMPLE, 3, 298,
            illustration=illustration("practice/deorado-speaking.webp", "Printed page 298 completed speaking example about the foreigner registration procedure and three picture speaking prompts."),
            examples=[
                text("외국인 등록 절차가 복잡하다 / 입국한 후 90일 이내에 외국인 등록을 하다 → 외국인 등록 절차가 복잡하더라도 입국한 후 90일 이내에 외국인 등록을 해야 돼요.", learnerEnglish="The foreigner registration procedure is complicated / register as a foreigner within 90 days of entry → Even if the foreigner registration procedure is complicated, you must register as a foreigner within 90 days of entry.", learnerTamil="வெளிநாட்டினர் பதிவு நடைமுறை சிக்கலானது / நுழைந்த பிறகு 90 நாட்களுக்குள் பதிவு செய்தல் → வெளிநாட்டினர் பதிவு நடைமுறை சிக்கலாக இருந்தாலும் நுழைந்த பிறகு 90 நாட்களுக்குள் பதிவு செய்ய வேண்டும்."),
            ],
            activities=[activity("deorado-speaking-prompts", "speaking", SPEAKING_AS_EXAMPLE,
                prompt_items=[
                    text("필요한 서류가 많다 / 꼼꼼하게 챙기다", learnerEnglish="there are many required documents / prepare carefully", learnerTamil="தேவையான ஆவணங்கள் அதிகம் / கவனமாகத் தயார் செய்தல்"),
                    text("수수료가 비싸다 / 수수료를 내다", learnerEnglish="the processing fee is expensive / pay the processing fee", learnerTamil="கட்டணம் விலை உயர்ந்தது / கட்டணத்தைச் செலுத்துதல்"),
                    text("지금 외국인 등록 신청서를 접수하다 / 외국인 등록증을 바로 받을 수 없다", learnerEnglish="submit the foreigner registration application now / cannot receive the residence card right away", learnerTamil="இப்போது வெளிநாட்டினர் பதிவு விண்ணப்பத்தைச் சமர்ப்பித்தல் / வெளிநாட்டினர் பதிவு அட்டையை உடனே பெற முடியாது"),
                ],
                note="The printed example is complete; all three picture prompts remain speaking prompts.")]),
    ]))

pages.append(page(4, 299,
    text("대화 1 · 발음", "CONVERSATION 1 · PRONUNCIATION", learnerTamil="உரையாடல் 1 · உச்சரிப்பு"),
    [
        block("residence-card-conversation", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 299,
            source_note="Printed audio track 318; no playable recording was supplied or found.",
            illustration=illustration("conversation/how-to-get-residence-card.webp", "Printed page 299 conversation between Madhu and Agung about how to get the residence card and which documents are needed, with a photo of two men talking outside a factory."),
            audio=unavailable_audio(318),
            dialogue=[
                turn("마두", "Madhu", "아궁 씨, 외국인 등록증을 발급받는 방법 알아요? 무슨 서류가 필요해요?", "Agung, do you know how to get the residence card? What documents do we need?", "அகுங் அவர்களே, வெளிநாட்டினர் பதிவு அட்டையைப் பெறும் முறை தெரியுமா? என்ன ஆவணங்கள் தேவை?"),
                turn("아궁", "Agung", "먼저 통합신청서하고 여권, 사진이 있어야 돼요. 그리고 체류지 입증 서류도 필요하고요. 마두 씨는 기숙사에 사니까 회사에서 숙소 제공 확인서를 받아서 제출하면 되겠네요.", "First, you need the application form, your passport, and a photo. You also need proof of residence. Since you live in the dormitory, you can get the confirmation of accommodation form from the company and submit that.", "முதலில் ஒருங்கிணைந்த விண்ணப்பப் படிவம், கடவுச்சீட்டு, புகைப்படம் வேண்டும். மேலும் வசிப்பிட நிரூபண ஆவணமும் தேவை. மாது அவர்கள் விடுதியில் வசிப்பதால், நிறுவனத்திடம் இருந்து தங்குமிட வழங்கல் உறுதிப்படுத்தலைப் பெற்றுச் சமர்ப்பித்தால் போதும்."),
                turn("마두", "Madhu", "더 필요한 건 없어요?", "Is there anything else I need?", "வேறு தேவையானது இல்லையா?"),
                turn("아궁", "Agung", "정확히 기억이 안 나는데 제가 필요한 서류 목록을 찾아서 문자 메시지로 알려 줄게요.", "I don't remember exactly, but I'll find the list of required documents and let you know by text.", "சரியாக நினைவில்லை, ஆனால் தேவையான ஆவணப் பட்டியலைக் கண்டுபிடித்து குறுஞ்செய்தியில் தெரிவிப்பேன்."),
                turn("마두", "Madhu", "정말 고마워요. 그런데 제가 이번 달에는 바빠서 외국인 등록을 할 시간이 없는데 다음 달에 해도 돼요?", "Thank you so much. But I'm busy this month and I don't have time to go register, so can I go next month?", "மிக்க நன்றி. ஆனால் இந்த மாதம் நான் பிஸியாக இருப்பதால் வெளிநாட்டினர் பதிவு செய்ய நேரம் இல்லை, அடுத்த மாதம் செய்தால் பரவாயில்லையா?"),
                turn("아궁", "Agung", "입국하고 90일 이내에는 해야 되니까 바쁘더라도 이번 달에 꼭 하세요.", "After you enter the country you need to register within 90 days, so even though you're busy absolutely do it this month.", "நாட்டுக்குள் நுழைந்து 90 நாட்களுக்குள் செய்ய வேண்டும் என்பதால், பிஸியாக இருந்தாலும் இந்த மாதம் கண்டிப்பாகச் செய்யுங்கள்."),
            ]),
        block("residence-card-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 299,
            illustration=illustration("practice/residence-card-answer-me.webp", "Printed page 299 two unanswered comprehension questions about the text message Agung will send and the registration deadline."),
            activities=[activity("residence-card-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("residence-card-question-1", text("아궁 씨는 마두 씨에게 문자 메시지로 무엇을 보내 주기로 했어요?", "What did Agung promise to send Madhu by text?", learnerTamil="அகுங் அவர்கள் மாது அவர்களுக்குக் குறுஞ்செய்தியில் எதை அனுப்புவதாக உறுதியளித்தார்?")),
                    question("residence-card-question-2", text("외국인 등록은 언제까지 해야 해요?", "Until when must foreign workers complete the foreigner registration?", learnerTamil="வெளிநாட்டினர் பதிவை எப்போது வரை முடிக்க வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("annual-leave-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 299,
            illustration=illustration("practice/annual-leave-speaking.webp", "Printed page 299 drawing of two men at a computer, two speaking cue sets, and a completed sample dialogue about filling out an annual leave application wrongly."),
            examples=[text("가: 연차신청서를 작성했는데 이렇게 하는 거 맞아요?\n나: 좀 잘못 쓴 것 같아요. 이렇게 하면 연차신청서를 내더라도 연차를 못 쓸 수 있어요.\n가: 아, 그래요? 그러면 어떻게 고치면 돼요?", learnerEnglish="A: I filled out the annual leave application form. Is this right?\nB: I think you wrote it a bit wrong. If you do it this way, even if you submit the annual leave application form, you may not be able to take the leave.\nA: Oh, really? Then how should I fix it?", learnerTamil="அ: ஆண்டு விடுமுறை விண்ணப்பப் படிவத்தை எழுதினேன், இப்படிச் செய்வது சரியா?\nஆ: கொஞ்சம் தவறாக எழுதியதுபோலத் தெரிகிறது. இப்படிச் செய்தால் விண்ணப்பத்தைச் சமர்ப்பித்தாலும் விடுமுறையைப் பயன்படுத்த முடியாமல் போகலாம்.\nஅ: ஓ, அப்படியா? அப்போது எப்படித் திருத்த வேண்டும்?")],
            activities=[activity("annual-leave-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("연차신청서를 작성하다, 연차신청서를 내다, 연차를 못 쓰다", learnerEnglish="fill out the annual leave application form, submit the annual leave application form, cannot take the leave", learnerTamil="ஆண்டு விடுமுறை விண்ணப்பப் படிவத்தை எழுதுதல், விண்ணப்பப் படிவத்தைச் சமர்ப்பித்தல், விடுமுறையைப் பயன்படுத்த முடியாது"),
                    text("외국인 등록을 위해 통합신청서를 작성하다, 통합신청서를 내다, 외국인 등록증을 못 받다", learnerEnglish="fill out the integrated application form for foreigner registration, submit the integrated application form, cannot receive the residence card", learnerTamil="வெளிநாட்டினர் பதிவுக்காக ஒருங்கிணைந்த விண்ணப்பப் படிவத்தை எழுதுதல், விண்ணப்பப் படிவத்தைச் சமர்ப்பித்தல், வெளிநாட்டினர் பதிவு அட்டையைப் பெற முடியாது"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("sai-siot-nasal-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 299,
            source_note="Printed audio track 319; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/sai-siot-nasal.webp", "Printed page 299 pronunciation rule that the inserted ㅅ is pronounced [ㄴ] before ㄴ or ㅁ sounds, with six example words."),
            audio=unavailable_audio(319),
            paragraphs=[
                text("사이시옷 뒤에 ‘ㄴ, ㅁ’ 소리가 결합되는 경우에는 사이시옷을 [ㄴ]으로 발음한다.", "When the inserted ‘ㅅ’ is followed by ‘ㄴ’ or ‘ㅁ’, the ‘ㅅ’ is pronounced as [ㄴ].", learnerTamil="사이시옷(ㅅ) 뒤에 ‘ㄴ, ㅁ’ ஒலி வரும்போது, 그 ㅅ-ஐ [ㄴ] என்று உச்சரிக்கவும்."),
            ],
            examples=[
                text("(1) 콧날[콜날 → 콘날] · 콧노래[콜노래 → 콘노래] · 첫눈[철눈 → 천눈]", learnerEnglish="(1) 콧날 [kolnal → konnal] (edge of the nose) · 콧노래 [kolnorae → konnorae] (humming) · 첫눈 [cheolnun → cheonnun] (first snow)", learnerTamil="(1) 콧날[콜날 → 콘날] (மூக்கின் விளிம்பு) · 콧노래[콜노래 → 콘노래] (மெல்லப் பாடுதல்) · 첫눈[철눈 → 천눈] (முதல் பனி)"),
                text("(2) 아랫니[아랜니 → 아랜니] · 콧물[콜물 → 콘물] · 뱃머리[밴머리 → 뱃머리]", learnerEnglish="(2) 아랫니 [araenni → araenni] (lower teeth) · 콧물 [kolmul → konmul] (runny nose) · 뱃머리 [baenmeori → baetmeori] (bow of a boat)", learnerTamil="(2) 아랫니[아랜니 → 아랜니] (கீழ் பற்கள்) · 콧물[콜물 → 콘물] (மூக்குச் சளி) · 뱃머리[밴머리 → 뱃머리] (படகின் முகப்பு)"),
            ]),
    ]))

pages.append(page(5, 300,
    text("어휘 2 · 체류 기간 연장 관련 어휘", "VOCABULARY 2 · Extension of Stay", learnerTamil="சொற்கள் 2 · தங்கியிருக்கும் கால நீட்டிப்பு"),
    [
        block("extension-of-stay", "vocabulary", text("체류 기간 연장 관련 어휘", "Extension of Stay", learnerTamil="தங்கியிருக்கும் கால நீட்டிப்பு தொடர்பான சொற்கள்"), 5, 300,
            illustration=illustration("vocabulary/extension-of-stay.webp", "Printed page 300 ten pictured extension-of-stay words, from staying and period of stay to a job seeker, a voluntary departure form, and receiving permission."),
            vocabularyIds=vocabulary_ids(20, 29)),
        block("extension-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 300,
            source_note="The blue strip below the pictures contains ten related words in three lines.",
            vocabularyIds=vocabulary_ids(30, 39)),
        block("extension-conversations-practice", "activity", text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 5, 300,
            illustration=illustration("practice/extension-of-stay-conversations.webp", "Printed page 300 word bank of 체류 기간 만료일, 구직자, 체류 가능 기간, and 사업장 변경 가능 횟수, and four unanswered conversations."),
            activities=[activity("extension-conversation-completion", "open-response",
                text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("체류 기간 만료일 · 구직자 · 체류 가능 기간 · 사업장 변경 가능 횟수", learnerEnglish="expiration date of period of stay · job seeker · permitted length of stay · number of times permitted to change workplace", learnerTamil="தங்கியிருக்கும் காலம் முடியும் நாள் · வேலை தேடுபவர் · தங்க அனுமதிக்கப்பட்ட காலம் · பணியிடத்தை மாற்ற அனுமதிக்கப்பட்ட முறைகள்"),
                ],
                questions=[
                    question("extension-conversation-1", text(f"가: 한국에서 일하면서 몇 번까지 직장을 바꿀 수 있어요?\n나: 처음 3년 동안 {BLANK}은/는 세 번이에요.", learnerEnglish=f"A: While working in Korea, how many times can I change jobs?\nB: For the first three years, the {BLANK} is three times.", learnerTamil=f"அ: கொரியாவில் வேலை செய்யும்போது எத்தனை முறை வரை வேலையை மாற்றலாம்?\nஆ: முதல் 3 ஆண்டுகளில் {BLANK} மூன்று முறை.")),
                    question("extension-conversation-2", text(f"가: 귀국할 날이 얼마 안 남았지요? {BLANK}이/가 언제예요?\n나: 5월 23일인데 체류 기간을 연장할 거예요.", learnerEnglish=f"A: There isn't much time left until you return home, right? When is the {BLANK}?\nB: It's May 23, but I'll extend my period of stay.", learnerTamil=f"அ: சொந்த நாட்டிற்குத் திரும்பும் நாள் அதிகம் இல்லை அல்லவா? {BLANK} எப்போது?\nஆ: மே 23, ஆனால் தங்கியிருக்கும் காலத்தை நீட்டுவேன்.")),
                    question("extension-conversation-3", text(f"가: 지금 새 직장을 찾고 있는데 {BLANK}은/는 체류 기간을 연장할 수 없어요?\n나: 아니요, 구직등록필증을 발급받은 후 90일 안에 신청하면 돼요.", learnerEnglish=f"A: I'm looking for a new job now. Can't a {BLANK} extend their period of stay?\nB: No, you can apply within 90 days after receiving the job seeker registration certificate.", learnerTamil=f"அ: இப்போது புதிய வேலையைத் தேடுகிறேன், {BLANK} தங்கியிருக்கும் காலத்தை நீட்ட முடியாதா?\nஆ: இல்லை, வேலை தேடுவோர் பதிவுச் சான்றைப் பெற்ற பிறகு 90 நாட்களுக்குள் விண்ணப்பித்தால் போதும்.")),
                    question("extension-conversation-4", text(f"가: E-9 비자를 받았는데 한국에서 몇 년 동안 일할 수 있어요?\n나: {BLANK}은/는 4년 10개월이에요. 3년 일하고 체류 기간을 연장하면 1년 10개월 더 일할 수 있어요.", learnerEnglish=f"A: I received an E-9 visa. How many years can I work in Korea?\nB: The {BLANK} is 4 years and 10 months. If you work 3 years and extend your period of stay, you can work 1 year and 10 months more.", learnerTamil=f"அ: E-9 விசா கிடைத்தது, கொரியாவில் எத்தனை ஆண்டுகள் வேலை செய்யலாம்?\nஆ: {BLANK} 4 ஆண்டு 10 மாதங்கள். 3 ஆண்டுகள் வேலை செய்து காலத்தை நீட்டினால் மேலும் 1 ஆண்டு 10 மாதங்கள் வேலை செய்யலாம்.")),
                ],
                note="All four printed answer lines remain empty.")]),
    ]))

pages.append(page(6, 301,
    text("문법 2 · -는지/(으)ㄴ지", "GRAMMAR 2 · -는지/(으)ㄴ지", learnerTamil="இலக்கணம் 2 · -는지/(으)ㄴ지"),
    [
        block("neunji-grammar", "grammar", text(korean="-는지/(으)ㄴ지", learnerEnglish="Grammar: -는지/(으)ㄴ지", learnerTamil="‘…-ஆ’ என ஊகிக்கும் -는지/(으)ㄴ지"), 6, 301,
            illustration=illustration("grammar/neunji-pattern.webp", "Printed page 301 explanation of -는지/(으)ㄴ지 in Korean and English with a conjugation table and three examples."),
            paragraphs=[
                text("‘-는지/(으)ㄴ지’는 동사, 형용사에 붙어 앞의 내용이 확실하지는 않지만 뒤의 내용에 대한 근거거나 이유가 됨을 나타낸다.", "‘-는지/(으)ㄴ지’ is attached to verbs and adjectives, indicating that although the previous content is uncertain, it becomes the basis or reason for the following content.", learnerTamil="‘-는지/(으)ㄴ지’ வினைச்சொல், பண்புச்சொல்லுடன் சேர்ந்து, முன் பகுதி உறுதியாகத் தெரியாவிட்டாலும் அது பின் பகுதிக்கு அடிப்படையோ காரணமோ ஆகும் என்று காட்டுகிறது."),
                text("동사, 있다/없다 → -는지 (걸리다 → 걸리는지)", learnerEnglish="verbs, 있다/없다 → -는지 (걸리다 → 걸리는지)", learnerTamil="வினைச்சொல், 있다/없다 → -는지 (걸리다 → 걸리는지) — வினைச்சொல்லுடன் -는지 சேர்க்கவும்."),
                text("형용사 받침 ○ → -은지 (넓다 → 넓은지)", learnerEnglish="adjectives with a final consonant → -은지 (넓다 → 넓은지)", learnerTamil="வேர் மெய்யெழுத்தில் முடியும் 형용사와 -은지 சேர்க்கவும் (넓다 → 넓은지)."),
                text("형용사 받침 ×, 받침 ‘ㄹ’ → -ㄴ지 (유명하다 → 유명한지 · 힘들다 → 힘든지)", learnerEnglish="adjectives without a final consonant or with ‘ㄹ’ → -ㄴ지 (유명하다 → 유명한지 · 힘들다 → 힘든지)", learnerTamil="வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் 형용사와 -ㄴ지 சேர்க்கவும் (유명하다 → 유명한지 · 힘들다 → 힘든지)."),
            ],
            examples=[
                text("아궁 씨가 지금 일하는지 전화를 안 받네요.", learnerEnglish="Agung isn't answering the phone, maybe because he's working now.", learnerTamil="அகுங் அவர்கள் இப்போது வேலையில் இருக்கலாம், தொலைபேசி எடுக்கவில்லை."),
                text("자하라 씨가 기분이 좋은지 표정이 밝아요.", learnerEnglish="Zahra's expression is bright, maybe because she's in a good mood.", learnerTamil="ஜஹாரா அவர்களின் மனநிலை நன்றாக இருக்கலாம், முகம் மலர்ந்திருக்கிறது."),
                text("가: 아궁 씨가 일을 금방 배우네요. 나: 그렇지요? 동티모르에서도 같은 일을 한 경험이 있는지 잘하네요.", learnerEnglish="A: Agung learns the work quickly.\nB: Right? Maybe because he has experience doing the same work in Timor-Leste, he does well.", learnerTamil="அ: அகுங் அவர்கள் வேலையைச் சீக்கிரம் கற்றுக்கொள்கிறார்கள். ஆ: அப்படித்தானே? கிழக்கு திமோரிலும் இதே வேலை செய்த அனுபவம் இருக்கலாம், நன்றாகச் செய்கிறார்கள்."),
            ]),
        block("neunji-sentences-practice", "activity", COMPLETE_SENTENCES_AS_EXAMPLE, 6, 301,
            illustration=illustration("practice/neunji-sentences.webp", "Printed page 301 word bank of 아프다, 많다, 불다, 잘하다, and 마음에 들다, a completed example sentence, and four unanswered completions."),
            examples=[
                text("딜로바 씨가 아픈지 열이 나고 기침을 해요.", learnerEnglish="Diloba has a fever and is coughing, maybe because she's sick.", learnerTamil="திலோபா அவர்கள் நோய்வாய்ப்பட்டிருக்கலாம், காய்ச்சலும் இருமலும் உள்ளது."),
            ],
            activities=[activity("neunji-sentence-completion", "open-response", COMPLETE_SENTENCES_AS_EXAMPLE,
                prompt_items=[
                    text("아프다 · 많다 · 불다 · 잘하다 · 마음에 들다", learnerEnglish="be sick · be many · blow · do well · be pleasing", learnerTamil="நோய்வாய்ப்படுதல் · அதிகமாக இருத்தல் · வீசுதல் · நன்றாகச் செய்தல் · பிடித்திருத்தல்"),
                ],
                questions=[
                    question("neunji-sentence-1", text(f"(1) 바람이 강하게 {BLANK} 창문이 흔들려요.", learnerEnglish=f"(1) The window is shaking, maybe because the wind is {BLANK} strongly.", learnerTamil=f"(1) காற்று வலுவாக {BLANK} ஜன்னல் அசைகிறது.")),
                    question("neunji-sentence-2", text(f"(2) 마두 씨가 일을 {BLANK} 동료들이 일하다가 모르는 게 있으면 마두 씨에게 물어요.", learnerEnglish=f"(2) When colleagues don't know something while working, they ask Madhu, maybe because Madhu {BLANK} the work.", learnerTamil=f"(2) மாது அவர்கள் வேலையை {BLANK} சக ஊழியர்கள் வேலையில் தெரியாதது இருந்தால் மாது அவர்களிடம் கேட்கிறார்கள்.")),
                    question("neunji-sentence-3", text(f"(3) 출입국·외국인 사무소에 방문하려는 사람이 {BLANK} 다음 주까지 예약이 다 찼어요.", learnerEnglish=f"(3) Reservations are full until next week, maybe because there are {BLANK} people trying to visit the immigration office.", learnerTamil=f"(3) குடிவரவு·வெளிநாட்டினர் அலுவலகத்திற்குச் செல்ல விரும்புவோர் {BLANK} அடுத்த வாரம் வரை முன்பதிவு நிரம்பிவிட்டது.")),
                    question("neunji-sentence-4", text(f"(4) 자하라 씨는 근로 조건하고 임금이 {BLANK} 그 회사에 불만 없이 잘 다니고 있어요.", learnerEnglish=f"(4) Zahra goes to work well without complaints, maybe because she {BLANK} the working conditions and wages.", learnerTamil=f"(4) ஜஹாரா அவர்கள் வேலை நிலைமைகளும் ஊதியமும் {BLANK} அதிருப்தி இன்றி அந்த நிறுவனத்தில் நன்றாக வேலை செய்கிறார்.")),
                ],
                note="The printed example sentence is complete; the other four answer lines remain empty.")]),
        block("neunji-speaking-practice", "activity", SPEAKING_AS_EXAMPLE, 6, 301,
            illustration=illustration("practice/neunji-speaking.webp", "Printed page 301 completed speaking example about extending a period of stay with a job seeker registration certificate, and three picture speaking prompts."),
            examples=[
                text("가: 요즘 마두 씨 소식을 들었어요?\n나: 체류 기간을 연장하고 싶은지 지방고용노동관서에서 구직등록필증을 받았다고 해요.", learnerEnglish="A: Have you heard news of Madhu these days?\nB: I heard that, maybe because he wants to extend his period of stay, he received a job seeker registration certificate at the regional employment and labor office.", learnerTamil="அ: சமீபத்தில் மாது அவர்களின் செய்தி கேள்விப்பட்டீர்களா?\nஆ: தங்கியிருக்கும் காலத்தை நீட்ட விரும்பலாம், பிராந்திய வேலைவாய்ப்பு அலுவலகத்தில் வேலை தேடுவோர் பதிவுச் சான்றைப் பெற்றதாகச் சொல்கிறார்."),
            ],
            activities=[activity("neunji-speaking-prompts", "speaking", SPEAKING_AS_EXAMPLE,
                prompt_items=[
                    text("체류 기간 만료일이 얼마 남지 않았다 / 체류 기간 연장 서류를 준비하다", learnerEnglish="there isn't much time left until the expiration date of the period of stay / prepare the extension documents", learnerTamil="தங்கியிருக்கும் காலம் முடிய அதிக நாள் இல்லை / கால நீட்டிப்பு ஆவணங்களைத் தயார் செய்தல்"),
                    text("일하고 있는 공장에 문제가 있다 / 작업장을 옮기다", learnerEnglish="there is a problem at the factory where I work / move workplaces", learnerTamil="வேலை செய்யும் தொழிற்சாலையில் பிரச்சினை உள்ளது / பணியிடத்தை மாற்றுதல்"),
                    text("체류 기간 연장 허가를 받았다 / 1년 10개월 더 일하다", learnerEnglish="received permission to extend the period of stay / work 1 year and 10 months more", learnerTamil="தங்கியிருக்கும் கால நீட்டிப்புக்கு அனுமதி கிடைத்தது / மேலும் 1 ஆண்டு 10 மாதங்கள் வேலை செய்தல்"),
                ],
                note="The printed example dialogue is complete; all three picture prompts remain speaking prompts.")]),
    ]))

pages.append(page(7, 302,
    text("대화 2 · 유용한 표현", "CONVERSATION 2 · USEFUL EXPRESSION", learnerTamil="உரையாடல் 2 · பயனுள்ள சொற்றொடர்"),
    [
        block("extension-help-conversation", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 302,
            source_note="Printed audio track 320; no playable recording was supplied or found.",
            illustration=illustration("conversation/extension-of-stay-help.webp", "Printed page 302 conversation between Madhu and Zahra about extending Madhu's period of stay, with a photo of a man and woman talking outside a factory."),
            audio=unavailable_audio(320),
            dialogue=[
                turn("마두", "Madhu", "자하라 씨, 제 체류 기간이 4개월 정도 남았는데, 어떻게 해야 돼요?", "Zahra, there's about four months left of my period of stay, what should I do?", "ஜஹாரா அவர்களே, எனது தங்கியிருக்கும் காலம் சுமார் 4 மாதங்கள் மீதமுள்ளது, என்ன செய்ய வேண்டும்?"),
                turn("자하라", "Zahra", "아, 그래요? 좀 여유가 있지만 빨리 체류 기간 연장 허가 신청을 하면 좋겠네요. 지난번에 해 봐서 방법을 알아요. 도와줄까요?", "Oh, really? You still have some time, but it would be good to apply for an extension of stay soon. I've done it before, so I know how to do it. Shall I help you?", "ஓ, அப்படியா? சிறிது நேரம் இருக்கிறது, ஆனால் தங்கியிருக்கும் கால நீட்டிப்பு அனுமதியைச் சீக்கிரம் விண்ணப்பித்தால் நன்றாக இருக்கும். கடந்த முறை செய்ததால் முறை தெரியும். உதவட்டுமா?"),
                turn("마두", "Madhu", "네, 좀 도와주세요. 제 친구한테 신청 방법을 물어봤는데 요즘 너무 바쁜지 연락이 없어요.", "Yes, please help me. I asked my friend, but he hasn't contacted me because he has been so busy lately.", "ஆம், கொஞ்சம் உதவுங்கள். நண்பரிடம் விண்ணப்ப முறையைக் கேட்டேன், ஆனால் சமீபத்தில் மிகவும் பிஸியா என்று தொடர்பே இல்லை."),
                turn("자하라", "Zahra", "고민이 많았겠어요. 체류 기간 연장 허가 신청은 혼자 할 수 없어요. 팀장님한테 체류 기간을 연장하고 싶다고 하면 체류 기간 연장에 필요한 서류를 준비해 줄 거예요.", "You must have been worried so much. You can't apply for an extension of stay by yourself. If you tell your timjangnim you want to extend your stay he'll prepare the necessary documents for you.", "நிறையக் கவலைப்பட்டிருப்பீர்கள். தங்கியிருக்கும் கால நீட்டிப்பு அனுமதி விண்ணப்பத்தைத் தனியாகச் செய்ய முடியாது. 팀장님께 நீட்ட விரும்புவதாகச் சொன்னால் தேவையான ஆவணங்களைத் தயார் செய்து தருவார்."),
                turn("마두", "Madhu", "다른 건 더 필요한 거 없어요?", "What should I do after receiving those documents?", "வேறு தேவையானது இல்லையா?"),
                turn("자하라", "Zahra", "음, 여권하고 외국인 등록증 챙겨 가면 돼요. 출입국·외국인 사무소에 가기 전에 방문 예약 신청하고요.", "Apply for an appointment at the immigration office. When you go to the immigration office, make sure to bring your passport and residence card with you.", "ம், கடவுச்சீட்டையும் வெளிநாட்டினர் பதிவு அட்டையையும் எடுத்துச் சென்றால் போதும். குடிவரவு அலுவலகத்திற்குப் போவதற்கு முன் வருகை முன்பதிவை விண்ணப்பிக்கவும்."),
            ]),
        block("extension-help-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 302,
            illustration=illustration("practice/extension-of-stay-answer-me.webp", "Printed page 302 two unanswered comprehension questions about how long Madhu has left and what he must ask his team leader for."),
            activities=[activity("extension-help-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("extension-help-question-1", text("마두 씨의 체류 기간 만료일은 얼마나 남았어요?", "How much time does Madhu have until his period of stay expires?", learnerTamil="மாது அவர்களின் தங்கியிருக்கும் காலம் முடிய எவ்வளவு நேரம் மீதமுள்ளது?")),
                    question("extension-help-question-2", text("마두 씨가 팀장님에게 부탁해야 하는 것은 뭐예요?", "What does Madhu need to ask his timjangnim for?", learnerTamil="மாது அவர்கள் 팀장님께க் கேட்க வேண்டியது என்ன?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("workplace-change-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 302,
            illustration=illustration("practice/workplace-change-speaking.webp", "Printed page 302 drawing of a woman and a worried man, two speaking cue sets, and a completed sample dialogue about a friend whose contract is ending."),
            examples=[text("가: 친구가 일하고 있는 회사와의 계약이 곧 끝나는데 빨리 사업장 변경을 신청하고 싶대요.\n나: 친구가 마음이 급하겠어요.\n가: 혹시 우리 회사에서 일할 수 있어요?\n나: 저는 잘 모르겠네요. 팀장님께 물어보세요.", learnerEnglish="A: My friend's contract with the company where he works is ending soon, and he wants to apply quickly to change workplaces.\nB: Your friend must be in a hurry.\nA: By any chance, could he work at our company?\nB: I'm not sure. Please ask the team leader.", learnerTamil="அ: நண்பர் வேலை செய்யும் நிறுவனத்துடனான ஒப்பந்தம் விரைவில் முடிகிறது, சீக்கிரம் பணியிட மாற்றத்தை விண்ணப்பிக்க விரும்புகிறார்.\nஆ: நண்பர் அவசரப்படுவார்.\nஅ: ஒருவேளை எங்கள் நிறுவனத்தில் வேலை செய்யலாமா?\nஆ: எனக்கு நன்றாகத் தெரியாது. 팀장님께க் கேளுங்கள்.")],
            activities=[activity("workplace-change-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("일하고 있는 회사와의 계약이 곧 끝나다, 사업장 변경을 신청하다, 우리 회사에서 일하다", learnerEnglish="the contract with the company where he works is ending soon, apply to change workplaces, work at our company", learnerTamil="வேலை செய்யும் நிறுவனத்துடனான ஒப்பந்தம் விரைவில் முடிதல், பணியிட மாற்றத்தை விண்ணப்பித்தல், எங்கள் நிறுவனத்தில் வேலை செய்தல்"),
                    text("체류 기간이 곧 만료되다, 체류 기간을 연장하다, 신청 방법을 알려 주다", learnerEnglish="the period of stay expires soon, extend the period of stay, tell how to apply", learnerTamil="தங்கியிருக்கும் காலம் விரைவில் முடிதல், காலத்தை நீட்டுதல், விண்ணப்ப முறையைச் சொல்லுதல்"),
                ],
                note="The printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-do-not-get-distracted", "useful-expression", text("한눈 팔면 안 돼요.", "Don't get distracted.", learnerTamil="கவனம் சிதறக் கூடாது."), 7, 302,
            source_note="Printed audio track 321; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/do-not-get-distracted.webp", "Printed page 302 useful expression 한눈 팔면 안 돼요., meaning ‘Don't get distracted.’, with a short exchange about being careful when using a machine."),
            audio=unavailable_audio(321),
            examples=[
                text("가: 한눈 팔면 안 돼요. 기계를 사용할 때에는 위험해요.", "Don't get distracted. It's dangerous when using the machine.", learnerTamil="அ: கவனம் சிதறக் கூடாது. இயந்திரத்தைப் பயன்படுத்தும்போது ஆபத்தானது."),
                text("나: 네, 주의할게요.", "Yes, I'll be careful.", learnerTamil="ஆ: சரி, கவனமாக இருப்பேன்."),
            ]),
    ]))


pages.append(page(8, 303,
    text("문화와 정보 · 외국인 등록(증)", "CULTURE & INFORMATION · Foreigner Registration (Residence Card)", learnerTamil="கலாச்சாரமும் தகவலும் · வெளிநாட்டினர் பதிவு(அட்டை)"),
    [
        block("registration-culture", "culture", text("외국인 등록(증)", "Foreigner Registration (Residence Card)", learnerTamil="வெளிநாட்டினர் பதிவு(அட்டை)"), 8, 303,
            source_note="The culture page explains foreigner registration in four Korean paragraphs with printed English translations, printed in two columns over a background residence card image.",
            illustration=illustration("culture/foreigner-registration-explained.webp", "Printed page 303 culture page explaining foreigner registration under the Immigration Act: who must register within 90 days, what the residence card shows and is used for, which documents are needed, and reporting changes within 15 days."),
            paragraphs=[
                text("「출입국관리법」에 따르면, 외국인이 입국한 날부터 90일을 초과하여 대한민국에 체류하기 위해서는 입국한 날부터 90일 이내에 본인의 체류지를 관할하는 지방출입국·외국인관서(사무소 등)에 외국인 등록을 해야 합니다. 따라서 외국인 근로자는 1년 이상의 근로계약을 체결하고 한국에 입국했기 때문에 반드시 외국인 등록을 해야 합니다.", "In accordance with the Immigration Act, in order for a foreigner to stay in the Republic of Korea for more than 90 days from the date of entry, they must register as a foreigner at the local immigration office (or related offices) overseeing their place of residence within 90 days of their entry. Therefore, because foreign workers enter Korea with an employment contract of over one year, they are required to complete foreigner registration.", learnerTamil="「출입국관리법」-இன்படி, வெளிநாட்டினர் நுழைந்த நாளிலிருந்து 90 நாட்களுக்கு மேல் கொரியாவில் தங்க, நுழைந்து 90 நாட்களுக்குள் தமது வசிப்பிடத்தைக் கண்காணிக்கும் உள்ளூர் குடிவரவு·வெளிநாட்டினர் அலுவலகத்தில் வெளிநாட்டினராகப் பதிவு செய்ய வேண்டும். எனவே 1 ஆண்டுக்கு மேலான வேலை ஒப்பந்தத்துடன் கொரியாவுக்கு வந்த வெளிநாட்டுத் தொழிலாளர்கள் கண்டிப்பாகப் பதிவு செய்ய வேண்டும்."),
                text("외국인 등록은 국내에 장기 체류 중인 외국인의 현황을 파악하고, 아울러 여러 가지 편의를 제공하기 위하여 실시되고 있습니다. 외국인 등록증은 은행 계좌를 개설하거나 휴대전화 개통 신청, 주거 계약 등 다양한 상황에서 신분증으로 사용될 수 있습니다. 외국인 등록증에는 개인에게 주어진 외국인 등록번호와 함께 성명, 국가/지역, 체류 자격이 함께 표시됩니다.", "Foreigner registration is conducted to monitor the status of foreigners residing long-term in the country and to provide foreign residents with various conveniences. The residence card can be used as identification for various situations, such as opening a bank account, applying for a mobile phone plan, or signing a housing contract. The card includes the foreign registration number assigned to the individual, as well as their name, country/region of origin, and residency status.", learnerTamil="வெளிநாட்டினர் பதிவு, நாட்டில் நீண்ட காலம் தங்கியிருக்கும் வெளிநாட்டினரின் நிலையைப் புரிந்துகொள்ளவும், பல வசதிகளை வழங்கவும் செய்யப்படுகிறது. வெளிநாட்டினர் பதிவு அட்டையை வங்கிக் கணக்கு திறத்தல், கைபேசி இணைப்பு விண்ணப்பம், வீட்டு ஒப்பந்தம் போன்ற பல சூழ்நிலைகளில் அடையாள அட்டையாகப் பயன்படுத்தலாம். அட்டையில் தனிநபருக்கு வழங்கப்பட்ட பதிவு எண்ணுடன் பெயர், நாடு/பிராந்தியம், தங்குதல் தகுதி ஆகியவை காட்டப்படும்."),
                text("외국인 등록증을 신청할 때에는 통합신청서, 여권, 사진과 ‘체류지 입증 서류’가 필요합니다. 기숙사에서 사는 경우에는 회사로부터 받은 숙소 제공 확인서를 제출하고, 따로 집을 얻어 사는 경우에는 임대차 계약서를 제출하면 됩니다. 그리고 회사에서 받은 ‘사업자 등록증 사본’을 제출해야 하며, 경우에 따라서는 법무부가 지정한 의료기관에서 발행한 ‘마약 검사 확인서’를 제출해야 할 수 있습니다.", "When applying for a residence card, an application form, passport, photo, and proof of residence document are required. If you are living in a dormitory, a confirmation of accommodation from the company must be submitted, and if renting your own place, a lease agreement must be provided. Additionally, a copy of the company's business registration certificate and a drug test confirmation form issued by a medical institution designated by the Ministry of Justice must also be submitted.", learnerTamil="வெளிநாட்டினர் பதிவு அட்டைக்கு விண்ணப்பிக்கும்போது ஒருங்கிணைந்த விண்ணப்பப் படிவம், கடவுச்சீட்டு, புகைப்படம் மற்றும் ‘வசிப்பிட நிரூபண ஆவணம்’ தேவை. விடுதியில் வசித்தால் நிறுவனத்திடம் இருந்து பெற்ற தங்குமிட வழங்கல் உறுதிப்படுத்தலைச் சமர்ப்பிக்கவும்; தனியாக வீடு பெற்று வசித்தால் வாடகை ஒப்பந்தத்தைச் சமர்ப்பித்தால் போதும். மேலும் நிறுவனத்திடம் இருந்து பெற்ற ‘வணிகப் பதிவுச் சான்று நகலை’ச் சமர்ப்பிக்க வேண்டும்; சில சமயங்களில் நீதி அமைச்சகம் நியமித்த மருத்துவ நிறுவனம் வழங்கிய ‘போதைப்பொருள் பரிசோதனை உறுதிப்படுத்தலை’யும் சமர்ப்பிக்க வேண்டியிருக்கும்."),
                text("모든 서류가 준비되면 하이코리아 홈페이지(http://www.hikorea.go.kr)에서 방문 예약 신청하고, 관할 지방출입국·외국인 관서(사무소 등)를 방문하여 외국인 등록증을 신청하면 됩니다. 정해진 기간 내에 외국인 등록을 하지 않으면 불법 체류로 간주되어 처벌을 받을 수 있습니다. 또한 국적이나 여권이 변경된 경우에는 사유가 발생한 날로부터 15일 이내에 외국인 등록사항 변경 신고를 해야 합니다.", "Once all the documents are prepared, you can make an appointment on the HiKorea website (http://www.hikorea.go.kr) and visit the local immigration office (or related office) to apply for the residence card. Failure to complete foreigner registration within the designated period may result in being considered as an illegal resident, which can lead to penalties. Additionally, if there are changes to your nationality or passport, you must report the changes to your foreign registration details within 15 days of the occurrence.", learnerTamil="எல்லா ஆவணங்களும் தயாரானால் ஹைகொரியா இணையதளத்தில்(http://www.hikorea.go.kr) வருகை முன்பதிவை விண்ணப்பித்து, அதிகார வரம்புள்ள உள்ளூர் குடிவரவு·வெளிநாட்டினர் அலுவலகத்திற்குச் சென்று விண்ணப்பித்தால் போதும். நிர்ணயிக்கப்பட்ட காலத்திற்குள் பதிவு செய்யாவிட்டால் சட்டவிரோதமாகத் தங்கியவராகக் கருதப்பட்டுத் தண்டனை பெறலாம். குடியுரிமை அல்லது கடவுச்சீட்டு மாறினால், காரணம் ஏற்பட்ட நாளிலிருந்து 15 நாட்களுக்குள் பதிவு விவர மாற்றத்தை அறிவிக்க வேண்டும்."),
            ]),
        block("registration-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 303,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 303 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["foreigner-registration-procedure-questions", "extension-of-stay-method", "speculate-reason"],
            paragraphs=[
                text("외국인 등록 절차에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the foreigner registration procedure.", learnerTamil="வெளிநாட்டினர் பதிவு நடைமுறை பற்றிக் கேட்டுப் பதிலளிக்க என்னால் முடியும்."),
                text("체류 기간 연장 방법에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about how to extend the stay of one's residence.", learnerTamil="தங்கியிருக்கும் காலத்தை நீட்டும் முறை பற்றிக் கேட்டுப் பதிலளிக்க என்னால் முடியும்."),
                text("어떤 상황이나 상태의 이유를 추측하여 말할 수 있다.", "I can speculate about the reason for a certain situation or condition.", learnerTamil="ஒரு சூழ்நிலை அல்லது நிலையின் காரணத்தை ஊகித்துச் சொல்ல என்னால் முடியும்."),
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
            option("reading-question-1-option-1", "① 오늘은 작업이 빨리 끝났는 편이에요.", "① Today the work ended quickly, it seems.", "① இன்று வேலை சீக்கிரம் முடிந்துவிட்டதுபோலத் தெரிகிறது."),
            option("reading-question-1-option-2", "② 타설했다가 갑자기 비가 와서 작업을 중단했어요.", "② I was pouring concrete when rain suddenly came and stopped the work.", "② கான்கிரீட் ஊற்றிக்கொண்டிருந்தபோது திடீரென மழை வந்து வேலையை நிறுத்தினேன்."),
            option("reading-question-1-option-3", "③ 제가 재고를 파악하면서 아궁 씨가 물건을 옮겨요.", "③ While I check the inventory, Agung moves the goods.", "③ நான் இருப்பைப் பார்க்கும்போது அகுங் அவர்கள் பொருட்களை நகர்த்துகிறார்."),
            option("reading-question-1-option-4", "④ 외국인 등록증을 잃어버리더라도 다시 발급받을 수 있어요.", "④ Even if you lose your residence card, you can be issued another one.", "④ வெளிநாட்டினர் பதிவு அட்டையை இழந்தாலும் மீண்டும் பெறலாம்."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        stimulus=[text(f"외국인 등록증을 발급받기 위해 필요한 서류를 작성했습니다. 그리고 출입국·외국인 사무소에 방문해서 작성한 서류를 {BLANK}.", learnerEnglish=f"I filled out the documents needed to be issued a residence card. Then I visited the immigration office and {BLANK} the documents I filled out.", learnerTamil=f"வெளிநாட்டினர் பதிவு அட்டையைப் பெறத் தேவையான ஆவணங்களை எழுதினேன். பின்னர் குடிவரவு·வெளிநாட்டினர் அலுவலகத்திற்குச் சென்று எழுதிய ஆவணங்களை {BLANK}.")],
        options=[
            option("reading-question-2-option-1", "① 제출했습니다", "① submitted", "① சமர்ப்பித்தேன்"),
            option("reading-question-2-option-2", "② 혼합했습니다", "② mixed", "② கலந்தேன்"),
            option("reading-question-2-option-3", "③ 절단했습니다", "③ cut", "③ வெட்டினேன்"),
            option("reading-question-2-option-4", "④ 조절했습니다", "④ adjusted", "④ சரிசெய்தேன்"),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text("유수프: 5개월 후에 체류 기간이 만료돼요. 지금 체류 기간 연장을 신청해야겠지요?\n디안: 지금은 신청 못 해요. 체류 기간 만료일 4개월 전부터 신청할 수 있어요.", learnerEnglish="Yusuf: My period of stay expires in 5 months. I should apply to extend it now, right?\nDian: You can't apply now. You can apply from 4 months before the expiration date of your period of stay.", learnerTamil="யூசுப்: 5 மாதங்களில் எனது தங்கியிருக்கும் காலம் முடியும். இப்போது நீட்டிப்பை விண்ணப்பிக்க வேண்டுமல்லவா?\nதியான்: இப்போது விண்ணப்பிக்க முடியாது. காலம் முடியும் நாளுக்கு 4 மாதங்களுக்கு முன்பிருந்து விண்ணப்பிக்கலாம்.")],
        options=[
            option("reading-question-3-option-1", "① 유수프 씨는 체류 기간이 만료됐어요.", "① Yusuf's period of stay has expired.", "① யூசுப் அவர்களின் தங்கியிருக்கும் காலம் முடிந்துவிட்டது."),
            option("reading-question-3-option-2", "② 유수프 씨는 체류 기간 만료일을 몰라요.", "② Yusuf doesn't know the expiration date of his period of stay.", "② யூசுப் அவர்களுக்குத் தங்கியிருக்கும் காலம் முடியும் நாள் தெரியாது."),
            option("reading-question-3-option-3", "③ 유수프 씨는 체류 기간 연장을 신청하려고 해요.", "③ Yusuf is trying to apply for an extension of his period of stay.", "③ யூசுப் அவர்கள் தங்கியிருக்கும் கால நீட்டிப்பை விண்ணப்பிக்க முயல்கிறார்."),
            option("reading-question-3-option-4", "④ 유수프 씨는 지금 체류 기간 연장을 신청할 수 있어요.", "④ Yusuf can apply for an extension of his period of stay now.", "④ யூசுப் அவர்கள் இப்போது தங்கியிருக்கும் கால நீட்டிப்பை விண்ணப்பிக்கலாம்."),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("E-9 비자 근로자가 3년의 체류 기간을 초과하여 체류하고자 하는 경우 이것을 받아야 합니다.", learnerEnglish="An E-9 visa worker who wants to stay beyond a 3-year period of stay must receive this.", learnerTamil="E-9 விசா தொழிலாளி 3 ஆண்டு தங்கியிருக்கும் காலத்தைத் தாண்டித் தங்க விரும்பினால் இதைப் பெற வேண்டும்.")],
        options=[
            option("reading-question-4-option-1", "① 체류 가능 기간", "① permitted length of stay", "① தங்க அனுமதிக்கப்பட்ட காலம்"),
            option("reading-question-4-option-2", "② 구직 신청 방법", "② how to apply for a job", "② வேலை விண்ணப்ப முறை"),
            option("reading-question-4-option-3", "③ 외국인 등록 절차", "③ foreigner registration procedure", "③ வெளிநாட்டினர் பதிவு நடைமுறை"),
            option("reading-question-4-option-4", "④ 체류 기간 연장 허가", "④ permission to extend the period of stay", "④ தங்கியிருக்கும் கால நீட்டிப்பு அனுமதி"),
        ]),
    question("reading-question-5", READING_HEADINGS[2],
        stimulus=[text("대한민국에서 90일을 초과하여 체류하려고 하는 외국인은 외국인 등록을 해야 합니다. 외국인 등록을 하려면 먼저 필요한 서류를 준비해서 인터넷으로 출입국·외국인 사무소 방문 예약을 신청합니다. 그리고 예약일에 출입국·외국인 사무소에 방문해서 준비한 서류를 내면 외국인 등록증을 발급받을 수 있습니다.", learnerEnglish="A foreigner who wants to stay in the Republic of Korea for more than 90 days must register as a foreigner. To register, first prepare the necessary documents and apply online for a visit appointment at the immigration office. Then, on the appointment date, visit the immigration office and submit the prepared documents to be issued a residence card.", learnerTamil="கொரியாவில் 90 நாட்களுக்கு மேல் தங்க விரும்பும் வெளிநாட்டினர் பதிவு செய்ய வேண்டும். பதிவு செய்ய, முதலில் தேவையான ஆவணங்களைத் தயார் செய்து இணையத்தில் குடிவரவு அலுவலக வருகை முன்பதிவை விண்ணப்பிக்கவும். பின்னர் முன்பதிவு நாளில் அலுவலகத்திற்குச் சென்று தயார் செய்த ஆவணங்களைச் சமர்ப்பித்தால் வெளிநாட்டினர் பதிவு அட்டையைப் பெறலாம்.")],
        options=[
            option("reading-question-5-option-1", "① 인터넷으로 외국인 등록증을 발급받을 수 있습니다.", "① You can be issued a residence card online.", "① இணையம் வழியாக வெளிநாட்டினர் பதிவு அட்டையைப் பெறலாம்."),
            option("reading-question-5-option-2", "② 외국인 등록에 필요한 서류는 인터넷으로 내면 됩니다.", "② Documents needed for foreigner registration can be submitted online.", "② வெளிநாட்டினர் பதிவுக்குத் தேவையான ஆவணங்களை இணையத்தில் சமர்ப்பிக்கலாம்."),
            option("reading-question-5-option-3", "③ 체류 기간이 90일이 넘지 않아도 외국인 등록을 해야 합니다.", "③ Even if your stay is not over 90 days, you must register as a foreigner.", "③ தங்கியிருக்கும் காலம் 90 நாட்களைத் தாண்டாவிட்டாலும் வெளிநாட்டினராகப் பதிவு செய்ய வேண்டும்."),
            option("reading-question-5-option-4", "④ 출입국·외국인 사무소에 방문하기 전에 미리 예약해야 됩니다.", "④ You must make a reservation in advance before visiting the immigration office.", "④ குடிவரவு அலுவலகத்திற்குச் செல்வதற்கு முன் முன்பதிவு செய்ய வேண்டும்."),
        ]),
]
pages.append(page(9, 304,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 304,
            illustration=illustration("reading/immigration-act-reading.webp", "Printed page 304 EPS-TOPIK reading section with five questions, including a chat conversation between Yusuf and Dian, and no marked answers."),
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
    heading("여자의 체류 기간 연장 신청이 늦어지는 이유는 무엇입니까?", "Why is the woman's application to extend her period of stay being delayed?", "பெண்ணின் தங்கியிருக்கும் கால நீட்டிப்பு விண்ணப்பம் தாமதமாவதற்குக் காரணம் என்ன?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 외국인 등록증을 신청했어요.", "① Yes, I applied for the residence card.", "① ஆம், வெளிநாட்டினர் பதிவு அட்டைக்கு விண்ணப்பித்தேன்."),
            option("listening-question-1-option-2", "② 네, 외국인 등록증을 수령했어요.", "② Yes, I received the residence card.", "② ஆம், வெளிநாட்டினர் பதிவு அட்டையைப் பெற்றேன்."),
            option("listening-question-1-option-3", "③ 아니요, 외국인 등록증을 제출했어요.", "③ No, I submitted the residence card.", "③ இல்லை, வெளிநாட்டினர் பதிவு அட்டையைச் சமர்ப்பித்தேன்."),
            option("listening-question-1-option-4", "④ 아니요, 외국인 등록증을 준비했어요.", "④ No, I prepared the residence card.", "④ இல்லை, வெளிநாட்டினர் பதிவு அட்டையைத் தயார் செய்தேன்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 내일 예약하면 돼요.", "① You can make the appointment tomorrow.", "① நாளை முன்பதிவு செய்தால் போதும்."),
            option("listening-question-2-option-2", "② 천천히 예약하면 돼요.", "② You can make the appointment slowly.", "② மெதுவாக முன்பதிவு செய்தால் போதும்."),
            option("listening-question-2-option-3", "③ 퇴근 후에 예약하면 돼요.", "③ You can make the appointment after work.", "③ வேலை முடித்த பிறகு முன்பதிவு செய்தால் போதும்."),
            option("listening-question-2-option-4", "④ 인터넷으로 예약하면 돼요.", "④ You can make the appointment online.", "④ இணையத்தில் முன்பதிவு செய்தால் போதும்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 체류 가능 기간", "① permitted length of stay", "① தங்க அனுமதிக்கப்பட்ட காலம்"),
            option("listening-question-3-option-2", "② 체류 기간 만료일", "② expiration date of period of stay", "② தங்கியிருக்கும் காலம் முடியும் நாள்"),
            option("listening-question-3-option-3", "③ 구직 신청 방법", "③ how to apply for a job", "③ வேலை விண்ணப்ப முறை"),
            option("listening-question-3-option-4", "④ 외국인 등록 절차", "④ foreigner registration procedure", "④ வெளிநாட்டினர் பதிவு நடைமுறை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 여자는 지금 예약을 취소할 겁니다.", "① The woman will cancel the appointment now.", "① பெண் இப்போது முன்பதிவை ரத்து செய்வார்."),
            option("listening-question-4-option-2", "② 여자는 피곤해서 예약을 취소하려고 합니다.", "② The woman is trying to cancel the appointment because she is tired.", "② பெண் சோர்வாக இருப்பதால் முன்பதிவை ரத்து செய்ய முயல்கிறார்."),
            option("listening-question-4-option-3", "③ 오늘은 출입국·외국인 사무소에 가는 날입니다.", "③ Today is the day to go to the immigration office.", "③ இன்று குடிவரவு அலுவலகத்திற்குச் செல்லும் நாள்."),
            option("listening-question-4-option-4", "④ 방문하기 한 시간 전까지 예약을 취소할 수 있습니다.", "④ You can cancel the appointment up to one hour before the visit.", "④ வருகைக்கு ஒரு மணி நேரம் முன் வரை முன்பதிவை ரத்து செய்யலாம்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 2주 전에 신청을 해서", "① because she applied two weeks ago", "① இரண்டு வாரங்களுக்கு முன் விண்ணப்பித்ததால்"),
            option("listening-question-5-option-2", "② 신청 기간이 아니어서", "② because it was not the application period", "② விண்ணப்பக் காலம் இல்லாததால்"),
            option("listening-question-5-option-3", "③ 필요한 서류를 몰라서", "③ because she didn't know the required documents", "③ தேவையான ஆவணங்கள் தெரியாததால்"),
            option("listening-question-5-option-4", "④ 필요한 서류를 빨리 받지 못해서", "④ because she couldn't receive the required documents quickly", "④ தேவையான ஆவணங்களைச் சீக்கிரம் பெற முடியாததால்"),
        ]),
]

listening_script = [
    text("1. 남: 외국인 등록증을 발급받았어요?", learnerEnglish="1. Man: Were you issued a residence card?", learnerTamil="1. ஆண்: வெளிநாட்டினர் பதிவு அட்டை கிடைத்ததா?"),
    text("2. 여: 출입국·외국인 사무소 방문 예약을 어떻게 해요?", learnerEnglish="2. Woman: How do I make a visit appointment at the immigration office?", learnerTamil="2. பெண்: குடிவரவு அலுவலக வருகை முன்பதிவை எப்படிச் செய்வது?"),
    text("3. 남: 한국에서 몇 년 동안 일할 수 있어요?\n여: 3년 일한 후에 1년 10개월 더 일할 수 있어요.", learnerEnglish="3. Man: How many years can you work in Korea?\nWoman: After working 3 years, I can work 1 year and 10 months more.", learnerTamil="3. ஆண்: கொரியாவில் எத்தனை ஆண்டுகள் வேலை செய்யலாம்?\nபெண்: 3 ஆண்டுகள் வேலை செய்த பிறகு, மேலும் 1 ஆண்டு 10 மாதங்கள் வேலை செய்யலாம்."),
    text("4. 여: 내일 출입국·외국인 사무소에 가는 날인데 감기가 너무 심해요. 예약을 취소할 수 있을까요?\n남: 네, 예약 취소는 방문 하루 전까지 할 수 있어요.\n여: 그래요? 지금 바로 취소해야겠어요.", learnerEnglish="4. Woman: Tomorrow is the day I go to the immigration office, but my cold is too severe. Can I cancel the appointment?\nMan: Yes, you can cancel the appointment up to the day before the visit.\nWoman: Really? I have to cancel right now.", learnerTamil="4. பெண்: நாளை குடிவரவு அலுவலகத்திற்குச் செல்லும் நாள், ஆனால் சளி மிகவும் கடுமையாக உள்ளது. முன்பதிவை ரத்து செய்யலாமா?\nஆண்: ஆம், வருகைக்கு ஒரு நாள் முன் வரை முன்பதிவை ரத்து செய்யலாம்.\nபெண்: அப்படியா? இப்போதே ரத்து செய்ய வேண்டும்."),
    text("5. 남: 체류 기간 연장은 신청했어요?\n여: 아니요, 아직 신청하지 못했어요.\n남: 2주 전에 체류 기간 연장을 신청한다고 했잖아요.\n여: 회사에서 서류를 늦게 받아서 이제 신청하려고 해요.", learnerEnglish="5. Man: Did you apply to extend your period of stay?\nWoman: No, I haven't applied yet.\nMan: You said two weeks ago that you would apply to extend your period of stay.\nWoman: I received the documents late from the company, so I'm going to apply now.", learnerTamil="5. ஆண்: தங்கியிருக்கும் கால நீட்டிப்பை விண்ணப்பித்தீர்களா?\nபெண்: இல்லை, இன்னும் விண்ணப்பிக்கவில்லை.\nஆண்: இரண்டு வாரங்களுக்கு முன் விண்ணப்பிப்பதாகச் சொன்னீர்கள் அல்லவா.\nபெண்: நிறுவனத்திடம் இருந்து ஆவணங்களைத் தாமதமாகப் பெற்றதால் இப்போது விண்ணப்பிக்கப் போகிறேன்."),
]
pages.append(page(10, 305,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 305,
            source_note="Printed audio track 322; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/immigration-act-listening.webp", "Printed page 305 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(322),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 305,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 305 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 59,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 296–305. The sidecar preserves the opener and objectives, the seven registration documents, six procedure steps, the six related words and four green note boxes on page 297 with their unanswered text completion, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the 사이시옷 pronunciation rule and examples, the ten extension-of-stay pictures and ten related words on page 300 with their unanswered conversation exercise, the useful expression, the foreigner registration culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 318–322 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-59.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-59-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-59.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-59-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
