"""Generate Chapter 55 learner data and its verified source-book sidecar.

Run generate-chapter-55-assets.py against the supplied 55.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-55/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-55"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-24"
SOURCE_FILE = "55.pdf (user-provided source)"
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
            "src": "/images/chapter-55/" + rel,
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
    image_path = f"/images/chapter-55/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 257 and 260.
# Tamil meanings, romanization, and the example sentences are supplementary learner support, except
# for the entries in PRINTED_EXAMPLES, whose example is the definition printed under the heading on p. 260.
# When the last argument of vocab() is given, it holds the printed English gloss.
GENERAL = "General Gear"
SPECIALIZED = "Special Gear"
INSULATING = "Insulating Gear"
HEAT = "Heat Gear"
HYGIENE = "Hygiene Gear"
WORK_RELATED = "Work Words"
PRINTED_EXAMPLES = {"절연용 보호구", "방열 보호구", "위생 보호구"}

vocabulary_source = [
    vocab("공통 안전 장비", "gongtong anjeon jangbi", "எல்லா வேலைகளுக்கும் பொதுவான பாதுகாப்பு உபகரணங்கள்.", "general safety equipment", GENERAL, 257,
          "공통 안전 장비를 먼저 착용하세요.", "Gongtong anjeon jangbireul meonjeo chagyonghaseyo.", "பொதுவான பாதுகாப்பு உபகரணங்களை முதலில் அணியுங்கள்.", "Put on the general safety equipment first.", "medium"),
    vocab("안전모", "anjeonmo", "பாதுகாப்புத் தலைக்கவசம்.", "safety helmet", GENERAL, 257,
          "작업장에서는 항상 안전모를 쓰세요.", "Jageopjangeseoneun hangsang anjeonmoreul sseuseyo.", "பணியிடத்தில் எப்போதும் பாதுகாப்புத் தலைக்கவசம் அணியுங்கள்.", "Always wear a safety helmet in the workplace."),
    vocab("안전장갑", "anjeonjanggap", "பாதுகாப்புக் கையுறை.", "safety gloves", GENERAL, 257,
          "안전장갑을 끼고 일해요.", "Anjeonjanggabeul kkigo ilhaeyo.", "பாதுகாப்புக் கையுறை அணிந்து வேலை செய்கிறேன்.", "I work with safety gloves on."),
    vocab("작업복", "jageopbok", "வேலை உடை.", "work clothes", GENERAL, 257,
          "작업복으로 갈아입고 나왔어요.", "Jageopbogeuro garaipgo nawasseoyo.", "வேலை உடைக்கு மாறிவிட்டு வந்தேன்.", "I changed into my work clothes and came out."),
    vocab("안전화", "anjeonhwa", "பாதுகாப்புக் காலணி.", "safety shoes", GENERAL, 257,
          "새 안전화가 좀 작아요.", "Sae anjeonhwaga jom jagayo.", "புதிய பாதுகாப்புக் காலணி கொஞ்சம் சிறியதாக இருக்கிறது.", "My new safety shoes are a bit small."),
    vocab("안전대", "anjeondae", "பாதுகாப்புப் பட்டை (உயரத்தில் வேலை செய்யும்போது உடலில் கட்டுவது).", "safety harness", GENERAL, 257,
          "안전대를 확인하고 올라가세요.", "Anjeondaereul hwaginhago ollagaseyo.", "பாதுகாப்புப் பட்டையைச் சரிபார்த்துவிட்டு மேலே ஏறுங்கள்.", "Check your safety harness and then go up.", "medium"),
    vocab("특화 안전 장비", "teukhwa anjeon jangbi", "குறிப்பிட்ட வேலைகளுக்கான சிறப்புப் பாதுகாப்பு உபகரணங்கள்.", "specialized safety equipment", SPECIALIZED, 257,
          "작업마다 필요한 특화 안전 장비가 달라요.", "Jageommada piryohan teukhwa anjeon jangbiga dallayo.", "ஒவ்வொரு வேலைக்கும் தேவையான சிறப்புப் பாதுகாப்பு உபகரணங்கள் வேறுபடும்.", "Each job needs different specialized safety equipment.", "hard"),
    vocab("농약 방제복", "nongyak bangjebok", "பூச்சிக்கொல்லி தெளிக்கும்போது அணியும் பாதுகாப்பு உடை.", "pesticide protection suit", SPECIALIZED, 257,
          "농약을 뿌릴 때 방제복을 입어요.", "Nongyageul ppuril ttae bangjebogeul ibeoyo.", "பூச்சிக்கொல்லி தெளிக்கும்போது பாதுகாப்பு உடை அணிகிறேன்.", "I wear a protective suit when I spray pesticide.", "hard"),
    vocab("축산 작업복", "chuksan jageopbok", "கால்நடை வளர்ப்பு வேலைக்கான உடை.", "livestock work clothes", SPECIALIZED, 257,
          "축산 작업복을 입고 축사를 청소했어요.", "Chuksan jageopbogeul ipgo chuksareul cheongsohaesseoyo.", "கால்நடை வேலைக்கான உடை அணிந்து கொட்டிலைச் சுத்தம் செய்தேன்.", "I put on livestock work clothes and cleaned the barn.", "hard"),
    vocab("안면 보호구", "anmyeon bohogu", "முகத்தைப் பாதுகாக்கும் கவசம்.", "face protection equipment", SPECIALIZED, 257,
          "안면 보호구로 얼굴을 보호해요.", "Anmyeon bohoguro eolgureul bohohaeyo.", "முகப் பாதுகாப்புக் கவசத்தால் முகத்தைப் பாதுகாக்கிறேன்.", "I protect my face with face protection equipment.", "medium"),
    vocab("용접면", "yongjeommyeon", "வெல்டிங் செய்யும்போது முகத்தைக் காக்கும் கவசம்.", "welding face shield", SPECIALIZED, 257,
          "용접할 때 꼭 용접면을 쓰세요.", "Yongjeophal ttae kkok yongjeommyeoneul sseuseyo.", "வெல்டிங் செய்யும்போது கண்டிப்பாக வெல்டிங் முகக் கவசம் அணியுங்கள்.", "Be sure to wear a welding face shield when you weld.", "medium"),
    vocab("보안경", "boangyeong", "பாதுகாப்புக் கண்ணாடி.", "safety goggles", SPECIALIZED, 257,
          "눈을 보호하려고 보안경을 써요.", "Nuneul bohoharyeogo boangyeongeul sseoyo.", "கண்களைப் பாதுகாக்கப் பாதுகாப்புக் கண்ணாடி அணிகிறேன்.", "I wear safety goggles to protect my eyes."),
    vocab("방진 마스크", "bangjin maseukeu", "தூசியைத் தடுக்கும் முகக்கவசம்.", "dust mask", SPECIALIZED, 257,
          "방진 마스크는 작은 먼지를 막아 줘요.", "Bangjin maseukeuneun jageun meonjireul maga jwoyo.", "தூசித் தடுப்பு முகக்கவசம் சிறிய தூசியைத் தடுக்கிறது.", "A dust mask blocks fine dust.", "medium"),
    vocab("방독 마스크", "bangdok maseukeu", "நச்சு வாயுவிலிருந்து காக்கும் முகக்கவசம்.", "gas mask", SPECIALIZED, 257,
          "유해 가스가 있으면 방독 마스크가 필요해요.", "Yuhae gaseuga isseumyeon bangdok maseukeuga piryohaeyo.", "தீங்கான வாயு இருந்தால் நச்சு வாயுத் தடுப்பு முகக்கவசம் தேவை.", "If there is harmful gas, you need a gas mask.", "medium"),
    vocab("송기 마스크", "songgi maseukeu", "சுத்தமான காற்றைக் குழாய் வழியாக வழங்கும் முகக்கவசம்.", "air supply mask", SPECIALIZED, 257,
          "산소가 부족한 곳에서는 송기 마스크를 쓰세요.", "Sansoga bujokhan goseseoneun songgi maseukeureul sseuseyo.", "ஆக்ஸிஜன் குறைவாக உள்ள இடத்தில் காற்று வழங்கும் முகக்கவசம் அணியுங்கள்.", "Wear an air supply mask where there is not enough oxygen.", "hard"),
    vocab("귀마개", "gwimagae", "காதடைப்பான்.", "earplugs", SPECIALIZED, 257,
          "귀마개는 작아서 잃어버리기 쉬워요.", "Gwimagaeneun jagaseo ireobeorigi swiwoyo.", "காதடைப்பான் சிறியதாக இருப்பதால் எளிதில் தொலைந்துவிடும்.", "Earplugs are small, so they are easy to lose."),
    vocab("귀덮개", "gwideopgae", "காது மூடி (இரு காதுகளையும் முழுவதும் மூடுவது).", "earmuffs", SPECIALIZED, 257,
          "귀덮개를 쓰면 기계 소리가 작게 들려요.", "Gwideopgaereul sseumyeon gigye soriga jakge deullyeoyo.", "காது மூடி அணிந்தால் இயந்திரச் சத்தம் குறைவாகக் கேட்கும்.", "With earmuffs on, the machine sounds quieter.", "medium"),
    vocab("진행하다", "jinhaenghada", "வேலையை நடத்துதல்; தொடர்ந்து செய்தல்.", "to proceed", WORK_RELATED, 257,
          "작업을 계획대로 진행하고 있어요.", "Jageobeul gyehoekdaero jinhaenghago isseoyo.", "வேலையைத் திட்டத்தின்படி நடத்திக்கொண்டிருக்கிறோம்.", "We are carrying out the work as planned.", "medium"),
    vocab("무릎보호대", "mureupbohodae", "முழங்கால் பாதுகாப்புப் பட்டை.", "knee pad", SPECIALIZED, 260,
          "바닥에서 일할 때 무릎보호대를 해요.", "Badageseo ilhal ttae mureupbohodaereul haeyo.", "தரையில் வேலை செய்யும்போது முழங்கால் பாதுகாப்புப் பட்டை அணிகிறேன்.", "I wear knee pads when I work on the floor.", "medium"),
    vocab("구명조끼", "gumyeongjokki", "உயிர்காப்பு அங்கி (லைஃப் ஜாக்கெட்).", "life jacket", SPECIALIZED, 260,
          "배에서는 구명조끼를 꼭 입으세요.", "Baeeseoneun gumyeongjokkireul kkok ibeuseyo.", "படகில் கண்டிப்பாக உயிர்காப்பு அங்கி அணியுங்கள்.", "Be sure to wear a life jacket on the boat."),
    vocab("오븐 장갑", "obeun janggap", "சூடான பாத்திரங்களைப் பிடிக்கும் கையுறை.", "oven mitts", SPECIALIZED, 260,
          "뜨거운 냄비는 오븐 장갑을 끼고 잡아요.", "Tteugeoun naembineun obeun janggabeul kkigo jabayo.", "சூடான பாத்திரத்தை அதற்கான கையுறை அணிந்து பிடிக்கிறேன்.", "I hold hot pots with oven mitts on."),
    vocab("절단방지 장갑", "jeoldanbangji janggap", "கை வெட்டுப்படாமல் தடுக்கும் கையுறை.", "cut-resistant gloves", SPECIALIZED, 260,
          "칼을 쓸 때 절단방지 장갑을 껴요.", "Kareul sseul ttae jeoldanbangji janggabeul kkyeoyo.", "கத்தியைப் பயன்படுத்தும்போது வெட்டுத் தடுப்புக் கையுறை அணிகிறேன்.", "I wear cut-resistant gloves when I use a knife.", "hard"),
    vocab("방수 앞치마", "bangsu apchima", "நீர் புகாத ஏப்ரன்.", "waterproof apron", SPECIALIZED, 260,
          "설거지할 때 방수 앞치마를 입어요.", "Seolgeojihal ttae bangsu apchimareul ibeoyo.", "பாத்திரம் கழுவும்போது நீர் புகாத ஏப்ரன் அணிகிறேன்.", "I wear a waterproof apron when I wash dishes.", "medium"),
    vocab("LED 램프", "elidi raempeu", "LED விளக்கு (படத்தில் தலையில் அணியும் வகை).", "LED lamp", SPECIALIZED, 260,
          "어두운 곳에서는 LED 램프를 켜요.", "Eoduun goseseoneun elidi raempeureul kyeoyo.", "இருட்டான இடத்தில் LED விளக்கைப் போடுகிறேன்.", "I turn on an LED lamp in dark places.", "easy", "led lamp"),
    vocab("절연용 보호구", "jeoryeonyong bohogu", "மின்சாரம் தாக்காமல் காக்கும் பாதுகாப்பு உபகரணங்கள்.", "insulating protective gear", INSULATING, 260,
          "전기가 몸으로 흐르는 것을 막아 주는 장비", "Jeongiga momeuro heureuneun geoseul maga juneun jangbi", "மின்சாரம் உடலில் பாய்வதைத் தடுக்கும் உபகரணங்கள்", "equipment that prevents electricity from flowing through the body", "hard"),
    vocab("절연 안전모", "jeoryeon anjeonmo", "மின்காப்புத் தலைக்கவசம்.", "insulating helmet", INSULATING, 260,
          "전기 공사를 할 때 절연 안전모를 써요.", "Jeongi gongsareul hal ttae jeoryeon anjeonmoreul sseoyo.", "மின் வேலை செய்யும்போது மின்காப்புத் தலைக்கவசம் அணிகிறேன்.", "I wear an insulating helmet when I do electrical work.", "medium"),
    vocab("절연 장화", "jeoryeon janghwa", "மின்காப்பு பூட்ஸ்.", "insulating boots", INSULATING, 260,
          "절연 장화가 젖지 않게 하세요.", "Jeoryeon janghwaga jeotji anke haseyo.", "மின்காப்பு பூட்ஸ் நனையாமல் பார்த்துக்கொள்ளுங்கள்.", "Keep the insulating boots from getting wet.", "medium"),
    vocab("절연 장갑", "jeoryeon janggap", "மின்காப்புக் கையுறை.", "insulating gloves", INSULATING, 260,
          "절연 장갑에 구멍이 있는지 확인하세요.", "Jeoryeon janggabe gumeongi inneunji hwaginhaseyo.", "மின்காப்புக் கையுறையில் ஓட்டை இருக்கிறதா என்று சரிபாருங்கள்.", "Check whether there are holes in the insulating gloves.", "medium"),
    vocab("방열 보호구", "bangyeol bohogu", "கடும் வெப்பத்திலிருந்து காக்கும் பாதுகாப்பு உபகரணங்கள்.", "heat-resistant protective equipment", HEAT, 260,
          "뜨거운 열로부터 몸을 보호하는 장비", "Tteugeoun yeollobuteo momeul bohohaneun jangbi", "கடும் வெப்பத்திலிருந்து உடலைப் பாதுகாக்கும் உபகரணங்கள்", "equipment that protects the body from extreme heat", "hard"),
    vocab("방열두건", "bangyeoldugeon", "வெப்பம் தாங்கும் தலையுறை.", "heat-resistant hood", HEAT, 260,
          "방열두건은 얼굴과 목을 보호해요.", "Bangyeoldugeoneun eolgulgwa mogeul bohohaeyo.", "வெப்பம் தாங்கும் தலையுறை முகத்தையும் கழுத்தையும் பாதுகாக்கிறது.", "A heat-resistant hood protects your face and neck.", "hard"),
    vocab("방열상의", "bangyeolsangui", "வெப்பம் தாங்கும் மேலாடை.", "heat-resistant jacket", HEAT, 260,
          "방열상의는 아주 두꺼워요.", "Bangyeolsanguineun aju dukkeowoyo.", "வெப்பம் தாங்கும் மேலாடை மிகவும் தடிமனாக இருக்கிறது.", "The heat-resistant jacket is very thick.", "medium"),
    vocab("방열장갑", "bangyeoljanggap", "வெப்பம் தாங்கும் கையுறை.", "heat-resistant gloves", HEAT, 260,
          "뜨거운 것을 만질 때 방열장갑을 껴요.", "Tteugeoun geoseul manjil ttae bangyeoljanggabeul kkyeoyo.", "சூடான பொருளைத் தொடும்போது வெப்பம் தாங்கும் கையுறை அணிகிறேன்.", "I wear heat-resistant gloves when I touch hot things.", "medium"),
    vocab("방열하의", "bangyeolhaui", "வெப்பம் தாங்கும் கால்சட்டை.", "heat-resistant pants", HEAT, 260,
          "방열하의를 먼저 입고 장화를 신으세요.", "Bangyeolhauireul meonjeo ipgo janghwareul sineuseyo.", "முதலில் வெப்பம் தாங்கும் கால்சட்டையை அணிந்துவிட்டு பூட்ஸ் அணியுங்கள்.", "Put on the heat-resistant pants first, and then the boots.", "medium"),
    vocab("방열장화", "bangyeoljanghwa", "வெப்பம் தாங்கும் பூட்ஸ்.", "heat-resistant boots", HEAT, 260,
          "방열장화는 뜨거운 바닥에서 발을 보호해요.", "Bangyeoljanghwaneun tteugeoun badageseo bareul bohohaeyo.", "வெப்பம் தாங்கும் பூட்ஸ் சூடான தரையில் கால்களைப் பாதுகாக்கிறது.", "Heat-resistant boots protect your feet on hot floors.", "medium"),
    vocab("위생 보호구", "wisaeng bohogu", "சுகாதாரப் பாதுகாப்பு உபகரணங்கள்.", "hygiene protective equipment", HYGIENE, 260,
          "나쁜 것이 작업자의 몸에 닿지 않고 작업물이 깨끗하게 유지되도록 착용하는 장비", "Nappeun geosi jageopjaui mome dachi anko jageommuri kkaekkeuthage yujidoedorok chagyonghaneun jangbi", "தீங்கானவை பணியாளரின் உடலில் படாமலும், செய்யும் பொருள் சுத்தமாக இருக்கும்படியும் அணியும் உபகரணங்கள்", "equipment that prevents contaminants from touching the worker's body and keeps the work materials clean", "hard"),
    vocab("위생복", "wisaengbok", "சுகாதார உடை.", "sanitary clothing", HYGIENE, 260,
          "위생복은 매일 깨끗이 빨아요.", "Wisaengbogeun maeil kkaekkeusi pparayo.", "சுகாதார உடையைத் தினமும் சுத்தமாகத் துவைக்கிறேன்.", "I wash my sanitary clothing clean every day."),
    vocab("위생장갑", "wisaengjanggap", "சுகாதாரக் கையுறை.", "sanitary gloves", HYGIENE, 260,
          "음식을 만질 때 위생장갑을 껴요.", "Eumsigeul manjil ttae wisaengjanggabeul kkyeoyo.", "உணவைத் தொடும்போது சுகாதாரக் கையுறை அணிகிறேன்.", "I wear sanitary gloves when I touch food."),
    vocab("위생장화", "wisaengjanghwa", "சுகாதார பூட்ஸ்.", "sanitary boots", HYGIENE, 260,
          "위생장화를 신고 식품 공장에 들어가요.", "Wisaengjanghwareul singo sikpum gongjange deureogayo.", "சுகாதார பூட்ஸ் அணிந்து உணவுத் தொழிற்சாலைக்குள் செல்கிறேன்.", "I go into the food factory wearing sanitary boots."),
    vocab("위생모", "wisaengmo", "சுகாதாரத் தொப்பி.", "sanitary hat", HYGIENE, 260,
          "머리카락이 떨어지지 않게 위생모를 써요.", "Meorikaragi tteoreojiji anke wisaengmoreul sseoyo.", "தலைமுடி விழாமல் இருக்கச் சுகாதாரத் தொப்பி அணிகிறேன்.", "I wear a sanitary hat so that my hair does not fall."),
    vocab("위생마스크", "wisaengmaseukeu", "சுகாதார முகக்கவசம்.", "sanitary mask", HYGIENE, 260,
          "포장 작업을 할 때 위생마스크를 써요.", "Pojang jageobeul hal ttae wisaengmaseukeureul sseoyo.", "பொதியிடும் வேலை செய்யும்போது சுகாதார முகக்கவசம் அணிகிறேன்.", "I wear a sanitary mask when I do packing work."),
    vocab("열처리 작업", "yeolcheori jageop", "வெப்பப் பதப்படுத்தும் வேலை (உலோகம் போன்றவற்றைச் சூடாக்கிப் பதப்படுத்துதல்).", "heat treatment", WORK_RELATED, 260,
          "내일 열처리 작업이 있어요.", "Naeil yeolcheori jageobi isseoyo.", "நாளை வெப்பப் பதப்படுத்தும் வேலை இருக்கிறது.", "There is heat treatment work tomorrow.", "hard"),
    vocab("화상을 입다", "hwasangeul ipda", "தீக்காயம் அடைதல்; சூடுபட்டுக் காயமடைதல்.", "to get burned", WORK_RELATED, 260,
          "뜨거운 물 때문에 화상을 입었어요.", "Tteugeoun mul ttaemune hwasangeul ibeosseoyo.", "வெந்நீரால் சூடுபட்டுக் காயமடைந்தேன்.", "I got burned by hot water.", "medium"),
    vocab("평소", "pyeongso", "வழக்கமான நேரம்; சாதாரண நாட்கள்.", "usual", WORK_RELATED, 260,
          "오늘은 평소보다 일찍 일어났어요.", "Oneureun pyeongsoboda iljjik ireonasseoyo.", "இன்று வழக்கத்தைவிடச் சீக்கிரமாக எழுந்தேன்.", "I got up earlier than usual today."),
]

category_descriptions = {
    GENERAL: "Six terms from page 257 for gear worn in most jobs.",
    SPECIALIZED: "Seventeen terms from pages 257 and 260 for particular jobs.",
    INSULATING: "Four terms from page 260 for electrical work.",
    HEAT: "Six terms from page 260 for very hot work.",
    HYGIENE: "Six terms from page 260 for clean work.",
    WORK_RELATED: "Four useful words from the strips on pages 257 and 260.",
}
categories = list(category_descriptions)
category_tags = {
    GENERAL: "general-safety-equipment",
    SPECIALIZED: "specialized-safety-equipment",
    INSULATING: "insulating-protective-gear",
    HEAT: "heat-resistant-protective-equipment",
    HYGIENE: "hygiene-protective-equipment",
    WORK_RELATED: "work-related-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch55-v{item_index:03d}",
        "chapter": 55,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-55/vocabulary/items/ch55-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "textbook" if korean in PRINTED_EXAMPLES else "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-55", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "same-way-daero",
        "koreanPattern": "-는/(으)ㄴ 대로",
        "tamilTitle": "அதேபோலச் செய்தல்: ‘…செய்வதுபோலவே; …செய்தபடியே’",
        "beginnerSummaryTamil": "ஒரு செயலை அல்லது நிலையை மாற்றாமல் அப்படியே பின்பற்றுவதைச் சொல்ல வினைச்சொல் அல்லது உரிச்சொல்லுடன் -는/(으)ㄴ 대로 சேர்க்கப்படுகிறது. பயிற்சியில் கற்றபடி, மேலாளர் சொன்னபடி வேலை செய்யச் சொல்லும்போது அடிக்கடி வரும்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல், 있다/없다: இப்போது நடப்பது",
                "formula": "-는 대로 · 말하다 → 말하는 대로, 나와 있다 → 나와 있는 대로",
                "explanationTamil": "இப்போது நடக்கும் செயலைப் பின்பற்றினால், வேர் எப்படி முடிந்தாலும் -는 대로 சேர்க்கவும்.",
            },
            {
                "titleTamil": "வினைச்சொல்: முடிந்த செயல்",
                "formula": "받침 ○ → -은 대로 · 읽다 → 읽은 대로 / 받침 ×, ㄹ → -ㄴ 대로 · 배우다 → 배운 대로",
                "explanationTamil": "ஏற்கெனவே கற்றது, கேட்டது போன்றவற்றைப் பின்பற்றினால் கடந்தகால வடிவம் வரும். 듣다 என்ற வினை 들은 대로 என்று மாறும்.",
            },
            {
                "titleTamil": "உரிச்சொல்லுடனும் பெயர்ச்சொல்லுடனும்",
                "formula": "좁다 → 좁은 대로, 비싸다 → 비싼 대로 · 명사 + 대로: 설명서대로",
                "explanationTamil": "உரிச்சொல்லுக்கு -(으)ㄴ 대로. பெயர்ச்சொல்லுக்கு இடைவெளி இல்லாமல் நேராக 대로 சேர்க்கவும்; ‘…இன்படி’ என்று பொருள்.",
            },
        ],
        "examples": [
            {
                "korean": "반장님이 하는 대로 따라 하세요.",
                "romanization": "Banjangnimi haneun daero ttara haseyo.",
                "tamilMeaning": "மேற்பார்வையாளர் செய்வதுபோலவே நீங்களும் செய்யுங்கள்.",
                "source": "textbook",
                "sourcePage": 258,
            },
            {
                "korean": "안전 교육 시간에 배운 대로 보호구를 착용하세요.",
                "romanization": "Anjeon gyoyuk sigane baeun daero bohogureul chagyonghaseyo.",
                "tamilMeaning": "பாதுகாப்புப் பயிற்சியில் கற்றபடியே பாதுகாப்பு உபகரணங்களை அணியுங்கள்.",
                "source": "textbook",
                "sourcePage": 258,
            },
            {
                "korean": "설명서대로 만들었어요.",
                "romanization": "Seolmyeongseodaero mandeureosseoyo.",
                "tamilMeaning": "வழிமுறைக் கையேட்டின்படியே செய்தேன்.",
                "source": "textbook",
                "sourcePage": 258,
            },
        ],
        "tipTamil": "காலத்தைக் கவனியுங்கள்: 하는 대로 என்றால் ‘இப்போது செய்வதுபோலவே’; 한 대로 என்றால் ‘ஏற்கெனவே செய்தபடியே’. பின்னால் 만 சேர்த்தால் (배운 대로만) ‘அப்படி மட்டும் செய்தால் போதும்’ என்ற பொருள் வரும்.",
        "sourcePages": [258],
    },
    {
        "id": "intention-and-request-tenikka",
        "koreanPattern": "-(으)ㄹ 테니까",
        "tamilTitle": "நான் செய்கிறேன், நீங்கள் இதைச் செய்யுங்கள்: ‘…செய்வேன்; ஆகவே…’",
        "beginnerSummaryTamil": "‘நான் இதைச் செய்கிறேன்’ என்று சொல்லி, அதனால் மற்றவர் என்ன செய்ய வேண்டும் என்று கேட்க வினைச்சொல்லுடன் -(으)ㄹ 테니까 சேர்க்கப்படுகிறது. முதல் பகுதியைச் செய்பவர் ‘நான்’ (내가, 제가); இரண்டாம் பகுதி மற்றவருக்கான வேண்டுகோள் அல்லது அறிவுறுத்தல்.",
        "rules": [
            {
                "titleTamil": "மெய்யெழுத்தில் முடியும் வேர்",
                "formula": "받침 ○ → -을 테니까 · 있다 → 있을 테니까",
                "explanationTamil": "வேர் மெய்யெழுத்தில் முடிந்தால் -을 테니까 சேர்க்கவும்.",
            },
            {
                "titleTamil": "உயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் வேர்",
                "formula": "받침 ×, 받침 ㄹ → -ㄹ 테니까 · 정리하다 → 정리할 테니까",
                "explanationTamil": "வேர் உயிரெழுத்தில் முடிந்தால் -ㄹ 테니까. ㄹ-இல் முடிந்தால் ㄹ இரண்டு முறை வராது: 만들다 → 만들 테니까.",
            },
            {
                "titleTamil": "ஊகமாகவும் சொல்லலாம்",
                "formula": "비가 오다 → 비가 올 테니까 + -(으)세요",
                "explanationTamil": "முதல் பகுதி ‘நான்’ அல்லாமல் வேறு ஒருவரை அல்லது ஒன்றைப் பற்றி இருந்தால், அது பேசுபவரின் ஊகம்: ‘மழை பெய்யும்; ஆகவே…’. இந்தப் பொருளில் உரிச்சொல்லுடனும் வரும்.",
            },
        ],
        "examples": [
            {
                "korean": "내가 작업 도구를 정리할 테니까 마두 씨는 작업장을 청소해 주세요.",
                "romanization": "Naega jageop dogureul jeongnihal tenikka Madu ssineun jageopjangeul cheongsohae juseyo.",
                "tamilMeaning": "நான் வேலைக் கருவிகளை ஒழுங்குபடுத்துகிறேன்; மாது, நீங்கள் பணியிடத்தைச் சுத்தம் செய்யுங்கள்.",
                "source": "textbook",
                "sourcePage": 261,
            },
            {
                "korean": "작업 준비를 하고 있을 테니까 도착하면 연락하세요.",
                "romanization": "Jageop junbireul hago isseul tenikka dochakhamyeon yeollakhaseyo.",
                "tamilMeaning": "நான் வேலைக்கான ஏற்பாடுகளைச் செய்துகொண்டிருப்பேன்; வந்து சேர்ந்ததும் தொடர்புகொள்ளுங்கள்.",
                "source": "textbook",
                "sourcePage": 261,
            },
            {
                "korean": "비가 올 테니까 우산을 가지고 가세요.",
                "romanization": "Biga ol tenikka usaneul gajigo gaseyo.",
                "tamilMeaning": "மழை பெய்யும்; ஆகவே குடையை எடுத்துச் செல்லுங்கள்.",
                "source": "textbook",
                "sourcePage": 261,
            },
        ],
        "tipTamil": "22-ஆம் பாடத்தின் -(으)니까 ஏற்கெனவே தெரிந்த காரணத்தைச் சொல்கிறது. -(으)ㄹ 테니까 ‘நான் செய்வேன்’ என்ற உறுதியை அல்லது ‘அப்படி இருக்கும்’ என்ற ஊகத்தைக் காரணமாகச் சொல்கிறது. பின்னால் பெரும்பாலும் -(으)세요 அல்லது -아/어 주세요 வரும்.",
        "sourcePages": [261],
    },
]

source_limitations = [
    "Tracks 298, 299, 300, 301, and 302 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Conversation-completion, sentence-completion, and matching exercises, the conversation questions, the speaking prompts, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The headings 공통 안전 장비, 특화 안전 장비, 절연용 보호구, 방열 보호구, and 위생 보호구 are printed with their own English, so each one has a flashcard that shows pictures from its group. The heading 특화 안전 장비 is printed on both page 257 and page 260 and is added once.",
    "Related words in the blue strips on pages 257 and 260 are printed without pictures, so their flashcards show the printed words instead of a photo.",
    "The book spaces some compound words in two ways, such as 안전장갑 and 안전 장갑, or 위생장갑 and 위생 장갑. Each line keeps the spacing printed on its own page. Item 3 of the listening script says 절연화, a shorter word for insulating footwear; the word list on page 260 has 절연 장화.",
    "The page 263 sign for 귀마개(청각 보호기) is printed in English as earplugs, but its picture shows earmuffs. 안전띠 on the same page is printed as safety harness, the English also used for 안전대 on page 257. The printed English is kept in both places.",
    "The name 반장님 is printed without an English form, so ‘Foreman’ is learner support.",
    "The twenty-four directive signs on page 263 belong to the Culture & Information page. They appear in the source book and are not added to the flashcards.",
    "Tamil translations, romanization, grammar explanations, and most flashcard example sentences are supplementary learner support, not printed textbook content. The Korean and English definitions on the 절연용 보호구, 방열 보호구, and 위생 보호구 cards are printed on page 260.",
]

chapter_content = {
    "chapter": 55,
    "slug": "chapter-55",
    "title": "산업 안전 및 위생 장비",
    "englishTitle": "Industrial Safety and Hygiene Equipment",
    "description": "Learn the names of safety and hygiene equipment, from helmets and masks to insulating, heat-resistant, and sanitary gear, how to say ‘just as you learned’ with -는/(으)ㄴ 대로, how to offer something and make a request with -(으)ㄹ 테니까, and what twenty-four directive signs mean.",
    "heroImage": "/images/chapter-55/hero-industrial-safety-and-hygiene-equipment.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "교육받은 대로 안전대를 착용하세요.",
        "romanization": "Gyoyukbadeun daero anjeondaereul chagyonghaseyo.",
        "tamilMeaning": "பயிற்சியில் கற்றபடியே பாதுகாப்புப் பட்டையை அணியுங்கள்.",
        "englishMeaning": "Wear the safety harness just as you were trained.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 256–265",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 256–265. The source-book sidecar preserves the opener and objectives, the page 257 safety equipment with its unanswered picture conversations, the page 260 safety and hygiene equipment with its three printed definitions and unanswered picture sentences, both related-word strips, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the twenty-four directive signs on the page 263 culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(256, 266)),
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
PICTURE_CONVERSATIONS = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
CHOOSE_AND_COMPLETE = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct option.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_EXAMPLE_SENTENCES = text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="படங்களைப் பார்த்து எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
PICTURE_SENTENCES = text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
CONNECT_AND_COMPLETE = text("알맞은 것을 연결하고 문장을 완성하세요.", "Connect the related items and complete the sentences.", learnerTamil="தொடர்புடையவற்றை இணைத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
CHOOSE_FOR_CONVERSATIONS = text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
STANDARD_NOTE = text("※ 산업표준심의회의 KS S ISO 7010:2019를 따라 제시하였습니다.", learnerEnglish="The signs are shown according to KS S ISO 7010:2019 of the Korean Industrial Standards Council.", learnerTamil="இந்த அடையாளங்கள் கொரியத் தொழில்துறைத் தர மன்றத்தின் KS S ISO 7010:2019 தரத்தின்படி காட்டப்பட்டுள்ளன.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch55-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 256,
    text("산업 안전 및 위생 장비", "Industrial Safety and Hygiene Equipment", learnerTamil="தொழில் பாதுகாப்பு மற்றும் சுகாதார உபகரணங்கள்"),
    [
        block("chapter-opening", "chapter-intro", text("산업 안전 및 위생 장비", "Industrial Safety and Hygiene Equipment", learnerTamil="தொழில் பாதுகாப்பு மற்றும் சுகாதார உபகரணங்கள்"), 1, 256,
            illustration=illustration("hero-industrial-safety-and-hygiene-equipment.webp", "Printed page 256 Chapter 55 opener showing two men in hard hats talking in front of tall buildings, a small photo of a hard hat with earmuffs, a respirator, and work gloves, plus two speech bubbles about wearing safety equipment."),
            paragraphs=[
                text("문법: -는/(으)ㄴ 대로 · -(으)ㄹ 테니까", learnerEnglish="Grammar: -는/(으)ㄴ 대로 · -(으)ㄹ 테니까", learnerTamil="இலக்கணம்: -는/(으)ㄴ 대로 · -(으)ㄹ 테니까"),
                text("안전 장비", "Safety Equipment", learnerTamil="பாதுகாப்பு உபகரணங்கள்"),
                text("안전 · 위생 장비", "Safety and Hygiene Equipment", learnerTamil="பாதுகாப்பு மற்றும் சுகாதார உபகரணங்கள்"),
                text("문화와 정보: 지시 표지(강제행동 표지)", "Culture & Information: Directive Signs (Mandatory Action Signs)", learnerTamil="கலாச்சாரமும் தகவலும்: அறிவுறுத்தல் அடையாளங்கள் (கட்டாயச் செயல் அடையாளங்கள்)"),
            ],
            examples=[
                text("교육받은 대로 안전대를 착용하세요.", learnerEnglish="Wear the safety harness just as you were trained.", learnerTamil="பயிற்சியில் கற்றபடியே பாதுகாப்புப் பட்டையை அணியுங்கள்."),
                text("네, 귀덮개도 착용할까요?", learnerEnglish="Yes. Shall I wear earmuffs too?", learnerTamil="சரி. காது மூடியும் அணியட்டுமா?"),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 256,
            paragraphs=[
                text("보호구의 종류와 기능을 말할 수 있다.", "Can explain the types and functions of protective gear.", learnerTamil="பாதுகாப்பு உபகரணங்களின் வகைகளையும் பயன்பாட்டையும் சொல்ல முடியும்."),
                text("작업에 필요한 보호 장비에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about protective equipment needed for work.", learnerTamil="வேலைக்குத் தேவையான பாதுகாப்பு உபகரணங்கள் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 257,
    text("어휘 1 · 안전 장비", "VOCABULARY 1 · Safety Equipment", learnerTamil="சொற்கள் 1 · பாதுகாப்பு உபகரணங்கள்"),
    [
        block("safety-equipment-vocabulary", "vocabulary", text("안전 장비", "Safety Equipment", learnerTamil="பாதுகாப்பு உபகரணங்கள்"), 2, 257,
            source_note="The heading 공통 안전 장비 and its five items come first, then the heading 특화 안전 장비 and its ten items.",
            illustration=illustration("vocabulary/safety-equipment.webp", "Printed page 257 worker in full gear with five labeled items of general safety equipment, and four boxes with ten items of specialized safety equipment, above a strip with one related word."),
            vocabularyIds=vocabulary_ids(1, 17)),
        block("safety-equipment-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 257,
            source_note="The blue strip below the pictures contains one related word.",
            vocabularyIds=vocabulary_ids(18, 18)),
        block("safety-equipment-conversation-practice", "activity", PICTURE_CONVERSATIONS, 2, 257,
            illustration=illustration("practice/safety-equipment-conversations.webp", "Printed page 257 four pictures of safety equipment, each beside a short conversation with one unanswered blank."),
            activities=[activity("safety-equipment-conversation-completion", "open-response", PICTURE_CONVERSATIONS,
                questions=[
                    question("safety-equipment-conversation-1", text(f"(1) 가: {BLANK}을/를 안 써요?\n나: 지금 쓸 거예요.", learnerEnglish=f"(1) A: Aren't you going to wear {BLANK}?\nB: I'm going to put it on now.", learnerTamil=f"(1) அ: {BLANK} அணியவில்லையா?\nஆ: இப்போது அணியப் போகிறேன்.")),
                    question("safety-equipment-conversation-2", text(f"(2) 가: 보호구 모두 착용했어요?\n나: {BLANK}만 신으면 돼요.", learnerEnglish=f"(2) A: Have you put on all your protective gear?\nB: I only need to put on {BLANK}.", learnerTamil=f"(2) அ: பாதுகாப்பு உபகரணங்கள் எல்லாவற்றையும் அணிந்துவிட்டீர்களா?\nஆ: {BLANK} மட்டும் அணிந்தால் போதும்.")),
                    question("safety-equipment-conversation-3", text(f"(3) 가: {BLANK}을/를 착용하세요.\n나: 네, 알겠습니다.", learnerEnglish=f"(3) A: Please wear {BLANK}.\nB: Yes, I understand.", learnerTamil=f"(3) அ: {BLANK} அணியுங்கள்.\nஆ: சரி, புரிந்தது.")),
                    question("safety-equipment-conversation-4", text(f"(4) 가: {BLANK}을/를 안 써요?\n나: 지금 쓸 거예요.", learnerEnglish=f"(4) A: Aren't you going to wear {BLANK}?\nB: I'm going to put it on now.", learnerTamil=f"(4) அ: {BLANK} அணியவில்லையா?\nஆ: இப்போது அணியப் போகிறேன்.")),
                ],
                note="All four printed blanks remain unanswered; the item in each picture is not named here.")]),
    ]))

pages.append(page(3, 258,
    text("문법 1 · -는/(으)ㄴ 대로", "GRAMMAR 1 · -는/(으)ㄴ 대로", learnerTamil="இலக்கணம் 1 · -는/(으)ㄴ 대로"),
    [
        block("daero-grammar", "grammar", text(korean="-는/(으)ㄴ 대로", learnerEnglish="Grammar: -는/(으)ㄴ 대로", learnerTamil="அதேபோலச் செய்வதைச் சொல்லும் -는/(으)ㄴ 대로"), 3, 258,
            illustration=illustration("grammar/daero-pattern.webp", "Printed page 258 explanation of -는/(으)ㄴ 대로 in Korean and English, with a five-row form table, three examples, and a note on using 대로 after nouns with one example."),
            paragraphs=[
                text("‘-는/(으)ㄴ 대로’는 동사, 형용사에 붙어 ‘어떤 행위나 상태와 동일하게’의 의미를 나타낸다.", "The expression ‘-는/(으)ㄴ 대로’ is attached to verbs and adjectives to convey the meaning of ‘in the same manner as’ or ‘just as it is’.", learnerTamil="‘-는/(으)ㄴ 대로’ வினைச்சொல் மற்றும் உரிச்சொல்லுடன் சேர்ந்து, ‘ஒரு செயல் அல்லது நிலையைப் போலவே’ என்ற பொருளைத் தருகிறது."),
                text("동사, 있다/없다\n현재: -는 대로 · 말하다 → 말하는 대로\n과거, 받침 ○: -은 대로 · 읽다 → 읽은 대로\n과거, 받침 ×, 받침 ‘ㄹ’: -ㄴ 대로 · 배우다 → 배운 대로", learnerEnglish="Verbs and 있다/없다\nPresent: -는 대로\nPast, stem ending in a consonant: -은 대로\nPast, stem ending in a vowel or ㄹ: -ㄴ 대로", learnerTamil="வினைச்சொல், 있다/없다\nநிகழ்காலம்: -는 대로\nகடந்தகாலம், மெய்யெழுத்தில் முடியும் வேர்: -은 대로\nகடந்தகாலம், உயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் வேர்: -ㄴ 대로"),
                text("형용사\n받침 ○: -은 대로 · 좁다 → 좁은 대로\n받침 ×, 받침 ‘ㄹ’: -ㄴ 대로 · 비싸다 → 비싼 대로", learnerEnglish="Adjectives\nStem ending in a consonant: -은 대로\nStem ending in a vowel or ㄹ: -ㄴ 대로", learnerTamil="உரிச்சொல்\nமெய்யெழுத்தில் முடியும் வேர்: -은 대로\nஉயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் வேர்: -ㄴ 대로"),
                text("※ 명사와 함께 사용할 때는 ‘명사+대로’로 사용한다.", "When used with nouns it takes the form ‘noun+대로’.", learnerTamil="※ பெயர்ச்சொல்லுடன் வரும்போது ‘பெயர்ச்சொல்+대로’ என்ற அமைப்பில் பயன்படுத்தப்படுகிறது."),
            ],
            examples=[
                text("반장님이 하는 대로 따라 하세요.", learnerEnglish="Do it just as the foreman does.", learnerTamil="மேற்பார்வையாளர் செய்வதுபோலவே நீங்களும் செய்யுங்கள்."),
                text("안전 교육 시간에 배운 대로 보호구를 착용하세요.", learnerEnglish="Wear the protective gear just as you learned in safety training.", learnerTamil="பாதுகாப்புப் பயிற்சியில் கற்றபடியே பாதுகாப்பு உபகரணங்களை அணியுங்கள்."),
                text("아침 회의 시간에 들은 대로 오늘은 작업할 게 많네요.", learnerEnglish="Just as we heard at the morning meeting, there is a lot of work to do today.", learnerTamil="காலைக் கூட்டத்தில் கேட்டபடியே இன்று செய்ய வேண்டிய வேலை நிறைய இருக்கிறது."),
                text("설명서대로 만들었어요.", learnerEnglish="Noun example: I made it according to the instructions.", learnerTamil="பெயர்ச்சொல் எடுத்துக்காட்டு: வழிமுறைக் கையேட்டின்படியே செய்தேன்."),
            ]),
        block("daero-sentence-practice", "activity", CHOOSE_AND_COMPLETE, 3, 258,
            illustration=illustration("practice/daero-sentences.webp", "Printed page 258 four-item word bank and four sentences, each with one unanswered blank."),
            paragraphs=[text("배우다 · 나와 있다 · 지시하다 · 요구하다", learnerEnglish="Word bank: learn · be written there · instruct · request", learnerTamil="சொற்கள்: கற்றல் · எழுதப்பட்டிருத்தல் · அறிவுறுத்துதல் · கோருதல்")],
            activities=[activity("daero-sentence-completion", "open-response", CHOOSE_AND_COMPLETE,
                questions=[
                    question("daero-sentence-1", text(f"(1) 팀장님이 {BLANK} 작업을 진행하세요.", learnerEnglish=f"(1) {BLANK} by the team leader, proceed with the work.", learnerTamil=f"(1) குழுத் தலைவர் {BLANK} வேலையை நடத்துங்கள்.")),
                    question("daero-sentence-2", text(f"(2) 고객이 {BLANK} 제품을 만드세요.", learnerEnglish=f"(2) Make the product {BLANK} by the customer.", learnerTamil=f"(2) வாடிக்கையாளர் {BLANK} தயாரிப்பைச் செய்யுங்கள்.")),
                    question("daero-sentence-3", text(f"(3) 작업 지시서에 {BLANK} 작업을 했습니다.", learnerEnglish=f"(3) I did the work {BLANK} in the work instructions.", learnerTamil=f"(3) வேலை வழிமுறைத் தாளில் {BLANK} வேலையைச் செய்தேன்.")),
                    question("daero-sentence-4", text(f"(4) 안전 교육에서 {BLANK} 보호구를 착용하세요.", learnerEnglish=f"(4) Wear protective gear {BLANK} in safety training.", learnerTamil=f"(4) பாதுகாப்புப் பயிற்சியில் {BLANK} பாதுகாப்பு உபகரணங்களை அணியுங்கள்.")),
                ],
                note="All four printed blanks remain unanswered.")]),
        block("daero-picture-practice", "activity", PICTURE_EXAMPLE_SENTENCES, 3, 258,
            source_note="The notebook in the example is labeled 안전 교육, the sign in picture (1) says 안전 교육, the clipboard in picture (2) is titled 작업 계획서, and one worker in picture (3) is labeled 반장님.",
            illustration=illustration("practice/daero-picture-sentences.webp", "Printed page 258 completed example with a green safety training notebook, and three pictures of a man giving a training class, a work plan on a clipboard, and two workers beside a cutting machine, each with one unanswered blank."),
            examples=[text("작업이 끝나면 안전 교육 자료에 나와 있는 대로 보호구를 정리하세요.", learnerEnglish="When the work is finished, put away the protective gear just as it is written in the safety training material.", learnerTamil="வேலை முடிந்ததும், பாதுகாப்புப் பயிற்சிக் குறிப்பில் எழுதப்பட்டுள்ளபடியே பாதுகாப்பு உபகரணங்களை ஒழுங்காக வையுங்கள்.")],
            activities=[activity("daero-picture-sentence-completion", "open-response", PICTURE_EXAMPLE_SENTENCES,
                questions=[
                    question("daero-picture-sentence-1", text(f"(1) 안전 교육 시간에 {BLANK} 안전 장비를 착용하세요.", learnerEnglish=f"(1) Wear the safety equipment {BLANK} in the safety training class.", learnerTamil=f"(1) பாதுகாப்புப் பயிற்சி நேரத்தில் {BLANK} பாதுகாப்பு உபகரணங்களை அணியுங்கள்.")),
                    question("daero-picture-sentence-2", text(f"(2) 작업 계획서에 {BLANK} 작업을 하고 있습니다.", learnerEnglish=f"(2) I am doing the work {BLANK} in the work plan.", learnerTamil=f"(2) வேலைத் திட்டத்தில் {BLANK} வேலை செய்துகொண்டிருக்கிறேன்.")),
                    question("daero-picture-sentence-3", text(f"(3) 반장님이 {BLANK} 기계를 작동시켰습니다.", learnerEnglish=f"(3) I started the machine {BLANK} by the foreman.", learnerTamil=f"(3) மேற்பார்வையாளர் {BLANK} இயந்திரத்தை இயக்கினேன்.")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
    ]))

pages.append(page(4, 259,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Protective gear for welding", learnerTamil="உரையாடல் 1 · வெல்டிங் வேலைக்கான பாதுகாப்பு உபகரணங்கள்"),
    [
        block("welding-protective-gear-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 259,
            source_note="Printed audio track 298; no playable recording was supplied or found.",
            illustration=illustration("conversation/welding-protective-gear-dialogue.webp", "Printed page 259 conversation between 반장님 and 칼로 about protective gear for welding, with a photo of a welder and flying sparks above a pair of work gloves and a welding face shield."),
            audio=unavailable_audio(298),
            dialogue=[
                turn("반장님", "Foreman", "어제 안전 교육 시간에 배운 대로 필요한 보호구를 정확히 착용해야 돼요. 오늘 용접 작업을 할 때 필요한 보호구가 뭐지요?", "You must wear the required protective gear exactly as you learned in the safety training yesterday. What protective gear is needed for welding work today?", "நேற்று பாதுகாப்புப் பயிற்சியில் கற்றபடியே, தேவையான பாதுகாப்பு உபகரணங்களைச் சரியாக அணிய வேண்டும். இன்று வெல்டிங் வேலை செய்யும்போது தேவையான பாதுகாப்பு உபகரணங்கள் என்ன?"),
                turn("칼로", "Carlo", "용접 작업을 할 때는 용접면과 안전장갑을 착용해야 돼요.", "For welding we need a welding face shield and safety gloves.", "வெல்டிங் வேலை செய்யும்போது வெல்டிங் முகக் கவசமும் பாதுகாப்புக் கையுறையும் அணிய வேண்டும்."),
                turn("반장님", "Foreman", "맞아요. 그리고 호흡용 보호구도 꼭 착용하세요.", "That’s right. And don’t forget to wear respiratory protection equipment as well.", "சரிதான். அதோடு, சுவாசப் பாதுகாப்பு உபகரணத்தையும் கண்டிப்பாக அணியுங்கள்."),
                turn("칼로", "Carlo", "네, 알겠습니다.", "Got it. I will.", "சரி, புரிந்தது."),
                turn("반장님", "Foreman", "작업 전에 항상 보호구를 확인하세요. 안전 교육을 받은 대로만 하면 사고를 예방할 수 있어요.", "Always check your protective gear before work. If you follow what you learned in the safety training, you can prevent accidents.", "வேலைக்கு முன் எப்போதும் பாதுகாப்பு உபகரணங்களைச் சரிபாருங்கள். பாதுகாப்புப் பயிற்சியில் கற்றபடி செய்தாலே விபத்துகளைத் தடுக்கலாம்."),
            ]),
        block("welding-protective-gear-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 259,
            illustration=illustration("practice/welding-protective-gear-answer-me.webp", "Printed page 259 two unanswered comprehension questions about Carlo's safety training and the protective gear he needs."),
            activities=[activity("welding-protective-gear-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("welding-protective-gear-question-1", text("칼로 씨는 안전 교육 때 무엇에 대해서 배웠어요?", "What did Carlo learn during safety training?", learnerTamil="கார்லோ பாதுகாப்புப் பயிற்சியில் எதைப் பற்றிக் கற்றார்?")),
                    question("welding-protective-gear-question-2", text("칼로 씨가 착용해야 하는 보호구는 뭐예요?", "What protective gear does Carlo need to wear?", learnerTamil="கார்லோ அணிய வேண்டிய பாதுகாப்பு உபகரணங்கள் என்ன?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("protective-gear-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 259,
            illustration=illustration("practice/protective-gear-speaking.webp", "Printed page 259 completed sample dialogue and two speaking cue sets, beside a photo of work gloves, a yellow hard hat, and corded earplugs."),
            examples=[text("가: 보호구 모두 착용했지요?\n나: 네, 반장님이 말씀하신 대로 착용했어요.\n가: 오늘 작업은 소음이 심할 거예요. 귀마개도 착용하세요.", learnerEnglish="A: You've put on all your protective gear, haven't you?\nB: Yes, I put it on just as the foreman said.\nA: Today's work will be very noisy. Wear earplugs too.", learnerTamil="அ: பாதுகாப்பு உபகரணங்கள் எல்லாவற்றையும் அணிந்துவிட்டீர்கள்தானே?\nஆ: ஆம், மேற்பார்வையாளர் சொன்னபடியே அணிந்துவிட்டேன்.\nஅ: இன்றைய வேலையில் இரைச்சல் அதிகமாக இருக்கும். காதடைப்பானும் அணியுங்கள்.")],
            activities=[activity("protective-gear-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("반장님이 말씀하시다, 소음이 심하다, 귀마개", learnerEnglish="the foreman says, the noise is severe, earplugs", learnerTamil="மேற்பார்வையாளர் சொல்லுதல், இரைச்சல் அதிகமாக இருத்தல், காதடைப்பான்"),
                    text("안전 교육 시간에 배우다, 먼지가 많다, 마스크", learnerEnglish="learn in safety training, there is a lot of dust, mask", learnerTamil="பாதுகாப்புப் பயிற்சியில் கற்றல், தூசி அதிகமாக இருத்தல், முகக்கவசம்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("n-insertion-after-obstruent-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 259,
            source_note="Printed audio track 299; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/n-insertion-after-obstruent.webp", "Printed page 259 pronunciation rule for adding ㄴ after an obstruent final consonant, which then becomes a nasal, with six example words and their pronunciation in brackets."),
            audio=unavailable_audio(299),
            paragraphs=[text("합성어 및 파생어에서, 앞 낱말이나 접두사의 끝이 장애음이고 뒤 낱말이나 접미사의 첫음절이 ‘이, 야, 여, 요, 유’인 경우에는, ‘ㄴ’ 소리를 첨가하여 [니, 냐, 녀, 뇨, 뉴]로 발음한다. 이때, 앞 음절의 끝 자음은 같은 위치에서 나는 비음으로 발음한다.", "In compound and derived words when the final consonant of the first word or prefix is an obstruent and the first syllable of the next word or suffix begins with ‘이, 야, 여, 요, 유’, ‘ㄴ’ is inserted and pronounced as [니, 냐, 녀, 뇨, 뉴]. Here, the final obstruent of the first syllable is pronounced as a nasal sound produced in the same place of articulation.", learnerTamil="கூட்டுச் சொற்களிலும் முன்னொட்டு அல்லது பின்னொட்டுச் சேர்ந்த சொற்களிலும், முதல் பகுதி ㄱ, ㄷ, ㅂ போன்ற தடையொலியில் முடிந்து அடுத்த பகுதி ‘이, 야, 여, 요, 유’ என்று தொடங்கினால், ‘ㄴ’ ஒலி சேர்ந்து [니, 냐, 녀, 뇨, 뉴] என்று உச்சரிக்கப்படுகிறது. அப்போது முதல் பகுதியின் கடைசி மெய், அதே இடத்தில் பிறக்கும் மூக்கொலியாக மாறும்.")],
            examples=[
                text("(1) 깻잎[깬닙], 막-일[망닐], 꽃-잎[꼰닙]", learnerEnglish="perilla leaf, manual labor, flower petal", learnerTamil="பெரில்லா இலை, உடலுழைப்பு வேலை, பூவிதழ்"),
                text("(2) 소독-약[소동냑], 색-연필[생년필], 내복-약[내ː봉냑]", learnerEnglish="disinfectant, colored pencil, medicine taken by mouth", learnerTamil="கிருமிநாசினி, வண்ணப் பென்சில், உட்கொள்ளும் மருந்து"),
            ]),
    ]))


pages.append(page(5, 260,
    text("어휘 2 · 안전 · 위생 장비", "VOCABULARY 2 · Safety and Hygiene Equipment", learnerTamil="சொற்கள் 2 · பாதுகாப்பு மற்றும் சுகாதார உபகரணங்கள்"),
    [
        block("safety-and-hygiene-equipment-vocabulary", "vocabulary", text("안전 · 위생 장비", "Safety and Hygiene Equipment", learnerTamil="பாதுகாப்பு மற்றும் சுகாதார உபகரணங்கள்"), 5, 260,
            source_note="The top row repeats the heading 특화 안전 장비 from page 257. Each of the other three groups has a heading with a printed definition, followed by its items.",
            illustration=illustration("vocabulary/safety-and-hygiene-equipment.webp", "Printed page 260 six pictures of specialized safety equipment, three of insulating gear, a silver heat-resistant suit with five labeled parts, and five drawings of hygiene gear, above a strip of three related words."),
            paragraphs=[
                text("절연용 보호구: 전기가 몸으로 흐르는 것을 막아 주는 장비", "insulating protective gear: equipment that prevents electricity from flowing through the body", learnerTamil="மின்சாரம் தாக்காமல் காக்கும் பாதுகாப்பு உபகரணங்கள்: மின்சாரம் உடலில் பாய்வதைத் தடுக்கும் உபகரணங்கள்"),
                text("방열 보호구: 뜨거운 열로부터 몸을 보호하는 장비", "heat-resistant protective equipment: equipment that protects the body from extreme heat", learnerTamil="வெப்பம் தாங்கும் பாதுகாப்பு உபகரணங்கள்: கடும் வெப்பத்திலிருந்து உடலைப் பாதுகாக்கும் உபகரணங்கள்"),
                text("위생 보호구: 나쁜 것이 작업자의 몸에 닿지 않고 작업물이 깨끗하게 유지되도록 착용하는 장비", "hygiene protective equipment: equipment that prevents contaminants from touching the worker's body and keeps the work materials clean", learnerTamil="சுகாதாரப் பாதுகாப்பு உபகரணங்கள்: தீங்கானவை பணியாளரின் உடலில் படாமலும், செய்யும் பொருள் சுத்தமாக இருக்கும்படியும் அணியும் உபகரணங்கள்"),
            ],
            vocabularyIds=vocabulary_ids(19, 40)),
        block("safety-and-hygiene-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 260,
            source_note="The blue strip below the pictures contains three related words.",
            vocabularyIds=vocabulary_ids(41, 43)),
        block("hygiene-equipment-sentence-practice", "activity", PICTURE_SENTENCES, 5, 260,
            illustration=illustration("practice/hygiene-equipment-sentences.webp", "Printed page 260 two pictures of protective gear, each beside a sentence with one unanswered blank."),
            activities=[activity("hygiene-equipment-sentence-completion", "open-response", PICTURE_SENTENCES,
                questions=[
                    question("hygiene-equipment-sentence-1", text(f"(1) 전기 작업 전에는 {BLANK}을/를 신어야 해요.", learnerEnglish=f"(1) Before electrical work, you have to put on {BLANK}.", learnerTamil=f"(1) மின் வேலைக்கு முன் {BLANK} அணிய வேண்டும்.")),
                    question("hygiene-equipment-sentence-2", text(f"(2) {BLANK}을/를 입고 작업장에 들어가세요.", learnerEnglish=f"(2) Put on {BLANK} and go into the workplace.", learnerTamil=f"(2) {BLANK} அணிந்துகொண்டு பணியிடத்திற்குள் செல்லுங்கள்.")),
                ],
                note="Both printed blanks remain unanswered; the item in each picture is not named here.")]),
    ]))

pages.append(page(6, 261,
    text("문법 2 · -(으)ㄹ 테니까", "GRAMMAR 2 · -(으)ㄹ 테니까", learnerTamil="இலக்கணம் 2 · -(으)ㄹ 테니까"),
    [
        block("tenikka-grammar", "grammar", text(korean="-(으)ㄹ 테니까", learnerEnglish="Grammar: -(으)ㄹ 테니까", learnerTamil="நான் செய்வதைச் சொல்லி மற்றவரிடம் கேட்கும் -(으)ㄹ 테니까"), 6, 261,
            illustration=illustration("grammar/tenikka-pattern.webp", "Printed page 261 explanation of -(으)ㄹ 테니까 in Korean and English, with a two-row form table, three examples, and a tip box about using it for a guess, with one example."),
            paragraphs=[
                text("‘-(으)ㄹ 테니까’는 동사에 붙어 말하는 사람의 의지를 나타내면서 듣는 사람에게 뒤의 내용을 요청할 때 사용한다. 주어는 1인칭이 된다.", "‘-(으)ㄹ 테니까’ is used to express the speaker’s intention while requesting or instructing the listener to do something in the following sentence. The subject must be in the first person.", learnerTamil="‘-(으)ㄹ 테니까’ வினைச்சொல்லுடன் சேர்ந்து, பேசுபவர் தன் நோக்கத்தைச் சொல்லியபடி, பின்னால் வருவதைச் செய்யுமாறு கேட்பவரிடம் கேட்கப் பயன்படுகிறது. எழுவாய் ‘நான்’ (தன்மை) ஆக இருக்கும்."),
                text("받침 ○: -을 테니까 · 있다 → 있을 테니까\n받침 ×, 받침 ‘ㄹ’: -ㄹ 테니까 · 정리하다 → 정리할 테니까", learnerEnglish="Stem ending in a consonant: -을 테니까\nStem ending in a vowel or ㄹ: -ㄹ 테니까", learnerTamil="மெய்யெழுத்தில் முடியும் வேர்: -을 테니까\nஉயிரெழுத்தில் அல்லது ㄹ-இல் முடியும் வேர்: -ㄹ 테니까"),
                text("Tip: ‘-(으)ㄹ 테니까’는 동사, 형용사에 붙어 말하는 사람의 추측을 나타내면서 듣는 사람에게 뒤의 내용을 요청할 때 사용한다. 주어는 3인칭이 된다.", "‘-(으)ㄹ 테니까’ is also used to express the speaker’s assumption while requesting or instructing the listener to do something in the following sentence. The subject must be in the 3rd person.", learnerTamil="குறிப்பு: ‘-(으)ㄹ 테니까’ வினைச்சொல் மற்றும் உரிச்சொல்லுடன் சேர்ந்து, பேசுபவரின் ஊகத்தைச் சொல்லியபடி, பின்னால் வருவதைச் செய்யுமாறு கேட்பவரிடம் கேட்கவும் பயன்படுகிறது. அப்போது எழுவாய் நானோ நீங்களோ அல்லாத வேறு ஒருவர் அல்லது ஒன்றாக (படர்க்கை) இருக்கும்."),
            ],
            examples=[
                text("작업 준비를 하고 있을 테니까 도착하면 연락하세요.", learnerEnglish="I'll be getting ready for the work, so contact me when you arrive.", learnerTamil="நான் வேலைக்கான ஏற்பாடுகளைச் செய்துகொண்டிருப்பேன்; வந்து சேர்ந்ததும் தொடர்புகொள்ளுங்கள்."),
                text("내가 작업 도구를 정리할 테니까 마두 씨는 작업장을 청소해 주세요.", learnerEnglish="I'll put away the work tools, so Madhu, please clean the workplace.", learnerTamil="நான் வேலைக் கருவிகளை ஒழுங்குபடுத்துகிறேன்; மாது, நீங்கள் பணியிடத்தைச் சுத்தம் செய்யுங்கள்."),
                text("제가 오후에 재고를 파악할 테니까 민민아웅 씨가 창고를 정리해 주세요.", learnerEnglish="I'll check the stock in the afternoon, so Min Min Aung, please organize the warehouse.", learnerTamil="நான் பிற்பகலில் சரக்கு இருப்பைச் சரிபார்க்கிறேன்; மின் மின் ஆங், நீங்கள் கிடங்கை ஒழுங்குபடுத்துங்கள்."),
                text("비가 올 테니까 우산을 가지고 가세요.", learnerEnglish="Tip example: It will rain, so take an umbrella with you.", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: மழை பெய்யும்; ஆகவே குடையை எடுத்துச் செல்லுங்கள்."),
            ]),
        block("tenikka-matching-practice", "activity", CONNECT_AND_COMPLETE, 6, 261,
            source_note="No example line is drawn between the two columns, and each answer line already ends in 하세요.",
            illustration=illustration("practice/tenikka-matching-sentences.webp", "Printed page 261 four phrases on the left and four on the right with no lines drawn between them, above four empty answer lines that end in 하세요."),
            activities=[
                activity("tenikka-matching", "matching", CONNECT_AND_COMPLETE,
                    prompt_items=[
                        text("(1) 주문한 물건이 곧 도착하다", learnerEnglish="(1) the ordered goods arrive soon", learnerTamil="(1) ஆர்டர் செய்த பொருட்கள் விரைவில் வந்து சேருதல்"),
                        text("(2) 작업 순서를 설명하다", learnerEnglish="(2) explain the order of the work", learnerTamil="(2) வேலை வரிசையை விளக்குதல்"),
                        text("(3) 남은 일은 내가 마무리하다", learnerEnglish="(3) I finish the remaining work", learnerTamil="(3) மீதி வேலையை நான் முடித்தல்"),
                        text("(4) 보호구를 가지고 오다", learnerEnglish="(4) bring the protective gear", learnerTamil="(4) பாதுகாப்பு உபகரணங்களைக் கொண்டு வருதல்"),
                        text("먼저 퇴근하다", learnerEnglish="leave work first", learnerTamil="முதலில் வேலை முடித்துச் செல்லுதல்"),
                        text("보호구 상태를 확인하다", learnerEnglish="check the condition of the protective gear", learnerTamil="பாதுகாப்பு உபகரணங்களின் நிலையைச் சரிபார்த்தல்"),
                        text("확인한 후에 창고에 정리하다", learnerEnglish="check it and then put it away in the warehouse", learnerTamil="சரிபார்த்த பிறகு கிடங்கில் ஒழுங்குபடுத்தி வைத்தல்"),
                        text("들은 대로 일을 진행하다", learnerEnglish="carry out the work just as you heard", learnerTamil="கேட்டபடியே வேலையை நடத்துதல்"),
                    ],
                    note="The four numbered phrases from the left column come first, then the four phrases from the right column in printed order. No matches are assigned."),
                activity("tenikka-matching-sentence-completion", "open-response", CONNECT_AND_COMPLETE,
                    questions=[
                        question("tenikka-matching-sentence-1", text(f"(1) {BLANK}하세요.", learnerEnglish=f"(1) {BLANK} (ending 하세요: please do)", learnerTamil=f"(1) {BLANK} (முடிவு 하세요: …செய்யுங்கள்)")),
                        question("tenikka-matching-sentence-2", text(f"(2) {BLANK}하세요.", learnerEnglish=f"(2) {BLANK} (ending 하세요: please do)", learnerTamil=f"(2) {BLANK} (முடிவு 하세요: …செய்யுங்கள்)")),
                        question("tenikka-matching-sentence-3", text(f"(3) {BLANK}하세요.", learnerEnglish=f"(3) {BLANK} (ending 하세요: please do)", learnerTamil=f"(3) {BLANK} (முடிவு 하세요: …செய்யுங்கள்)")),
                        question("tenikka-matching-sentence-4", text(f"(4) {BLANK}하세요.", learnerEnglish=f"(4) {BLANK} (ending 하세요: please do)", learnerTamil=f"(4) {BLANK} (முடிவு 하세요: …செய்யுங்கள்)")),
                    ],
                    note="All four printed answer lines remain empty."),
            ]),
        block("tenikka-conversation-practice", "activity", CHOOSE_FOR_CONVERSATIONS, 6, 261,
            illustration=illustration("practice/tenikka-conversations.webp", "Printed page 261 four-item word bank and four short conversations, each with one unanswered blank."),
            paragraphs=[text("점검하다 · 가져오다 · 도와주다 · 확인하다", learnerEnglish="Word bank: inspect · bring · help · check", learnerTamil="சொற்கள்: ஆய்வு செய்தல் · கொண்டு வருதல் · உதவி செய்தல் · சரிபார்த்தல்")],
            activities=[activity("tenikka-conversation-completion", "open-response", CHOOSE_FOR_CONVERSATIONS,
                questions=[
                    question("tenikka-conversation-1", text(f"(1) 가: 장비가 무거워서 어떻게 옮겨야 할지 모르겠어요.\n나: 내가 {BLANK} 걱정하지 마세요.", learnerEnglish=f"(1) A: The equipment is heavy, so I don't know how to move it.\nB: I {BLANK}, so don't worry.", learnerTamil=f"(1) அ: உபகரணம் கனமாக இருப்பதால் எப்படி நகர்த்துவது என்று தெரியவில்லை.\nஆ: நான் {BLANK} கவலைப்படாதீர்கள்.")),
                    question("tenikka-conversation-2", text(f"(2) 가: 포장할 자재가 얼마 안 남았네요.\n나: 내가 창고에서 {BLANK} 잠시만 기다리세요.", learnerEnglish=f"(2) A: There isn't much packing material left.\nB: From the warehouse, I {BLANK}, so wait a moment.", learnerTamil=f"(2) அ: பொதியிடும் பொருட்கள் கொஞ்சம்தான் மீதி இருக்கின்றன.\nஆ: நான் கிடங்கிலிருந்து {BLANK} சிறிது நேரம் காத்திருங்கள்.")),
                    question("tenikka-conversation-3", text(f"(3) 가: 내일 작업에 필요한 보호구는 다 준비되었지요?\n나: 내가 {BLANK} 걱정하지 말고 퇴근하세요.", learnerEnglish=f"(3) A: The protective gear for tomorrow's work is all ready, isn't it?\nB: I {BLANK}, so don't worry and go home.", learnerTamil=f"(3) அ: நாளைய வேலைக்குத் தேவையான பாதுகாப்பு உபகரணங்கள் எல்லாம் தயாராகிவிட்டன அல்லவா?\nஆ: நான் {BLANK} கவலைப்படாமல் வேலை முடித்துச் செல்லுங்கள்.")),
                    question("tenikka-conversation-4", text(f"(4) 가: 기계가 갑자기 멈췄어요.\n나: 내가 {BLANK} 아궁 씨는 다른 일부터 하세요.", learnerEnglish=f"(4) A: The machine suddenly stopped.\nB: I {BLANK}, so Agung, please do other work first.", learnerTamil=f"(4) அ: இயந்திரம் திடீரென்று நின்றுவிட்டது.\nஆ: நான் {BLANK} அகுங், நீங்கள் முதலில் வேறு வேலையைச் செய்யுங்கள்.")),
                ],
                note="All four printed blanks remain unanswered.")]),
    ]))

pages.append(page(7, 262,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Getting ready for heat treatment work", learnerTamil="உரையாடல் 2 · வெப்பப் பதப்படுத்தும் வேலைக்குத் தயாராகுதல்"),
    [
        block("heat-treatment-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 262,
            source_note="Printed audio track 300; no playable recording was supplied or found.",
            illustration=illustration("conversation/heat-treatment-dialogue.webp", "Printed page 262 conversation between 반장님 and 유수프 about heat-resistant gear, with a photo of two men in hard hats looking at a clipboard and a photo of two people in silver protective suits spraying foam."),
            audio=unavailable_audio(300),
            dialogue=[
                turn("반장님", "Foreman", "오늘은 열처리 작업이 있습니다. 모두 방열복을 착용하세요. 이번 작업은 온도가 평소보다 높으니까 더 조심해야 돼요.", "Today we are doing heat treatment work. Everyone, please wear heat-resistant protective gear. This time the temperature will be higher than usual, so be extra careful.", "இன்று வெப்பப் பதப்படுத்தும் வேலை இருக்கிறது. எல்லோரும் வெப்பம் தாங்கும் உடையை அணியுங்கள். இந்த வேலையில் வெப்பநிலை வழக்கத்தைவிட அதிகமாக இருப்பதால் இன்னும் கவனமாக இருக்க வேண்டும்."),
                turn("유수프", "Yusuf", "네, 알겠습니다. 방열장갑과 방열장화도 착용해야 되지요?", "Yes, understood. Should we also wear heat-resistant gloves and boots?", "சரி, புரிந்தது. வெப்பம் தாங்கும் கையுறையும் பூட்ஸும் அணிய வேண்டும் அல்லவா?"),
                turn("반장님", "Foreman", "물론이죠. 방열 보호구를 모두 착용하는 것이 아주 중요해요. 모두 착용하고 준비되면 알려 주세요.", "Of course. It’s very important to wear all heat-resistant protective gear. Let me know when you’re all ready after putting them on.", "நிச்சயமாக. வெப்பம் தாங்கும் பாதுகாப்பு உபகரணங்கள் எல்லாவற்றையும் அணிவது மிகவும் முக்கியம். எல்லாவற்றையும் அணிந்து தயாரானதும் சொல்லுங்கள்."),
                turn("유수프", "Yusuf", "네, 그런데 방열두건은 없는데 방열두건은 안 써도 돼요?", "Okay. But I don’t have a heat-resistant hood. Do I not need to wear one?", "சரி. ஆனால் வெப்பம் தாங்கும் தலையுறை என்னிடம் இல்லை. அதை அணியாவிட்டாலும் பரவாயில்லையா?"),
                turn("반장님", "Foreman", "얼굴이나 목 부분에 화상을 입을 수도 있으니까 써야 돼요. 방열두건을 가지고 올 테니까 잠시만 기다리세요.", "You must wear one since you could get burned on your face or neck. I’ll go get you a heat-resistant hood, so please wait a moment.", "முகத்திலோ கழுத்திலோ தீக்காயம் ஏற்படலாம் என்பதால் அணிய வேண்டும். நான் வெப்பம் தாங்கும் தலையுறையைக் கொண்டு வருகிறேன்; சிறிது நேரம் காத்திருங்கள்."),
            ]),
        block("heat-treatment-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 262,
            illustration=illustration("practice/heat-treatment-answer-me.webp", "Printed page 262 two unanswered comprehension questions about today's work and the heat-resistant gear Yusuf needs."),
            activities=[activity("heat-treatment-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("heat-treatment-question-1", text("오늘은 무슨 작업이 있어요?", "What work is being done today?", learnerTamil="இன்று என்ன வேலை இருக்கிறது?")),
                    question("heat-treatment-question-2", text("유수프 씨가 착용해야 하는 방열 보호구는 뭐예요?", "What heat-resistant protective gear does Yusuf need to wear?", learnerTamil="யூசுப் அணிய வேண்டிய வெப்பம் தாங்கும் பாதுகாப்பு உபகரணங்கள் என்ன?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("missing-gear-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 262,
            illustration=illustration("practice/missing-gear-speaking.webp", "Printed page 262 completed sample dialogue and two speaking cue sets, beside drawings of an insulating helmet, gloves, and boots."),
            examples=[text("가: 오늘은 전기 작업이 있으니까 보호구를 잘 착용하세요.\n나: 네, 반장님. 절연 장화와 절연 안전모는 있는데 절연 장갑이 안 보입니다.\n가: 내가 절연 장갑을 가지고 올 테니까 다른 보호구를 먼저 착용하세요.", learnerEnglish="A: There is electrical work today, so wear your protective gear properly.\nB: Yes, sir. I have the insulating boots and the insulating helmet, but I can't see the insulating gloves.\nA: I'll bring the insulating gloves, so put on the other protective gear first.", learnerTamil="அ: இன்று மின் வேலை இருப்பதால் பாதுகாப்பு உபகரணங்களைச் சரியாக அணியுங்கள்.\nஆ: சரி, மேற்பார்வையாளரே. மின்காப்பு பூட்ஸும் மின்காப்புத் தலைக்கவசமும் இருக்கின்றன; ஆனால் மின்காப்புக் கையுறையைக் காணவில்லை.\nஅ: நான் மின்காப்புக் கையுறையைக் கொண்டு வருகிறேன்; மற்ற பாதுகாப்பு உபகரணங்களை முதலில் அணியுங்கள்.")],
            activities=[activity("missing-gear-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("전기 작업, 절연 장화, 절연 안전모, 절연 장갑", learnerEnglish="electrical work, insulating boots, insulating helmet, insulating gloves", learnerTamil="மின் வேலை, மின்காப்பு பூட்ஸ், மின்காப்புத் தலைக்கவசம், மின்காப்புக் கையுறை"),
                    text("식품 포장 작업, 위생모, 위생 장갑, 위생 마스크", learnerEnglish="food packing work, sanitary hat, sanitary gloves, sanitary mask", learnerTamil="உணவுப் பொதியிடும் வேலை, சுகாதாரத் தொப்பி, சுகாதாரக் கையுறை, சுகாதார முகக்கவசம்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-fresh-air", "useful-expression", text("바람 좀 쐬고 올게요.", "I’m going to get some fresh air.", learnerTamil="கொஞ்சம் காற்று வாங்கிவிட்டு வருகிறேன்."), 7, 262,
            source_note="Printed audio track 301; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/get-some-fresh-air.webp", "Printed page 262 useful expression 바람 좀 쐬고 올게요., meaning ‘I'm going to get some fresh air.’, with a short exchange about having a headache."),
            audio=unavailable_audio(301),
            examples=[
                text("가: 어디 가요?", "Where are you going?", learnerTamil="அ: எங்கே போகிறீர்கள்?"),
                text("나: 바람 좀 쐬고 올게요. 머리가 아파서요.", "I’m going to get some fresh air because I have a headache.", learnerTamil="ஆ: கொஞ்சம் காற்று வாங்கிவிட்டு வருகிறேன். தலை வலிக்கிறது."),
            ]),
    ]))

pages.append(page(8, 263,
    text("문화와 정보 · 지시 표지(강제행동 표지)", "CULTURE & INFORMATION · Directive Signs (Mandatory Action Signs)", learnerTamil="கலாச்சாரமும் தகவலும் · அறிவுறுத்தல் அடையாளங்கள் (கட்டாயச் செயல் அடையாளங்கள்)"),
    [
        block("directive-signs-culture", "culture", text("지시 표지(강제행동 표지)", "Directive Signs (Mandatory Action Signs)", learnerTamil="அறிவுறுத்தல் அடையாளங்கள் (கட்டாயச் செயல் அடையாளங்கள்)"), 8, 263,
            source_note="Six of the twenty-four signs have a highlighted title and an explanation box. The box text is transcribed under the title of its sign. The sign titled 귀마개(청각 보호기) shows earmuffs.",
            illustration=illustration("culture/directive-signs.webp", "Printed page 263 twenty-four round blue directive signs in four rows, each with a Korean and English title, and six blue explanation boxes."),
            paragraphs=[STANDARD_NOTE],
            examples=[
                text("일반적인 강제 행동 표지\n특정 행동을 해야 한다는 것을 알리기 위해 사용하는 표지", "general mandatory action signs\nsigns used to indicate a required action", learnerTamil="பொதுவான கட்டாயச் செயல் அடையாளம்\nகுறிப்பிட்ட ஒரு செயலைச் செய்ய வேண்டும் என்று தெரிவிக்கப் பயன்படும் அடையாளம்"),
                text("사용설명서/책자를 참조하시오", "Refer to the user manual/booklet", learnerTamil="பயன்பாட்டுக் கையேட்டைப் பார்க்கவும்"),
                text("귀마개(청각 보호기)를 착용하시오", "Wear earplugs (hearing protection)", learnerTamil="காதடைப்பான் (செவிப் பாதுகாப்பு) அணியவும்"),
                text("보안경(눈 보호기)을 착용하시오", "Wear safety goggles (eye protection)", learnerTamil="பாதுகாப்புக் கண்ணாடி (கண் பாதுகாப்பு) அணியவும்"),
                text("전기 플러그를 콘센트에서 분리하시오\n전기플러그를 콘센트에서 빼십시오.", "Unplug the electrical plug from the outlet\nUnplug the electrical plug from the outlet.", learnerTamil="மின்செருகியைச் சாக்கெட்டிலிருந்து அகற்றவும்\nமின்செருகியைச் சாக்கெட்டிலிருந்து பிடுங்குங்கள்."),
                text("불투명 보안대를 반드시 착용하시오\n불투명한 고글이나 안경을 꼭 쓰십시오.", "Wear opaque protective goggles\nWear opaque goggles or glasses.", learnerTamil="ஒளி ஊடுருவாத பாதுகாப்புக் கண்ணாடியைக் கண்டிப்பாக அணியவும்\nஒளி ஊடுருவாத பாதுகாப்புக் கண்ணாடியையோ மூக்குக் கண்ணாடியையோ கண்டிப்பாக அணியுங்கள்."),
                text("안전화를 착용하시오", "Wear safety shoes", learnerTamil="பாதுகாப்புக் காலணி அணியவும்"),
                text("보호 장갑을 착용하시오", "Wear protective gloves", learnerTamil="பாதுகாப்புக் கையுறை அணியவும்"),
                text("방호복을 착용하시오", "Wear protective clothing", learnerTamil="பாதுகாப்பு உடை அணியவும்"),
                text("손을 씻으시오", "Wash hands", learnerTamil="கைகளைக் கழுவவும்"),
                text("손잡이를 사용하시오", "Use the handrail", learnerTamil="கைப்பிடியைப் பயன்படுத்தவும்"),
                text("얼굴 보호구를 착용하시오", "Wear face protection", learnerTamil="முகப் பாதுகாப்புக் கவசம் அணியவும்"),
                text("가시성이 높은 옷(반사 조끼)을 착용하시오\n멀리서도 잘 보이는 반사 조끼를 입으십시오.", "Wear high-visibility clothing (reflective vest)\nWear a reflective vest that can be seen from a distance.", learnerTamil="நன்றாகத் தெரியும் உடை (ஒளி பிரதிபலிக்கும் மேல்சட்டை) அணியவும்\nதூரத்திலிருந்தும் நன்றாகத் தெரியும் ஒளி பிரதிபலிக்கும் மேல்சட்டையை அணியுங்கள்."),
                text("머리 보호구를 착용하시오", "Wear head protection", learnerTamil="தலைப் பாதுகாப்புக் கவசம் அணியவும்"),
                text("마스크를 착용하시오", "Wear face mask", learnerTamil="முகக்கவசம் அணியவும்"),
                text("호흡기 보호 장치를 착용하시오", "Wear respiratory protection", learnerTamil="சுவாசப் பாதுகாப்புச் சாதனம் அணியவும்"),
                text("안전띠를 착용하시오", "Wear safety harness", learnerTamil="பாதுகாப்புப் பட்டை அணியவும்"),
                text("용접 마스크를 착용하시오", "Wear welding mask", learnerTamil="வெல்டிங் முகக் கவசம் அணியவும்"),
                text("안전벨트를 착용하시오", "Wear safety belt", learnerTamil="இருக்கைப் பட்டை (சீட் பெல்ட்) அணியவும்"),
                text("이 통로를 이용하시오\n이 길로 다니십시오.", "Use this passage\nTake this route.", learnerTamil="இந்த நடைவழியைப் பயன்படுத்தவும்\nஇந்த வழியாகச் செல்லுங்கள்."),
                text("보호용 앞치마를 착용하시오", "Wear protective apron", learnerTamil="பாதுகாப்பு ஏப்ரன் அணியவும்"),
                text("잠그시오", "Lock it", learnerTamil="பூட்டவும்"),
                text("경적을 울리시오\n주의나 신호를 주기 위해 경고음을 내십시오.", "Sound horn\nUse a warning sound to bring attention to or signal something.", learnerTamil="ஹார்ன் ஒலிக்கவும்\nஎச்சரிக்கவோ சைகை கொடுக்கவோ எச்சரிக்கை ஒலி எழுப்புங்கள்."),
                text("쓰레기통을 사용하시오", "Use trash can", learnerTamil="குப்பைத் தொட்டியைப் பயன்படுத்தவும்"),
            ]),
        block("safety-equipment-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 263,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 263 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["types-and-functions-of-protective-gear", "protective-equipment-vocabulary", "suggesting-while-stating-intention"],
            paragraphs=[
                text("보호구의 종류와 기능을 말할 수 있다.", "I can explain the types and functions of protective gear.", learnerTamil="பாதுகாப்பு உபகரணங்களின் வகைகளையும் பயன்பாட்டையும் என்னால் சொல்ல முடியும்."),
                text("작업에 필요한 보호 장비의 어휘를 익혀 활용할 수 있다.", "I can proficiently use the vocabulary for protective equipment needed for work.", learnerTamil="வேலைக்குத் தேவையான பாதுகாப்பு உபகரணங்களின் சொற்களைக் கற்று என்னால் பயன்படுத்த முடியும்."),
                text("의도나 계획을 표현하면서 상대방에게 어떤 행동을 제안하거나 요청할 수 있다.", "I can suggest or request actions to others while expressing intentions or plans.", learnerTamil="என் நோக்கத்தை அல்லது திட்டத்தைச் சொல்லியபடி, ஒரு செயலைச் செய்யுமாறு மற்றவருக்குப் பரிந்துரைக்கவோ அவரிடம் கேட்கவோ என்னால் முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following text.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 알맞은 표현을 골라 문장을 완성하십시오.", "Choose the right expression for the blank and complete the sentence.", "வெற்றிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுத்து வாக்கியத்தை நிறைவு செய்யவும்."),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the text and choose the statement that matches it.", "பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("마스크를 착용하시오.", learnerEnglish="Wear a mask.", learnerTamil="முகக்கவசம் அணியவும்.")],
        options=[
            option("reading-question-1-option-1", english="① Blue circle: a head seen from the front, with glasses.", tamil="① நீல வட்டம்: முன்பக்கமாகத் தெரியும் தலை, கண்ணாடியுடன்."),
            option("reading-question-1-option-2", english="② Blue circle: a head seen from the front, with both ears covered.", tamil="② நீல வட்டம்: முன்பக்கமாகத் தெரியும் தலை, இரு காதுகளும் மூடியபடி."),
            option("reading-question-1-option-3", english="③ Blue circle: a head seen from the side, with the nose and mouth covered.", tamil="③ நீல வட்டம்: பக்கவாட்டில் தெரியும் தலை, மூக்கும் வாயும் மூடியபடி."),
            option("reading-question-1-option-4", english="④ Blue circle: a head seen from the side, with a hard hat.", tamil="④ நீல வட்டம்: பக்கவாட்டில் தெரியும் தலை, தலைக்கவசத்துடன்."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        options=[
            option("reading-question-2-option-1", "① 높은 곳에서 작업할 때는 안전대를 착용하세요.", "① Something to do with a safety harness when you work in a high place.", "① உயரமான இடத்தில் வேலை செய்யும்போது பாதுகாப்புப் பட்டை தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
            option("reading-question-2-option-2", "② 오늘 작업은 소음이 심하니까 귀마개를 지키세요.", "② Something to do with earplugs, because today's work is noisy.", "② இன்றைய வேலையில் இரைச்சல் அதிகம் என்பதால் காதடைப்பான் தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
            option("reading-question-2-option-3", "③ 날카로운 물건을 만질 때는 안전 장갑을 끼우세요.", "③ Something to do with safety gloves when you touch sharp things.", "③ கூர்மையான பொருட்களைத் தொடும்போது பாதுகாப்புக் கையுறை தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
            option("reading-question-2-option-4", "④ 작업장 안에는 공기가 좋지 않으니까 마스크를 입으세요.", "④ Something to do with a mask, because the air in the workplace is not good.", "④ பணியிடத்திற்குள் காற்று நன்றாக இல்லாததால் முகக்கவசம் தொடர்பாகச் செய்ய வேண்டிய ஒன்று."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"무거운 물건을 옮길 때는 안전화를 {BLANK} 안전사고를 예방할 수 있습니다.", learnerEnglish=f"You can prevent accidents only if you {BLANK} safety shoes when you move heavy objects.", learnerTamil=f"கனமான பொருட்களை நகர்த்தும்போது பாதுகாப்புக் காலணியை {BLANK} விபத்தைத் தடுக்க முடியும்.")],
        options=[
            option("reading-question-3-option-1", "① 닦아야", "① polish", "① துடைத்தால்தான்"),
            option("reading-question-3-option-2", "② 받아야", "② receive", "② பெற்றால்தான்"),
            option("reading-question-3-option-3", "③ 잡아야", "③ hold", "③ பிடித்தால்தான்"),
            option("reading-question-3-option-4", "④ 신어야", "④ put on (footwear)", "④ (காலில்) அணிந்தால்தான்"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text(f"기계 작업을 할 때에는 안전 장갑과 보안경을 반드시 착용해야 합니다. 작업 전에는 기계를 점검하고, 기계가 작동 중일 때는 기계에 가까이 가지 않도록 주의해야 합니다. {BLANK} 기계의 전원을 반드시 꺼야 안전사고를 예방할 수 있습니다.", learnerEnglish=f"When you work with machines, you must wear safety gloves and safety goggles. Before work, inspect the machine, and while the machine is running, be careful not to go near it. {BLANK}, you must turn off the machine's power to prevent accidents.", learnerTamil=f"இயந்திர வேலை செய்யும்போது பாதுகாப்புக் கையுறையும் பாதுகாப்புக் கண்ணாடியும் கண்டிப்பாக அணிய வேண்டும். வேலைக்கு முன் இயந்திரத்தை ஆய்வு செய்ய வேண்டும்; இயந்திரம் இயங்கும்போது அதன் அருகே செல்லாமல் கவனமாக இருக்க வேண்டும். {BLANK} இயந்திரத்தின் மின்சாரத்தைக் கண்டிப்பாக அணைத்தால்தான் விபத்தைத் தடுக்க முடியும்.")],
        options=[
            option("reading-question-4-option-1", "① 작업이 끝나면", "① when the work is finished", "① வேலை முடிந்ததும்"),
            option("reading-question-4-option-2", "② 작업이 필요하면", "② if work is needed", "② வேலை தேவைப்பட்டால்"),
            option("reading-question-4-option-3", "③ 기계가 설치되면", "③ when the machine is installed", "③ இயந்திரம் பொருத்தப்பட்டால்"),
            option("reading-question-4-option-4", "④ 기계가 작동하면", "④ when the machine runs", "④ இயந்திரம் இயங்கினால்"),
        ]),
    question("reading-question-5", READING_HEADINGS[4],
        stimulus=[text("작업 현장에서 안전 장비를 착용하는 것은 작업자의 생명과 건강을 지키기 위해 반드시 필요합니다. 소음이 심한 환경에서는 귀마개나 귀덮개를 사용하여 청력을 보호해야 합니다. 또한 화학 물질이나 먼지가 많은 환경에서는 방독 마스크나 송기 마스크를 반드시 착용해야 하며, 고온에서 작업할 때는 방열 보호구를 착용해야 합니다.", learnerEnglish="Wearing safety equipment at the work site is absolutely necessary to protect workers' lives and health. In very noisy environments, you must protect your hearing with earplugs or earmuffs. In environments with a lot of chemicals or dust, you must wear a gas mask or an air supply mask, and when you work at high temperatures, you must wear heat-resistant protective equipment.", learnerTamil="வேலைத் தளத்தில் பாதுகாப்பு உபகரணங்களை அணிவது, பணியாளர்களின் உயிரையும் ஆரோக்கியத்தையும் காக்க மிகவும் அவசியம். இரைச்சல் அதிகமான சூழலில் காதடைப்பான் அல்லது காது மூடியைப் பயன்படுத்திச் செவித்திறனைப் பாதுகாக்க வேண்டும். மேலும், இரசாயனப் பொருட்கள் அல்லது தூசி அதிகமான சூழலில் நச்சு வாயுத் தடுப்பு முகக்கவசம் அல்லது காற்று வழங்கும் முகக்கவசத்தைக் கண்டிப்பாக அணிய வேண்டும்; அதிக வெப்பநிலையில் வேலை செய்யும்போது வெப்பம் தாங்கும் பாதுகாப்பு உபகரணங்களை அணிய வேண்டும்.")],
        options=[
            option("reading-question-5-option-1", "① 방열 보호구는 고온으로부터 작업자를 보호합니다.", "① Heat-resistant protective equipment protects workers from high temperatures.", "① வெப்பம் தாங்கும் பாதுகாப்பு உபகரணங்கள் அதிக வெப்பத்திலிருந்து பணியாளரைப் பாதுகாக்கின்றன."),
            option("reading-question-5-option-2", "② 소음이 심한 작업장에서는 방독 마스크를 써야 합니다.", "② In a very noisy workplace, you must wear a gas mask.", "② இரைச்சல் அதிகமான பணியிடத்தில் நச்சு வாயுத் தடுப்பு முகக்கவசம் அணிய வேண்டும்."),
            option("reading-question-5-option-3", "③ 작업장에 화학 물질이 있으면 귀덮개를 착용해야 합니다.", "③ If there are chemicals in the workplace, you must wear earmuffs.", "③ பணியிடத்தில் இரசாயனப் பொருட்கள் இருந்தால் காது மூடி அணிய வேண்டும்."),
            option("reading-question-5-option-4", "④ 작업 현장에서 안전 장비를 착용하는 것은 선택 사항입니다.", "④ Wearing safety equipment at the work site is optional.", "④ வேலைத் தளத்தில் பாதுகாப்பு உபகரணங்களை அணிவது அவரவர் விருப்பம்."),
        ]),
]
pages.append(page(9, 264,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 264,
            source_note="Question 2 underlines 착용하세요, 지키세요, 끼우세요, and 입으세요 in choices ① to ④; the choices are transcribed exactly as printed.",
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 264 EPS-TOPIK reading section with five questions, including four blue circle picture choices and two passages about machine work and safety equipment, and no marked answers."),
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
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றுள் நீங்கள் கேட்டதுடன் பொருந்துவது எது?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 안전 교육이 어려워요.", "① Yes, the safety training is difficult.", "① ஆம், பாதுகாப்புப் பயிற்சி கடினமாக இருக்கிறது."),
            option("listening-question-1-option-2", "② 네, 안전 교육을 들었어요.", "② Yes, I took the safety training.", "② ஆம், பாதுகாப்புப் பயிற்சியில் கலந்துகொண்டேன்."),
            option("listening-question-1-option-3", "③ 아니요, 안전 교육이 많아요.", "③ No, there is a lot of safety training.", "③ இல்லை, பாதுகாப்புப் பயிற்சி நிறைய இருக்கிறது."),
            option("listening-question-1-option-4", "④ 아니요, 안전 교육이 없어요.", "④ No, there is no safety training.", "④ இல்லை, பாதுகாப்புப் பயிற்சி இல்லை."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 다섯 번 해요.", "① We do it five times.", "① ஐந்து முறை செய்கிறோம்."),
            option("listening-question-2-option-2", "② 열 시에 해요.", "② We do it at ten o'clock.", "② பத்து மணிக்குச் செய்கிறோம்."),
            option("listening-question-2-option-3", "③ 실외에서 해요.", "③ We do it outdoors.", "③ வெளிப்புறத்தில் செய்கிறோம்."),
            option("listening-question-2-option-4", "④ 마두 씨가 해요.", "④ Madhu does it.", "④ மாது செய்கிறார்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 작업 수칙", "① work rules", "① வேலை விதிமுறைகள்"),
            option("listening-question-3-option-2", "② 작업 시간", "② working hours", "② வேலை நேரம்"),
            option("listening-question-3-option-3", "③ 작업 장소", "③ place of work", "③ வேலை செய்யும் இடம்"),
            option("listening-question-3-option-4", "④ 작업 도구", "④ work tools", "④ வேலைக் கருவிகள்"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 어제 안전 교육을 했어요.", "① We had safety training yesterday.", "① நேற்று பாதுகாப்புப் பயிற்சி நடந்தது."),
            option("listening-question-4-option-2", "② 안전 보호구 착용법을 배웠어요.", "② I learned how to wear safety protective gear.", "② பாதுகாப்பு உபகரணங்களை அணியும் முறையைக் கற்றேன்."),
            option("listening-question-4-option-3", "③ 안전 교육 시간은 2시부터 4시까지예요.", "③ The safety training is from 2 to 4 o'clock.", "③ பாதுகாப்புப் பயிற்சி 2 மணி முதல் 4 மணி வரை."),
            option("listening-question-4-option-4", "④ 여기에서 일하는 모든 사람이 배워야 돼요.", "④ Everyone who works here has to learn it.", "④ இங்கே வேலை செய்யும் எல்லோரும் கற்க வேண்டும்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 남자는 안전모를 준비하지 않았습니다.", "① The man did not prepare a safety helmet.", "① ஆண் பாதுகாப்புத் தலைக்கவசத்தைத் தயார் செய்யவில்லை."),
            option("listening-question-5-option-2", "② 방진 마스크는 착용하지 않아도 됩니다.", "② It is all right not to wear a dust mask.", "② தூசித் தடுப்பு முகக்கவசம் அணியாவிட்டாலும் பரவாயில்லை."),
            option("listening-question-5-option-3", "③ 남자는 보안경이 없어서 챙기지 못했습니다.", "③ The man had no safety goggles, so he could not pack them.", "③ ஆணிடம் பாதுகாப்புக் கண்ணாடி இல்லாததால் எடுத்துவைக்க முடியவில்லை."),
            option("listening-question-5-option-4", "④ 오늘은 먼지가 많이 발생하는 작업을 할 겁니다.", "④ Today they will do work that produces a lot of dust.", "④ இன்று அதிகத் தூசி உண்டாகும் வேலையைச் செய்யப் போகிறார்கள்."),
        ]),
]

listening_script = [
    text("1. 여: 오늘 안전 교육이 있어요?", learnerEnglish="1. Woman: Is there safety training today?", learnerTamil="1. பெண்: இன்று பாதுகாப்புப் பயிற்சி இருக்கிறதா?"),
    text("2. 남: 몇 시에 전기 작업을 해요?", learnerEnglish="2. Man: What time do you do the electrical work?", learnerTamil="2. ஆண்: மின் வேலையை எத்தனை மணிக்குச் செய்கிறீர்கள்?"),
    text("3. 남: 전원을 꼭 차단해야 돼요?\n여: 그럼요. 전기 작업을 할 때에는 전원을 차단해야 돼요. 그리고 절연 장갑과 절연화도 꼭 착용해야 돼요.", learnerEnglish="3. Man: Do we really have to cut off the power?\nWoman: Of course. When you do electrical work, you have to cut off the power. You also have to wear insulating gloves and insulating shoes.", learnerTamil="3. ஆண்: மின்சாரத்தைக் கண்டிப்பாகத் துண்டிக்க வேண்டுமா?\nபெண்: நிச்சயமாக. மின் வேலை செய்யும்போது மின்சாரத்தைத் துண்டிக்க வேண்டும். அதோடு, மின்காப்புக் கையுறையும் மின்காப்புக் காலணியும் கண்டிப்பாக அணிய வேண்டும்."),
    text("4. 여: 안전 교육 시간에 무엇에 대해 배웠어요?", learnerEnglish="4. Woman: What did you learn about in the safety training?", learnerTamil="4. பெண்: பாதுகாப்புப் பயிற்சியில் எதைப் பற்றிக் கற்றீர்கள்?"),
    text("5. 남: 반장님, 오늘 작업할 때 마스크도 써야 돼요?\n여: 네, 작업 중에 먼지가 많이 발생할 테니까 방진 마스크를 꼭 쓰세요. 다른 보호 장비는 다 챙겼어요?\n남: 네, 안전화는 신었고, 안전모하고 보안경은 챙겼습니다.\n여: 좋아요. 마스크도 잊지 말고 챙기세요.", learnerEnglish="5. Man: Foreman, do I have to wear a mask too when I work today?\nWoman: Yes, there will be a lot of dust during the work, so be sure to wear a dust mask. Have you got all your other protective equipment?\nMan: Yes, I have my safety shoes on, and I have packed my safety helmet and safety goggles.\nWoman: Good. Don't forget to take a mask too.", learnerTamil="5. ஆண்: மேற்பார்வையாளரே, இன்று வேலை செய்யும்போது முகக்கவசமும் அணிய வேண்டுமா?\nபெண்: ஆம், வேலையின்போது அதிகத் தூசி உண்டாகும்; ஆகவே தூசித் தடுப்பு முகக்கவசத்தைக் கண்டிப்பாக அணியுங்கள். மற்ற பாதுகாப்பு உபகரணங்கள் எல்லாவற்றையும் எடுத்துக்கொண்டீர்களா?\nஆண்: ஆம், பாதுகாப்புக் காலணி அணிந்துவிட்டேன்; பாதுகாப்புத் தலைக்கவசத்தையும் பாதுகாப்புக் கண்ணாடியையும் எடுத்துக்கொண்டேன்.\nபெண்: நல்லது. முகக்கவசத்தையும் மறக்காமல் எடுத்துக்கொள்ளுங்கள்."),
]
pages.append(page(10, 265,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 265,
            source_note="Printed audio track 302; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 265 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(302),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 265,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 265 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 55,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 256–265. The sidecar preserves the opener and objectives, all 43 vocabulary entries from pages 257 and 260, the unanswered picture conversations, sentence exercises, and matching exercise, both grammar explanations, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the twenty-four directive signs on the culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 298–302 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-55.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-55-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-55.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-55-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
