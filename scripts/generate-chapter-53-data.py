"""Generate Chapter 53 learner data and its verified source-book sidecar.

Run generate-chapter-53-assets.py against the supplied 53.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-53/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-53"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-24"
SOURCE_FILE = "53.pdf (user-provided source)"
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
            "src": "/images/chapter-53/" + rel,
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
    image_path = f"/images/chapter-53/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 237, 238, 240, and 241.
# The example on each sign card is the explanation printed under that sign, with its printed English.
# Tamil meanings, romanization, and the examples of the related words are supplementary learner support.
# When the last argument of vocab() is given, it holds the printed English gloss.
WARNING = "Warning Signs"
PROHIBITION = "Prohibition Signs"
SAFETY_RELATED = "Safety Words"

vocabulary_source = [
    vocab("일반 경고표지", "ilban gyeonggopyoji", "பொது எச்சரிக்கை அடையாளம்.", "general warning sign", WARNING, 237,
          "위험한 곳이니까 조심하세요.", "Wiheomhan gosinikka josimhaseyo.", "ஆபத்தான இடம் என்பதால் கவனமாக இருங்கள்.", "Be careful as this place is dangerous.", "medium"),
    vocab("경고: 방사능 물질 또는 이온화 방사선", "gyeonggo: bangsaneung muljil ttoneun ionhwa bangsaseon", "எச்சரிக்கை: கதிரியக்கப் பொருட்கள் அல்லது அயனியாக்கும் கதிர்வீச்சு.", "warning: radioactive materials or ionizing radiation", WARNING, 237,
          "방사능이 나오는 물질이 있으니까 조심하세요.", "Bangsaneungi naoneun muljiri isseunikka josimhaseyo.", "கதிரியக்கம் வெளிவரும் பொருள் இருப்பதால் கவனமாக இருங்கள்.", "Be careful as there is radioactive material.", "hard"),
    vocab("경고: 바닥면 장애물", "gyeonggo: badangmyeon jangaemul", "எச்சரிக்கை: தரையில் தடைப்பொருள்.", "warning: obstacle on floor", WARNING, 237,
          "바닥에 장애물이 있으니까 조심하세요.", "Badage jangaemuri isseunikka josimhaseyo.", "தரையில் தடைப்பொருட்கள் இருப்பதால் கவனமாக இருங்கள்.", "Be careful as there are obstacles on the floor.", "medium"),
    vocab("경고: 추락", "gyeonggo: churak", "எச்சரிக்கை: உயரத்திலிருந்து விழும் ஆபத்து.", "warning: fall", WARNING, 237,
          "떨어지면 허리나 머리를 다칠 수 있으니까 조심하세요.", "Tteoreojimyeon heorina meorireul dachil su isseunikka josimhaseyo.", "கீழே விழுந்தால் முதுகிலோ தலையிலோ காயம் ஏற்படலாம்; கவனமாக இருங்கள்.", "Be careful as you may hurt your back or head if you fall.", "medium"),
    vocab("경고: 전기", "gyeonggo: jeongi", "எச்சரிக்கை: மின்சாரம்.", "warning: electricity", WARNING, 237,
          "감전될 수 있으니까 조심하세요.", "Gamjeondoel su isseunikka josimhaseyo.", "மின்சாரம் தாக்கலாம்; கவனமாக இருங்கள்.", "Be careful as you can get electrocuted."),
    vocab("경고: 미끄러운 표면", "gyeonggo: mikkeureoun pyomyeon", "எச்சரிக்கை: வழுக்கும் மேற்பரப்பு.", "warning: slippery surface", WARNING, 237,
          "바닥이 미끄러우니까 조심하세요.", "Badagi mikkeureounikka josimhaseyo.", "தரை வழுக்கும் என்பதால் கவனமாக இருங்கள்.", "Be careful as the floor is slippery."),
    vocab("경고: 생물학적 위해", "gyeonggo: saengmulhakjeok wihae", "எச்சரிக்கை: உயிரியல் ஆபத்து.", "warning: biological hazard", WARNING, 237,
          "생물에 있는 세균이나 바이러스가 유출될 수 있으니까 조심하세요.", "Saengmure inneun segyunina baireoseuga yuchuldoel su isseunikka josimhaseyo.", "உயிரினங்களில் உள்ள பாக்டீரியாவோ வைரஸோ வெளியே பரவலாம்; கவனமாக இருங்கள்.", "Be careful as live bacteria or viruses may leak out.", "hard"),
    vocab("경고: 지게차와 산업용 운반기계", "gyeonggo: jigechawa saneomnyong unbangigye", "எச்சரிக்கை: ஃபோர்க்லிஃப்ட்டும் பிற தொழிற்சாலை வாகனங்களும்.", "warning: forklift trucks and other industrial vehicles", WARNING, 237,
          "지게차와 산업용 운반기계가 다니는 곳이니까 조심하세요.", "Jigechawa saneomnyong unbangigyega danineun gosinikka josimhaseyo.", "ஃபோர்க்லிஃப்ட்டும் தொழிற்சாலை வாகனங்களும் செல்லும் இடம் என்பதால் கவனமாக இருங்கள்.", "Be careful as there are forklifts and industrial equipment moving around.", "medium"),
    vocab("경고: 독성 물질", "gyeonggo: dokseong muljil", "எச்சரிக்கை: நச்சுப் பொருட்கள்.", "warning: toxic substances", WARNING, 237,
          "독성이 있는 물질이니까 조심하세요.", "Dokseongi inneun muljirinikka josimhaseyo.", "நச்சுத்தன்மை உள்ள பொருள் என்பதால் கவனமாக இருங்கள்.", "Be careful as there are toxic substances.", "medium"),
    vocab("경고: 뜨거운 표면", "gyeonggo: tteugeoun pyomyeon", "எச்சரிக்கை: சூடான மேற்பரப்பு.", "warning: hot surface", WARNING, 237,
          "표면이 뜨거우니까 조심하세요.", "Pyomyeoni tteugeounikka josimhaseyo.", "மேற்பரப்பு சூடாக இருப்பதால் கவனமாக இருங்கள்.", "Be careful as the surface is hot."),
    vocab("경고: 인화 물질", "gyeonggo: inhwa muljil", "எச்சரிக்கை: எளிதில் தீப்பிடிக்கும் பொருட்கள்.", "warning: flammable materials", WARNING, 238,
          "불이 붙을 수 있으니까 조심하세요.", "Buri buteul su isseunikka josimhaseyo.", "தீப்பிடிக்கலாம்; கவனமாக இருங்கள்.", "Be careful as this material could catch fire.", "medium"),
    vocab("경고: 낙하물", "gyeonggo: nakhamul", "எச்சரிக்கை: மேலிருந்து விழும் பொருட்கள்.", "warning: falling objects", WARNING, 238,
          "위에서 물체가 떨어질 수 있으니까 조심하세요.", "Wieseo mulchega tteoreojil su isseunikka josimhaseyo.", "மேலிருந்து பொருட்கள் விழலாம்; கவனமாக இருங்கள்.", "Be careful as objects may fall from above.", "medium"),
    vocab("미끄럽다", "mikkeureopda", "வழுக்கலாக இருத்தல்.", "to be slippery", SAFETY_RELATED, 238,
          "비가 와서 길이 미끄러워요.", "Biga waseo giri mikkeureowoyo.", "மழை பெய்ததால் சாலை வழுக்கலாக இருக்கிறது.", "The road is slippery because it rained."),
    vocab("그냥", "geunyang", "வெறும்; சும்மா.", "just", SAFETY_RELATED, 238,
          "이건 그냥 물이에요.", "Igeon geunyang murieyo.", "இது வெறும் தண்ணீர்தான்.", "This is just water."),
    vocab("위험하다", "wiheomhada", "ஆபத்தாக இருத்தல்.", "to be dangerous", SAFETY_RELATED, 238,
          "그 기계는 위험해요.", "Geu gigyeneun wiheomhaeyo.", "அந்த இயந்திரம் ஆபத்தானது.", "That machine is dangerous."),
    vocab("상황", "sanghwang", "சூழ்நிலை.", "situation", SAFETY_RELATED, 238,
          "위험한 상황에서는 작업을 멈추세요.", "Wiheomhan sanghwangeseoneun jageobeul meomchuseyo.", "ஆபத்தான சூழ்நிலையில் வேலையை நிறுத்துங்கள்.", "Stop working in a dangerous situation.", "medium"),
    vocab("알리다", "allida", "தெரிவித்தல்; அறிவித்தல்.", "to notify", SAFETY_RELATED, 238,
          "사고가 나면 바로 반장님께 알리세요.", "Sagoga namyeon baro banjangnimkke alliseyo.", "விபத்து நடந்தால் உடனே மேற்பார்வையாளருக்குத் தெரிவியுங்கள்.", "If there is an accident, notify the foreman right away."),
    vocab("취급하다", "chwigeuphada", "கையாளுதல்.", "to handle", SAFETY_RELATED, 238,
          "유리는 조심해서 취급하세요.", "Yurineun josimhaeseo chwigeuphaseyo.", "கண்ணாடியைக் கவனமாகக் கையாளுங்கள்.", "Handle glass carefully.", "medium"),
    vocab("데다", "deda", "சூடு பட்டுக் காயமடைதல்.", "to get burned", SAFETY_RELATED, 238,
          "뜨거운 물에 손을 데었어요.", "Tteugeoun mure soneul deeosseoyo.", "சூடான நீர் பட்டுக் கையில் தீக்காயம் ஏற்பட்டது.", "I burned my hand with hot water.", "medium"),
    vocab("일반적인 금지표지", "ilbanjeogin geumjipyoji", "பொதுத் தடை அடையாளம்.", "general prohibition sign", PROHIBITION, 240,
          "하지 마세요.", "Haji maseyo.", "செய்யாதீர்கள்.", "Do not carry out action.", "medium", "General prohibition sign"),
    vocab("금연(담배를 피우지 마시오)", "geumyeon (dambaereul piuji masio)", "புகைபிடிக்கத் தடை.", "no smoking", PROHIBITION, 240,
          "담배를 피우지 마세요.", "Dambaereul piuji maseyo.", "சிகரெட் புகைக்காதீர்கள்.", "Do not smoke.", "easy", "No smoking"),
    vocab("착화 금지; 화재, 발화원과 발연 금지", "chakhwa geumji; hwajae, balhwawongwa baryeon geumji", "தீ மூட்டத் தடை; தீ, தீயை உண்டாக்கும் பொருட்கள், புகை ஆகியவற்றுக்குத் தடை.", "no ignition; fire, ignition sources, and smoke prohibited", PROHIBITION, 240,
          "불을 붙이지 마세요.", "Bureul buchiji maseyo.", "தீ மூட்டாதீர்கள்.", "Do not light a fire.", "hard", "No ignition; fire, ignition sources, and smoke prohibited"),
    vocab("통행 금지(통행하지 마시오)", "tonghaeng geumji (tonghaenghaji masio)", "இந்த வழியாகச் செல்லத் தடை.", "no passing through", PROHIBITION, 240,
          "지나가지 마세요.", "Jinagaji maseyo.", "இந்த வழியாகச் செல்லாதீர்கள்.", "Do not pass through.", "medium", "No thoroughfare"),
    vocab("장갑을 착용하지 마시오", "janggabeul chagyonghaji masio", "கையுறை அணியாதீர்கள்.", "do not wear gloves", PROHIBITION, 240,
          "장갑을 끼지 마세요.", "Janggabeul kkiji maseyo.", "கையுறை அணியாதீர்கள்.", "Do not wear gloves.", "medium", "Do not wear gloves"),
    vocab("물로 불을 끄지 마시오", "mullo bureul kkeuji masio", "தண்ணீரால் தீயை அணைக்காதீர்கள்.", "do not put out fire with water", PROHIBITION, 240,
          "물을 사용해서 불을 끄지 마세요.", "Mureul sayonghaeseo bureul kkeuji maseyo.", "தண்ணீரைப் பயன்படுத்தித் தீயை அணைக்காதீர்கள்.", "Do not use water to put out fire.", "easy", "Do not extinguish with water"),
    vocab("손을 넣지 마시오(손 삽입 금지)", "soneul neochi masio (son sabip geumji)", "கையை உள்ளே விடாதீர்கள்.", "do not put your hand in", PROHIBITION, 240,
          "기계나 물체의 안에 손을 넣지 마세요.", "Gigyena mulcheui ane soneul neochi maseyo.", "இயந்திரத்திற்குள்ளோ பொருளுக்குள்ளோ கையை விடாதீர்கள்.", "Do not reach your hand inside the machine or object.", "medium", "Do not insert hand"),
    vocab("지게차, 산업용 차량 접근 금지", "jigecha, saneomnyong charyang jeopgeun geumji", "ஃபோர்க்லிஃப்ட்டும் தொழிற்சாலை வாகனங்களும் வரத் தடை.", "forklift trucks and other industrial vehicles not allowed", PROHIBITION, 240,
          "지게차나 산업용 차량을 타고 다니지 마세요.", "Jigechana saneomnyong charyangeul tago daniji maseyo.", "ஃபோர்க்லிஃப்ட்டையோ தொழிற்சாலை வாகனத்தையோ ஓட்டிச் செல்லாதீர்கள்.", "Do not ride around on forklifts or industrial vehicles.", "medium", "Forklift truck and other industrial vehicle access prohibited"),
    vocab("스위치의 상태를 바꾸지 마시오", "seuwichiui sangtaereul bakkuji masio", "சுவிட்சின் நிலையை மாற்றாதீர்கள்.", "do not change the switch position", PROHIBITION, 240,
          "스위치의 현재 상태를 바꾸지 마세요.", "Seuwichiui hyeonjae sangtaereul bakkuji maseyo.", "சுவிட்ச் இப்போது இருக்கும் நிலையை மாற்றாதீர்கள்.", "Do not change the current state of the switch.", "medium", "Do not move the switch"),
    vocab("휴대용 그라인더에 사용하지 마시오", "hyudaeyong geuraindeoe sayonghaji masio", "இதைக் கையில் பிடிக்கும் அரைக்கும் மின்கருவியில் பயன்படுத்தாதீர்கள்.", "do not use with a hand-held grinder", PROHIBITION, 240,
          "휴대용 그라인더를 사용해서 작업하지 마세요.", "Hyudaeyong geuraindeoreul sayonghaeseo jageophaji maseyo.", "கையில் பிடிக்கும் அரைக்கும் மின்கருவியைப் பயன்படுத்தி வேலை செய்யாதீர்கள்.", "Do not use a portable grinder to work with this product.", "hard", "Do not use with hand-held grinding machine"),
    vocab("이 승강기를 승객용으로 사용하지 마시오", "i seunggangireul seunggaengnyongeuro sayonghaji masio", "இந்த மின்தூக்கியை ஆட்கள் செல்வதற்குப் பயன்படுத்தாதீர்கள்.", "do not use this lift for people", PROHIBITION, 240,
          "이 승강기에 타지 마세요.", "I seunggangie taji maseyo.", "இந்த மின்தூக்கியில் ஏறாதீர்கள்.", "Do not get on and ride this lift.", "hard", "Do not use this lift for people"),
    vocab("야외용 신발 금지", "yaoeyong sinbal geumji", "வெளியே அணியும் காலணிகளுக்குத் தடை.", "no outdoor shoes", PROHIBITION, 240,
          "밖에서 신는 신발을 신지 마세요.", "Bakkeseo sinneun sinbareul sinji maseyo.", "வெளியே அணியும் காலணிகளை அணியாதீர்கள்.", "Do not wear shoes that you wear outside.", "medium", "Outdoor footwear prohibited"),
    vocab("만지지 마시오", "manjiji masio", "தொடாதீர்கள்.", "do not touch", PROHIBITION, 241,
          "만지지 마세요.", "Manjiji maseyo.", "தொடாதீர்கள்.", "Do not touch.", "easy", "Do not touch"),
    vocab("기대지 마시오", "gidaeji masio", "சாயாதீர்கள்.", "no leaning", PROHIBITION, 241,
          "기대지 마세요.", "Gidaeji maseyo.", "சாயாதீர்கள்.", "Do not lean", "easy", "No leaning"),
    vocab("통로", "tongno", "நடைவழி; செல்லும் வழி.", "passage", SAFETY_RELATED, 241,
          "통로에 상자를 두지 마세요.", "Tongnoe sangjareul duji maseyo.", "நடைவழியில் பெட்டிகளை வைக்காதீர்கள்.", "Do not leave boxes in the passage."),
    vocab("지나가다", "jinagada", "கடந்து செல்லுதல்.", "to pass through", SAFETY_RELATED, 241,
          "통로가 좁아서 지나가기 힘들어요.", "Tongnoga jobaseo jinagagi himdeureoyo.", "நடைவழி குறுகலாக இருப்பதால் கடந்து செல்வது கடினம்.", "The passage is narrow, so it is hard to pass through."),
]

category_descriptions = {
    WARNING: "Twelve yellow warning signs from pages 237 and 238, each with the explanation printed under it.",
    PROHIBITION: "Fourteen red prohibition signs from pages 240 and 241. On a sign, -지 마시오 is the formal written form of -지 마세요.",
    SAFETY_RELATED: "Nine useful words printed in the blue strips on pages 238 and 241.",
}
categories = list(category_descriptions)
category_tags = {
    WARNING: "warning-signs",
    PROHIBITION: "prohibition-signs",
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
        "id": f"ch53-v{item_index:03d}",
        "chapter": 53,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-53/vocabulary/items/ch53-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice" if category == SAFETY_RELATED else "textbook",
        },
        "difficulty": difficulty,
        "tags": ["chapter-53", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "result-of-my-action-atdeoni",
        "koreanPattern": "-았더니/었더니",
        "tamilTitle": "நான் செய்ததும் நடந்தது: ‘…செய்தேன்; அதனால்/அப்போது…’",
        "beginnerSummaryTamil": "பேசுபவர் தானே செய்த ஒரு செயல் பின்னால் நடந்த நிலைமைக்குப் பின்னணியாகவோ காரணமாகவோ இருந்தது என்று சொல்ல, வினைச்சொல்லுடன் -았더니/었더니 சேர்க்கப்படுகிறது. முதல் பகுதியில் நான் செய்தது வரும்; இரண்டாம் பகுதியில் அதற்குப் பிறகு நான் கண்டது அல்லது நடந்த விளைவு வரும்.",
        "rules": [
            {
                "titleTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ",
                "formula": "ㅏ, ㅗ → -았더니 · 가다 → 갔더니",
                "explanationTamil": "இறந்தகால வடிவமான 갔- உடன் 더니 சேர்ந்தது என்று நினைவில் கொள்ளலாம்.",
            },
            {
                "titleTamil": "மற்ற உயிரெழுத்துகள்",
                "formula": "ㅓ, ㅜ, ㅣ… → -었더니 · 먹다 → 먹었더니",
                "explanationTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ, ㅗ அல்லாமல் வேறு எழுத்து என்றால் -었더니 சேர்க்கவும்.",
            },
            {
                "titleTamil": "-하다 வினைகள்",
                "formula": "-하다 → -했더니 · 전화하다 → 전화했더니",
                "explanationTamil": "하다 எப்போதும் 했더니 என்று மாறும்.",
            },
            {
                "titleTamil": "யார் செய்தார்?",
                "formula": "(내가) 휴게실에 갔더니 + 반장님이 계셨어요",
                "explanationTamil": "முதல் பகுதியின் செயலைப் பொதுவாகப் பேசுபவரே செய்திருப்பார். இரண்டாம் பகுதியில் வேறு ஒருவரோ, அங்கே கண்ட நிலைமையோ வரலாம்.",
            },
        ],
        "examples": [
            {
                "korean": "휴게실에 갔더니 반장님이 계셨어요.",
                "romanization": "Hyugesire gatdeoni banjangnimi gyesyeosseoyo.",
                "tamilMeaning": "ஓய்வறைக்குப் போனேன்; அங்கே மேற்பார்வையாளர் இருந்தார்.",
                "source": "textbook",
                "sourcePage": 238,
            },
            {
                "korean": "동료의 작업을 도와줬더니 밥을 사 줬어요.",
                "romanization": "Dongnyoui jageobeul dowajwotdeoni babeul sa jwosseoyo.",
                "tamilMeaning": "சக ஊழியரின் வேலைக்கு உதவினேன்; அதனால் அவர் எனக்குச் சாப்பாடு வாங்கிக் கொடுத்தார்.",
                "source": "textbook",
                "sourcePage": 238,
            },
            {
                "korean": "감기약을 먹었더니 졸려요.",
                "romanization": "Gamgiyageul meogeotdeoni jollyeoyo.",
                "tamilMeaning": "சளி மருந்து சாப்பிட்டதால் தூக்கம் வருகிறது.",
                "source": "textbook",
                "sourcePage": 238,
            },
        ],
        "tipTamil": "இரண்டாம் பகுதி ஏற்கெனவே நடந்ததையோ இப்போது உணர்வதையோ சொல்ல வேண்டும். ‘செய்யுங்கள்’ என்ற கட்டளையையோ ‘செய்வோம்’ என்ற அழைப்பையோ -았더니/었더니-க்குப் பின் சொல்ல முடியாது.",
        "sourcePages": [238],
    },
    {
        "id": "lasting-result-a-eo-itda",
        "koreanPattern": "-아/어 있다",
        "tamilTitle": "செயல் முடிந்து அதன் நிலை தொடர்தல்: ‘…ஆகி இருக்கிறது’",
        "beginnerSummaryTamil": "ஒரு செயல் முடிந்த பிறகும் அதன் விளைவு அப்படியே தொடர்கிறது என்று சொல்ல, செயப்படுபொருள் (을/를) எடுக்காத வினைச்சொல்லுடன் -아/어 있다 சேர்க்கப்படுகிறது. எடுத்துக்காட்டாக, 붙다 (ஒட்டுதல்) → 붙어 있다 (ஒட்டப்பட்டிருக்கிறது).",
        "rules": [
            {
                "titleTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ",
                "formula": "ㅏ, ㅗ → -아 있다 · 남다 → 남아 있다",
                "explanationTamil": "வேருடன் -아 சேர்த்து, இடைவெளி விட்டு 있다 எழுதவும்.",
            },
            {
                "titleTamil": "மற்ற உயிரெழுத்துகள்",
                "formula": "ㅓ, ㅜ, ㅣ… → -어 있다 · 붙다 → 붙어 있다",
                "explanationTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ, ㅗ அல்லாமல் வேறு எழுத்து என்றால் -어 있다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "-하다 வினைகள்",
                "formula": "-하다 → -해 있다 · 도착하다 → 도착해 있다",
                "explanationTamil": "하다 எப்போதும் 해 있다 என்று மாறும்.",
            },
            {
                "titleTamil": "பொருளை ஏற்கும் வினைகளுடன் சேராது",
                "formula": "작업장 문을 열어 있었어요. (X)",
                "explanationTamil": "열다 (திறத்தல்) பொருளை ஏற்கும் வினை என்பதால் -어 있다 சேராது. 열리다 (திறந்துகொள்ளுதல்) என்ற வினையுடன் ‘문이 열려 있어요’ என்று சொல்ல வேண்டும்.",
            },
        ],
        "examples": [
            {
                "korean": "재고가 아직 남아 있어요.",
                "romanization": "Jaegoga ajik nama isseoyo.",
                "tamilMeaning": "சரக்கு இருப்பு இன்னும் மீதம் இருக்கிறது.",
                "source": "textbook",
                "sourcePage": 241,
            },
            {
                "korean": "휴게실 문이 열려 있어요.",
                "romanization": "Hyugesil muni yeollyeo isseoyo.",
                "tamilMeaning": "ஓய்வறைக் கதவு திறந்திருக்கிறது.",
                "source": "textbook",
                "sourcePage": 241,
            },
            {
                "korean": "작업장에 붙어 있는 금지표지의 의미를 익히세요.",
                "romanization": "Jageopjange buteo inneun geumjipyojiui uimireul ikhiseyo.",
                "tamilMeaning": "பணியிடத்தில் ஒட்டப்பட்டிருக்கும் தடை அடையாளங்களின் பொருளைக் கற்றுக்கொள்ளுங்கள்.",
                "source": "textbook",
                "sourcePage": 241,
            },
        ],
        "tipTamil": "20-ஆம் பாடத்தின் -고 있다 ‘செய்துகொண்டிருக்கிறேன்’ என்று நடந்துகொண்டிருக்கும் செயலைச் சொல்கிறது. -아/어 있다 முடிந்த செயலின் நிலை தொடர்வதைச் சொல்கிறது.",
        "sourcePages": [241],
    },
]

source_limitations = [
    "Tracks 288, 289, 290, 291, and 292 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Both matching exercises, the conversation questions, the speaking prompts, the EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The seven related words on page 238 and the two on page 241 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "‘No thoroughfare’ (통행 금지) and a few other sign titles are kept as Textbook English, with clearer meanings added as learner support.",
    "The printed explanation under 휴대용 그라인더에 사용하지 마시오 on page 240 says not to work with a portable grinder, while the sign title says not to use the item with one. Both are kept as printed.",
    "The page 239 English spells 다린두 as ‘Thalindu’. No English name is printed for 칸, so ‘Khan’ is learner support.",
    "The fifteen prohibition signs on page 243 belong to the Culture & Information page. They appear in the source book and are not added to the flashcards.",
    "Tamil translations, romanization, grammar explanations, and the flashcard examples of the nine related words are supplementary learner support, not printed textbook content. The Korean and English examples on the 26 sign cards are the explanations printed under the signs.",
]

chapter_content = {
    "chapter": 53,
    "slug": "chapter-53",
    "title": "산업 안전 및 보건 표지",
    "englishTitle": "Industrial Safety and Health Signs",
    "description": "Learn the warning and prohibition signs used at Korean workplaces, say what happened after something you did with -았더니/었더니, describe a state that continues with -아/어 있다, and read about fifteen more prohibition signs.",
    "heroImage": "/images/chapter-53/hero-industrial-safety-and-health-signs.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "여기 붙어 있는 경고 표지는 무슨 의미예요?",
        "romanization": "Yeogi buteo inneun gyeonggo pyojineun museun uimiyeyo?",
        "tamilMeaning": "இங்கே ஒட்டப்பட்டிருக்கும் எச்சரிக்கை அடையாளத்தின் பொருள் என்ன?",
        "englishMeaning": "What does the warning sign posted here mean?",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 236–245",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 236–245. The source-book sidecar preserves the opener and objectives, the twelve warning signs on pages 237 and 238 and the fourteen prohibition signs on pages 240 and 241 with their printed explanations, both related-word strips, both unanswered matching exercises, both grammar explanations, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the fifteen prohibition signs on the page 243 culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(236, 246)),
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
CONNECT_ITEMS = text("관계있는 것끼리 연결하세요.", "Connect the related items.", learnerTamil="தொடர்புடையவற்றை இணைக்கவும்.")
STANDARD_NOTE = text("※ 산업표준심의회의 KS S ISO 7010:2019를 따라 제시하였습니다.", learnerEnglish="The signs are shown according to KS S ISO 7010:2019 of the Korean Industrial Standards Council.", learnerTamil="இந்த அடையாளங்கள் கொரியத் தொழில்துறைத் தர மன்றத்தின் KS S ISO 7010:2019 தரத்தின்படி காட்டப்பட்டுள்ளன.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch53-v{i:03d}" for i in range(first, last + 1)]


def printed_sign_boxes(first, last):
    """Pair each printed sign title with the explanation box printed under it."""
    boxes = []
    for item in vocabulary[first - 1:last]:
        example = item["exampleSentence"]
        boxes.append(text(
            f"{item['korean']}\n{example['korean']}",
            f"{item['sourceEnglish']}\n{example['englishMeaning']}",
            learnerTamil=f"{item['tamilMeaning']}\n{example['tamilMeaning']}",
        ))
    return boxes


pages = []
pages.append(page(1, 236,
    text("산업 안전 및 보건 표지", "Industrial Safety and Health Signs", learnerTamil="தொழில் பாதுகாப்பு மற்றும் சுகாதார அடையாளங்கள்"),
    [
        block("chapter-opening", "chapter-intro", text("산업 안전 및 보건 표지", "Industrial Safety and Health Signs", learnerTamil="தொழில் பாதுகாப்பு மற்றும் சுகாதார அடையாளங்கள்"), 1, 236,
            illustration=illustration("hero-industrial-safety-and-health-signs.webp", "Printed page 236 Chapter 53 opener showing a worker in a yellow hard hat facing a fence with a yellow triangle sign labeled 장애물 주의, plus two speech bubbles about the meaning of the sign."),
            paragraphs=[
                text("문법: -았더니/었더니 · -아/어 있다", learnerEnglish="Grammar: -았더니/었더니 · -아/어 있다", learnerTamil="இலக்கணம்: -았더니/었더니 · -아/어 있다"),
                text("경고 표지", "Warning Signs", learnerTamil="எச்சரிக்கை அடையாளங்கள்"),
                text("금지 표지 1", "Prohibition Signs 1", learnerTamil="தடை அடையாளங்கள் 1"),
                text("문화와 정보: 금지 표지 2", "Culture & Information: Prohibition Signs 2", learnerTamil="கலாச்சாரமும் தகவலும்: தடை அடையாளங்கள் 2"),
            ],
            examples=[
                text("여기 붙어 있는 경고 표지는 무슨 의미예요?", learnerEnglish="What does the warning sign posted here mean?", learnerTamil="இங்கே ஒட்டப்பட்டிருக்கும் எச்சரிக்கை அடையாளத்தின் பொருள் என்ன?"),
                text("바닥에 장애물이 있으니까 조심하라는 의미예요.", learnerEnglish="It means to be careful because there is an obstacle on the floor.", learnerTamil="தரையில் தடைப்பொருள் இருப்பதால் கவனமாக இருங்கள் என்று பொருள்."),
                text("장애물 주의", learnerEnglish="Sign in the photo: Caution, obstacle", learnerTamil="படத்தில் உள்ள அறிவிப்பு: தடைப்பொருள், கவனம்"),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 236,
            paragraphs=[
                text("경고 표지의 의미에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the meanings of warning signs.", learnerTamil="எச்சரிக்கை அடையாளங்களின் பொருள் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
                text("금지 표지의 의미에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the meanings of prohibition signs.", learnerTamil="தடை அடையாளங்களின் பொருள் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
            ]),
    ]))

pages.append(page(2, 237,
    text("어휘 1 · 경고 표지", "VOCABULARY 1 · Warning Signs", learnerTamil="சொற்கள் 1 · எச்சரிக்கை அடையாளங்கள்"),
    [
        block("warning-signs-vocabulary", "vocabulary", text("경고 표지", "Warning Signs", learnerTamil="எச்சரிக்கை அடையாளங்கள்"), 2, 237,
            source_note="Each sign is printed with its title and an explanation box. The first title is printed without a space, 경고표지.",
            illustration=illustration("vocabulary/warning-signs.webp", "Printed page 237 ten yellow triangle warning signs in two columns, each with a Korean and English title and an explanation box."),
            vocabularyIds=vocabulary_ids(1, 10),
            paragraphs=[STANDARD_NOTE],
            examples=printed_sign_boxes(1, 10)),
    ]))

pages.append(page(3, 238,
    text("어휘 1 · 문법 1 · -았더니/었더니", "VOCABULARY 1 · GRAMMAR 1 · -았더니/었더니", learnerTamil="சொற்கள் 1 · இலக்கணம் 1 · -았더니/었더니"),
    [
        block("more-warning-signs-vocabulary", "vocabulary", text("경고 표지", learnerEnglish="Warning signs, continued", learnerTamil="எச்சரிக்கை அடையாளங்கள் (தொடர்ச்சி)"), 3, 238,
            source_note="The two signs continue the page 237 vocabulary; no heading is printed above them on this page.",
            illustration=illustration("vocabulary/more-warning-signs.webp", "Printed page 238 two yellow triangle warning signs for flammable materials and falling objects, with a strip of seven related words below."),
            vocabularyIds=vocabulary_ids(11, 12),
            examples=printed_sign_boxes(11, 12)),
        block("warning-signs-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 3, 238,
            source_note="The blue strip below the signs contains seven related words.",
            vocabularyIds=vocabulary_ids(13, 19)),
        block("warning-signs-matching-practice", "activity", CONNECT_ITEMS, 3, 238,
            illustration=illustration("practice/warning-signs-matching.webp", "Printed page 238 four yellow triangle signs to match with four sentences; none is connected."),
            activities=[activity("warning-signs-matching", "matching", CONNECT_ITEMS,
                prompt_items=[
                    text(learnerEnglish="(1) Sign: a person with an arm up and objects above", learnerTamil="(1) அடையாளம்: கையை உயர்த்திய ஒருவரும், மேலே சில பொருட்களும்"),
                    text(learnerEnglish="(2) Sign: a zigzag arrow pointing down", learnerTamil="(2) அடையாளம்: கீழ்நோக்கிய வளைந்த அம்புக்குறி"),
                    text(learnerEnglish="(3) Sign: a person leaning back above a line", learnerTamil="(3) அடையாளம்: ஒரு கோட்டின் மேல் பின்பக்கம் சாயும் ஒருவர்"),
                    text(learnerEnglish="(4) Sign: three wavy lines above a bar", learnerTamil="(4) அடையாளம்: ஒரு பட்டையின் மேல் மூன்று அலைக் கோடுகள்"),
                    text("바닥이 미끄러워요.", learnerEnglish="The floor is slippery.", learnerTamil="தரை வழுக்கலாக இருக்கிறது."),
                    text("표면이 뜨거워요.", learnerEnglish="The surface is hot.", learnerTamil="மேற்பரப்பு சூடாக இருக்கிறது."),
                    text("전기가 흘러요.", learnerEnglish="Electricity is flowing.", learnerTamil="மின்சாரம் பாய்கிறது."),
                    text("위에서 물체가 떨어질 수 있어요.", learnerEnglish="Objects may fall from above.", learnerTamil="மேலிருந்து பொருட்கள் விழலாம்."),
                ],
                note="The four signs and four sentences are listed in source order. The signs are described for accessibility; no matching lines are drawn and no matches are assigned.")]),
        block("atdeoni-grammar", "grammar", text(korean="-았더니/었더니", learnerEnglish="Grammar: -았더니/었더니", learnerTamil="நான் செய்ததன் விளைவைச் சொல்லும் -았더니/었더니"), 3, 238,
            illustration=illustration("grammar/eotdeoni-pattern.webp", "Printed page 238 explanation of -았더니/었더니 in Korean and English, with a three-row table and three example sentences."),
            paragraphs=[
                text("‘-았더니/었더니’는 동사에 붙어 직접 한 어떤 일이 배경이나 원인이 되어 뒤의 상황이 펼쳐짐을 나타낸다.", "‘-았더니/었더니’ is attached to verbs to indicate that something the speaker did is the background or cause for the following situation.", learnerTamil="‘-았더니/었더니’ வினைச்சொல்லுடன் சேர்ந்து, பேசுபவர் தானே செய்த ஒரு செயல் பின்னணியாகவோ காரணமாகவோ அமைந்து, அடுத்த நிலைமை உருவானதைக் காட்டுகிறது."),
                text("ㅏ, ㅗ: -았더니 (가다 → 갔더니)\nㅓ, ㅜ, ㅣ…: -었더니 (먹다 → 먹었더니)\n-하다: -했더니 (전화하다 → 전화했더니)", learnerEnglish="Use -았더니 after ㅏ or ㅗ, -었더니 after ㅓ, ㅜ, ㅣ and other vowels, and -했더니 for -하다 verbs.", learnerTamil="ㅏ, ㅗ-க்குப் பின் -았더니; ㅓ, ㅜ, ㅣ போன்றவற்றுக்குப் பின் -었더니; -하다 இல் முடியும் வினைகளுக்கு -했더니."),
            ],
            examples=[
                text("휴게실에 갔더니 반장님이 계셨어요.", learnerEnglish="I went to the break room, and the foreman was there.", learnerTamil="ஓய்வறைக்குப் போனேன்; அங்கே மேற்பார்வையாளர் இருந்தார்."),
                text("동료의 작업을 도와줬더니 밥을 사 줬어요.", learnerEnglish="I helped a coworker with his work, so he bought me a meal.", learnerTamil="சக ஊழியரின் வேலைக்கு உதவினேன்; அதனால் அவர் எனக்குச் சாப்பாடு வாங்கிக் கொடுத்தார்."),
                text("감기약을 먹었더니 졸려요.", learnerEnglish="I took cold medicine, so now I'm sleepy.", learnerTamil="சளி மருந்து சாப்பிட்டதால் தூக்கம் வருகிறது."),
            ]),
    ]))

pages.append(page(4, 239,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Asking what a warning sign means", learnerTamil="உரையாடல் 1 · எச்சரிக்கை அடையாளத்தின் பொருளைக் கேட்டல்"),
    [
        block("warning-sign-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 239,
            source_note="Printed audio track 288; no playable recording was supplied or found. The page prints ‘Thalindu’ for 다린두 and no English name for 칸, so ‘Khan’ is learner support.",
            illustration=illustration("conversation/warning-sign-dialogue.webp", "Printed page 239 conversation between 칸 and 다린두 about a warning sign, with a photo of chemical bottles in an orange cabinet marked with a skull and crossbones triangle."),
            audio=unavailable_audio(288),
            dialogue=[
                turn("칸", "Khan", "다린두 씨, 이 그림은 뭐예요?", "Thalindu, what is this picture?", "தரிந்து, இந்தப் படம் என்ன?"),
                turn("다린두", "Thalindu", "이건 그냥 그림이 아니라 경고 표지예요.", "This is not just a picture, it’s a warning sign.", "இது வெறும் படம் இல்லை; எச்சரிக்கை அடையாளம்."),
                turn("칸", "Khan", "경고 표지요? 그게 뭐예요?", "A warning sign? What’s that?", "எச்சரிக்கை அடையாளமா? அது என்ன?"),
                turn("다린두", "Thalindu", "위험할 수 있으니까 조심하라고 알려 주는 표지예요. 이 경고 표지는 독성 물질 경고 표지예요. 독성이 있는 물질이 있을 때는 이 경고 표지를 붙여요.", "It’s a sign that tells you to be careful because something could be dangerous. This warning sign means toxic substances. It's posted when there are toxic materials.", "ஆபத்து இருக்கலாம் என்பதால் கவனமாக இருங்கள் என்று தெரிவிக்கும் அடையாளம். இது நச்சுப் பொருள் எச்சரிக்கை அடையாளம். நச்சுத்தன்மை உள்ள பொருள் இருக்கும்போது இந்த எச்சரிக்கை அடையாளத்தை ஒட்டுவார்கள்."),
                turn("칸", "Khan", "아, 위험한 물질이 있으니까 취급할 때 조심하라는 뜻이군요. 다린두 씨는 이런 걸 어떻게 알아요?", "Ah, so it means to be careful when handling dangerous materials. How do you know about this, Thalindu?", "ஓ, ஆபத்தான பொருள் இருப்பதால், கையாளும்போது கவனமாக இருக்க வேண்டும் என்று அர்த்தம், இல்லையா? தரிந்து, உங்களுக்கு இதெல்லாம் எப்படித் தெரியும்?"),
                turn("다린두", "Thalindu", "예전에 외국인 근로자 교육을 받으러 갔더니 책을 주더라고요. 그 책에서 봤어요.", "I went to foreign worker training before, and they gave us a book. I saw it in the book.", "முன்பு வெளிநாட்டுத் தொழிலாளர் பயிற்சிக்குப் போனபோது ஒரு புத்தகம் கொடுத்தார்கள். அந்தப் புத்தகத்தில் பார்த்தேன்."),
            ]),
        block("warning-sign-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 239,
            illustration=illustration("practice/warning-sign-answer-me.webp", "Printed page 239 two unanswered comprehension questions about why warning signs are posted and how Thalindu knows their meaning."),
            activities=[activity("warning-sign-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("warning-sign-question-1", text("경고 표지를 왜 붙여요?", "Why are warning signs posted?", learnerTamil="எச்சரிக்கை அடையாளங்களை ஏன் ஒட்டுகிறார்கள்?")),
                    question("warning-sign-question-2", text("다린두 씨는 어떻게 경고 표지의 의미를 알아요?", "How does Thalindu understand the meaning of warning signs?", learnerTamil="எச்சரிக்கை அடையாளங்களின் பொருள் தரிந்துவுக்கு எப்படித் தெரியும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("be-careful-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 239,
            illustration=illustration("practice/be-careful-speaking.webp", "Printed page 239 completed sample dialogue and two speaking cue sets, beside a photo of a yellow floor sign labeled 미끄럼 주의 in front of a staircase."),
            examples=[
                text("가: 물청소를 했더니 아주 미끄러워요.\n나: 그렇네요. 조심해야겠어요.\n가: 네, 넘어지지 않게 조심하세요.", learnerEnglish="A: I washed the floor with water, so it is very slippery.\nB: It is. I'll have to be careful.\nA: Yes, be careful not to fall.", learnerTamil="அ: தரையைத் தண்ணீரால் கழுவியதால் மிகவும் வழுக்கலாக இருக்கிறது.\nஆ: ஆமாம். கவனமாக இருக்க வேண்டும்.\nஅ: ஆம், விழாமல் கவனமாக இருங்கள்."),
                text("미끄럼 주의", learnerEnglish="Sign in the photo: Caution, slippery", learnerTamil="படத்தில் உள்ள அறிவிப்பு: வழுக்கும், கவனம்"),
            ],
            activities=[activity("be-careful-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("물청소를 하다, 미끄럽다, 넘어지다", learnerEnglish="wash with water, be slippery, fall down", learnerTamil="தண்ணீரால் கழுவுதல், வழுக்கலாக இருத்தல், விழுதல்"),
                    text("기계를 오래 작동하다, 뜨겁다, 손을 데다", learnerEnglish="run the machine for a long time, be hot, burn one's hand", learnerTamil="இயந்திரத்தை நீண்ட நேரம் இயக்குதல், சூடாக இருத்தல், கையில் சூடு படுதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("digeut-hi-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 239,
            source_note="Printed audio track 289; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/digeut-hi-as-chi.webp", "Printed page 239 pronunciation rule for final ㄷ followed by the suffix 히 said as 치, with five example words and their pronunciation in brackets."),
            audio=unavailable_audio(289),
            paragraphs=[text("받침 ‘ㄷ’ 뒤에 접미사 ‘히’가 결합되어 ‘티’를 이루는 것도 [치]로 발음한다.", "When the final consonant ‘ㄷ’ is combined with the suffix ‘히,’ it is pronounced as [치].", learnerTamil="இறுதி மெய்யெழுத்து ‘ㄷ’-க்குப் பின் ‘히’ என்ற பின்னொட்டு சேர்ந்து ‘티’ ஒலி உருவாகும்போதும், அது [치] என்று உச்சரிக்கப்படுகிறது.")],
            examples=[
                text("(1) 갇히다[가치다], 걷히다[거치다], 굳히다[구치다]", learnerEnglish="to be locked in, to clear away (fog, clouds), to harden something", learnerTamil="அடைபடுதல், (மூடுபனி, மேகம்) விலகுதல், ஒன்றைக் கெட்டியாக்குதல்"),
                text("(2) 닫히다[다치다], 묻히다[무치다]", learnerEnglish="to be closed, to be buried", learnerTamil="மூடப்படுதல், புதைக்கப்படுதல்"),
            ]),
    ]))

pages.append(page(5, 240,
    text("어휘 2 · 금지 표지 1", "VOCABULARY 2 · Prohibition Signs 1", learnerTamil="சொற்கள் 2 · தடை அடையாளங்கள் 1"),
    [
        block("prohibition-signs-vocabulary", "vocabulary", text("금지 표지 1", "Prohibition Signs 1", learnerTamil="தடை அடையாளங்கள் 1"), 5, 240,
            source_note="Each sign is printed with its title and an explanation box. The first title is printed without a space, 금지표지.",
            illustration=illustration("vocabulary/prohibition-signs.webp", "Printed page 240 twelve red circle prohibition signs in three columns, each with a Korean and English title and an explanation box."),
            vocabularyIds=vocabulary_ids(20, 31),
            paragraphs=[STANDARD_NOTE],
            examples=printed_sign_boxes(20, 31)),
    ]))

pages.append(page(6, 241,
    text("어휘 2 · 문법 2 · -아/어 있다", "VOCABULARY 2 · GRAMMAR 2 · -아/어 있다", learnerTamil="சொற்கள் 2 · இலக்கணம் 2 · -아/어 있다"),
    [
        block("more-prohibition-signs-vocabulary", "vocabulary", text("금지 표지 1", learnerEnglish="Prohibition signs 1, continued", learnerTamil="தடை அடையாளங்கள் 1 (தொடர்ச்சி)"), 6, 241,
            source_note="The two signs continue the page 240 vocabulary; no heading is printed above them on this page. The box under 기대지 마시오 prints ‘Do not lean’ without a full stop.",
            illustration=illustration("vocabulary/more-prohibition-signs.webp", "Printed page 241 two red circle prohibition signs for not touching and not leaning, with a box of two related words beside them."),
            vocabularyIds=vocabulary_ids(32, 33),
            examples=printed_sign_boxes(32, 33)),
        block("prohibition-signs-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 6, 241,
            source_note="The blue box beside the signs contains two related words.",
            vocabularyIds=vocabulary_ids(34, 35)),
        block("prohibition-signs-matching-practice", "activity", CONNECT_ITEMS, 6, 241,
            illustration=illustration("practice/prohibition-signs-matching.webp", "Printed page 241 four red circle signs to match with four sentences; none is connected."),
            activities=[activity("prohibition-signs-matching", "matching", CONNECT_ITEMS,
                prompt_items=[
                    text(learnerEnglish="(1) Sign: a lever with an arrow on each side", learnerTamil="(1) அடையாளம்: இருபுறமும் அம்புக்குறி உள்ள ஒரு நெம்புகோல்"),
                    text(learnerEnglish="(2) Sign: a tipped bucket above flames", learnerTamil="(2) அடையாளம்: நெருப்பின் மேல் சாய்ந்த ஒரு வாளி"),
                    text(learnerEnglish="(3) Sign: a person taking a step", learnerTamil="(3) அடையாளம்: அடியெடுத்து வைக்கும் ஒருவர்"),
                    text(learnerEnglish="(4) Sign: a person standing against a vertical line", learnerTamil="(4) அடையாளம்: செங்குத்துக் கோட்டை ஒட்டி நிற்கும் ஒருவர்"),
                    text("기대면 안 됩니다.", learnerEnglish="You must not lean.", learnerTamil="சாயக் கூடாது."),
                    text("물로 불을 끄면 안 됩니다.", learnerEnglish="You must not put out fire with water.", learnerTamil="தண்ணீரால் தீயை அணைக்கக் கூடாது."),
                    text("스위치를 만지면 안 됩니다.", learnerEnglish="You must not touch the switch.", learnerTamil="சுவிட்சைத் தொடக் கூடாது."),
                    text("이 장소를 지나가면 안 됩니다.", learnerEnglish="You must not pass through this place.", learnerTamil="இந்த இடத்தைக் கடந்து செல்லக் கூடாது."),
                ],
                note="The four signs and four sentences are listed in source order. The signs are described for accessibility; no matching lines are drawn and no matches are assigned.")]),
        block("a-eo-itda-grammar", "grammar", text(korean="-아/어 있다", learnerEnglish="Grammar: -아/어 있다", learnerTamil="முடிந்த செயலின் நிலை தொடர்வதைச் சொல்லும் -아/어 있다"), 6, 241,
            source_note="The tip box marks its example sentence with (X), which means the sentence is wrong.",
            illustration=illustration("grammar/a-eo-itda-pattern.webp", "Printed page 241 explanation of -아/어 있다 in Korean and English, with a three-row table, three example sentences, and a tip box about transitive verbs."),
            paragraphs=[
                text("‘-아/어 있다’는 자동사에 붙어 어떤 행위의 결과가 지속되고 있음을 나타낸다.", "‘-아/어 있다’ is attached to intransitive verbs that don't take an object to indicate that the result of an action continues.", learnerTamil="‘-아/어 있다’ செயப்படுபொருள் ஏற்காத வினைச்சொல்லுடன் சேர்ந்து, ஒரு செயலின் விளைவு தொடர்ந்து இருப்பதைக் காட்டுகிறது."),
                text("ㅏ, ㅗ: -아 있다 (남다 → 남아 있다)\nㅓ, ㅜ, ㅣ…: -어 있다 (붙다 → 붙어 있다)\n-하다: -해 있다 (도착하다 → 도착해 있다)", learnerEnglish="Use -아 있다 after ㅏ or ㅗ, -어 있다 after ㅓ, ㅜ, ㅣ and other vowels, and -해 있다 for -하다 verbs.", learnerTamil="ㅏ, ㅗ-க்குப் பின் -아 있다; ㅓ, ㅜ, ㅣ போன்றவற்றுக்குப் பின் -어 있다; -하다 இல் முடியும் வினைகளுக்கு -해 있다."),
                text("Tip: 타동사와는 결합하지 않는다.", "‘-아/어 있다’ is not combined with transitive verbs that do take an object.", learnerTamil="குறிப்பு: செயப்படுபொருள் ஏற்கும் வினைச்சொல்லுடன் ‘-아/어 있다’ சேராது."),
            ],
            examples=[
                text("재고가 아직 남아 있어요.", learnerEnglish="There is still stock left.", learnerTamil="சரக்கு இருப்பு இன்னும் மீதம் இருக்கிறது."),
                text("휴게실 문이 열려 있어요.", learnerEnglish="The break room door is open.", learnerTamil="ஓய்வறைக் கதவு திறந்திருக்கிறது."),
                text("작업장에 붙어 있는 금지표지의 의미를 익히세요.", learnerEnglish="Learn the meanings of the prohibition signs posted in the workplace.", learnerTamil="பணியிடத்தில் ஒட்டப்பட்டிருக்கும் தடை அடையாளங்களின் பொருளைக் கற்றுக்கொள்ளுங்கள்."),
                text("작업장 문을 열어 있었어요. (X)", learnerEnglish="Wrong sentence printed in the tip box: 열다 (to open something) takes an object, so -어 있다 cannot follow it.", learnerTamil="குறிப்புப் பெட்டியில் உள்ள தவறான வாக்கியம்: 열다 (ஒன்றைத் திறத்தல்) செயப்படுபொருள் ஏற்கும் வினை என்பதால், அதனுடன் -어 있다 சேராது."),
            ]),
    ]))

pages.append(page(7, 242,
    text("대화 2", "CONVERSATION 2", learnerEnglish="A place where forklifts are not allowed", learnerTamil="உரையாடல் 2 · ஃபோர்க்லிஃப்ட் செல்லக் கூடாத இடம்"),
    [
        block("forklift-not-allowed-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 242,
            source_note="Printed audio track 290; no playable recording was supplied or found.",
            illustration=illustration("conversation/forklift-not-allowed-dialogue.webp", "Printed page 242 conversation between 마두 and 투안 about a forklift, with a photo of a forklift driver in an orange hard hat and a sign labeled 지게차 통행금지."),
            audio=unavailable_audio(290),
            dialogue=[
                turn("마두", "Madhu", "투안 씨, 잠깐만요. 여기는 지게차가 다닐 수 없는 곳이에요.", "Tuan, hold on. Forklifts can't go into this place.", "துவான், கொஞ்சம் பொறுங்கள். இது ஃபோர்க்லிஃப்ட் செல்ல முடியாத இடம்."),
                turn("투안", "Tuan", "네? 반장님이 제품 상자를 모두 옮기라고 하셔서 지게차에 다 싣고 왔는데요.", "What? Banjangnim told me to move all the product boxes, so I loaded them all onto the forklift.", "என்ன? மேற்பார்வையாளர் தயாரிப்புப் பெட்டிகள் எல்லாவற்றையும் நகர்த்தச் சொன்னதால், எல்லாவற்றையும் ஃபோர்க்லிஃப்ட்டில் ஏற்றிக்கொண்டு வந்தேன்."),
                turn("마두", "Madhu", "저기 붙어 있는 표지판을 보세요. 여기는 지게차를 타고 지나가면 안 돼요.", "Look at the sign posted there. You can’t drive a forklift through here.", "அங்கே ஒட்டப்பட்டிருக்கும் அடையாளப் பலகையைப் பாருங்கள். இந்த வழியாக ஃபோர்க்லிஃப்ட்டை ஓட்டிச் செல்லக் கூடாது."),
                turn("투안", "Tuan", "아, 안전 표지를 못 봤어요. 그런데 왜 지게차를 타고 갈 수 없어요? 충분히 지나갈 수 있을 정도로 통로가 넓은데요.", "Ah, I didn’t see the safety sign. But why can’t forklifts go through? The passage is wide enough to pass through.", "ஓ, பாதுகாப்பு அடையாளத்தைக் கவனிக்கவில்லை. ஆனால் ஏன் ஃபோர்க்லிஃப்ட்டில் போக முடியாது? தாராளமாகக் கடந்து செல்லும் அளவுக்கு நடைவழி அகலமாக இருக்கிறதே."),
                turn("마두", "Madhu", "여기는 사람들이 많이 지나다니는 곳이라서 사고가 나기 쉽거든요.", "Many people pass through here, so it’s easy for accidents to happen.", "இங்கே நிறையப் பேர் நடமாடுவதால் விபத்து எளிதில் நடக்கலாம்."),
                turn("투안", "Tuan", "아, 그렇군요. 죄송합니다. 핸드카로 상자를 옮겨야겠네요.", "Ah, I see. I’m sorry. I’ll move the boxes with a handcart.", "ஓ, அப்படியா. மன்னிக்கவும். பெட்டிகளைக் கைவண்டியில்தான் நகர்த்த வேண்டும்."),
            ]),
        block("forklift-not-allowed-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 242,
            illustration=illustration("practice/forklift-not-allowed-answer-me.webp", "Printed page 242 two unanswered comprehension questions about why the forklift can't pass and what Tuan will use instead."),
            activities=[activity("forklift-not-allowed-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("forklift-not-allowed-question-1", text("왜 지게차를 타고 지나갈 수 없어요?", "Why can't he take the forklift and pass through?", learnerTamil="ஏன் ஃபோர்க்லிஃப்ட்டை ஓட்டிக் கடந்து செல்ல முடியாது?")),
                    question("forklift-not-allowed-question-2", text("투안 씨는 지게차 말고 무엇으로 상자를 옮기려고 해요?", "What will Tuan use to move the boxes instead of the forklift?", learnerTamil="துவான் ஃபோர்க்லிஃப்ட்டுக்குப் பதிலாக எதைப் பயன்படுத்திப் பெட்டிகளை நகர்த்தப் போகிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("prohibited-action-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 242,
            illustration=illustration("practice/prohibited-action-speaking.webp", "Printed page 242 completed sample dialogue and two speaking cue sets, beside a red circle sign showing a walking person."),
            examples=[text("가: 아지자 씨, 들어가지 마세요. 저기 통행금지 표지가 붙어 있어요.\n나: 아, 그렇네요. 못 봤어요.\n가: 저 표지가 있으면 들어가면 안 된다는 뜻이에요.", learnerEnglish="A: Aziza, don't go in. There is a no-passing sign posted there.\nB: Oh, you're right. I didn't see it.\nA: If that sign is there, it means you must not go in.", learnerTamil="அ: அசிசா, உள்ளே போகாதீர்கள். அங்கே ‘செல்லத் தடை’ அடையாளம் ஒட்டப்பட்டிருக்கிறது.\nஆ: ஓ, ஆமாம். நான் கவனிக்கவில்லை.\nஅ: அந்த அடையாளம் இருந்தால் உள்ளே போகக் கூடாது என்று பொருள்.")],
            activities=[activity("prohibited-action-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("들어가다, 통행금지, 붙다, 들어가면 안 되다", learnerEnglish="go in, no passing, be posted, must not go in", learnerTamil="உள்ளே போதல், செல்லத் தடை, ஒட்டப்படுதல், உள்ளே போகக் கூடாது"),
                    text("기계에 손을 넣다, 손 삽입 금지, 걸리다, 손을 넣으면 안 되다", learnerEnglish="put one's hand in the machine, no inserting hands, be hung up, must not put one's hand in", learnerTamil="இயந்திரத்திற்குள் கையை விடுதல், கையை உள்ளே விடத் தடை, தொங்கவிடப்படுதல், கையை உள்ளே விடக் கூடாது"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-i-have-gotten-used-to-it", "useful-expression", text("익숙해졌어요.", "I’ve gotten used to it.", learnerTamil="பழகிவிட்டேன்."), 7, 242,
            source_note="Printed audio track 291; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/i-have-gotten-used-to-it.webp", "Printed page 242 useful expression 익숙해졌어요., meaning ‘I’ve gotten used to it.’, with a short exchange about living in Korea."),
            audio=unavailable_audio(291),
            examples=[
                text("가: 한국에서 생활하는 게 힘들지요?", "Isn’t living in Korea difficult?", learnerTamil="அ: கொரியாவில் வாழ்வது கடினம்தானே?"),
                text("나: 아니에요. 처음에는 힘들었는데 이제 익숙해졌어요.", "No, it was hard at first, but now I’ve gotten used to it.", learnerTamil="ஆ: இல்லை. முதலில் கடினமாக இருந்தது; ஆனால் இப்போது பழகிவிட்டேன்."),
            ]),
    ]))

pages.append(page(8, 243,
    text("문화와 정보 · 금지 표지 2", "CULTURE & INFORMATION · Prohibition signs 2", learnerTamil="கலாச்சாரமும் தகவலும் · தடை அடையாளங்கள் 2"),
    [
        block("prohibition-signs-2-culture", "culture", text("금지 표지 2", "Prohibition signs 2", learnerTamil="தடை அடையாளங்கள் 2"), 8, 243,
            source_note="Each sign is printed with its title and an explanation box. The boxes for the cell phone, water, pushing, and sitting signs are in English only; their Korean is printed in brackets under the title. 수영금지 is printed without a space.",
            illustration=illustration("culture/prohibition-signs-2.webp", "Printed page 243 fifteen red circle prohibition signs in three rows, each with a Korean and English title and an explanation box."),
            paragraphs=[STANDARD_NOTE],
            examples=[
                text("휴대폰 전원을 끄시오\n(휴대폰 사용 금지)", "Turn off your cell phone\nNo cell phone use", learnerTamil="கைப்பேசியை அணைத்துவிடுங்கள்\n(கைப்பேசி பயன்படுத்தத் தடை)"),
                text("물을 마시지 마시오\n(마시면 안 되는 물)", "Do not drink\nWater not safe for drinking", learnerTamil="இந்தத் தண்ணீரைக் குடிக்காதீர்கள்\n(குடிக்கக் கூடாத தண்ணீர்)"),
                text("올라가지 마시오\n등반 금지", "No climbing\nClimbing prohibited", learnerTamil="மேலே ஏறாதீர்கள்\nஏறுவதற்குத் தடை"),
                text("밀지 마시오\n(미는 것 금지)", "No pushing\nPushing prohibited", learnerTamil="தள்ளாதீர்கள்\n(தள்ளுவதற்குத் தடை)"),
                text("앉지 마시오\n(착석 금지)", "No sitting\nSitting prohibited", learnerTamil="உட்காராதீர்கள்\n(உட்காருவதற்குத் தடை)"),
                text("애견 금지\n애완견을 데리고 들어가지 마세요.", "No dogs\nDo not bring in dogs.", learnerTamil="நாய்களுக்குத் தடை\nவளர்ப்பு நாயை உள்ளே கூட்டிச் செல்லாதீர்கள்."),
                text("식음료 금지\n무엇을 먹거나 마시지 마세요.", "No eating or drinking\nDo not eat or drink anything.", learnerTamil="உணவுக்கும் பானங்களுக்கும் தடை\nஎதையும் சாப்பிடவோ குடிக்கவோ வேண்டாம்."),
                text("사진 촬영 금지\n사진을 찍지 마세요.", "No photography\nDo not take pictures.", learnerTamil="புகைப்படம் எடுக்கத் தடை\nபுகைப்படம் எடுக்காதீர்கள்."),
                text("달리기 금지\n뛰지 마세요.", "No running\nDo not run.", learnerTamil="ஓடத் தடை\nஓடாதீர்கள்."),
                text("수영금지\n수영하지 마세요.", "No swimming\nDo not swim.", learnerTamil="நீந்தத் தடை\nநீந்தாதீர்கள்."),
                text("의자를 흔들지 마시오\n의자를 앞뒤로 흔들지 마세요.", "Do not swing the chair\nDo not rock the chair back and forth.", learnerTamil="இருக்கையை ஆட்டாதீர்கள்\nஇருக்கையை முன்னும் பின்னும் ஆட்டாதீர்கள்."),
                text("임산부 금지\n임산부는 들어가지 마세요.", "Pregnant women prohibited\nDo not enter here if pregnant.", learnerTamil="கர்ப்பிணிகளுக்குத் தடை\nகர்ப்பிணிகள் உள்ளே செல்லாதீர்கள்."),
                text("중독된 사람 금지\n술이나 약 등에 취한 사람은 들어가지 마세요.", "Intoxicated persons prohibited\nDo not enter if under the influence of alcohol or drugs.", learnerTamil="போதையில் இருப்பவர்களுக்குத் தடை\nமது அல்லது போதைப்பொருளின் போதையில் இருப்பவர்கள் உள்ளே செல்லாதீர்கள்."),
                text("로프에 매듭을 짓지 마시오\n줄에 매듭을 만들지 마세요.", "Do not tie knots in the rope\nDo not tie a knot in the string.", learnerTamil="கயிற்றில் முடிச்சுப் போடாதீர்கள்\nகயிற்றில் முடிச்சு உண்டாக்காதீர்கள்."),
                text("토트랙을 벗어나지 마시오\n토트랙을 이탈하지 마세요.", "Do not leave the tow-track\nDo not stray from the tow-track.", learnerTamil="இழுவைத் தடத்தை விட்டு வெளியேறாதீர்கள்\nஇழுவைத் தடத்திலிருந்து விலகாதீர்கள்."),
            ]),
        block("safety-signs-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 243,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 243 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["meaning-of-warning-signs", "meaning-of-prohibition-signs", "continuing-state-of-an-action"],
            paragraphs=[
                text("경고 표지의 의미에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the meanings of warning signs.", learnerTamil="எச்சரிக்கை அடையாளங்களின் பொருள் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("금지 표지의 의미에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the meanings of prohibition signs.", learnerTamil="தடை அடையாளங்களின் பொருள் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("어떤 행동이 끝나고 그 상태가 지속됨을 표현할 수 있다.", "I can express that the result of a completed action is maintained.", learnerTamil="ஒரு செயல் முடிந்த பிறகும் அதன் நிலை தொடர்வதை என்னால் சொல்ல முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following text.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("표면이 뜨거우니까 조심하십시오.", learnerEnglish="Be careful because the surface is hot.", learnerTamil="மேற்பரப்பு சூடாக இருப்பதால் கவனமாக இருங்கள்.")],
        options=[
            option("reading-question-1-option-1", english="① Yellow triangle: a zigzag arrow pointing down.", tamil="① மஞ்சள் முக்கோணம்: கீழ்நோக்கிய வளைந்த அம்புக்குறி."),
            option("reading-question-1-option-2", english="② Yellow triangle: flames above a bar.", tamil="② மஞ்சள் முக்கோணம்: ஒரு பட்டையின் மேல் தீச்சுடர்."),
            option("reading-question-1-option-3", english="③ Yellow triangle: a person bending forward over a block.", tamil="③ மஞ்சள் முக்கோணம்: ஒரு கட்டையின் மேல் முன்பக்கம் சாயும் ஒருவர்."),
            option("reading-question-1-option-4", english="④ Yellow triangle: three wavy lines above a bar.", tamil="④ மஞ்சள் முக்கோணம்: ஒரு பட்டையின் மேல் மூன்று அலைக் கோடுகள்."),
        ]),
    question("reading-question-2", READING_HEADINGS[0],
        stimulus=[text("통행하지 마십시오.", learnerEnglish="Do not pass through.", learnerTamil="இந்த வழியாகச் செல்லாதீர்கள்.")],
        options=[
            option("reading-question-2-option-1", english="① Red circle with a line: a person taking a step.", tamil="① குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: அடியெடுத்து வைக்கும் ஒருவர்."),
            option("reading-question-2-option-2", english="② Red circle with a line: a person on a frame of bars.", tamil="② குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: கம்பிச் சட்டத்தின் மேல் ஒருவர்."),
            option("reading-question-2-option-3", english="③ Red circle with a line: a person with both arms against a block.", tamil="③ குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: இரு கைகளையும் ஒரு கட்டையின் மேல் வைத்த ஒருவர்."),
            option("reading-question-2-option-4", english="④ Red circle with a line: a boot.", tamil="④ குறுக்குக் கோடுள்ள சிவப்பு வட்டம்: ஒரு பூட்ஸ் காலணி."),
        ]),
    question("reading-question-3", READING_HEADINGS[1],
        options=[
            option("reading-question-3-option-1", "① 장갑을 끼면 안 됩니다.", "① Something you must not do with gloves.", "① கையுறை தொடர்பாகச் செய்யக் கூடாத ஒன்று."),
            option("reading-question-3-option-2", "② 담배를 마시면 안 됩니다.", "② Something you must not do with cigarettes.", "② சிகரெட் தொடர்பாகச் செய்யக் கூடாத ஒன்று."),
            option("reading-question-3-option-3", "③ 사진을 켜면 안 됩니다.", "③ Something you must not do with photos.", "③ புகைப்படம் தொடர்பாகச் செய்யக் கூடாத ஒன்று."),
            option("reading-question-3-option-4", "④ 물로 불을 뿌리면 안 됩니다.", "④ Something you must not do with water and fire.", "④ தண்ணீரும் நெருப்பும் தொடர்பாகச் செய்யக் கூடாத ஒன்று."),
        ]),
    question("reading-question-4", READING_HEADINGS[2],
        stimulus=[text(f"우리 회사에는 작업장 밖에도 금연 표지가 붙어 있습니다. 작업장 밖에서도 담배를 {BLANK} 안 됩니다.", learnerEnglish=f"At our company, no-smoking signs are posted outside the workplace too. Even outside the workplace, {BLANK} cigarettes is not allowed.", learnerTamil=f"எங்கள் நிறுவனத்தில் பணியிடத்திற்கு வெளியேயும் ‘புகைபிடிக்கத் தடை’ அடையாளம் ஒட்டப்பட்டிருக்கிறது. பணியிடத்திற்கு வெளியேயும் சிகரெட்டை {BLANK} கூடாது.")],
        options=[
            option("reading-question-4-option-1", "① 바꾸면", "① if you change", "① மாற்றினால்"),
            option("reading-question-4-option-2", "② 옮기면", "② if you move", "② நகர்த்தினால்"),
            option("reading-question-4-option-3", "③ 피우면", "③ if you smoke", "③ புகைத்தால்"),
            option("reading-question-4-option-4", "④ 만들면", "④ if you make", "④ தயாரித்தால்"),
        ]),
    question("reading-question-5", READING_HEADINGS[3],
        stimulus=[text("위험한 것을 조심할 수 있도록 미리 주의를 주기 위하여 만든 표지입니다.", learnerEnglish="It is a sign made to alert people in advance so that they can be careful of something dangerous.", learnerTamil="ஆபத்தானவற்றில் கவனமாக இருக்க முடியும்படி, முன்கூட்டியே கவனப்படுத்துவதற்காக உருவாக்கப்பட்ட அடையாளம்.")],
        options=[
            option("reading-question-5-option-1", "① 안내 표지", "① information sign", "① தகவல் அடையாளம்"),
            option("reading-question-5-option-2", "② 경고 표지", "② warning sign", "② எச்சரிக்கை அடையாளம்"),
            option("reading-question-5-option-3", "③ 지시 표지", "③ instruction sign", "③ அறிவுறுத்தல் அடையாளம்"),
            option("reading-question-5-option-4", "④ 금지 표지", "④ prohibition sign", "④ தடை அடையாளம்"),
        ]),
]
pages.append(page(9, 244,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 244,
            source_note="Questions 1 and 2 share the first instruction. Question 3 underlines 끼면, 마시면, 켜면, and 뿌리면 in choices ① to ④; the choices are transcribed exactly as printed.",
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 244 EPS-TOPIK reading section with five questions about safety signs, including eight picture choices, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The picture choices in questions 1 and 2 are described for accessibility. Question 3's learner translations give only the topic of each choice, because the underlined verb is what the question tests. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 들은 내용과 같은 것은 무엇입니까?", "Which of the following matches what you heard?", "பின்வருவனவற்றுள் கேட்ட தகவலுடன் பொருந்துவது எது?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", "① 네, 기계예요.", "① Yes, it is a machine.", "① ஆம், இது இயந்திரம்."),
            option("listening-question-1-option-2", "② 네, 많이 있어요.", "② Yes, there are many.", "② ஆம், நிறைய இருக்கின்றன."),
            option("listening-question-1-option-3", "③ 아니요, 뜨겁지 않아요.", "③ No, it is not hot.", "③ இல்லை, சூடாக இல்லை."),
            option("listening-question-1-option-4", "④ 아니요, 기계가 아니에요.", "④ No, it is not a machine.", "④ இல்லை, இது இயந்திரம் இல்லை."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-2-option-1", "① 오전에 넘어졌어요.", "① I fell in the morning.", "① காலையில் விழுந்தேன்."),
            option("listening-question-2-option-2", "② 마두 씨가 넘어졌어요.", "② Madhu fell.", "② மாது விழுந்தார்."),
            option("listening-question-2-option-3", "③ 작업장에서 넘어졌어요.", "③ I fell in the workplace.", "③ பணியிடத்தில் விழுந்தேன்."),
            option("listening-question-2-option-4", "④ 바닥이 미끄러워서 넘어졌어요.", "④ The floor was slippery, so I fell.", "④ தரை வழுக்கியதால் விழுந்தேன்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-3-option-1", "① 시설 점검", "① facility inspection", "① வசதிகளைப் பரிசோதித்தல்"),
            option("listening-question-3-option-2", "② 작업 순서", "② order of work", "② வேலை வரிசை"),
            option("listening-question-3-option-3", "③ 안전 수칙", "③ safety rules", "③ பாதுகாப்பு விதிகள்"),
            option("listening-question-3-option-4", "④ 업무 환경", "④ work environment", "④ வேலைச் சூழல்"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-4-option-1", "① 지게차를 운전할 줄 몰라요.", "① I don't know how to drive a forklift.", "① எனக்கு ஃபோர்க்லிஃப்ட் ஓட்டத் தெரியாது."),
            option("listening-question-4-option-2", "② 무거워서 지게차로 옮겼어요.", "② It was heavy, so I moved it with a forklift.", "② கனமாக இருந்ததால் ஃபோர்க்லிஃப்ட்டால் நகர்த்தினேன்."),
            option("listening-question-4-option-3", "③ 지게차로 상자를 옮기고 있어요.", "③ I am moving boxes with a forklift.", "③ ஃபோர்க்லிஃப்ட்டால் பெட்டிகளை நகர்த்திக்கொண்டிருக்கிறேன்."),
            option("listening-question-4-option-4", "④ 지게차가 다닐 수 없는지 몰랐어요.", "④ I didn't know that forklifts can't go here.", "④ ஃபோர்க்லிஃப்ட் செல்ல முடியாது என்று எனக்குத் தெரியாது."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-5-option-1", "① 남자는 안전화로 바꿔 신어야 합니다.", "① The man has to change into safety shoes.", "① ஆண் பாதுகாப்புக் காலணிக்கு மாற்றி அணிய வேண்டும்."),
            option("listening-question-5-option-2", "② 남자는 안전모를 가지고 오지 않았습니다.", "② The man did not bring his hard hat.", "② ஆண் பாதுகாப்புத் தலைக்கவசத்தைக் கொண்டு வரவில்லை."),
            option("listening-question-5-option-3", "③ 여자는 남자에게 안전장갑을 가져다줄 겁니다.", "③ The woman will bring the man safety gloves.", "③ பெண் ஆணுக்குப் பாதுகாப்புக் கையுறையைக் கொண்டு வந்து கொடுப்பார்."),
            option("listening-question-5-option-4", "④ 여자는 남자에게 안전 표지에 대해 설명했습니다.", "④ The woman explained a safety sign to the man.", "④ பெண் ஆணுக்குப் பாதுகாப்பு அடையாளத்தைப் பற்றி விளக்கினார்."),
        ]),
]

listening_script = [
    text("1. 남: 기계가 뜨거워요?", learnerEnglish="1. Man: Is the machine hot?", learnerTamil="1. ஆண்: இயந்திரம் சூடாக இருக்கிறதா?"),
    text("2. 남: 왜 넘어졌어요?", learnerEnglish="2. Man: Why did you fall?", learnerTamil="2. ஆண்: ஏன் விழுந்தீர்கள்?"),
    text("3. 여: 작업장 안에서는 담배를 피우면 안 돼요. 불이 붙기 쉬운 것들이 많이 있어요.\n남: 죄송합니다. 앞으로는 작업장 안에서 담배를 피우지 않겠습니다.", learnerEnglish="3. Woman: You must not smoke inside the workplace. There are many things that catch fire easily.\nMan: I'm sorry. From now on, I won't smoke inside the workplace.", learnerTamil="3. பெண்: பணியிடத்திற்குள் சிகரெட் புகைக்கக் கூடாது. எளிதில் தீப்பிடிக்கும் பொருட்கள் நிறைய இருக்கின்றன.\nஆண்: மன்னிக்கவும். இனிமேல் பணியிடத்திற்குள் சிகரெட் புகைக்க மாட்டேன்."),
    text("4. 여: 여기는 지게차를 타고 지나가면 안 돼요.", learnerEnglish="4. Woman: You must not drive a forklift through here.", learnerTamil="4. பெண்: இந்த வழியாக ஃபோர்க்லிஃப்ட்டை ஓட்டிச் செல்லக் கூடாது."),
    text("5. 남: 대리님, 말씀하신 대로 안전화도 신고 안전장갑도 꼈습니다.\n여: 잘했어요. 어, 그런데 왜 안전모를 손에 들고 있어요?\n남: 날씨가 너무 더워서 벗었습니다.\n여: 저기에 붙어 있는 안전 표지를 보세요. 건설 현장에서는 위에서 물체가 떨어질 수 있기 때문에 항상 안전모를 써야 돼요.", learnerEnglish="5. Man: Assistant manager, I put on safety shoes and safety gloves, just as you said.\nWoman: Well done. Oh, but why are you holding your hard hat in your hand?\nMan: The weather is so hot that I took it off.\nWoman: Look at the safety sign posted over there. At a construction site, objects can fall from above, so you must always wear a hard hat.", learnerTamil="5. ஆண்: உதவி மேலாளரே, நீங்கள் சொன்னபடியே பாதுகாப்புக் காலணியும் பாதுகாப்புக் கையுறையும் அணிந்திருக்கிறேன்.\nபெண்: நல்லது. ஆனால் ஏன் பாதுகாப்புத் தலைக்கவசத்தைக் கையில் வைத்திருக்கிறீர்கள்?\nஆண்: வெயில் அதிகமாக இருந்ததால் கழற்றினேன்.\nபெண்: அங்கே ஒட்டப்பட்டிருக்கும் பாதுகாப்பு அடையாளத்தைப் பாருங்கள். கட்டுமானத் தளத்தில் மேலிருந்து பொருட்கள் விழலாம் என்பதால், எப்போதும் பாதுகாப்புத் தலைக்கவசம் அணிய வேண்டும்."),
]
pages.append(page(10, 245,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 245,
            source_note="Printed audio track 292; no playable recording was supplied or found. Questions 1 and 2 share the first instruction.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 245 EPS-TOPIK listening section with five multiple-choice groups and no marked answers."),
            audio=unavailable_audio(292),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 245,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 245 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 53,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 236–245. The sidecar preserves the opener and objectives, all 35 vocabulary entries from pages 237, 238, 240, and 241 with the printed explanation of each sign, both unanswered matching exercises, both grammar explanations, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the fifteen prohibition signs on the culture page, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 288–292 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}


CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-53.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-53-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-53.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-53-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
