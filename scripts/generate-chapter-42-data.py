"""Generate Chapter 42 learner data and its verified source-book sidecar.

Run generate-chapter-42-assets.py against the supplied 42.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-42/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-42"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"
SOURCE_FILE = "42.pdf (user-provided source)"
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
            "src": "/images/chapter-42/" + rel,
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
    image_path = f"/images/chapter-42/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 127 and 130.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
vocabulary_source = [
    # Page 127: furniture-making preparation (wood, dimensions, units, and tools).
    vocab("원목/목재", "wonmok/mokjae", "மரக்கட்டை; மரப்பொருள்.", "hardwood", "Furniture Making Preparations", 127,
          "원목의 길이와 폭을 확인해요.", "Wonmok-ui giriwa pokeul hwaginhaeyo.", "கடின மரத்தின் நீளத்தையும் அகலத்தையும் சரிபார்க்கிறேன்.", "I check the length and width of the hardwood."),
    vocab("길이", "giri", "நீளம்.", "length", "Furniture Making Preparations", 127,
          "원목의 길이를 재요.", "Wonmok-ui gireul jaeyo.", "கடின மரத்தின் நீளத்தை அளக்கிறேன்.", "I measure the length of the hardwood."),
    vocab("폭", "pok", "அகலம்.", "width", "Furniture Making Preparations", 127,
          "목재의 폭을 확인해요.", "Mokjae-ui pokeul hwaginhaeyo.", "மரப்பொருளின் அகலத்தைச் சரிபார்க்கிறேன்.", "I check the width of the lumber."),
    vocab("두께", "dukke", "தடிமன்.", "thickness", "Furniture Making Preparations", 127,
          "이 목재의 두께는 25밀리미터예요.", "I mokjae-ui dukkaeneun isip-o millimiteoyeyo.", "இந்த மரப்பொருளின் தடிமன் 25 மில்லிமீட்டர்.", "This lumber is 25 millimeters thick."),
    vocab("센티미터", "sentimiteo", "சென்டிமீட்டர்.", "centimeter", "Furniture Making Preparations", 127,
          "이 자는 센티미터로 표시돼요.", "I janeun sentimiteoro pyosidwaeyo.", "இந்த அளவுகோல் சென்டிமீட்டரில் குறிக்கப்பட்டுள்ளது.", "This ruler is marked in centimeters.", source_english="centimeters"),
    vocab("밀리미터", "millimiteo", "மில்லிமீட்டர்.", "millimeter", "Furniture Making Preparations", 127,
          "목재의 두께를 밀리미터로 재요.", "Mokjae-ui dukkaereul millimiteoro jaeyo.", "மரப்பொருளின் தடிமனை மில்லிமீட்டரில் அளக்கிறேன்.", "I measure the lumber thickness in millimeters.", source_english="millimeters"),
    vocab("인치", "inchi", "அங்குலம்.", "inch", "Furniture Making Preparations", 127,
          "이 치수는 인치로도 표시돼요.", "I chisuneun inchirodo pyosidwaeyo.", "இந்த அளவும் அங்குலத்தில் குறிக்கப்பட்டுள்ளது.", "This measurement is also shown in inches."),
    vocab("테이블톱과 날물", "teibeultopgwa nalmul", "மேசை வட்டரம்பமும் அதன் வெட்டுக் கத்தியும்.", "table saw and saw blade", "Furniture Making Preparations", 127,
          "테이블톱과 날물로 목재를 자를 수 있어요.", "Teibeultopgwa nalmullo mokjaereul jareul su isseoyo.", "மேசை வட்டரம்பமும் அதன் கத்தியையும் கொண்டு மரத்தை வெட்டலாம்.", "You can cut lumber with a table saw and saw blade."),
    vocab("그라인더", "geuraindeo", "அரைக்கும் மின்கருவி.", "grinder", "Furniture Making Preparations", 127,
          "그라인더로 목재 표면을 다듬어요.", "Geuraindeoro mokjae pyomyeoneul dadeumeoyo.", "அரைக்கும் கருவியால் மரத்தின் மேற்பரப்பைச் செம்மைப்படுத்துகிறேன்.", "I smooth the lumber surface with a grinder."),
    vocab("대패", "daepae", "மரச்சீவுளி.", "plane", "Furniture Making Preparations", 127,
          "대패로 목재 표면을 매끄럽게 해요.", "Daepaero mokjae pyomyeoneul maekkeureopge haeyo.", "மரச்சீவுளியால் மரத்தின் மேற்பரப்பை மென்மையாக்குகிறேன்.", "I smooth the lumber surface with a plane."),
    vocab("끌", "kkeul", "உளி.", "chisel", "Furniture Making Preparations", 127,
          "끌로 목재에 홈을 파요.", "Kkeullo mokjae-e homeul payo.", "உளியால் மரத்தில் பள்ளம் வெட்டுகிறேன்.", "I carve a groove in the wood with a chisel."),
    vocab("클램프", "keullaempeu", "பிடிப்புக் கருவி; கிளாம்பு.", "clamp", "Furniture Making Preparations", 127,
          "클램프로 원목을 고정해요.", "Keullaempeuro wonmogeul gojeonghaeyo.", "கிளாம்பால் மரக்கட்டையை உறுதியாகப் பிடிக்கிறேன்.", "I secure the hardwood with a clamp."),
    # Page 127: related words in the blue strip.
    vocab("-짜리", "-jjari", "ஒரு குறிப்பிட்ட மதிப்பு, அளவு அல்லது தொகையைக் குறிக்கும் இணைப்பு.", "of a stated value or size", "Furniture Preparation Related Words", 127,
          "25밀리미터짜리 목재가 필요해요.", "Isip-o millimiteo-jjari mokjaega piryohaeyo.", "25 மில்லிமீட்டர் தடிமனுள்ள மரப்பொருள் தேவை.", "I need lumber that is 25 millimeters thick.", source_english="worth (money, time, etc)"),
    vocab("메모하다", "memohada", "குறிப்பெடுத்தல்.", "to take notes", "Furniture Preparation Related Words", 127,
          "작업 내용을 메모해요.", "Jageop naeyongeul memohaeyo.", "வேலை விவரங்களைக் குறிப்பெடுக்கிறேன்.", "I take notes on the work."),
    # Page 130: nine furniture-sanding and painting actions.
    vocab("물을 뿌리다", "mureul ppurida", "நீரைத் தெளித்தல்.", "to sprinkle water", "Furniture Sanding and Painting", 130,
          "작업하기 전에 목재에 물을 뿌려요.", "Jageophagi jeone mokjae-e mureul ppuryeoyo.", "வேலை செய்வதற்கு முன் மரத்தில் நீரைத் தெளிக்கிறேன்.", "I sprinkle water on the wood before working."),
    vocab("샌딩을 하다/사포질을 하다", "saendingeul hada/sapojireul hada", "மணல் காகிதத்தால் தேய்த்தல்.", "to sand", "Furniture Sanding and Painting", 130,
          "페인트를 칠하기 전에 목재를 사포질해요.", "Peinteureul chilhagi jeone mokjaereul sapojilhaeyo.", "பெயிண்ட் பூசுவதற்கு முன் மரத்தை மணல் காகிதத்தால் தேய்க்கிறேன்.", "I sand the wood before painting it."),
    vocab("홈을 메우다", "homeul meuda", "பள்ளங்களை நிரப்புதல்.", "to fill up grooves", "Furniture Sanding and Painting", 130,
          "퍼티로 목재의 홈을 메워요.", "Putiro mokjae-ui homeul mewoyo.", "புட்டியால் மரத்தின் பள்ளங்களை நிரப்புகிறேன்.", "I fill the grooves in the wood with putty."),
    vocab("초벌재를 칠하다/바르다", "chobeoljaereul chilhada/baruda", "முதற்கட்டப் பூச்சைப் பூசுதல்.", "to apply a base coat", "Furniture Sanding and Painting", 130,
          "가구에 초벌재를 발라요.", "Gagu-e chobeoljaereul ballayo.", "தளபாடத்தில் முதற்கட்டப் பூச்சைப் பூசுகிறேன்.", "I apply a base coat to the furniture."),
    vocab("페인트를 칠하다", "peinteureul chilhada", "பெயிண்ட் பூசுதல்.", "to paint", "Furniture Sanding and Painting", 130,
          "붓으로 가구에 페인트를 칠해요.", "Buseuro gagu-e peinteureul chilhaeyo.", "தூரிகையால் தளபாடத்தில் பெயிண்ட் பூசுகிறேன்.", "I paint the furniture with a brush."),
    vocab("마감재를 칠하다/바르다", "magamjaereul chilhada/baruda", "இறுதிப் பூச்சைப் பூசுதல்.", "to apply a finish (coating)", "Furniture Sanding and Painting", 130,
          "마지막으로 가구에 마감재를 발라요.", "Majimageuro gagu-e magamjaereul ballayo.", "இறுதியாகத் தளபாடத்தில் இறுதிப் பூச்சைப் பூசுகிறேன்.", "I apply a finish coat to the furniture."),
    vocab("페인트를 섞다/혼합하다", "peinteureul seokda/honhaphada", "பெயிண்டைக் கலத்தல்.", "to mix paint", "Furniture Sanding and Painting", 130,
          "원하는 색이 나오도록 페인트를 섞어요.", "Wonhaneun saegi naodorok peinteureul seogeoyo.", "விரும்பிய நிறம் கிடைக்கப் பெயிண்டைக் கலக்கிறேன்.", "I mix the paint to get the color I want."),
    vocab("스프레이를 뿌리다", "seupeureireul ppurida", "தெளிப்பானால் தெளித்தல்.", "to spray", "Furniture Sanding and Painting", 130,
          "스프레이 건으로 페인트를 뿌려요.", "Seupeurei geoneuro peinteureul ppuryeoyo.", "ஸ்ப்ரே துப்பாக்கியால் பெயிண்டைத் தெளிக்கிறேன்.", "I spray the paint with a spray gun."),
    vocab("말리다/건조시키다", "mallida/geonjoshikida", "உலர்த்துதல்.", "to dry", "Furniture Sanding and Painting", 130,
          "도장한 가구를 열풍기로 말려요.", "Dojanghan gagureul yeolpungiro mallyeoyo.", "பூச்சிடப்பட்ட தளபாடத்தை வெப்பக் காற்று விசிறியால் உலர்த்துகிறேன்.", "I dry the painted furniture with a hot air fan."),
    # Page 130: materials and tools labeled in the illustrations.
    vocab("분무기", "bunmugi", "நீர்த் தெளிப்பான்.", "sprayer", "Furniture Finishing Tools and Materials", 130,
          "분무기로 목재에 물을 뿌려요.", "Bunmugiro mokjae-e mureul ppuryeoyo.", "நீர்த் தெளிப்பானால் மரத்தில் நீரைத் தெளிக்கிறேன்.", "I spray water on the wood with a sprayer."),
    vocab("사포", "sapo", "மணல் காகிதம்.", "sandpaper", "Furniture Finishing Tools and Materials", 130,
          "사포로 목재 표면을 매끄럽게 해요.", "Sapo-ro mokjae pyomyeoneul maekkeureopge haeyo.", "மணல் காகிதத்தால் மரத்தின் மேற்பரப்பை மென்மையாக்குகிறேன்.", "I smooth the wood surface with sandpaper."),
    vocab("퍼티헤라", "peotihera", "புட்டி தடவும் கத்தி.", "putty knife", "Furniture Finishing Tools and Materials", 130,
          "퍼티헤라로 홈에 퍼티를 발라요.", "Peotiheraro home putireul ballayo.", "புட்டி கத்தியால் பள்ளத்தில் புட்டியைப் பூசுகிறேன்.", "I apply putty in the groove with a putty knife.", source_english="puttyhera"),
    vocab("홈", "hom", "பள்ளம்; நீளமான குழிவு.", "groove", "Furniture Finishing Tools and Materials", 130,
          "목재에 홈이 있어서 퍼티로 메워요.", "Mokjae-e homi isseoseo putiro mewoyo.", "மரத்தில் பள்ளம் இருப்பதால் புட்டியால் நிரப்புகிறேன்.", "There is a groove in the wood, so I fill it with putty."),
    vocab("퍼티", "peoti", "மரப்பரப்பில் உள்ள பள்ளங்களை நிரப்பும் புட்டி.", "putty", "Furniture Finishing Tools and Materials", 130,
          "퍼티로 목재의 홈을 메워요.", "Peotiro mokjae-ui homeul mewoyo.", "புட்டியால் மரத்தின் பள்ளங்களை நிரப்புகிறேன்.", "I fill the grooves in the wood with putty."),
    vocab("젯소", "jetso", "அடிப்பூச்சுக்குப் பயன்படும் ஜெஸ்ஸோ.", "gesso", "Furniture Finishing Tools and Materials", 130,
          "페인트를 칠하기 전에 젯소를 발라요.", "Peinteureul chilhagi jeone jetsoreul ballayo.", "பெயிண்ட் பூசுவதற்கு முன் ஜெஸ்ஸோவைப் பூசுகிறேன்.", "I apply gesso before painting."),
    vocab("롤러", "rolle", "உருளைத் தூரிகை.", "roller", "Furniture Finishing Tools and Materials", 130,
          "롤러로 넓은 면에 페인트를 칠해요.", "Rollero neolbeun myeone peinteureul chilhaeyo.", "உருளைத் தூரிகையால் அகலமான பரப்பில் பெயிண்ட் பூசுகிறேன்.", "I paint a wide surface with a roller."),
    vocab("페인트", "peinteu", "பெயிண்ட்; வண்ணப் பூச்சு.", "paint", "Furniture Finishing Tools and Materials", 130,
          "페인트를 잘 섞은 다음 가구에 칠해요.", "Peinteureul jal seogeun daeum gagu-e chilhaeyo.", "பெயிண்டை நன்றாகக் கலந்த பிறகு தளபாடத்தில் பூசுகிறேன்.", "I mix the paint well and then apply it to the furniture."),
    vocab("붓", "but", "தூரிகை.", "brush", "Furniture Finishing Tools and Materials", 130,
          "붓으로 모서리에 페인트를 칠해요.", "Buseuro moseorie peinteureul chilhaeyo.", "தூரிகையால் ஓரங்களில் பெயிண்ட் பூசுகிறேன்.", "I paint the edges with a brush."),
    vocab("바니시", "banisi", "மரத்துக்கு இறுதிப் பூச்சாகப் பயன்படும் வார்னிஷ்.", "varnish", "Furniture Finishing Tools and Materials", 130,
          "마지막으로 가구에 바니시를 발라요.", "Majimageuro gagu-e banisireul ballayo.", "இறுதியாகத் தளபாடத்தில் வார்னிஷ் பூசுகிறேன்.", "I apply varnish to the furniture as the final coat."),
    vocab("스프레이 건", "seupeurei geon", "வண்ணத் தெளிப்புத் துப்பாக்கி.", "spray gun", "Furniture Finishing Tools and Materials", 130,
          "스프레이 건으로 가구에 페인트를 뿌려요.", "Seupeurei geoneuro gagu-e peinteureul ppuryeoyo.", "ஸ்ப்ரே துப்பாக்கியால் தளபாடத்தில் பெயிண்டைத் தெளிக்கிறேன்.", "I spray paint onto the furniture with a spray gun."),
    vocab("열풍기", "yeolpunggi", "வெப்பக் காற்று விசிறி.", "hot air fan", "Furniture Finishing Tools and Materials", 130,
          "열풍기로 도장한 가구를 말려요.", "Yeolpungiro dojanghan gagureul mallyeoyo.", "வெப்பக் காற்று விசிறியால் பூச்சிடப்பட்ட தளபாடத்தை உலர்த்துகிறேன்.", "I dry the painted furniture with a hot air fan."),
    vocab("도색", "dosaek", "வண்ணம் பூசுதல்; பெயிண்டிங்.", "painting", "Furniture Sanding and Painting Related Words", 130,
          "오늘은 가구 도색 작업을 해요.", "Oneureun gagu dosaek jageobeul haeyo.", "இன்று தளபாடங்களுக்கு வண்ணம் பூசும் வேலையைச் செய்கிறேன்.", "Today I am painting furniture."),
]

category_descriptions = {
    "Furniture Making Preparations": "Wood, dimensions, measuring units, and five tools pictured on page 127.",
    "Furniture Preparation Related Words": "The suffix -짜리 and 메모하다, printed in the page 127 related-word strip.",
    "Furniture Sanding and Painting": "Nine pictured actions for sanding, priming, painting, finishing, spraying, and drying furniture on page 130.",
    "Furniture Finishing Tools and Materials": "Twelve tools and materials labeled in the page 130 furniture-finishing illustrations.",
    "Furniture Sanding and Painting Related Words": "The related word 도색, printed on page 130.",
}
categories = list(category_descriptions)
category_tags = {
    "Furniture Making Preparations": "furniture-making-preparations",
    "Furniture Preparation Related Words": "furniture-preparation-related-words",
    "Furniture Sanding and Painting": "furniture-sanding-painting",
    "Furniture Finishing Tools and Materials": "furniture-finishing-tools-materials",
    "Furniture Sanding and Painting Related Words": "furniture-sanding-painting-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch42-v{item_index:03d}",
        "chapter": 42,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-42/vocabulary/items/ch42-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-42", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "concern-and-preparation-eulkka-bwa",
        "koreanPattern": "-(으)ㄹ까 봐",
        "tamilTitle": "ஏதாவது நடந்துவிடுமோ என்ற கவலையைக் குறிக்கும் -(으)ㄹ까 봐",
        "beginnerSummaryTamil": "முன் கூறிய நிலை நடந்துவிடுமோ என்று கவலைப்படுவதையும், அதற்குத் தயாராக இருப்பதையும் அல்லது அது நடக்காமல் இருக்க வேண்டும் என்று விரும்புவதையும் -(으)ㄹ까 봐 காட்டுகிறது.",
        "rules": [
            {
                "titleTamil": "받침 உள்ள வினைச்சொற்கள்",
                "formula": "받침 O → -을까 봐 · 먹다 → 먹을까 봐",
                "explanationTamil": "வினைச்சொல் வேரில் இறுதி மெய் இருந்தால் -을까 봐 சேர்க்கவும்.",
            },
            {
                "titleTamil": "받침 இல்லாத அல்லது ㄹ-இல் முடியும் வேர்கள்",
                "formula": "받침 X, ㄹ → -ㄹ까 봐 · 가다 → 갈까 봐 · 돌다 → 돌까 봐",
                "explanationTamil": "வினைச்சொல் வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -ㄹ까 봐 சேர்க்கவும்.",
            },
        ],
        "examples": [
            {
                "korean": "손을 다칠까 봐 장갑을 끼고 사포질을 했어요.",
                "romanization": "Soneul dachilkka bwa janggabeul kkigo sapojireul haesseoyo.",
                "tamilMeaning": "கையில் காயம் ஏற்படுமோ என்று கவலைப்பட்டு கையுறைகளை அணிந்து மணல் காகிதத்தால் தேய்த்தேன்.",
                "source": "textbook",
                "sourcePage": 128,
            },
            {
                "korean": "원목이 비에 젖을까 봐 덮개를 덮었어요.",
                "romanization": "Wonmogi bie jeojeulkka bwa deopgaereul deopeosseoyo.",
                "tamilMeaning": "மரக்கட்டை மழையில் நனைந்துவிடுமோ என்று கவலைப்பட்டு மூடியால் மூடினேன்.",
                "source": "textbook",
                "sourcePage": 128,
            },
            {
                "korean": "작업 중에 실수를 할까 봐 걱정돼요.",
                "romanization": "Jageop junge silsureul halkka bwa geokjeongdwaeyo.",
                "tamilMeaning": "வேலையின்போது தவறு செய்துவிடுவேனோ என்று கவலைப்படுகிறேன்.",
                "source": "textbook",
                "sourcePage": 128,
            },
        ],
        "tipTamil": "இந்த வடிவம் ‘அப்படிச் செய்துவிடுவேனோ என்று பயந்து/கவலைப்பட்டு’ என்ற பொருளில் வரும்; பின்வரும் செயல் அந்த நிலைக்கான எதிர்வினையாக அமையும்.",
        "sourcePages": [128],
    },
    {
        "id": "reported-questions-neunyao-(eu)nyago",
        "koreanPattern": "-느냐고/(으)냐고 하다",
        "tamilTitle": "மற்றொருவர் கேட்ட கேள்வியை எடுத்துரைக்கும் -느냐고/(으)냐고 하다",
        "beginnerSummaryTamil": "வேறொருவர் கேட்ட கேள்வியை மறைமுகமாகத் தெரிவிக்க வினைச்சொல் அல்லது பெயரடையுடன் -느냐고/(으)냐고 하다 பயன்படுத்தப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "வினைச்சொற்கள் மற்றும் 있다/없다",
                "formula": "동사, 있다/없다 → -느냐고 하다 · 먹다 → 먹느냐고 하다",
                "explanationTamil": "வினைச்சொற்கள் மற்றும் 있다/없다-க்கு -느냐고 하다 சேர்த்து கேள்வியை எடுத்துரைக்கவும்.",
            },
            {
                "titleTamil": "받침 உள்ள பெயரடைகள்",
                "formula": "받침 O → -으냐고 하다 · 작다 → 작으냐고 하다",
                "explanationTamil": "பெயரடை வேர் மெய்யெழுத்தில் முடிந்தால் -으냐고 하다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "받침 இல்லாத அல்லது ㄹ-இல் முடியும் பெயரடைகள்",
                "formula": "받침 X, ㄹ → -냐고 하다 · 예쁘다 → 예쁘냐고 하다 · 멀다 → 머냐고 하다",
                "explanationTamil": "பெயரடை வேர் உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -냐고 하다 பயன்படுத்தவும்.",
            },
        ],
        "examples": [
            {
                "korean": "프엉 씨가 지금 어디에 있느냐고 했어요.",
                "romanization": "Peuong ssiga jigeum eodie inneunyago haesseoyo.",
                "tamilMeaning": "ஃபுவோங் இப்போது எங்கே இருக்கிறார் என்று கேட்டார்.",
                "source": "textbook",
                "sourcePage": 131,
            },
            {
                "korean": "아궁 씨가 바니시를 언제 주문하느냐고 물었어요.",
                "romanization": "Agung ssiga banisireul eonje jumunhaneunyago mureosseoyo.",
                "tamilMeaning": "அகுங் வார்னிஷை எப்போது ஆர்டர் செய்கிறார் என்று கேட்டார்.",
                "source": "textbook",
                "sourcePage": 131,
            },
            {
                "korean": "반장님께서 목재의 먼지를 다 털었느냐고 하셨어요.",
                "romanization": "Banjangnimkkeseo mokjae-ui meonjireul da teoreonneunyago hasyeosseoyo.",
                "tamilMeaning": "மரப்பொருளிலிருந்த தூசியை முழுவதும் தட்டிவிட்டீர்களா என்று மேற்பார்வையாளர் கேட்டார்.",
                "source": "textbook",
                "sourcePage": 131,
            },
            {
                "korean": "아궁 씨가 나한테 언제 고향에 가냐고 물었어요.",
                "romanization": "Agung ssiga nahante eonje gohyange ganyago mureosseoyo.",
                "tamilMeaning": "அகுங் நான் எப்போது சொந்த ஊருக்குச் செல்கிறேன் என்று என்னிடம் கேட்டார்.",
                "source": "textbook",
                "sourcePage": 131,
            },
        ],
        "tipTamil": "பேச்சு வழக்கில் -느냐고 அல்லது -(으)냐고 என்பதற்குப் பதிலாக -냐고 என்பதும் பயன்படும்.",
        "sourcePages": [131],
    },
]

source_limitations = [
    "Tracks 233, 234, 235, 236, and 237 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Vocabulary matching, grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 42,
    "slug": "chapter-42",
    "title": "가구 제작",
    "englishTitle": "Furniture Making",
    "description": "Learn vocabulary for preparing wood and finishing furniture, use -(으)ㄹ까 봐 and reported-question forms, and explore built-in furniture.",
    "heroImage": "/images/chapter-42/hero-furniture-making.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "오늘까지 도장 작업을 끝낼 수 있느냐고 하셨어요.",
        "romanization": "Oneulkkaji dojang jageobeul kkeutnael su inneunyago hasyeosseoyo.",
        "tamilMeaning": "இன்றைக்குள் பூச்சு வேலையை முடிக்க முடியுமா என்று அவர் கேட்டார்.",
        "englishMeaning": "He asked whether we could finish the painting work by today.",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 126–135",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 126–135. The source-book sidecar preserves the opener and objectives, the page 127 wood/dimensions/units/tools vocabulary and unanswered matching task, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the built-in-furniture article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(126, 136)),
        "limitations": source_limitations,
    },
    "categories": categories,
    "vocabulary": vocabulary,
}

pages = []
pages.append(page(1, 126,
    text("가구 제작", "Furniture Making", learnerTamil="தளபாடத் தயாரிப்பு"),
    [
        block("chapter-opening", "chapter-intro", text("가구 제작", "Furniture Making", learnerTamil="தளபாடத் தயாரிப்பு"), 1, 126,
            illustration=illustration("hero-furniture-making.webp", "Printed page 126 Chapter 42 opener showing furniture making, reported-question speech bubbles, grammar patterns, vocabulary topics, built-in furniture, and learning objectives."),
            paragraphs=[
                text("문법: -(으)ㄹ까 봐 · -느냐고/(으)냐고 하다", learnerEnglish="Grammar: -(으)ㄹ까 봐 · -느냐고/(으)냐고 하다"),
                text("가구 제작 준비 관련 어휘", "Vocabulary Related to Furniture Making Preparations", learnerTamil="தளபாடத் தயாரிப்புக்கான சொற்கள்"),
                text("가구 연마 및 도장 작업 관련 어휘", "Vocabulary Related to Sanding and Painting Furniture", learnerTamil="தளபாடத்தைத் தேய்த்தல் மற்றும் பூச்சிடுதல் தொடர்பான சொற்கள்"),
                text("문화와 정보: 빌트인 가구", "Culture & Information: Built-in Furniture", learnerTamil="கலாச்சாரமும் தகவலும்: உள்ளமைக்கப்பட்ட தளபாடங்கள்"),
            ],
            examples=[
                text("반장님이 뭐라고 하셨어요?", learnerEnglish="What did the foreman say?", learnerTamil="மேற்பார்வையாளர் என்ன சொன்னார்?"),
                text("오늘까지 도장 작업을 끝낼 수 있느냐고 하셨어요.", learnerEnglish="He asked whether we could finish the painting work by today.", learnerTamil="இன்றைக்குள் பூச்சு வேலையை முடிக்க முடியுமா என்று அவர் கேட்டார்."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 126,
            paragraphs=[
                text("가구 제작 준비에 대해 말할 수 있다.", "Can talk about preparing for furniture making tasks.", learnerTamil="தளபாடத் தயாரிப்புப் பணிகளைப் பற்றிப் பேச முடியும்."),
                text("가구 연마 및 도장 작업에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about sanding and painting furniture.", learnerTamil="தளபாடத்தைத் தேய்த்தல் மற்றும் பூச்சிடுதல் பற்றி கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 127,
    text("어휘 1 · 가구 제작 준비", "VOCABULARY 1 · Furniture Making Preparations", learnerTamil="சொற்கள் 1 · தளபாடத் தயாரிப்பு"),
    [
        block("furniture-making-preparation-vocabulary", "vocabulary", text("가구 제작 준비 관련 어휘", "Furniture Making Preparations", learnerTamil="தளபாடத் தயாரிப்புக்கான சொற்கள்"), 2, 127,
            illustration=illustration("vocabulary/furniture-making-preparations.webp", "Printed page 127 hardwood and lumber dimensions, centimeter/millimeter/inch ruler labels, and five furniture-making tools."),
            vocabularyIds=[f"ch42-v{i:03d}" for i in range(1, 13)]),
        block("furniture-preparation-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 127,
            source_note="The blue strip below the page 127 vocabulary contains two related terms.",
            illustration=illustration("vocabulary/furniture-making-preparations.webp", "Printed page 127 related-word strip with -짜리 and 메모하다."),
            vocabularyIds=["ch42-v013", "ch42-v014"]),
        block("wood-tools-matching-practice", "activity", text("빈칸에 알맞은 도구를 골라 연결하세요.", "Connect the correct tool that belongs in the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமான கருவியைத் தேர்ந்தெடுத்து இணைக்கவும்."), 2, 127,
            illustration=illustration("practice/wood-tools-matching.webp", "Printed page 127 four unanswered sentences to connect with pictures of a table saw and blade, chisel, plane, and clamp."),
            activities=[activity("wood-tool-matching", "matching",
                text("빈칸에 알맞은 도구를 골라 연결하세요.", "Connect the correct tool that belongs in the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமான கருவியைத் தேர்ந்தெடுத்து இணைக்கவும்."),
                prompt_items=[
                    text("테이블톱과 날물", learnerEnglish="table saw and saw blade", learnerTamil="மேசை வட்டரம்பமும் அதன் வெட்டுக் கத்தியும்"),
                    text("대패", learnerEnglish="plane", learnerTamil="மரச்சீவுளி"),
                    text("끌", learnerEnglish="chisel", learnerTamil="உளி"),
                    text("클램프", learnerEnglish="clamp", learnerTamil="கிளாம்பு"),
                ],
                questions=[
                    question("wood-tool-match-1", text("(1) ____________________(으)로 원목을 자르면 쉽게 자를 수 있어요.", learnerEnglish="(1) You can cut the hardwood easily with ____________________.", learnerTamil="(1) ____________________ கொண்டு மரக்கட்டையை எளிதாக வெட்டலாம்.")),
                    question("wood-tool-match-2", text("(2) 홈을 좀 파야 되니까 ____________________을/를 좀 가져오세요.", learnerEnglish="(2) We need to carve a groove, so please bring ____________________.", learnerTamil="(2) ஒரு பள்ளத்தை வெட்ட வேண்டும்; ஆகவே ____________________ கொண்டு வாருங்கள்.")),
                    question("wood-tool-match-3", text("(3) 원목의 표면을 다듬을 때는 ____________________이/가 필요해요.", learnerEnglish="(3) You need ____________________ to smooth the surface of hardwood.", learnerTamil="(3) மரக்கட்டையின் மேற்பரப்பைச் செம்மைப்படுத்த ____________________ தேவை.")),
                    question("wood-tool-match-4", text("(4) ____________________(으)로 원목을 고정하고 작업하면 편해요.", learnerEnglish="(4) It is convenient to secure the hardwood with ____________________ while working.", learnerTamil="(4) வேலை செய்யும்போது மரக்கட்டையை ____________________ கொண்டு நிலைநிறுத்துவது வசதியானது.")),
                ],
                note="The four tool pictures and four sentences remain unmatched; no matching lines or answers are supplied." )]),
    ]))

pages.append(page(3, 128,
    text("문법 1 · -(으)ㄹ까 봐", "GRAMMAR 1 · -(으)ㄹ까 봐", learnerTamil="இலக்கணம் 1 · -(으)ㄹ까 봐"),
    [
        block("eulkka-bwa-grammar", "grammar", text(korean="-(으)ㄹ까 봐", learnerEnglish="Grammar: -(으)ㄹ까 봐", learnerTamil="ஏதாவது நடந்துவிடுமோ என்ற கவலையைக் குறிக்கும் -(으)ㄹ까 봐"), 3, 128,
            illustration=illustration("grammar/-(eu)lkkabwa-pattern.webp", "Printed page 128 explanation and conjugation table for -(으)ㄹ까 봐, with three examples about injury, rain, and making mistakes."),
            paragraphs=[
                text("‘-(으)ㄹ까 봐’는 동사, 형용사에 붙어 앞 절에서 말하는 상황이 될 것 같아 걱정하면서 그 상황에 대비하거나 그 상황이 일어나지 않기를 바랄 때 사용한다.", "‘-(으)ㄹ까 봐’ is used with verbs or adjectives to express concern that the situation mentioned in the first clause might happen, and to prepare for or hope that it doesn’t.", learnerTamil="முன் கூறிய நிலை நடந்துவிடுமோ என்று கவலைப்படுவதையும், அதற்குத் தயாராவதையும் அல்லது அது நடக்காமல் இருக்க விரும்புவதையும் ‘-(으)ㄹ까 봐’ குறிக்கிறது."),
                text("받침이 있으면 -을까 봐, 받침이 없거나 ㄹ 받침이면 -ㄹ까 봐를 사용한다.", learnerEnglish="Use -을까 봐 after a stem ending in a consonant; use -ㄹ까 봐 after a vowel or ㄹ-ending stem.", learnerTamil="வேரில் இறுதி மெய் இருந்தால் -을까 봐, உயிரெழுத்தில் அல்லது ㄹ-இல் முடிந்தால் -ㄹ까 봐 பயன்படுத்தவும்."),
            ],
            examples=[
                text("손을 다칠까 봐 장갑을 끼고 사포질을 했어요.", learnerEnglish="I put on gloves and sanded because I was worried I might injure my hand.", learnerTamil="கையில் காயம் ஏற்படுமோ என்று கவலைப்பட்டு கையுறைகளை அணிந்து மணல் காகிதத்தால் தேய்த்தேன்."),
                text("원목이 비에 젖을까 봐 덮개를 덮었어요.", learnerEnglish="I covered the hardwood because I was worried it might get wet in the rain.", learnerTamil="மரக்கட்டை மழையில் நனைந்துவிடுமோ என்று கவலைப்பட்டு மூடியால் மூடினேன்."),
                text("작업 중에 실수를 할까 봐 걱정돼요.", learnerEnglish="I’m worried I might make a mistake while working.", learnerTamil="வேலையின்போது தவறு செய்துவிடுவேனோ என்று கவலைப்படுகிறேன்."),
            ]),
        block("eulkka-bwa-word-bank-practice", "activity", text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 128,
            illustration=illustration("practice/-(eu)lkkabwa-word-bank.webp", "Printed page 128 four-item word bank and four unanswered sentence-completion prompts using -(으)ㄹ까 봐."),
            activities=[activity("eulkka-bwa-word-bank-sentences", "open-response",
                text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("고장 나다", learnerEnglish="to break down", learnerTamil="பழுதடையுதல்"),
                    text("기다리다", learnerEnglish="to wait", learnerTamil="காத்திருத்தல்"),
                    text("미끄러지다", learnerEnglish="to slip", learnerTamil="வழுக்குதல்"),
                    text("지각하다", learnerEnglish="to be late", learnerTamil="தாமதமாக வருதல்"),
                ],
                questions=[
                    question("eulkka-bwa-word-bank-1", text("(1) 늦게 일어나서 회사에 ____________________ 택시를 탔어요.", learnerEnglish="(1) I woke up late and took a taxi to work, ____________________.", learnerTamil="(1) தாமதமாக எழுந்ததால், ____________________ என்று நிறுவனத்துக்கு டாக்ஸியில் சென்றேன்.")),
                    question("eulkka-bwa-word-bank-2", text("(2) 작업 중에 기계가 ____________________ 매일 꼼꼼하게 점검해요.", learnerEnglish="(2) I check the machine carefully every day, ____________________ while working.", learnerTamil="(2) வேலையின்போது இயந்திரம் ____________________ என்று தினமும் கவனமாகச் சரிபார்க்கிறேன்.")),
                    question("eulkka-bwa-word-bank-3", text("(3) 작업장에서 사람들이 ____________________ 바닥을 깨끗하게 닦았어요.", learnerEnglish="(3) I cleaned the floor at the workplace, ____________________.", learnerTamil="(3) வேலை இடத்தில் மக்கள் ____________________ என்று தரையைச் சுத்தமாகத் துடைத்தேன்.")),
                    question("eulkka-bwa-word-bank-4", text("(4) 친구가 ____________________ 좀 늦을 거라고 미리 연락했어요.", learnerEnglish="(4) My friend contacted me in advance, saying they would be a little late, ____________________.", learnerTamil="(4) நண்பர் ____________________ என்று கொஞ்சம் தாமதமாக வருவதாக முன்கூட்டியே தொடர்புகொண்டார்.")),
                ],
                note="The four printed word-bank entries and four blanks are preserved; none is assigned to a sentence." )]),
        block("eulkka-bwa-conversation-practice", "activity", text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 128,
            illustration=illustration("practice/-(eu)lkkabwa-conversations.webp", "Printed page 128 completed example and four unanswered conversation prompts using -(으)ㄹ까 봐."),
            examples=[text("가: 왜 그렇게 크게 말했어요?\n나: 작업장이 시끄러워서 내 말을 못 들을까 봐 크게 말했어요. (내 말을 못 듣다)", learnerEnglish="A: Why did you speak so loudly?\nB: The workplace was noisy, so I spoke loudly because I was worried you would not hear me.", learnerTamil="அ: ஏன் இவ்வளவு சத்தமாகப் பேசினீர்கள்?\nஆ: வேலை இடம் சத்தமாக இருந்ததால், என் பேச்சைக் கேட்க முடியாதோ என்று கவலைப்பட்டு சத்தமாகப் பேசினேன்.")],
            activities=[activity("eulkka-bwa-conversation-completion", "open-response",
                text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("eulkka-bwa-conversation-1", text("(1) 가: 왜 사포로 작업을 했어요?\n나: 원목이 얇아서 ____________________ 사포로 작업을 했어요. (부러지다)", learnerEnglish="(1) A: Why did you work with sandpaper?\nB: The hardwood was thin, so I sanded it ____________________. (break)", learnerTamil="(1) அ: ஏன் மணல் காகிதத்தால் வேலை செய்தீர்கள்?\nஆ: மரக்கட்டை மெல்லியதாக இருந்ததால் ____________________ மணல் காகிதத்தால் வேலை செய்தேன். (உடைதல்)")),
                    question("eulkka-bwa-conversation-2", text("(2) 가: 왜 목재에 덮개를 덮었어요?\n나: 비가 와서 ____________________ 덮개를 덮었어요. (목재가 젖다)", learnerEnglish="(2) A: Why did you cover the lumber?\nB: It was raining, so I covered it ____________________. (the lumber gets wet)", learnerTamil="(2) அ: ஏன் மரப்பொருளை மூடியால் மூடினீர்கள்?\nஆ: மழை பெய்ததால் ____________________ என்று மூடியால் மூடினேன். (மரப்பொருள் நனையுதல்)")),
                    question("eulkka-bwa-conversation-3", text("(3) 가: 왜 클램프를 끼우고 작업해요?\n나: ____________________ 클램프를 끼우고 작업해요. (원목이 흔들리다)", learnerEnglish="(3) A: Why do you work with a clamp attached?\nB: I work with a clamp attached ____________________. (the hardwood moves)", learnerTamil="(3) அ: ஏன் கிளாம்பைப் பொருத்தி வேலை செய்கிறீர்கள்?\nஆ: ____________________ என்று கிளாம்பைப் பொருத்தி வேலை செய்கிறேன். (மரக்கட்டை அசைதல்)")),
                    question("eulkka-bwa-conversation-4", text("(4) 가: 오늘은 왜 야근해요?\n나: ____________________ 야근해요. (주문량을 못 맞추다)", learnerEnglish="(4) A: Why are you working overtime today?\nB: I am working overtime ____________________. (we do not meet the order quantity)", learnerTamil="(4) அ: இன்று ஏன் கூடுதல் நேரம் வேலை செய்கிறீர்கள்?\nஆ: ____________________ என்று கூடுதல் நேரம் வேலை செய்கிறேன். (ஆர்டர் அளவை எட்டாமை)")),
                ],
                note="The printed example is complete; the four remaining conversation responses are unanswered." )]),
    ]))

pages.append(page(4, 129,
    text("대화 1 · 가구 제작 준비", "CONVERSATION 1 · Furniture Making Preparations", learnerTamil="உரையாடல் 1 · தளபாடத் தயாரிப்பு"),
    [
        block("furniture-preparations-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 129,
            source_note="Printed audio track 233; no playable recording was supplied or found.",
            illustration=illustration("conversation/furniture-preparations-dialogue.webp", "Printed page 129 conversation between Agung and the foreman about checking lumber thickness before cutting."),
            audio={"track": 233, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("반장님, 원목 준비해 뒀습니다. 이제 재단하면 되지요?", "Banjangnim, the wood is ready. Shall we start cutting now?", learnerTamil="மேற்பார்வையாளரே, மரத்தைத் தயாராக வைத்துள்ளேன். இப்போது வெட்டத் தொடங்கலாமா?")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("잠깐만요. 이건 우리가 작업할 원목이 아닌 것 같아요. 25밀리미터 두께가 필요한데 이건 35밀리미터짜리인데요.", "Wait a minute. This doesn’t look like the wood we’re supposed to use. We need wood with a thickness of 25 millimeters, but this is 35 millimeters.", learnerTamil="கொஞ்சம் பொறுங்கள். இது நாம் பயன்படுத்த வேண்டிய மரம் போலத் தெரியவில்லை. 25 மில்லிமீட்டர் தடிமனுள்ள மரம் தேவை; ஆனால் இது 35 மில்லிமீட்டர் தடிமனுள்ளது.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("그래요? 실수할까 봐 메모를 해 뒀는데 제가 메모를 잘못 한 것 같습니다. 죄송합니다.", "Really? I took down notes because I was worried I’d make a mistake, but it looks like I wrote it down wrong. I’m sorry.", learnerTamil="அப்படியா? தவறு செய்துவிடுவேனோ என்று கவலைப்பட்டு குறிப்பெடுத்திருந்தேன்; ஆனால் தவறாகக் குறிப்பெடுத்துவிட்டேன் போலிருக்கிறது. மன்னிக்கவும்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("괜찮아요. 이거 갖다 놓고 다시 가져오세요. 그사이에 내가 작업 준비를 하고 있을게요.", "It’s okay. Put this one back and bring the correct one. In the meantime, I’ll get the workspace ready.", learnerTamil="பரவாயில்லை. இதைத் திருப்பி வைத்துவிட்டு சரியானதை மீண்டும் கொண்டு வாருங்கள். அதற்குள் நான் வேலை இடத்தைத் தயாராக்குகிறேன்.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("알겠습니다. 얼른 다시 가져올게요.", "Understood. I’ll bring it right away.", learnerTamil="சரி. உடனே மீண்டும் கொண்டு வருகிறேன்.")]},
                {"speaker": "반장님", "speakerEnglish": "Foreman", "lines": [text("그래도 작업 전에 확인했으니까 다행이에요. 원목 두께가 다른 걸 쓰면 큰일 나거든요.", "Luckily we checked before we started working. If we use the wrong thickness, it could be a big problem.", learnerTamil="வேலை தொடங்குவதற்கு முன் சரிபார்த்தது நல்லது. வேறு தடிமனுள்ள மரத்தைப் பயன்படுத்தினால் பெரிய பிரச்சினையாகிவிடும்.")]},
            ]),
        block("furniture-preparations-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 129,
            illustration=illustration("practice/furniture-preparations-answer-me.webp", "Printed page 129 two unanswered comprehension questions about Agung's task and the required lumber thickness."),
            activities=[activity("furniture-preparations-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", "Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("furniture-preparations-question-1", text("아궁 씨는 무슨 일을 할 거예요?", "What is Agung going to do?", learnerTamil="அகுங் என்ன வேலை செய்யப் போகிறார்?")),
                    question("furniture-preparations-question-2", text("아궁 씨는 어떤 원목을 가져와야 해요?", "What kind of wood does Agung need to bring?", learnerTamil="அகுங் எத்தகைய மரக்கட்டையைக் கொண்டு வர வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered." )]),
        block("furniture-preparations-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 129,
            illustration=illustration("practice/furniture-preparations-speaking.webp", "Printed page 129 completed sample dialogue and two speaking cue sets about lumber thickness and clamps."),
            examples=[text("가: 반장님, 원목은 25밀리미터짜리로 준비하면 되지요?\n나: 맞아요. 아까 말했는데 잊어버렸어요?\n가: 아니요, 알고 있는데 혹시 잘못 가져올까 봐 확인하려고요.\n나: 그래요? 25밀리미터짜리가 맞으니까 얼른 준비하세요.", learnerEnglish="A: Banjangnim, should I prepare 25-millimeter-thick hardwood?\nB: That’s right. I told you earlier. Did you forget?\nA: No, I know, but I wanted to check in case I might bring the wrong one.\nB: Is that so? 25 millimeters is correct, so prepare it quickly.", learnerTamil="அ: மேற்பார்வையாளரே, 25 மில்லிமீட்டர் தடிமனுள்ள மரத்தைத் தயாரிக்கலாமா?\nஆ: சரி. முன்பே சொன்னேன்; மறந்துவிட்டீர்களா?\nஅ: இல்லை, தெரியும். தவறானதை எடுத்துவந்துவிடுவேனோ என்று சரிபார்க்க நினைத்தேன்.\nஆ: அப்படியா? 25 மில்லிமீட்டர்தான் சரி; விரைவாகத் தயாரியுங்கள்.")],
            activities=[activity("furniture-preparations-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("25밀리미터짜리로 준비하다 · 잘못 가져오다 · 25밀리미터짜리가 맞다", learnerEnglish="prepare 25-millimeter-thick wood · bring the wrong one · 25 millimeters is correct", learnerTamil="25 மில்லிமீட்டர் தடிமனுள்ள மரத்தைத் தயாரித்தல் · தவறானதை எடுத்துவருதல் · 25 மில்லிமீட்டர்தான் சரி"),
                    text("클램프로 고정하다 · 제가 잘못 기억하고 있다 · 클램프가 맞다", learnerEnglish="secure it with a clamp · I remember incorrectly · the clamp is correct", learnerTamil="கிளாம்பால் நிலைநிறுத்துதல் · நான் தவறாக நினைவில் வைத்திருக்கிறேன் · கிளாம்புதான் சரி"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts." )]),
        block("compound-sai-siot-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 129,
            source_note="Printed audio track 234; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/compound-sai-siot-tensing.webp", "Printed page 129 pronunciation rule for tense consonants after inserted 사이시옷 in compounds, with eight examples."),
            audio={"track": 234, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[text("관형격 기능을 지니는 사이시옷이 있어야 할 (휴지가 성립되는) 합성어의 경우에는, 뒤 낱말의 첫소리 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’를 된소리로 발음한다.", "In compound words where an inserted ‘ㅅ’ is required for genitive function (when there is a pause), the initial consonants ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ of the following syllable are pronounced as a tense sound.", learnerTamil="உடைமைப் பொருளைக் குறிக்கும் இடைச் ‘ㅅ’ தேவைப்படும் கூட்டுச் சொற்களில், பின்னர் வரும் சொல்லின் முதல் ㄱ, ㄷ, ㅂ, ㅅ, ㅈ ஆகியவை வலிய ஒலிகளாக உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("빵-집[빵찝] · 눈-동자[눈똥자] · 손-가락[손까락] · 산-새[산쌔]", learnerEnglish="bakery · pupil of the eye · finger · mountain bird", learnerTamil="ரொட்டிக்கடை · கண்மணி · விரல் · மலைப்பறவை"),
                text("손-재주[손째주] · 술-집[술찝] · 아침-밥[아침빱] · 발-바닥[발빠닥]", learnerEnglish="hand skill · bar/pub · breakfast · sole of the foot", learnerTamil="கைத் திறமை · மதுக்கடை · காலை உணவு · உள்ளங்கால்"),
            ]),
    ]))

pages.append(page(5, 130,
    text("어휘 2 · 가구 연마 및 도장", "VOCABULARY 2 · Furniture Sanding and Painting", learnerTamil="சொற்கள் 2 · தளபாடத்தைத் தேய்த்தலும் பூச்சிடுதலும்"),
    [
        block("furniture-sanding-painting-vocabulary", "vocabulary", text("가구 연마 및 도장 작업 관련 어휘", "Furniture Sanding and Painting", learnerTamil="தளபாடத்தைத் தேய்த்தல் மற்றும் பூச்சிடுதல்"), 5, 130,
            illustration=illustration("vocabulary/furniture-sanding-painting.webp", "Printed page 130 nine furniture-sanding and painting actions, illustrated with their materials and tools."),
            vocabularyIds=[f"ch42-v{i:03d}" for i in range(15, 24)]),
        block("furniture-finishing-tools-materials", "related-words", text("도구 및 재료", learnerEnglish="Tools and materials", learnerTamil="கருவிகளும் பொருட்களும்"), 5, 130,
            source_note="Twelve tool and material labels are embedded in the nine illustrated process panels.",
            illustration=illustration("vocabulary/furniture-sanding-painting.webp", "Printed page 130 labels for sprayer, sandpaper, putty knife, groove, putty, gesso, roller, paint, brush, varnish, spray gun, and hot air fan."),
            vocabularyIds=[f"ch42-v{i:03d}" for i in range(24, 36)]),
        block("furniture-sanding-painting-related-words", "related-words", text("관련 어휘", learnerEnglish="Related word", learnerTamil="தொடர்புடைய சொல்"), 5, 130,
            source_note="The page 130 blue strip contains the related word 도색.",
            illustration=illustration("vocabulary/furniture-sanding-painting.webp", "Printed page 130 related-word strip defining 도색 as painting."),
            vocabularyIds=["ch42-v036"]),
        block("furniture-finishing-conversation-practice", "activity", text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 5, 130,
            illustration=illustration("practice/furniture-sanding-painting-conversations.webp", "Printed page 130 four-item word bank and four unanswered illustrated conversation prompts about finishing furniture."),
            activities=[activity("furniture-finishing-conversation-completion", "open-response",
                text("알맞은 것을 골라 대화를 완성하세요.", "Complete the conversations with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("말리다", learnerEnglish="to dry", learnerTamil="உலர்த்துதல்"),
                    text("홈을 메우다", learnerEnglish="to fill up grooves", learnerTamil="பள்ளங்களை நிரப்புதல்"),
                    text("사포질을 하다", learnerEnglish="to sand", learnerTamil="மணல் காகிதத்தால் தேய்த்தல்"),
                    text("마감재를 칠하다", learnerEnglish="to apply a finish", learnerTamil="இறுதிப் பூச்சைப் பூசுதல்"),
                ],
                questions=[
                    question("furniture-finishing-conversation-1", text("(1) 가: 이제 뭘 하면 돼요?\n나: 붓으로 ____________________ 돼요.", learnerEnglish="(1) A: What should I do now?\nB: You should ____________________ with a brush.", learnerTamil="(1) அ: இப்போது என்ன செய்ய வேண்டும்?\nஆ: தூரிகையால் ____________________ வேண்டும்.")),
                    question("furniture-finishing-conversation-2", text("(2) 가: 뭘 하고 있어요?\n나: 목재에 파인 곳이 있어서 ____________________ 있어요.", learnerEnglish="(2) A: What are you doing?\nB: There are holes in the wood, so I am ____________________.", learnerTamil="(2) அ: என்ன செய்கிறீர்கள்?\nஆ: மரத்தில் பள்ளங்கள் இருப்பதால் ____________________ கொண்டிருக்கிறேன்.")),
                    question("furniture-finishing-conversation-3", text("(3) 가: 이제 뭘 할까요?\n나: 도장한 가구를 열풍기로 ____________________ 주세요.", learnerEnglish="(3) A: What should we do now?\nB: Please ____________________ the painted furniture with a hot air fan.", learnerTamil="(3) அ: இப்போது என்ன செய்வோம்?\nஆ: பூச்சிடப்பட்ட தளபாடத்தை வெப்பக் காற்று விசிறியால் ____________________ செய்யுங்கள்.")),
                    question("furniture-finishing-conversation-4", text("(4) 가: 뭘 해야 돼요?\n나: ____________________ 표면을 매끄럽게 만들어야 돼요.", learnerEnglish="(4) A: What should I do?\nB: You need to ____________________ to make the surface smooth.", learnerTamil="(4) அ: என்ன செய்ய வேண்டும்?\nஆ: மேற்பரப்பை மென்மையாக்க ____________________ வேண்டும்.")),
                ],
                note="The printed word bank and four illustrated blanks remain unanswered; no option is assigned to a prompt." )]),
    ]))

pages.append(page(6, 131,
    text("문법 2 · -느냐고/(으)냐고 하다", "GRAMMAR 2 · -느냐고/(으)냐고 하다", learnerTamil="இலக்கணம் 2 · -느냐고/(으)냐고 하다"),
    [
        block("reported-question-grammar", "grammar", text(korean="-느냐고/(으)냐고 하다", learnerEnglish="Grammar: -느냐고/(으)냐고 하다", learnerTamil="மற்றொருவர் கேட்ட கேள்வியை எடுத்துரைக்கும் -느냐고/(으)냐고 하다"), 6, 131,
            illustration=illustration("grammar/neunyao-(eu)nyago-pattern.webp", "Printed page 131 explanation, conjugation table, speech tip, and examples for reporting another person's question."),
            paragraphs=[
                text("‘-느냐고/(으)냐고 하다’는 동사, 형용사에 붙여 다른 사람이 질문한 내용을 전달할 때 사용한다.", "‘-느냐고/(으)냐고 하다’ is used with verbs or adjectives to relay a question asked by someone else.", learnerTamil="வேறொருவர் கேட்ட கேள்வியை எடுத்துரைக்க வினைச்சொல் அல்லது பெயரடையுடன் ‘-느냐고/(으)냐고 하다’ சேர்க்கப்படுகிறது."),
                text("말할 때는 ‘-느냐고’, ‘-(으)냐고’ 대신에 ‘-냐고’를 사용하기도 한다.", "In speech, ‘-냐고’ is sometimes used instead of ‘-느냐고’ or ‘-(으)냐고’.", learnerTamil="பேச்சு வழக்கில் ‘-느냐고’ அல்லது ‘-(으)냐고’ என்பதற்குப் பதிலாக ‘-냐고’ என்பதும் பயன்படுத்தப்படுகிறது."),
            ],
            examples=[
                text("프엉 씨가 지금 어디에 있느냐고 했어요.", learnerEnglish="They asked where Phuong is now.", learnerTamil="ஃபுவோங் இப்போது எங்கே இருக்கிறார் என்று கேட்டார்கள்."),
                text("아궁 씨가 바니시를 언제 주문하느냐고 물었어요.", learnerEnglish="Agung asked when to order the varnish.", learnerTamil="வார்னிஷை எப்போது ஆர்டர் செய்வது என்று அகுங் கேட்டார்."),
                text("반장님께서 목재의 먼지를 다 털었느냐고 하셨어요.", learnerEnglish="The foreman asked whether all the dust had been brushed off the lumber.", learnerTamil="மரப்பொருளிலிருந்த தூசியை முழுவதும் தட்டிவிட்டீர்களா என்று மேற்பார்வையாளர் கேட்டார்."),
                text("아궁 씨가 나한테 언제 고향에 가냐고 물었어요.", learnerEnglish="Agung asked me when I was going to my hometown.", learnerTamil="அகுங் நான் எப்போது சொந்த ஊருக்குச் செல்கிறேன் என்று என்னிடம் கேட்டார்."),
            ]),
        block("reported-question-sentence-rewrite", "activity", text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."), 6, 131,
            illustration=illustration("practice/neunyao-question-reporting-rewrite.webp", "Printed page 131 completed example and four unanswered sentence transformations into reported questions."),
            examples=[text("무슨 색 페인트를 섞어야 돼요? → 무슨 색 페인트를 섞어야 되느냐고 했어요.", learnerEnglish="What color paint should we mix? → They asked what color paint we should mix.", learnerTamil="எந்த நிறப் பெயிண்டைக் கலக்க வேண்டும்? → எந்த நிறப் பெயிண்டைக் கலக்க வேண்டும் என்று கேட்டார்கள்.")],
            activities=[activity("reported-question-sentence-rewrite", "open-response",
                text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."),
                questions=[
                    question("reported-question-rewrite-1", text("(1) 홈을 무엇으로 메워요?\n→ ______________________________.", learnerEnglish="(1) What do we fill the groove with?\n→ ______________________________.", learnerTamil="(1) பள்ளத்தை எதைக் கொண்டு நிரப்புகிறோம்?\n→ ______________________________.")),
                    question("reported-question-rewrite-2", text("(2) 롤러를 어디에 두었어요?\n→ ______________________________.", learnerEnglish="(2) Where did you put the roller?\n→ ______________________________.", learnerTamil="(2) உருளைத் தூரிகையை எங்கே வைத்தீர்கள்?\n→ ______________________________.")),
                    question("reported-question-rewrite-3", text("(3) 바니시를 어디에 발라야 해요?\n→ ______________________________.", learnerEnglish="(3) Where should I apply the varnish?\n→ ______________________________.", learnerTamil="(3) வார்னிஷை எங்கே பூச வேண்டும்?\n→ ______________________________.")),
                    question("reported-question-rewrite-4", text("(4) 열풍기를 언제 수리할 거예요?\n→ ______________________________.", learnerEnglish="(4) When will you repair the hot air fan?\n→ ______________________________.", learnerTamil="(4) வெப்பக் காற்று விசிறியை எப்போது பழுது பார்க்கப் போகிறீர்கள்?\n→ ______________________________.")),
                ],
                note="The printed example is complete; all four sentence rewrites remain unanswered." )]),
        block("reported-question-speaking-practice", "activity", text("[보기]와 같이 대화해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்."), 6, 131,
            illustration=illustration("practice/neunyao-question-reporting-speaking.webp", "Printed page 131 completed reported-question example and four unanswered picture-based speaking prompts."),
            examples=[text("가: 뭐라고 했어요?\n나: 언제 페인트를 칠하면 되느냐고 했어요.", learnerEnglish="A: What did they say?\nB: They asked when we should paint.", learnerTamil="அ: என்ன சொன்னார்கள்?\nஆ: எப்போது பெயிண்ட் பூச வேண்டும் என்று கேட்டார்கள்.")],
            activities=[activity("reported-question-speaking-prompts", "speaking",
                text("[보기]와 같이 대화해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("도색 작업을 언제 시작해요?", learnerEnglish="When do we start painting work?", learnerTamil="வண்ணம் பூசும் வேலையை எப்போது தொடங்குகிறோம்?"),
                    text("페인트가 다 말랐어요?", learnerEnglish="Has all the paint dried?", learnerTamil="பெயிண்ட் முழுவதும் உலர்ந்துவிட்டதா?"),
                    text("젯소가 몇 통 남았어요?", learnerEnglish="How many cans of gesso are left?", learnerTamil="எத்தனை டப்பா ஜெஸ்ஸோ மீதமுள்ளது?"),
                    text("열풍기를 몇 시간 동안 틀어야 돼요?", learnerEnglish="How many hours should we run the hot air fan?", learnerTamil="வெப்பக் காற்று விசிறியை எத்தனை மணி நேரம் இயக்க வேண்டும்?"),
                ],
                note="The first printed exchange is a completed example; all four pictured speaking prompts remain unanswered." )]),
    ]))

pages.append(page(7, 132,
    text("대화 2 · 가구 도장", "CONVERSATION 2 · Painting Furniture", learnerTamil="உரையாடல் 2 · தளபாடப் பூச்சு"),
    [
        block("furniture-painting-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 132,
            source_note="Printed audio track 235; no playable recording was supplied or found.",
            illustration=illustration("conversation/furniture-painting-dialogue.webp", "Printed page 132 conversation between Jinsu and Madhu about spray-painting furniture and finishing chairs with varnish."),
            audio={"track": 235, "status": "unavailable", "note": AUDIO_NOTE},
            dialogue=[
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("마두 씨, 반장님께서 뭐라고 하셨어요?", "Madhu, what did the banjangnim say?", learnerTamil="மாது, மேற்பார்வையாளர் என்ன சொன்னார்?")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("오늘까지 도색 작업을 끝낼 수 있느냐고 물으셨어요. 야근을 해야 될 것 같아요.", "He asked if we could finish the painting work by today. I think we’ll need to work overtime.", learnerTamil="இன்றைக்குள் வண்ணம் பூசும் வேலையை முடிக்க முடியுமா என்று கேட்டார். கூடுதல் நேரம் வேலை செய்ய வேண்டியிருக்கும் போலிருக்கிறது.")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("이건 스프레이로 도색하는 거라서 오래 안 걸릴 거예요.", "This is spray painting, so it won’t take too long.", learnerTamil="இது ஸ்ப்ரே மூலம் வண்ணம் பூசுவது என்பதால் அதிக நேரம் எடுக்காது.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("그거 말고 의자도 있잖아요. 그것도 도색까지 하려면 시간이 꽤 걸릴 것 같은데요.", "But we also have the chairs. It might take some time to finish painting those too.", learnerTamil="அது மட்டுமல்ல, நாற்காலிகளும் இருக்கின்றன. அவற்றுக்கும் வண்ணம் பூச நேரம் ஆகும் போலிருக்கிறது.")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("그건 바니시로 마감재만 바르면 되는 거라서 젯소나 페인트 작업을 할 필요가 없어요.", "For those we just need to apply varnish for the finish, so there’s no need for primer or paint.", learnerTamil="அவற்றுக்கு வார்னிஷ் இறுதிப் பூச்சாகப் பூசினால் போதும்; ஜெஸ்ஸோ அல்லது பெயிண்ட் பூச வேண்டியதில்லை.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("그럼 퇴근 시간 전에 다 끝낼 수 있겠네요. 어서 시작합시다.", "Then we can finish everything before the end of the day. Let’s quickly get started.", learnerTamil="அப்படியானால் வேலை முடியும் நேரத்திற்கு முன் எல்லாவற்றையும் முடிக்கலாம். விரைவாகத் தொடங்குவோம்.")]},
            ]),
        block("furniture-painting-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 132,
            illustration=illustration("practice/furniture-painting-answer-me.webp", "Printed page 132 two unanswered comprehension questions about the foreman's request and painting chairs."),
            activities=[activity("furniture-painting-comprehension", "open-response",
                text("대화 내용을 생각하며 대답해 보세요.", "Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("furniture-painting-question-1", text("반장님은 마두 씨에게 뭐라고 했어요?", "What did the banjangnim say to Madhu?", learnerTamil="மேற்பார்வையாளர் மாதுவிடம் என்ன சொன்னார்?")),
                    question("furniture-painting-question-2", text("의자 도색은 무엇으로 해요?", "What is used to paint the chairs?", learnerTamil="நாற்காலிகளுக்கு வண்ணம் பூச எதைப் பயன்படுத்துகிறார்கள்?")),
                ],
                note="Both printed comprehension questions remain unanswered." )]),
        block("furniture-painting-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 132,
            illustration=illustration("practice/furniture-painting-speaking.webp", "Printed page 132 completed reported-question example and two speaking cue sets about preparing and painting furniture."),
            examples=[text("가: 반장님이 뭐라고 하셨어요?\n나: 도색 준비를 마쳤느냐고 하셨어요.\n가: 이제 페인트만 섞으면 돼요.\n나: 그럼 제가 붓하고 롤러를 가져올게요.", learnerEnglish="A: What did the foreman say?\nB: He asked whether we had finished preparing to paint.\nA: Now we just need to mix the paint.\nB: Then I’ll bring the brush and roller.", learnerTamil="அ: மேற்பார்வையாளர் என்ன சொன்னார்?\nஆ: வண்ணம் பூசுவதற்கான தயாரிப்பை முடித்துவிட்டோமா என்று கேட்டார்.\nஅ: இப்போது பெயிண்டை மட்டும் கலக்க வேண்டும்.\nஆ: அப்படியானால் தூரிகையையும் உருளைத் தூரிகையையும் கொண்டு வருகிறேன்.")],
            activities=[activity("furniture-painting-speaking-cues", "speaking",
                text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("도색 준비를 마쳤다 · 페인트를 섞다 · 붓하고 롤러를 가져오다", learnerEnglish="finish painting preparations · mix the paint · bring a brush and roller", learnerTamil="வண்ணம் பூசுவதற்கான தயாரிப்பை முடித்தல் · பெயிண்டைக் கலத்தல் · தூரிகையையும் உருளைத் தூரிகையையும் கொண்டு வருதல்"),
                    text("도장 작업을 끝냈다 · 젯소를 말리다 · 열풍기를 가져오다", learnerEnglish="finish the coating work · dry the gesso · bring the hot air fan", learnerTamil="பூச்சு வேலையை முடித்தல் · ஜெஸ்ஸோவை உலர்த்தல் · வெப்பக் காற்று விசிறியைக் கொண்டு வருதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts." )]),
        block("useful-expression-extremely-busy", "useful-expression", text("눈코 뜰 새 없이 바빠요.", "I’m extremely busy.", learnerTamil="கண்ணிமைக்கக்கூட நேரமில்லாமல் மிகவும் பிஸியாக இருக்கிறேன்."), 7, 132,
            source_note="Printed audio track 236; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/extremely-busy.webp", "Printed page 132 useful expression 눈코 뜰 새 없이 바빠요, meaning ‘I’m extremely busy,’ with a short question-and-answer example."),
            audio={"track": 236, "status": "unavailable", "note": AUDIO_NOTE},
            examples=[
                text("가: 요즘도 일이 많아요?", "Are you still busy these days?", learnerTamil="அ: இப்போதும் வேலை அதிகமாக இருக்கிறதா?"),
                text("나: 네, 눈코 뜰 새 없이 바빠요.", "Yes, I’m extremely busy.", learnerTamil="ஆ: ஆம், கண்ணிமைக்கக்கூட நேரமில்லாமல் மிகவும் பிஸியாக இருக்கிறேன்."),
            ]),
    ]))

culture_paragraphs = [
    text(
        "빌트인 가구는 주택이나 건물의 특정한 실내 공간에 딱 맞게 제작되어 내장되는 ‘붙박이 가구’를 말합니다. 옷장, 수납장, 장식장, 책장 등이 주로 빌트인으로 설치됩니다. 빌트인 가구는 사용자의 취향 및 공간의 특징에 맞추어 설계되기 때문에 공간을 효율적으로 활용할 수 있게 해 준다는 장점이 있습니다. 또한 벽이나 바닥에 고정되어 있어 일반 가구보다 견고하고 안정적입니다.",
        "Built-in furniture refers to custom-fit furniture that is designed to be installed and integrated into specific indoor spaces within a house or building. Examples include closets, storage cabinets, display cabinets, and bookshelves. Built-in furniture is tailored to match the user’s preferences and the characteristics of the space, offering the advantage of efficient space utilization. Additionally, as it is fixed to the walls or floors it is generally more robust and stable than freestanding furniture.",
        learnerTamil="வீடு அல்லது கட்டிடத்தின் குறிப்பிட்ட உட்புற இடத்திற்கேற்ப தயாரித்து பொருத்தப்படும் ‘உள்ளமைக்கப்பட்ட தளபாடம்’ என்பதே built-in furniture ஆகும். அலமாரிகள், சேமிப்புப் பெட்டிகள், காட்சிப் பெட்டிகள், புத்தக அலமாரிகள் ஆகியவை பொதுவாக இவ்வாறு பொருத்தப்படுகின்றன. பயனரின் விருப்பத்திற்கும் இடத்தின் தன்மைக்கும் ஏற்ப வடிவமைக்கப்படுவதால் இடத்தைத் திறமையாகப் பயன்படுத்தலாம். சுவர் அல்லது தரையில் பொருத்தப்பட்டிருப்பதால் தனியாக வைக்கப்படும் தளபாடங்களை விட உறுதியானதும் நிலையானதுமாக இருக்கும்.",
    ),
    text(
        "그러나 빌트인 가구는 설치와 철거에 비용이 많이 들고, 디자인 트렌드가 바뀌거나 더 이상 필요하지 않아도 쉽게 교체하거나 철거하기 어렵다는 단점이 있습니다.",
        "However, built-in furniture has the drawback of being costly to install and remove. Additionally, it is not easy to replace or dismantle if design trends change or if it is no longer needed.",
        learnerTamil="ஆனால் உள்ளமைக்கப்பட்ட தளபாடங்களை நிறுவவும் அகற்றவும் அதிகச் செலவாகும். வடிவமைப்புப் போக்குகள் மாறினாலும் அல்லது அவை தேவையில்லாமல் போனாலும் எளிதில் மாற்றவோ அகற்றவோ முடியாது என்பது ஒரு குறையாகும்.",
    ),
    text(
        "이러한 단점에도 불구하고 고품질의 빌트인 가구는 실내 인테리어와 조화를 이루며 깔끔하고 현대적인 느낌을 주기 때문에 더욱 인기가 많아지고 있습니다. 최근에 지은 아파트에 고급스럽고 실용적인 빌트인 가구가 많이 설치되고 있는 것도 이 때문입니다. 또한, 최근에는 가구뿐만 아니라 에어컨, 전기 오븐, 식기 세척기 등의 가전제품도 빌트인으로 제공되어 더욱 편리하고 세련된 공간을 제공하고 있습니다.",
        "Despite these drawbacks, high-quality built-in furniture is becoming increasingly popular because it harmonizes with interior design and provides a clean and modern look. This is why many newly-built apartments feature luxurious and practical built-in furniture. Not just furniture, but also appliances like air conditioners, electric ovens, and dishwashers are being offered as built-in options, providing even more convenience and sophistication to a space.",
        learnerTamil="இந்தக் குறைகள் இருந்தாலும், உயர்தர உள்ளமைக்கப்பட்ட தளபாடங்கள் உட்புற வடிவமைப்புடன் ஒத்துப்பட்டு நேர்த்தியான நவீன தோற்றத்தைத் தருவதால் அதிகம் பிரபலமாகின்றன. புதிதாகக் கட்டப்படும் பல குடியிருப்புகளில் ஆடம்பரமானதும் பயனுள்ளதுமான உள்ளமைக்கப்பட்ட தளபாடங்கள் பொருத்தப்படுவதும் இதற்காகத்தான். தளபாடங்கள் மட்டுமல்லாமல் குளிர்சாதனப் பெட்டி, மின்சார ஓவன், பாத்திரம் கழுவும் இயந்திரம் போன்ற வீட்டு உபகரணங்களும் உள்ளமைக்கப்பட்ட வகையில் வழங்கப்படுவதால் இடம் மேலும் வசதியாகவும் நவீனமாகவும் அமைகிறது.",
    ),
]

pages.append(page(8, 133,
    text("문화와 정보 · 빌트인 가구", "CULTURE & INFORMATION · Built-in Furniture", learnerTamil="கலாச்சாரமும் தகவலும் · உள்ளமைக்கப்பட்ட தளபாடங்கள்"),
    [
        block("built-in-furniture-culture", "culture", text("빌트인 가구", "Built-in Furniture", learnerTamil="உள்ளமைக்கப்பட்ட தளபாடங்கள்"), 8, 133,
            illustration=illustration("culture/built-in-furniture.webp", "Printed page 133 article on the meaning, benefits, drawbacks, and growing popularity of built-in furniture and appliances."),
            paragraphs=culture_paragraphs),
        block("furniture-making-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 133,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 133 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["furniture-sanding-tasks", "furniture-painting-conversations", "reported-questions"],
            paragraphs=[
                text("가구 연마 작업에 대해 말할 수 있다.", "I can talk about furniture sanding tasks.", learnerTamil="தளபாடத்தைத் தேய்க்கும் பணிகளைப் பற்றிப் பேச முடியும்."),
                text("가구 도장 작업에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about furniture painting tasks.", learnerTamil="தளபாடப் பூச்சு வேலைகளைப் பற்றி கேட்டு பதிலளிக்க முடியும்."),
                text("질문을 전달하는 표현을 사용할 수 있다.", "I can use expressions to relay questions.", learnerTamil="கேள்விகளை எடுத்துரைக்கும் சொற்றொடர்களைப் பயன்படுத்த முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("원목을 재단해요.", learnerEnglish="Cutting hardwood.", learnerTamil="மரக்கட்டையை வெட்டுதல்."),
        options=[
            option("reading-question-1-option-1", english="① Sanding a piece of wood with a power tool.", tamil="① மின்கருவியால் மரத்தைத் தேய்த்தல்."),
            option("reading-question-1-option-2", english="② Measuring the length of a board.", tamil="② மரப்பலகையின் நீளத்தை அளவிடுதல்."),
            option("reading-question-1-option-3", english="③ Chiseling a piece of wood.", tamil="③ மரத்தில் உளியால் வெட்டுதல்."),
            option("reading-question-1-option-4", english="④ Smoothing a wooden board by hand.", tamil="④ மரப்பலகையை கையால் மென்மையாக்குதல்."),
        ]),
    question("reading-question-2",
        text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence in which the underlined part is correct.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-2-option-1", "① 작업장이 어디 있자고 했어요.", "① They asked where the workplace was.", "① வேலை இடம் எங்கே இருக்கிறது என்று கேட்டார்கள்."),
            option("reading-question-2-option-2", "② 언제 퇴근을 했느냐고 했어요.", "② They asked when I got off work.", "② நான் எப்போது வேலை முடித்தேன் என்று கேட்டார்கள்."),
            option("reading-question-2-option-3", "③ 뭘로 먼지를 털었다고 했어요.", "③ They said they brushed off the dust with something.", "③ எதையோ கொண்டு தூசியைத் தட்டினார்கள் என்று சொன்னார்கள்."),
            option("reading-question-2-option-4", "④ 몇 시에 점심을 먹으라고 했어요.", "④ They told someone what time to eat lunch.", "④ மதிய உணவை எந்த நேரத்தில் சாப்பிட வேண்டும் என்று சொன்னார்கள்."),
        ]),
    question("reading-question-3",
        text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="வெற்றிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("목재에 홈이 있어서 퍼티로 홈을 ____________________.", learnerEnglish="There is a groove in the lumber, so fill the groove with putty ____________________.", learnerTamil="மரப்பொருளில் பள்ளம் இருப்பதால், புட்டியால் அந்தப் பள்ளத்தை ____________________." )],
        options=[
            option("reading-question-3-option-1", "① 팠어요", "① dug", "① தோண்டினேன்"),
            option("reading-question-3-option-2", "② 메웠어요", "② filled", "② நிரப்பினேன்"),
            option("reading-question-3-option-3", "③ 뚫었어요", "③ drilled through", "③ துளைத்தேன்"),
            option("reading-question-3-option-4", "④ 만들었어요", "④ made", "④ செய்தேன்"),
        ]),
    question("reading-question-4",
        text("다음은 무엇에 대한 설명입니까?", learnerEnglish="What is the following an explanation of?", learnerTamil="பின்வருவது எதைப் பற்றிய விளக்கம்?"),
        stimulus=[text("재단을 마친 목재에 젯소를 발라 페인트 색깔이 더 선명하게 보이도록 하는 작업입니다.", learnerEnglish="This is the process of applying gesso to cut lumber so that the paint color looks more vivid.", learnerTamil="வெட்டிய மரப்பொருளில் ஜெஸ்ஸோவைப் பூசி, பெயிண்ட் நிறம் மேலும் தெளிவாகத் தெரியச் செய்யும் வேலை இது.")],
        options=[
            option("reading-question-4-option-1", "① 도장 작업", "① painting/coating work", "① பூச்சு வேலை"),
            option("reading-question-4-option-2", "② 연마 작업", "② sanding work", "② தேய்த்தல் வேலை"),
            option("reading-question-4-option-3", "③ 선반 작업", "③ lathe work", "③ கடைசல் இயந்திர வேலை"),
            option("reading-question-4-option-4", "④ 포장 작업", "④ packaging work", "④ பொதியிடும் வேலை"),
        ]),
    question("reading-question-5",
        text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the text and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        stimulus=[text("빌트인 가구는 특정 공간에 맞추어 제작된 가구로 옷장과 수납장, 책장 등이 있습니다. 공간을 효율적으로 활용할 수는 있지만 설치와 철거 비용이 많이 들고 교체가 어렵다는 단점이 있습니다. 이러한 단점에도 불구하고 최근에는 인기가 많아져서 가전제품도 빌트인으로 제작되고 있습니다.", learnerEnglish="Built-in furniture is made to fit a specific space and includes closets, storage cabinets, and bookshelves. Although it makes efficient use of space, installation and removal are costly and it is difficult to replace. Despite these disadvantages, it has recently become popular, and home appliances are also being made as built-in units.", learnerTamil="உள்ளமைக்கப்பட்ட தளபாடங்கள் குறிப்பிட்ட இடத்திற்கேற்ப தயாரிக்கப்படுகின்றன; அவற்றில் அலமாரி, சேமிப்புப் பெட்டி, புத்தக அலமாரி போன்றவை அடங்கும். இடத்தைத் திறமையாகப் பயன்படுத்தினாலும், நிறுவவும் அகற்றவும் அதிகச் செலவாகும்; மாற்றுவதும் கடினம். இந்தக் குறைகள் இருந்தபோதும், சமீபத்தில் இவை பிரபலமடைந்து வீட்டு உபகரணங்களும் உள்ளமைக்கப்பட்ட வகையில் தயாரிக்கப்படுகின்றன.")],
        options=[
            option("reading-question-5-option-1", "① 빌트인 가구는 설치하기가 쉽습니다.", "① Built-in furniture is easy to install.", "① உள்ளமைக்கப்பட்ட தளபாடங்களை நிறுவுவது எளிது."),
            option("reading-question-5-option-2", "② 빌트인 가구는 쉽게 교체할 수 있습니다.", "② Built-in furniture can be replaced easily.", "② உள்ளமைக்கப்பட்ட தளபாடங்களை எளிதாக மாற்றலாம்."),
            option("reading-question-5-option-3", "③ 빌트인 가구는 요즘 별로 인기가 없습니다.", "③ Built-in furniture is not very popular these days.", "③ இந்நாள்களில் உள்ளமைக்கப்பட்ட தளபாடங்கள் அவ்வளவாகப் பிரபலமில்லை."),
            option("reading-question-5-option-4", "④ 빌트인 가구는 공간을 효율적으로 사용하게 해 줍니다.", "④ Built-in furniture helps use space efficiently.", "④ உள்ளமைக்கப்பட்ட தளபாடங்கள் இடத்தைத் திறமையாகப் பயன்படுத்த உதவுகின்றன."),
        ]),
]
pages.append(page(9, 134,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசித்தல் · EPS-TOPIK"), 9, 134,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 134 EPS-TOPIK reading section with five unanswered questions, all picture choices, and the built-in furniture passage."),
            paragraphs=[text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following.", learnerTamil="பின்வருவனவற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்.")],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The picture choices and underlined portions are preserved in the page illustration; no option is selected." )]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① Sprinkling water on a piece of wood.", tamil="① மரத்தில் நீரைத் தெளித்தல்."),
            option("listening-question-1-option-2", english="② Drilling into a board with a power tool.", tamil="② மின்கருவியால் பலகையில் துளையிடுதல்."),
            option("listening-question-1-option-3", english="③ Applying paint to a wooden surface.", tamil="③ மரப்பரப்பில் பெயிண்ட் பூசுதல்."),
            option("listening-question-1-option-4", english="④ Filling a groove in the wood with putty.", tamil="④ மரப்பள்ளத்தைப் புட்டியால் நிரப்புதல்."),
        ]),
    question("listening-question-2",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 네, 그라인더가 있어요.", "① Yes, there is a grinder.", "① ஆம், அரைக்கும் கருவி இருக்கிறது."),
            option("listening-question-2-option-2", "② 네, 그라인더를 써 봤어요.", "② Yes, I have tried using a grinder.", "② ஆம், அரைக்கும் கருவியைப் பயன்படுத்திப் பார்த்திருக்கிறேன்."),
            option("listening-question-2-option-3", "③ 아니요, 그라인더가 잘 돼요.", "③ No, the grinder works well.", "③ இல்லை, அரைக்கும் கருவி நன்றாக வேலை செய்கிறது."),
            option("listening-question-2-option-4", "④ 아니요, 그라인더가 가벼워요.", "④ No, the grinder is light.", "④ இல்லை, அரைக்கும் கருவி எடை குறைவானது."),
        ]),
    question("listening-question-3",
        text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the answer that fits the question.", learnerTamil="கேட்டு வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-3-option-1", "① 두 통 있어요.", "① There are two cans.", "① இரண்டு டப்பாக்கள் உள்ளன."),
            option("listening-question-3-option-2", "② 창고에 있어요.", "② It is in the storage room.", "② அது கிடங்கில் உள்ளது."),
            option("listening-question-3-option-3", "③ 지금 바르고 있어요.", "③ I am applying it now.", "③ இப்போது அதைப் பூசிக்கொண்டிருக்கிறேன்."),
            option("listening-question-3-option-4", "④ 아궁 씨한테 있어요.", "④ Agung has it.", "④ அது அகுங் வசம் உள்ளது."),
        ]),
    question("listening-question-4",
        text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 알겠어요. 그렇게 할게요.", "① Okay. I’ll do that.", "① சரி. அப்படியே செய்கிறேன்."),
            option("listening-question-4-option-2", "② 알겠어요. 거의 다 되어 가요.", "② Okay. It is almost done.", "② சரி. கிட்டத்தட்ட முடிந்துவிட்டது."),
            option("listening-question-4-option-3", "③ 좋아요. 지금 작업 중이에요.", "③ Good. I am working on it now.", "③ நல்லது. இப்போது வேலை செய்துகொண்டிருக்கிறேன்."),
            option("listening-question-4-option-4", "④ 좋아요. 작업을 빨리 끝낼게요.", "④ Good. I’ll finish the work quickly.", "④ நல்லது. வேலையை விரைவாக முடிக்கிறேன்."),
        ]),
    question("listening-question-5",
        text("여자는 왜 창고에 갑니까?", learnerEnglish="Why is the woman going to the storage room?", learnerTamil="பெண் ஏன் கிடங்குக்குச் செல்கிறார்?"),
        options=[
            option("listening-question-5-option-1", "① 페인트를 갖다 놓으려고", "① To put away the paint.", "① பெயிண்டை அங்கே வைக்க."),
            option("listening-question-5-option-2", "② 페인트를 가져오려고", "② To bring the paint.", "② பெயிண்டைக் கொண்டு வர."),
            option("listening-question-5-option-3", "③ 작업 도구를 갖다 놓으려고", "③ To put away the work tools.", "③ வேலைக் கருவிகளை அங்கே வைக்க."),
            option("listening-question-5-option-4", "④ 작업 도구를 가져오려고", "④ To bring the work tools.", "④ வேலைக் கருவிகளைக் கொண்டு வர."),
        ]),
]

listening_script = [
    text("1. 남: 오후에는 무슨 작업을 해야 돼요?\n여: 도색 작업을 해야 돼요.", learnerEnglish="1. Man: What work do we have to do in the afternoon?\nWoman: We have to do painting work.", learnerTamil="1. ஆண்: பிற்பகலில் என்ன வேலை செய்ய வேண்டும்?\nபெண்: வண்ணம் பூசும் வேலையைச் செய்ய வேண்டும்."),
    text("2. 남: 그라인더를 사용해 봤어요?", learnerEnglish="2. Man: Have you tried using a grinder?", learnerTamil="2. ஆண்: அரைக்கும் கருவியைப் பயன்படுத்திப் பார்த்திருக்கிறீர்களா?"),
    text("3. 여: 페인트가 얼마나 있어요?", learnerEnglish="3. Woman: How much paint is there?", learnerTamil="3. பெண்: எவ்வளவு பெயிண்ட் இருக்கிறது?"),
    text("4. 남: 마스크 꼭 쓰고 스프레이를 뿌리세요.", learnerEnglish="4. Man: Be sure to wear a mask and spray it.", learnerTamil="4. ஆண்: முகக்கவசம் அணிந்துகொண்டு ஸ்ப்ரே செய்யுங்கள்."),
    text("5. 여: 작업한 후에 뚜껑을 안 닫아 둬서 페인트가 좀 굳었어요.\n남: 한번 봐요. 아, 너무 굳어서 새 페인트를 가져와야겠네요.\n여: 제가 창고에 가서 가져올게요. 빨간색 한 통이랑 흰색 한 통 가져오면 되죠?\n남: 네, 그러면 될 것 같아요. 전 작업 도구를 준비해 놓을게요.", learnerEnglish="5. Woman: I left the lid open after working, so the paint has hardened a little.\nMan: Let me see. Oh, it is too hard, so we’ll have to get new paint.\nWoman: I’ll go to the storage room and get it. I should bring one can of red and one can of white, right?\nMan: Yes, that should do. I’ll get the work tools ready.", learnerTamil="5. பெண்: வேலை செய்த பிறகு மூடியை மூடாமல் விட்டதால் பெயிண்ட் கொஞ்சம் கெட்டியாகிவிட்டது.\nஆண்: பார்க்கிறேன். ஆ, இது மிகவும் கெட்டியாகிவிட்டது; புதிய பெயிண்ட் கொண்டு வர வேண்டும்.\nபெண்: நான் கிடங்குக்குச் சென்று கொண்டு வருகிறேன். ஒரு டப்பா சிவப்பும் ஒரு டப்பா வெள்ளையும் கொண்டு வந்தால் சரிதானே?\nஆண்: ஆம், அதுவே போதும். நான் வேலைக் கருவிகளைத் தயாராக வைக்கிறேன்."),
]
pages.append(page(10, 135,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 135,
            source_note="Printed audio track 237; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 135 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio={"track": 237, "status": "unavailable", "note": AUDIO_NOTE},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you hear.", learnerTamil="கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="[2–3] Listen and choose the answer that fits each question.", learnerTamil="[2–3] கேட்டு ஒவ்வொரு வினாவுக்கும் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
                text("여자는 왜 창고에 갑니까?", learnerEnglish="Why is the woman going to the storage room?", learnerTamil="பெண் ஏன் கிடங்குக்குச் செல்கிறார்?"),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are preserved in the page illustration; no response or substitute recording is provided." )]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 135,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 135 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 42,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 126–135. The sidecar preserves the opener and objectives, all 36 vocabulary entries from pages 127 and 130, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the built-in-furniture article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 233–237 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-42.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-42-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-42.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-42-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
