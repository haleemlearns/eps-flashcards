"""Generate Chapter 46 learner data and its verified source-book sidecar.

Run generate-chapter-46-assets.py against the supplied 46.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-46/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-46"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-23"
SOURCE_FILE = "46.pdf (user-provided source)"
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
            "src": "/images/chapter-46/" + rel,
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
    image_path = f"/images/chapter-46/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 167 and 170.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
ANIMALS = "Livestock and Farming"
FEED = "Feed and Equipment"
FEEDING_RELATED = "Feeding Livestock Related Words"
BARN = "Barns and Equipment"
STEPS = "Barn Cleaning Steps"
BARN_RELATED = "Barn Cleaning Related Words"
vocabulary_source = [
    # Page 167: three animals with their type of farming, then four more animals.
    vocab("소", "so", "மாடு.", "cow", ANIMALS, 167,
          "할아버지가 소를 키워요.", "Harabeojiga soreul kiwoyo.", "தாத்தா மாடு வளர்க்கிறார்.", "My grandfather raises cows."),
    vocab("양우", "yangu", "மாடு வளர்ப்பு.", "cattle farming", ANIMALS, 167,
          "우리 마을은 양우로 유명해요.", "Uri maeureun yanguro yumyeonghaeyo.", "எங்கள் ஊர் மாடு வளர்ப்புக்குப் பெயர் பெற்றது.", "Our village is famous for cattle farming.", "medium"),
    vocab("돼지", "dwaeji", "பன்றி.", "pig", ANIMALS, 167,
          "아기 돼지가 귀여워요.", "Agi dwaejiga gwiyeowoyo.", "பன்றிக்குட்டி அழகாக உள்ளது.", "The baby pig is cute."),
    vocab("양돈", "yangdon", "பன்றி வளர்ப்பு.", "pig farming", ANIMALS, 167,
          "저는 양돈 기술을 배우고 있어요.", "Jeoneun yangdon gisureul baeugo isseoyo.", "நான் பன்றி வளர்ப்புத் தொழில்நுட்பத்தைக் கற்றுக்கொண்டிருக்கிறேன்.", "I am learning pig farming skills.", "medium"),
    vocab("닭", "dak", "கோழி.", "chicken", ANIMALS, 167,
          "닭이 마당에 있어요.", "Dalgi madange isseoyo.", "கோழி முற்றத்தில் உள்ளது.", "The chicken is in the yard."),
    vocab("양계", "yanggye", "கோழி வளர்ப்பு.", "poultry farming", ANIMALS, 167,
          "삼촌은 양계 일을 해요.", "Samchoneun yanggye ireul haeyo.", "சித்தப்பா கோழி வளர்ப்பு வேலை செய்கிறார்.", "My uncle works in poultry farming.", "medium"),
    vocab("양", "yang", "செம்மறி ஆடு.", "sheep", ANIMALS, 167,
          "양이 풀을 먹어요.", "Yangi pureul meogeoyo.", "செம்மறி ஆடு புல் தின்கிறது.", "The sheep eats grass."),
    vocab("오리", "ori", "வாத்து.", "duck", ANIMALS, 167,
          "오리가 물에서 놀아요.", "Origa mureseo norayo.", "வாத்து தண்ணீரில் விளையாடுகிறது.", "The duck plays in the water."),
    vocab("말", "mal", "குதிரை.", "horse", ANIMALS, 167,
          "말은 빨리 달려요.", "Mareun ppalli dallyeoyo.", "குதிரை வேகமாக ஓடும்.", "Horses run fast."),
    vocab("토끼", "tokki", "முயல்.", "rabbit", ANIMALS, 167,
          "토끼가 당근을 좋아해요.", "Tokkiga danggeuneul joahaeyo.", "முயலுக்குக் கேரட் பிடிக்கும்.", "The rabbit likes carrots."),
    # Page 167: three pictured items and six text-only boxes about feed.
    vocab("사료/먹이", "saryo/meogi", "தீவனம் / இரை.", "feed/food", FEED, 167,
          "사료 한 포대가 무거워요.", "Saryo han podaega mugeowoyo.", "ஒரு மூட்டைத் தீவனம் கனமாக உள்ளது.", "One sack of feed is heavy."),
    vocab("짚", "jip", "வைக்கோல்.", "straw", FEED, 167,
          "바닥에 짚을 깔았어요.", "Badage jipeul kkarasseoyo.", "தரையில் வைக்கோலை விரித்தேன்.", "I spread straw on the floor."),
    vocab("바가지", "bagaji", "கைப்பிடிக் கிண்ணம்.", "bowl with handle", FEED, 167,
          "바가지로 물을 퍼요.", "Bagajiro mureul peoyo.", "கைப்பிடிக் கிண்ணத்தால் தண்ணீர் அள்ளுகிறேன்.", "I scoop water with a bowl with a handle."),
    vocab("급이기", "geubigi", "தீவனமூட்டி.", "feeder", FEED, 167,
          "급이기를 새것으로 바꿨어요.", "Geubigireul saegeoseuro bakkwosseoyo.", "தீவனமூட்டியைப் புதியதாக மாற்றினோம்.", "We replaced the feeder with a new one.", "medium"),
    vocab("사료조", "saryojo", "தீவனத் தொட்டி.", "feed bin", FEED, 167,
          "사료조가 비어 있어요.", "Saryojoga bieo isseoyo.", "தீவனத் தொட்டி காலியாக உள்ளது.", "The feed bin is empty.", "medium"),
    vocab("급수기", "geupsugi", "நீரூட்டி.", "waterer", FEED, 167,
          "급수기에서 물이 안 나와요.", "Geupsugieseo muri an nawayo.", "நீரூட்டியிலிருந்து தண்ணீர் வரவில்லை.", "No water comes out of the waterer.", "medium"),
    vocab("배합 사료", "baehap saryo", "கலப்புத் தீவனம்.", "compound feed", FEED, 167,
          "어제 배합 사료를 주문했어요.", "Eoje baehap saryoreul jumunhaesseoyo.", "நேற்று கலப்புத் தீவனம் ஆர்டர் செய்தேன்.", "I ordered compound feed yesterday.", "medium"),
    vocab("조사료", "josaryo", "நார்த்தீவனம்.", "coarse forage", FEED, 167,
          "조사료는 섬유질이 많아요.", "Josaryoneun seomyujiri manayo.", "நார்த்தீவனத்தில் நார்ச்சத்து அதிகம்.", "Coarse forage has a lot of fiber.", "medium"),
    vocab("계량컵", "gyeryangkeop", "அளவுக் கோப்பை.", "measuring cup", FEED, 167,
          "계량컵으로 물의 양을 재요.", "Gyeryangkeobeuro murui yangeul jaeyo.", "அளவுக் கோப்பையால் தண்ணீரின் அளவை அளக்கிறேன்.", "I measure the amount of water with a measuring cup."),
    # Page 167: two related words in the blue strip.
    vocab("키우다", "kiuda", "வளர்த்தல்.", "to raise", FEEDING_RELATED, 167,
          "집에서 고양이를 키워요.", "Jibeseo goyangireul kiwoyo.", "வீட்டில் பூனை வளர்க்கிறேன்.", "I raise a cat at home."),
    vocab("농장", "nongjang", "பண்ணை.", "farm", FEEDING_RELATED, 167,
          "농장이 집에서 멀어요.", "Nongjangi jibeseo meoreoyo.", "பண்ணை வீட்டிலிருந்து தூரத்தில் உள்ளது.", "The farm is far from home."),
    # Page 170: three pairs of farm and barn names, then four pictured items.
    vocab("소 농장/소 축사", "so nongjang/so chuksa", "மாட்டுப் பண்ணை / கொட்டில்.", "cow farm/cow barn", BARN, 170,
          "소 축사에 소가 열 마리 있어요.", "So chuksae soga yeol mari isseoyo.", "மாட்டுக் கொட்டிலில் பத்து மாடுகள் உள்ளன.", "There are ten cows in the cow barn."),
    vocab("돼지 농장/돼지 축사", "dwaeji nongjang/dwaeji chuksa", "பன்றிப் பண்ணை / கொட்டில்.", "pig farm/pig barn", BARN, 170,
          "돼지 농장에서 3년 일했어요.", "Dwaeji nongjangeseo samnyeon ilhaesseoyo.", "பன்றிப் பண்ணையில் மூன்று ஆண்டுகள் வேலை செய்தேன்.", "I worked at a pig farm for three years."),
    vocab("닭 농장/양계장", "dak nongjang/yanggyejang", "கோழிப் பண்ணை.", "chicken farm/poultry house", BARN, 170,
          "양계장에서 달걀을 모아요.", "Yanggyejangeseo dalgyareul moayo.", "கோழிப் பண்ணையில் முட்டைகளைச் சேகரிக்கிறேன்.", "I gather eggs at the poultry house."),
    vocab("분뇨", "bunnyo", "சாணம்; கழிவு.", "manure", BARN, 170,
          "분뇨 냄새가 심해요.", "Bunnyo naemsaega simhaeyo.", "சாணத்தின் நாற்றம் அதிகமாக உள்ளது.", "The smell of manure is strong.", "medium"),
    vocab("분뇨 탱크", "bunnyo taengkeu", "சாணக் கழிவுத் தொட்டி.", "manure tank", BARN, 170,
          "분뇨 탱크가 꽉 찼어요.", "Bunnyo taengkeuga kkwak chasseoyo.", "சாணக் கழிவுத் தொட்டி நிரம்பிவிட்டது.", "The manure tank is full.", "medium"),
    vocab("건초", "geoncho", "உலர் புல்.", "hay", BARN, 170,
          "건초를 창고에 쌓아 두었어요.", "Geonchoreul changgoe ssaa dueosseoyo.", "உலர் புல்லைக் கிடங்கில் அடுக்கி வைத்தேன்.", "I stacked the hay in the warehouse.", "medium"),
    vocab("트랙터", "teuraekteo", "டிராக்டர்.", "tractor", BARN, 170,
          "트랙터로 건초를 옮겨요.", "Teuraekteoro geonchoreul omgyeoyo.", "டிராக்டரால் உலர் புல்லை எடுத்துச் செல்கிறேன்.", "I move the hay with a tractor."),
    # Page 170: the six boxes of the flow chart under 축사 청소는 어떻게 할까요?
    # The Tamil card labels are short so they fit the word cards; each example gives the full sense.
    vocab("소를 다른 우방으로 이동시켜요.", "soreul dareun ubangeuro idongsikyeoyo", "மாடுகளை இடம் மாற்றுதல்.", "Move the cows to another stall.", STEPS, 170,
          "청소하기 전에 소를 다른 우방으로 이동시켜요.", "Cheongsohagi jeone soreul dareun ubangeuro idongsikyeoyo.", "சுத்தம் செய்வதற்கு முன் மாடுகளை வேறு தடுப்பறைக்கு மாற்றுகிறோம்.", "Before cleaning, we move the cows to another stall.", "medium"),
    vocab("톱밥과 분뇨를 치워요.", "topbapgwa bunnyoreul chiwoyo", "மரத்தூள், சாணம் அகற்றல்.", "Remove the sawdust and manure.", STEPS, 170,
          "삽으로 톱밥과 분뇨를 치워요.", "Sabeuro topbapgwa bunnyoreul chiwoyo.", "மண்வாரியால் மரத்தூளையும் சாணத்தையும் அகற்றுகிறோம்.", "We remove the sawdust and manure with a shovel.", "medium"),
    vocab("물청소를 해요.", "mulcheongsoreul haeyo", "தண்ணீரால் கழுவுதல்.", "Wash with water.", STEPS, 170,
          "축사 바닥은 물청소를 해요.", "Chuksa badageun mulcheongsoreul haeyo.", "கொட்டில் தரையைத் தண்ணீரால் கழுவுகிறோம்.", "We wash the barn floor with water."),
    vocab("분무기로 소독약을 뿌려요.", "bunmugiro sodogyageul ppuryeoyo", "கிருமிநாசினி தெளித்தல்.", "Spray disinfectant using a sprayer.", STEPS, 170,
          "마스크를 쓰고 분무기로 소독약을 뿌려요.", "Maseukeureul sseugo bunmugiro sodogyageul ppuryeoyo.", "முகக்கவசம் அணிந்து தெளிப்பானால் கிருமிநாசினி தெளிக்கிறோம்.", "We put on a mask and spray disinfectant using a sprayer.", "medium"),
    vocab("바닥을 말려요.", "badageul mallyeoyo", "தரையை உலர்த்துதல்.", "Dry the floor.", STEPS, 170,
          "창문을 열고 바닥을 말려요.", "Changmuneul yeolgo badageul mallyeoyo.", "ஜன்னலைத் திறந்து தரையை உலர்த்துகிறோம்.", "We open the windows and dry the floor."),
    vocab("소를 다시 우방으로 이동시켜요.", "soreul dasi ubangeuro idongsikyeoyo", "மாடுகளைத் திரும்ப விடுதல்.", "Move the cows back to the stall.", STEPS, 170,
          "청소가 끝나면 소를 다시 우방으로 이동시켜요.", "Cheongsoga kkeunnamyeon soreul dasi ubangeuro idongsikyeoyo.", "சுத்தம் முடிந்ததும் மாடுகளை மீண்டும் தடுப்பறைக்கு மாற்றுகிறோம்.", "When the cleaning is done, we move the cows back to the stall.", "medium"),
    # Page 170: one related word in the blue strip.
    vocab("톱밥", "topbap", "மரத்தூள்.", "sawdust", BARN_RELATED, 170,
          "새 톱밥이 도착했어요.", "Sae topbabi dochakhaesseoyo.", "புதிய மரத்தூள் வந்து சேர்ந்தது.", "The new sawdust has arrived."),
]

category_descriptions = {
    ANIMALS: "Seven farm animals and three kinds of livestock farming pictured on page 167.",
    FEED: "Nine words for feed, feeding tools, and barn equipment on page 167.",
    FEEDING_RELATED: "Two useful words printed in the page 167 related-word strip.",
    BARN: "Three kinds of farm buildings, manure, hay, and equipment pictured on page 170.",
    STEPS: "The six steps of the barn-cleaning flow chart on page 170, in printed order.",
    BARN_RELATED: "The one useful word printed in the page 170 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    ANIMALS: "livestock-and-farming",
    FEED: "feed-and-equipment",
    FEEDING_RELATED: "feeding-livestock-related-words",
    BARN: "barns-and-equipment",
    STEPS: "barn-cleaning-steps",
    BARN_RELATED: "barn-cleaning-related-words",
}

vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch46-v{item_index:03d}",
        "chapter": 46,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-46/vocabulary/items/ch46-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-46", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "past-experience-eun-jeogi-itda",
        "koreanPattern": "-(으)ㄴ 적이 있다, 없다",
        "tamilTitle": "‘செய்திருக்கிறேன் / செய்ததில்லை’ என்று அனுபவத்தைச் சொல்லுதல்",
        "beginnerSummaryTamil": "கடந்த காலத்தில் ஒன்றைச் செய்த அனுபவம் இருக்கிறது என்றால் -(으)ㄴ 적이 있다, இல்லை என்றால் -(으)ㄴ 적이 없다 என்று வினைச்சொல்லுடன் சேர்த்துச் சொல்ல வேண்டும்.",
        "rules": [
            {
                "titleTamil": "இறுதி மெய் இருந்தால்",
                "formula": "받침 ○ + -은 적이 있다, 없다 · 먹다 → 먹은 적이 있다, 없다",
                "explanationTamil": "வினைச்சொல்லின் வேரில் இறுதி மெய் இருந்தால் -은 적이 있다, 없다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறுதி மெய் இல்லாவிட்டால்",
                "formula": "받침 × + -ㄴ 적이 있다, 없다 · 가다 → 간 적이 있다, 없다",
                "explanationTamil": "வேரில் இறுதி மெய் இல்லாவிட்டால் -ㄴ 적이 있다, 없다 சேர்க்கவும்.",
            },
            {
                "titleTamil": "இறுதி மெய் ㄹ என்றால்",
                "formula": "받침 ‘ㄹ’ → -ㄴ 적이 있다, 없다 · 만들다 → 만든 적이 있다, 없다",
                "explanationTamil": "வேர் ㄹ இல் முடிந்தால் அந்த ㄹ நீங்கி, அதன் இடத்தில் ㄴ வரும்.",
            },
        ],
        "examples": [
            {
                "korean": "떡볶이를 먹어 본 적이 없어요.",
                "romanization": "Tteokbokkireul meogeo bon jeogi eopseoyo.",
                "tamilMeaning": "நான் தொக்பொக்கி சாப்பிட்டதில்லை.",
                "source": "textbook",
                "sourcePage": 168,
            },
            {
                "korean": "고향에서 닭을 키운 적이 있어요.",
                "romanization": "Gohyangeseo dalgeul kiun jeogi isseoyo.",
                "tamilMeaning": "சொந்த ஊரில் கோழி வளர்த்திருக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 168,
            },
            {
                "korean": "양우 농가에서 일해 본 적이 있어요.",
                "romanization": "Yangu nonggaeseo ilhae bon jeogi isseoyo.",
                "tamilMeaning": "மாடு வளர்க்கும் பண்ணையில் வேலை செய்திருக்கிறேன்.",
                "source": "textbook",
                "sourcePage": 168,
            },
        ],
        "tipTamil": "‘செய்து பார்த்த அனுபவம்’ என்று சொல்ல -아/어 보다 உடன் சேர்த்து -아/어 본 적이 있다, 없다 என்று அடிக்கடி சொல்வார்கள்: 먹어 본 적이 없어요, 일해 본 적이 있어요.",
        "sourcePages": [168],
    },
    {
        "id": "make-or-let-someone-ge-hada",
        "koreanPattern": "-게 하다",
        "tamilTitle": "மற்றவரை ஒன்றைச் செய்ய வைத்தல் அல்லது செய்ய அனுமதித்தல்",
        "beginnerSummaryTamil": "வேறொருவரை ஒரு வேலையைச் செய்ய வைப்பதையோ செய்ய அனுமதிப்பதையோ சொல்ல வினைச்சொல்லுடன் -게 하다 சேர்க்கப்படுகிறது. தமிழில் ‘…செய்ய வைத்தார்’ அல்லது ‘…செய்ய விட்டார்’ என்று சொல்லலாம்.",
        "rules": [
            {
                "titleTamil": "வினைச்சொல் + -게 하다",
                "formula": "옮기다 → 옮기게 하다 · 가져오다 → 가져오게 하다",
                "explanationTamil": "வினைச்சொல்லின் 다-வை நீக்கி -게 하다 சேர்க்கவும். இறுதி மெய் இருந்தாலும் இல்லாவிட்டாலும் வடிவம் மாறாது.",
            },
            {
                "titleTamil": "யாரைச் செய்ய வைக்கிறோம்: -에게",
                "formula": "A이/가 B에게 …-게 하다",
                "explanationTamil": "வேலையைச் செய்ய வைப்பவர் A; உண்மையில் வேலையைச் செய்பவர் B. B-க்குப் பின் -에게 அல்லது -한테 வரும்.",
            },
            {
                "titleTamil": "பெயரடை + -게 하다",
                "formula": "시끄럽다 → 시끄럽게 하다",
                "explanationTamil": "பெயரடையுடன் சேரும்போது ஒன்றை அந்த நிலைக்கு ஆக்குதல் என்று பொருள்படும்: 시끄럽게 하다 = சத்தம் உண்டாக்குதல்.",
            },
        ],
        "examples": [
            {
                "korean": "소가 시원한 물을 자주 마시게 하세요.",
                "romanization": "Soga siwonhan mureul jaju masige haseyo.",
                "tamilMeaning": "மாடுகளை அடிக்கடி குளிர்ந்த தண்ணீர் குடிக்க வையுங்கள்.",
                "source": "textbook",
                "sourcePage": 171,
            },
            {
                "korean": "아지자 씨가 다린두 씨에게 상자를 옮기게 했어요.",
                "romanization": "Ajija ssiga Darindu ssiege sangjareul omgige haesseoyo.",
                "tamilMeaning": "அசிசா தரிந்துவைப் பெட்டியை எடுத்துச் செல்ல வைத்தார்.",
                "source": "textbook",
                "sourcePage": 171,
            },
            {
                "korean": "아궁 씨가 마두 씨에게 공구를 가져오게 했어요.",
                "romanization": "Agung ssiga Madu ssiege gonggureul gajyeooge haesseoyo.",
                "tamilMeaning": "அகுங் மாதுவைக் கருவியைக் கொண்டு வர வைத்தார்.",
                "source": "textbook",
                "sourcePage": 171,
            },
            {
                "korean": "도서관에서 시끄럽게 하면 안 돼요.",
                "romanization": "Doseogwaneseo sikkeureopge hamyeon an dwaeyo.",
                "tamilMeaning": "நூலகத்தில் சத்தம் போடக் கூடாது.",
                "source": "textbook",
                "sourcePage": 171,
            },
        ],
        "tipTamil": "வேலையைச் செய்பவருக்கு -에게 சேர்க்க மறக்காதீர்கள். 다린두 씨가 옮겼어요 = தரிந்து தானே எடுத்துச் சென்றார்; 다린두 씨에게 옮기게 했어요 = தரிந்துவை எடுத்துச் செல்ல வைத்தார்.",
        "sourcePages": [171],
    },
]

source_limitations = [
    "Tracks 253, 254, 255, 256, and 257 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Picture conversations, sentence writing, the experience chart, text completion, grammar exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "Six feed and equipment words on page 167, the related words, and the six barn-cleaning steps on page 170 are printed without their own picture, so their flashcards show the printed text box instead of a photo.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 46,
    "slug": "chapter-46",
    "title": "사육 관리",
    "englishTitle": "Livestock Management",
    "description": "Learn vocabulary for farm animals, feed, and barn cleaning, talk about past experience with -(으)ㄴ 적이 있다, 없다, say that you make or let someone do something with -게 하다, and read about meat consumption in Korea.",
    "heroImage": "/images/chapter-46/hero-livestock-management.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "소를 키워 본 적이 있어요?",
        "romanization": "Soreul kiwo bon jeogi isseoyo?",
        "tamilMeaning": "நீங்கள் மாடு வளர்த்திருக்கிறீர்களா?",
        "englishMeaning": "Have you ever raised a cow?",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 166–175",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 166–175. The source-book sidecar preserves the opener and objectives, the page 167 feeding vocabulary and unanswered picture conversations, the page 170 barn-cleaning vocabulary, flow chart, and unanswered text, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the meat consumption article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(166, 176)),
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


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch46-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 166,
    text("사육 관리", "Livestock Management", learnerTamil="கால்நடை வளர்ப்பு மேலாண்மை"),
    [
        block("chapter-opening", "chapter-intro", text("사육 관리", "Livestock Management", learnerTamil="கால்நடை வளர்ப்பு மேலாண்மை"), 1, 166,
            illustration=illustration("hero-livestock-management.webp", "Printed page 166 Chapter 46 opener showing a smiling worker in gloves feeding straw to a brown cow, plus two speech bubbles about raising cows."),
            paragraphs=[
                text("문법: -(으)ㄴ 적이 있다, 없다 · -게 하다", learnerEnglish="Grammar: -(으)ㄴ 적이 있다, 없다 · -게 하다"),
                text("사료 급여 관련 어휘", "Vocabulary Related to Feeding Livestock", learnerTamil="கால்நடைகளுக்குத் தீவனம் கொடுத்தல் தொடர்பான சொற்கள்"),
                text("축사 청소 관련 어휘", "Vocabulary Related to Barn Cleaning", learnerTamil="கொட்டில் சுத்தம் தொடர்பான சொற்கள்"),
                text("문화와 정보: 한국의 육류 소비", "Culture & Information: Korea's Meat Consumption", learnerTamil="கலாச்சாரமும் தகவலும்: கொரியாவின் இறைச்சி நுகர்வு"),
            ],
            examples=[
                text("소를 키워 본 적이 있어요?", learnerEnglish="Have you ever raised a cow?", learnerTamil="நீங்கள் மாடு வளர்த்திருக்கிறீர்களா?"),
                text("아니요, 키워 본 적이 없어요.", learnerEnglish="No, I have never raised one.", learnerTamil="இல்லை, நான் வளர்த்ததில்லை."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 166,
            paragraphs=[
                text("사료 급여 방법에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about the methods of feeding livestock.", learnerTamil="கால்நடைகளுக்குத் தீவனம் கொடுக்கும் முறைகளைப் பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
                text("축사 청소 방법 및 순서에 대해 말할 수 있다.", "Can talk about the methods and procedures for cleaning a barn.", learnerTamil="கொட்டிலைச் சுத்தம் செய்யும் முறைகளையும் வரிசையையும் பற்றிப் பேச முடியும்."),
            ]),
    ]))

PICTURE_CONVERSATIONS = text("그림을 보고 대화를 완성하세요.", "Look at the pictures and complete the conversations.", learnerTamil="படங்களைப் பார்த்து உரையாடல்களை நிறைவு செய்யுங்கள்.")
pages.append(page(2, 167,
    text("어휘 1 · 사료 급여", "VOCABULARY 1 · Feeding Livestock", learnerTamil="சொற்கள் 1 · தீவனம் கொடுத்தல்"),
    [
        block("feeding-livestock-vocabulary", "vocabulary", text("사료 급여 관련 어휘", "Feeding Livestock", learnerTamil="கால்நடைகளுக்குத் தீவனம் கொடுத்தல் தொடர்பான சொற்கள்"), 2, 167,
            illustration=illustration("vocabulary/feeding-livestock.webp", "Printed page 167 photos of a cow, pig, chicken, sheep, ducks, horse, and rabbit with three kinds of farming, above feed, straw, a scoop, and six text boxes."),
            vocabularyIds=vocabulary_ids(1, 19)),
        block("feeding-livestock-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 167,
            source_note="The blue strip below the page 167 vocabulary contains two related words.",
            vocabularyIds=vocabulary_ids(20, 21)),
        block("feeding-conversation-practice", "activity", PICTURE_CONVERSATIONS, 2, 167,
            illustration=illustration("practice/feeding-conversations.webp", "Printed page 167 four pictures repeated from the vocabulary section beside unanswered conversations about farm work and feeding."),
            activities=[activity("feeding-conversation-completion", "open-response", PICTURE_CONVERSATIONS,
                questions=[
                    question("feeding-conversation-1", text(f"(1) 가: 양돈 농장에서 일해요?\n나: 아니요, {BLANK} 농장에서 일하고 있어요.", learnerEnglish=f"(1) A: Do you work at a pig farm?\nB: No, I am working at a {BLANK} farm.", learnerTamil=f"(1) அ: பன்றிப் பண்ணையில் வேலை செய்கிறீர்களா?\nஆ: இல்லை, {BLANK} பண்ணையில் வேலை செய்துகொண்டிருக்கிறேன்.")),
                    question("feeding-conversation-2", text(f"(2) 가: 이제 뭐 할까요?\n나: 급이기로 소에게 {BLANK}을/를 주세요.", learnerEnglish=f"(2) A: What shall I do now?\nB: Give {BLANK} to the cows with the feeder.", learnerTamil=f"(2) அ: இப்போது என்ன செய்யட்டும்?\nஆ: தீவனமூட்டியால் மாடுகளுக்கு {BLANK} கொடுங்கள்.")),
                    question("feeding-conversation-3", text(f"(3) 가: 삽으로 먹이를 줄까요?\n나: 아니요, {BLANK}(으)로 주세요.", learnerEnglish=f"(3) A: Shall I give them the food with a shovel?\nB: No, give it with {BLANK}.", learnerTamil=f"(3) அ: மண்வாரியால் இரை கொடுக்கட்டுமா?\nஆ: வேண்டாம், {BLANK} பயன்படுத்திக் கொடுங்கள்.")),
                    question("feeding-conversation-4", text(f"(4) 가: 어떤 사료를 먼저 줄까요?\n나: 배합 사료보다는 짚 같은 {BLANK}을/를 주세요.", learnerEnglish=f"(4) A: Which feed shall I give first?\nB: Give {BLANK} such as straw rather than compound feed.", learnerTamil=f"(4) அ: எந்தத் தீவனத்தை முதலில் கொடுக்கட்டும்?\nஆ: கலப்புத் தீவனத்தைவிட வைக்கோல் போன்ற {BLANK} கொடுங்கள்.")),
                ],
                note="No example is completed on the page; all four conversation blanks remain unanswered.")]),
    ]))

EXPERIENCE_SENTENCES = text("[보기]와 같이 문장을 쓰세요.", "Write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை எழுதுங்கள்.")
EXPERIENCE_CHART = text("표에 ○ 또는 X를 하고 [보기]와 같이 대화해 보세요.", "Mark ○ or X in the chart and practice speaking as shown in the example.", learnerTamil="அட்டவணையில் ○ அல்லது X இட்டு, எடுத்துக்காட்டைப் போல உரையாடிப் பயிற்சி செய்யுங்கள்.")
pages.append(page(3, 168,
    text("문법 1 · -(으)ㄴ 적이 있다, 없다", "GRAMMAR 1 · -(으)ㄴ 적이 있다, 없다", learnerTamil="இலக்கணம் 1 · -(으)ㄴ 적이 있다, 없다"),
    [
        block("eun-jeogi-itda-grammar", "grammar", text(korean="-(으)ㄴ 적이 있다, 없다", learnerEnglish="Grammar: -(으)ㄴ 적이 있다, 없다", learnerTamil="கடந்த கால அனுபவத்தைச் சொல்லும் -(으)ㄴ 적이 있다, 없다"), 3, 168,
            illustration=illustration("grammar/eun-jeogi-itda-pattern.webp", "Printed page 168 explanation, conjugation table, and three examples for -(으)ㄴ 적이 있다, 없다."),
            paragraphs=[
                text("‘-(으)ㄴ 적이 있다, 없다’는 동사에 붙어 어떤 일을 과거에 경험해 보았거나 경험해 보지 못하였음을 나타낸다.", "‘-(으)ㄴ 적이 있다, 없다’ is attached to verbs to indicate whether one has or does not have experience doing something in the past.", learnerTamil="‘-(으)ㄴ 적이 있다, 없다’ வினைச்சொல்லுடன் சேர்ந்து, கடந்த காலத்தில் ஒன்றைச் செய்த அனுபவம் இருக்கிறதா இல்லையா என்பதைக் காட்டுகிறது."),
                text("받침 ○: -은 적이 있다, 없다 (먹다 → 먹은 적이 있다, 없다)\n받침 ×, 받침 ‘ㄹ’: -ㄴ 적이 있다, 없다 (가다 → 간 적이 있다, 없다 · 만들다 → 만든 적이 있다, 없다)", learnerEnglish="After a final consonant use -은 적이 있다, 없다; after a vowel or a final ㄹ use -ㄴ 적이 있다, 없다.", learnerTamil="இறுதி மெய் இருந்தால் -은 적이 있다, 없다; இறுதி மெய் இல்லாவிட்டால் அல்லது ㄹ இருந்தால் -ㄴ 적이 있다, 없다."),
            ],
            examples=[
                text("떡볶이를 먹어 본 적이 없어요.", learnerEnglish="I have never eaten tteokbokki.", learnerTamil="நான் தொக்பொக்கி சாப்பிட்டதில்லை."),
                text("고향에서 닭을 키운 적이 있어요.", learnerEnglish="I have raised chickens in my hometown.", learnerTamil="சொந்த ஊரில் கோழி வளர்த்திருக்கிறேன்."),
                text("양우 농가에서 일해 본 적이 있어요.", learnerEnglish="I have worked at a cattle farm.", learnerTamil="மாடு வளர்க்கும் பண்ணையில் வேலை செய்திருக்கிறேன்."),
            ]),
        block("experience-sentence-practice", "activity", EXPERIENCE_SENTENCES, 3, 168,
            illustration=illustration("practice/experience-sentences.webp", "Printed page 168 one completed example and four cue boxes marked with a circle or a cross above blank answer lines."),
            examples=[text("고향에서 소를 키우다 ○ → 고향에서 소를 키운 적이 있어요.", learnerEnglish="raise cows in one’s hometown ○ → I have raised cows in my hometown.", learnerTamil="சொந்த ஊரில் மாடு வளர்த்தல் ○ → சொந்த ஊரில் மாடு வளர்த்திருக்கிறேன்.")],
            activities=[activity("experience-sentence-writing", "open-response", EXPERIENCE_SENTENCES,
                questions=[
                    question("experience-sentence-1", text(f"(1) 모내기를 해 보다 ○\n{BLANK}.", learnerEnglish=f"(1) try planting rice seedlings ○\n{BLANK}.", learnerTamil=f"(1) நெல் நாற்று நட்டுப் பார்த்தல் ○\n{BLANK}.")),
                    question("experience-sentence-2", text(f"(2) 전기 용접기를 사용하다 ×\n{BLANK}.", learnerEnglish=f"(2) use an electric welder ×\n{BLANK}.", learnerTamil=f"(2) மின்சார வெல்டிங் கருவியைப் பயன்படுத்துதல் ×\n{BLANK}.")),
                    question("experience-sentence-3", text(f"(3) 밀링 작업을 해 보다 ×\n{BLANK}.", learnerEnglish=f"(3) try milling work ×\n{BLANK}.", learnerTamil=f"(3) மில்லிங் வேலை செய்து பார்த்தல் ×\n{BLANK}.")),
                    question("experience-sentence-4", text(f"(4) 양계장에서 일하다 ○\n{BLANK}.", learnerEnglish=f"(4) work at a poultry house ○\n{BLANK}.", learnerTamil=f"(4) கோழிப் பண்ணையில் வேலை செய்தல் ○\n{BLANK}.")),
                ],
                note="The ○ and × marks are printed beside each cue. Only the example is complete; all four answer lines remain blank.")]),
        block("experience-chart-speaking", "activity", EXPERIENCE_CHART, 3, 168,
            illustration=illustration("practice/experience-chart-speaking.webp", "Printed page 168 chart of three feeder experiences with marks in the example column and empty columns for me and a friend, beside a completed sample dialogue."),
            examples=[text("가: 급이기 작동 방법을 배운 적이 있어요?\n나: 네, 배운 적이 있어요.\n가: 그럼 급이기를 작동할 수 있지요?\n나: 네, 해 본 적이 있어요.\n가: 급이기를 쓴 후에 세척도 해 보았지요?\n나: 아니요, 세척은 해 본 적이 없어요.",
                learnerEnglish="A: Have you ever learned how to operate a feeder?\nB: Yes, I have learned it.\nA: Then you can operate the feeder, right?\nB: Yes, I have done it.\nA: You have also washed the feeder after using it, right?\nB: No, I have never washed it.",
                learnerTamil="அ: தீவனமூட்டியை இயக்கும் முறையைக் கற்றிருக்கிறீர்களா?\nஆ: ஆம், கற்றிருக்கிறேன்.\nஅ: அப்படியானால் தீவனமூட்டியை இயக்க முடியும் அல்லவா?\nஆ: ஆம், செய்திருக்கிறேன்.\nஅ: தீவனமூட்டியைப் பயன்படுத்திய பிறகு கழுவியும் இருக்கிறீர்கள் அல்லவா?\nஆ: இல்லை, கழுவியதில்லை.")],
            activities=[activity("experience-chart-cues", "speaking", EXPERIENCE_CHART,
                prompt_items=[
                    text("급이기 작동 방법을 배우다 — [보기] ○ · 나 ____ · 친구 ____", learnerEnglish="learn how to operate a feeder — [example] ○ · me ____ · friend ____", learnerTamil="தீவனமூட்டியை இயக்கும் முறையைக் கற்றல் — [எடுத்துக்காட்டு] ○ · நான் ____ · நண்பர் ____"),
                    text("급이기를 작동해 보다 — [보기] ○ · 나 ____ · 친구 ____", learnerEnglish="try operating a feeder — [example] ○ · me ____ · friend ____", learnerTamil="தீவனமூட்டியை இயக்கிப் பார்த்தல் — [எடுத்துக்காட்டு] ○ · நான் ____ · நண்பர் ____"),
                    text("급이기를 쓴 후 세척을 해 보다 — [보기] × · 나 ____ · 친구 ____", learnerEnglish="try washing the feeder after using it — [example] × · me ____ · friend ____", learnerTamil="தீவனமூட்டியைப் பயன்படுத்திய பின் கழுவிப் பார்த்தல் — [எடுத்துக்காட்டு] × · நான் ____ · நண்பர் ____"),
                ],
                note="Only the printed example column is marked. The columns for 나 (me) and 친구 (friend) are blank for the learner to fill in.")]),
    ]))

pages.append(page(4, 169,
    text("대화 1 · 사료 급여", "CONVERSATION 1 · Feeding Livestock", learnerTamil="உரையாடல் 1 · தீவனம் கொடுத்தல்"),
    [
        block("feeding-cows-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 169,
            source_note="Printed audio track 253; no playable recording was supplied or found.",
            illustration=illustration("conversation/feeding-cows-dialogue.webp", "Printed page 169 conversation between the farm owner and Dara about feeding cows, with a photo of a person offering hay to cows in a barn."),
            audio=unavailable_audio(253),
            dialogue=[
                turn("사장님", "Sajangnim", "다라 씨, 사료를 줘 본 적이 있어요?", "Dara, have you ever fed animals before?", "தாரா, நீங்கள் கால்நடைகளுக்குத் தீவனம் கொடுத்திருக்கிறீர்களா?"),
                turn("다라", "Dara", "아니요, 사료를 줘 본 적이 없습니다.", "No. I have never fed them.", "இல்லை, நான் தீவனம் கொடுத்ததில்லை."),
                turn("사장님", "Sajangnim", "그럼 오늘 한번 해 보세요. 소에게 사료를 줄 때는 저울로 재서 양을 맞추세요. 그리고 바가지로 퍼서 주세요.", "Then give it a try today. When feeding the cows, measure the amount using a scale. Then scoop it with a bowl and give it to them.", "அப்படியானால் இன்று ஒருமுறை செய்து பாருங்கள். மாடுகளுக்குத் தீவனம் கொடுக்கும்போது தராசில் எடை பார்த்துச் சரியான அளவை எடுங்கள். பிறகு கைப்பிடிக் கிண்ணத்தால் அள்ளிக் கொடுங்கள்."),
                turn("다라", "Dara", "네, 해 보겠습니다. 그런데 배합 사료랑 조사료를 같이 주면 될까요?", "Alright, I will try. Should I give them both compound feed and coarse forage together?", "சரி, செய்து பார்க்கிறேன். ஆனால் கலப்புத் தீவனத்தையும் நார்த்தீவனத்தையும் சேர்த்துக் கொடுக்கலாமா?"),
                turn("사장님", "Sajangnim", "조사료를 먼저 주고 배합 사료는 나중에 주세요. 두 가지를 같이 주면 배합 사료만 골라 먹거든요.", "Give them the coarse forage first and then the compound feed later. If you give them both together, they will only pick out the compound feed.", "முதலில் நார்த்தீவனத்தைக் கொடுத்துவிட்டு, கலப்புத் தீவனத்தைப் பிறகு கொடுங்கள். இரண்டையும் சேர்த்துக் கொடுத்தால் கலப்புத் தீவனத்தை மட்டும் பொறுக்கித் தின்றுவிடும்."),
                turn("다라", "Dara", "네. 그럼 조사료를 먼저 준 후에 소가 다 먹으면 배합 사료를 주겠습니다.", "Okay. I will give them the coarse forage first and then after they finish give them the compound feed.", "சரி. அப்படியானால் முதலில் நார்த்தீவனத்தைக் கொடுத்து, மாடுகள் முழுவதும் தின்ற பிறகு கலப்புத் தீவனத்தைக் கொடுக்கிறேன்."),
            ]),
        block("feeding-cows-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 169,
            illustration=illustration("practice/feeding-cows-answer-me.webp", "Printed page 169 two unanswered comprehension questions about Dara's feeding experience and the two kinds of feed."),
            activities=[activity("feeding-cows-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("feeding-cows-question-1", text("다라 씨는 사료를 줘 봤어요?", "Has Dara ever fed the animals before?", learnerTamil="தாரா இதற்கு முன் தீவனம் கொடுத்திருக்கிறாரா?")),
                    question("feeding-cows-question-2", text("왜 조사료와 배합 사료를 같이 주면 안 돼요?", "Why shouldn't they feed the animals coarse forage and compound feed together?", learnerTamil="நார்த்தீவனத்தையும் கலப்புத் தீவனத்தையும் ஏன் சேர்த்துக் கொடுக்கக் கூடாது?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("feeding-work-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 169,
            illustration=illustration("practice/feeding-speaking.webp", "Printed page 169 completed sample dialogue and two speaking cue sets about feeding, beside a drawing of a worker scooping feed for cows."),
            examples=[text("가: 이제 무슨 작업을 할까요?\n나: 사료를 줘야 돼요. 사료를 줘 본 적이 있어요?\n가: 네, 사료를 줘 본 적이 있어요.\n나: 잘됐네요. 그럼 여기 있는 바가지를 사용해서 해 보세요.", learnerEnglish="A: What work shall I do now?\nB: You have to give the feed. Have you ever given feed?\nA: Yes, I have given feed.\nB: That’s good. Then try doing it using the bowl here.", learnerTamil="அ: இப்போது என்ன வேலை செய்யட்டும்?\nஆ: தீவனம் கொடுக்க வேண்டும். நீங்கள் தீவனம் கொடுத்திருக்கிறீர்களா?\nஅ: ஆம், தீவனம் கொடுத்திருக்கிறேன்.\nஆ: நல்லது. அப்படியானால் இங்கே உள்ள கைப்பிடிக் கிண்ணத்தைப் பயன்படுத்திச் செய்து பாருங்கள்.")],
            activities=[activity("feeding-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("사료를 주다 · 바가지를 사용하다", learnerEnglish="give feed · use a bowl with a handle", learnerTamil="தீவனம் கொடுத்தல் · கைப்பிடிக் கிண்ணத்தைப் பயன்படுத்துதல்"),
                    text("사료의 무게를 재다 · 저울을 사용하다", learnerEnglish="weigh the feed · use a scale", learnerTamil="தீவனத்தின் எடையை அளத்தல் · தராசைப் பயன்படுத்துதல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("weak-hieut-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 169,
            source_note="Printed audio track 254; no playable recording was supplied or found. The three word groups are kept in the printed order.",
            illustration=illustration("pronunciation/weak-hieut.webp", "Printed page 169 pronunciation rule for a lightly pronounced ㅎ after vowels and ㄴ, ㅁ, ㅇ, ㄹ, with three groups of example words."),
            audio=unavailable_audio(254),
            paragraphs=[text("모음과 공명음(ㄴ, ㅁ, ㅇ, ㄹ) 뒤의 ‘ㅎ’는 약하게 발음할 수 있다.", "‘ㅎ’ can be pronounced lightly after vowels and the consonants ‘ㄴ, ㅁ, ㅇ, ㄹ’.", learnerTamil="உயிரெழுத்துகளுக்கும் ‘ㄴ, ㅁ, ㅇ, ㄹ’ மெய்களுக்கும் பின் வரும் ‘ㅎ’-ஐ லேசாக உச்சரிக்கலாம்.")],
            examples=[
                text("(1) 시험, 고향, 전화, 교환, 위험, 보험, 비행기", learnerEnglish="exam, hometown, telephone, exchange, danger, insurance, airplane", learnerTamil="தேர்வு, சொந்த ஊர், தொலைபேசி, மாற்றுதல், ஆபத்து, காப்பீடு, விமானம்"),
                text("(2) 은행, 번호, 문화, 신호등, 간호사, 삼행시", learnerEnglish="bank, number, culture, traffic light, nurse, three-line acrostic poem", learnerTamil="வங்கி, எண், கலாச்சாரம், போக்குவரத்து விளக்கு, செவிலியர், மூன்று வரிக் கவிதை"),
                text("(3) 명함, 경험, 영향, 운동화, 실행, 발행, 결혼", learnerEnglish="business card, experience, influence, sneakers, execution, issue (publication), marriage", learnerTamil="வணிக அட்டை, அனுபவம், தாக்கம், விளையாட்டுக் காலணி, செயல்படுத்துதல், வெளியீடு, திருமணம்"),
            ]),
    ]))

TEXT_COMPLETION = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="சரியானவற்றைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(5, 170,
    text("어휘 2 · 축사 청소", "VOCABULARY 2 · Barn Cleaning", learnerTamil="சொற்கள் 2 · கொட்டில் சுத்தம்"),
    [
        block("barn-cleaning-vocabulary", "vocabulary", text("축사 청소 관련 어휘", "Barn Cleaning", learnerTamil="கொட்டில் சுத்தம் தொடர்பான சொற்கள்"), 5, 170,
            illustration=illustration("vocabulary/barn-cleaning.webp", "Printed page 170 photos of a cow barn, pig barn, and poultry house, then manure, a manure tank, hay, and a tractor, above a six-step cleaning flow chart."),
            vocabularyIds=vocabulary_ids(22, 28)),
        block("barn-cleaning-steps", "vocabulary", text("축사 청소는 어떻게 할까요?", "How do we clean a barn?", learnerTamil="கொட்டிலை எப்படிச் சுத்தம் செய்வது?"), 5, 170,
            source_note="Arrows on the page link the six boxes in this order.",
            illustration=illustration("vocabulary/barn-cleaning-steps.webp", "Printed page 170 flow chart of six barn-cleaning steps joined by arrows, from moving the cows out to moving them back."),
            vocabularyIds=vocabulary_ids(29, 34)),
        block("barn-cleaning-related-words", "related-words", text("관련 어휘", learnerEnglish="Related word", learnerTamil="தொடர்புடைய சொல்"), 5, 170,
            source_note="The blue strip below the page 170 vocabulary contains one related word.",
            vocabularyIds=vocabulary_ids(35, 35)),
        block("barn-cleaning-text-practice", "activity", TEXT_COMPLETION, 5, 170,
            illustration=illustration("practice/barn-cleaning-text.webp", "Printed page 170 five-item word bank and a short text about cleaning a barn with five numbered blanks."),
            activities=[activity("barn-cleaning-text-completion", "open-response", TEXT_COMPLETION,
                prompt_items=[
                    text("물청소", learnerEnglish="washing with water", learnerTamil="தண்ணீரால் கழுவுதல்"),
                    text("소독약", learnerEnglish="disinfectant", learnerTamil="கிருமிநாசினி"),
                    text("분뇨", learnerEnglish="manure", learnerTamil="சாணம்"),
                    text("톱밥", learnerEnglish="sawdust", learnerTamil="மரத்தூள்"),
                    text("우방", learnerEnglish="cow stall", learnerTamil="மாட்டுத் தடுப்பறை"),
                ],
                questions=[
                    question("barn-cleaning-text", text(
                        f"저는 오늘 축사 청소를 했어요. 먼저 소를 다른 (1) {BLANK}(으)로 이동시켰어요. 그리고 더러운 (2) {BLANK}을/를 치우고, (3) {BLANK}을/를 한 후에 분무기로 (4) {BLANK}을/를 뿌리고 바닥을 말렸어요. 바닥이 마른 후에 새로운 (5) {BLANK}을/를 깔았어요.",
                        learnerEnglish=f"I cleaned the barn today. First I moved the cows to another (1) {BLANK}. Then I removed the dirty (2) {BLANK}, did the (3) {BLANK}, sprayed (4) {BLANK} with a sprayer, and dried the floor. After the floor dried, I spread new (5) {BLANK}.",
                        learnerTamil=f"நான் இன்று கொட்டிலைச் சுத்தம் செய்தேன். முதலில் மாடுகளை வேறு (1) {BLANK} மாற்றினேன். பிறகு அழுக்கான (2) {BLANK} அகற்றி, (3) {BLANK} செய்த பின் தெளிப்பானால் (4) {BLANK} தெளித்துத் தரையை உலர்த்தினேன். தரை உலர்ந்த பிறகு புதிய (5) {BLANK} விரித்தேன்.")),
                ],
                note="No example is completed on the page; the word bank and all five blanks remain unanswered.")]),
    ]))

GE_HADA_CHANGES = text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்.")
GE_HADA_TEXT = text("그림을 보고 글을 완성하세요.", "Look at the pictures and complete the text.", learnerTamil="படங்களைப் பார்த்து உரையை நிறைவு செய்யுங்கள்.")
pages.append(page(6, 171,
    text("문법 2 · -게 하다", "GRAMMAR 2 · -게 하다", learnerTamil="இலக்கணம் 2 · -게 하다"),
    [
        block("ge-hada-grammar", "grammar", text(korean="-게 하다", learnerEnglish="Grammar: -게 하다", learnerTamil="மற்றவரைச் செய்ய வைத்தல் / அனுமதித்தல் என்று சொல்லும் -게 하다"), 6, 171,
            illustration=illustration("grammar/ge-hada-pattern.webp", "Printed page 171 explanation of -게 하다 with three examples and a tip box about using it with adjectives."),
            paragraphs=[
                text("‘-게 하다’는 동사에 붙어 다른 사람에게 어떤 일을 시키거나 허락함을 나타낸다.", "‘-게 하다’ is attached to verbs to indicate making or allowing someone to do something.", learnerTamil="‘-게 하다’ வினைச்சொல்லுடன் சேர்ந்து, மற்றவரை ஒரு செயலைச் செய்ய வைப்பதையோ செய்ய அனுமதிப்பதையோ காட்டுகிறது."),
                text("Tip: ‘-게 하다’가 형용사에 붙으면 어떤 상태가 되도록 만듦을 나타낸다.", "When attached to adjectives, ‘-게 하다’ indicates making something into some state.", learnerTamil="குறிப்பு: ‘-게 하다’ பெயரடையுடன் சேர்ந்தால், ஒன்றை ஒரு குறிப்பிட்ட நிலைக்கு ஆக்குவதைக் காட்டுகிறது."),
            ],
            examples=[
                text("소가 시원한 물을 자주 마시게 하세요.", learnerEnglish="Have the cows drink cool water often.", learnerTamil="மாடுகளை அடிக்கடி குளிர்ந்த தண்ணீர் குடிக்க வையுங்கள்."),
                text("아지자 씨가 다린두 씨에게 상자를 옮기게 했어요.", learnerEnglish="Aziza had Thalindu move the box.", learnerTamil="அசிசா தரிந்துவைப் பெட்டியை எடுத்துச் செல்ல வைத்தார்."),
                text("아궁 씨가 마두 씨에게 공구를 가져오게 했어요.", learnerEnglish="Agung had Madhu bring the tool.", learnerTamil="அகுங் மாதுவைக் கருவியைக் கொண்டு வர வைத்தார்."),
                text("도서관에서 시끄럽게 하면 안 돼요.", learnerEnglish="Tip example: You must not make noise in the library.", learnerTamil="குறிப்பின் எடுத்துக்காட்டு: நூலகத்தில் சத்தம் போடக் கூடாது."),
            ]),
        block("ge-hada-sentence-practice", "activity", GE_HADA_CHANGES, 6, 171,
            illustration=illustration("practice/ge-hada-sentence-changes.webp", "Printed page 171 one completed example and four requests between coworkers above blank answer lines."),
            examples=[text("프엉: 다라 씨, 축사 송풍기를 켜 주세요.\n➡ 프엉 씨가 다라 씨에게 축사 송풍기를 켜게 했어요.", learnerEnglish="Phuong: Dara, please turn on the barn fan.\n➡ Phuong had Dara turn on the barn fan.", learnerTamil="ஃபுவோங்: தாரா, கொட்டிலின் காற்று ஊதியை இயக்குங்கள்.\n➡ ஃபுவோங் தாராவைக் கொட்டிலின் காற்று ஊதியை இயக்க வைத்தார்.")],
            activities=[activity("ge-hada-sentence-change", "open-response", GE_HADA_CHANGES,
                questions=[
                    question("ge-hada-sentence-1", text(f"(1) 자하라: 마두 씨, 상자를 크기별로 분류해 주세요.\n➡ {BLANK}.", learnerEnglish=f"(1) Zahara: Madhu, please sort the boxes by size.\n➡ {BLANK}.", learnerTamil=f"(1) ஜஹாரா: மாது, பெட்டிகளை அளவு வாரியாக வகைப்படுத்துங்கள்.\n➡ {BLANK}.")),
                    question("ge-hada-sentence-2", text(f"(2) 프엉: 다라 씨, 창고에 가서 소독약을 가져오세요.\n➡ {BLANK}.", learnerEnglish=f"(2) Phuong: Dara, go to the warehouse and bring the disinfectant.\n➡ {BLANK}.", learnerTamil=f"(2) ஃபுவோங்: தாரா, கிடங்கிற்குச் சென்று கிருமிநாசினியைக் கொண்டு வாருங்கள்.\n➡ {BLANK}.")),
                    question("ge-hada-sentence-3", text(f"(3) 마두: 아궁 씨, 포장지를 작업장에 갖다 놓으세요.\n➡ {BLANK}.", learnerEnglish=f"(3) Madhu: Agung, take the wrapping paper to the workplace and leave it there.\n➡ {BLANK}.", learnerTamil=f"(3) மாது: அகுங், பொதியும் தாளை வேலை இடத்தில் கொண்டுபோய் வையுங்கள்.\n➡ {BLANK}.")),
                    question("ge-hada-sentence-4", text(f"(4) 아궁: 자하라 씨, 내일까지 박스에 라벨을 붙여 주세요.\n➡ {BLANK}.", learnerEnglish=f"(4) Agung: Zahara, please put labels on the boxes by tomorrow.\n➡ {BLANK}.", learnerTamil=f"(4) அகுங்: ஜஹாரா, நாளைக்குள் பெட்டிகளில் லேபிள் ஒட்டுங்கள்.\n➡ {BLANK}.")),
                ],
                note="Only the printed example is complete; all four answer lines remain blank.")]),
        block("ge-hada-picture-text-practice", "activity", GE_HADA_TEXT, 6, 171,
            illustration=illustration("practice/ge-hada-picture-text.webp", "Printed page 171 drawing of a stern man pointing, surrounded by five speech bubbles with barn-cleaning orders, above a short text with three numbered blanks."),
            activities=[activity("ge-hada-picture-text-completion", "open-response", GE_HADA_TEXT,
                prompt_items=[
                    text("축사가 엉망이네요. 청소하세요.", learnerEnglish="The barn is a mess. Clean it.", learnerTamil="கொட்டில் அலங்கோலமாக இருக்கிறது. சுத்தம் செய்யுங்கள்."),
                    text("프엉 씨, (1) 분뇨를 치우세요.", learnerEnglish="Phuong, (1) remove the manure.", learnerTamil="ஃபுவோங், (1) சாணத்தை அகற்றுங்கள்."),
                    text("다라 씨는 그동안 (2) 톱밥을 가져오세요.", learnerEnglish="Dara, in the meantime, (2) bring the sawdust.", learnerTamil="தாரா, அதற்கிடையில் (2) மரத்தூளைக் கொண்டு வாருங்கள்."),
                    text("바트 씨는 (3) 톱밥을 바닥에 까세요.", learnerEnglish="Batu, (3) spread the sawdust on the floor.", learnerTamil="பாது, (3) மரத்தூளைத் தரையில் விரியுங்கள்."),
                    text("청소가 끝나면 청소 도구를 정리하세요.", learnerEnglish="When the cleaning is done, put away the cleaning tools.", learnerTamil="சுத்தம் முடிந்ததும் சுத்தம் செய்யும் கருவிகளை ஒழுங்காக வையுங்கள்."),
                ],
                questions=[
                    question("ge-hada-picture-text", text(
                        f"어제 축사를 치우지 않고 퇴근해서 축사가 엉망이었습니다. 그래서 상우 씨가 축사를 청소하라고 했습니다.\n프엉 씨에게는 (1) {BLANK}. 다라 씨에게는 그동안 (2) {BLANK}.\n바트 씨에게는 다라 씨가 가져온 (3) {BLANK}. 그리고 청소가 끝나면 청소 도구를 정리하라고 했습니다.",
                        learnerEnglish=f"We left work yesterday without cleaning the barn, so the barn was a mess. So Sangwoo told us to clean the barn.\nPhuong: (1) {BLANK}. Dara, in the meantime: (2) {BLANK}.\nBatu, with what Dara brought: (3) {BLANK}. And he told us to put away the cleaning tools when the cleaning was done.",
                        learnerTamil=f"நேற்று கொட்டிலைச் சுத்தம் செய்யாமல் வேலையிலிருந்து கிளம்பியதால் கொட்டில் அலங்கோலமாக இருந்தது. அதனால் சாங்வூ கொட்டிலைச் சுத்தம் செய்யச் சொன்னார்.\nஃபுவோங்கை (1) {BLANK}. அதற்கிடையில் தாராவை (2) {BLANK}.\nபாதுவை, தாரா கொண்டு வந்த (3) {BLANK}. மேலும், சுத்தம் முடிந்ததும் சுத்தம் செய்யும் கருவிகளை ஒழுங்காக வைக்கச் சொன்னார்.")),
                ],
                note="The five orders are printed in speech bubbles; (1), (2), and (3) mark the underlined parts to use. No example is completed, and all three blanks remain unanswered.")]),
    ]))

pages.append(page(7, 172,
    text("대화 2 · 축사 청소", "CONVERSATION 2 · Barn Cleaning", learnerTamil="உரையாடல் 2 · கொட்டில் சுத்தம்"),
    [
        block("barn-cleaning-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 172,
            source_note="Printed audio track 255; no playable recording was supplied or found.",
            illustration=illustration("conversation/barn-cleaning-dialogue.webp", "Printed page 172 conversation between the farm owner and Phuong about cleaning and disinfecting the barn, with a photo of a person in protective clothing spraying a barn."),
            audio=unavailable_audio(255),
            dialogue=[
                turn("사장님", "Sajangnim", "프엉 씨, 오후에는 축사 청소를 해야 돼요.", "Phuong, we need to clean the barn this afternoon.", "ஃபுவோங், பிற்பகலில் கொட்டிலைச் சுத்தம் செய்ய வேண்டும்."),
                turn("프엉", "Phuong", "그럼 지금 소들을 다른 우방으로 이동시킬까요?", "Then should we move the cows to another stall now?", "அப்படியானால் இப்போது மாடுகளை வேறு தடுப்பறைக்கு மாற்றட்டுமா?"),
                turn("사장님", "Sajangnim", "혼자 하기 힘드니까 다라 씨랑 같이 하세요. 나는 트랙터로 톱밥 좀 가져올게요. 참, 소독도 해야 되는데…….", "It’s hard to do alone, so do it with Dara. I’ll go get some sawdust with the tractor. Oh, and we need to disinfect as well…", "தனியாகச் செய்வது கஷ்டம் என்பதால் தாராவுடன் சேர்ந்து செய்யுங்கள். நான் டிராக்டரில் கொஞ்சம் மரத்தூள் கொண்டு வருகிறேன். ஓ, கிருமிநீக்கமும் செய்ய வேண்டுமே…"),
                turn("프엉", "Phuong", "소독이요? 지난주에 소독을 했는데요.", "Disinfect? But we disinfected last week.", "கிருமிநீக்கமா? கடந்த வாரம் கிருமிநீக்கம் செய்தோமே."),
                turn("사장님", "Sajangnim", "일주일에 한 번씩 소독해야 소들이 병에 걸리지 않아요. 소 이동시키고 다라 씨한테 청소 도구 좀 가져오게 하고, 프엉 씨는 소독할 준비를 좀 해 주세요. 다라 씨는 소독을 해 본 적이 없거든요.", "We need to disinfect once a week so the cows don’t get sick. Move the cows and have Dara bring the cleaning tools. Phuong, please prepare for the disinfecting. Dara has never done the disinfecting before.", "வாரத்திற்கு ஒருமுறை கிருமிநீக்கம் செய்தால்தான் மாடுகளுக்கு நோய் வராது. மாடுகளை மாற்றிவிட்டு, தாராவைச் சுத்தம் செய்யும் கருவிகளைக் கொண்டு வர வையுங்கள்; ஃபுவோங், நீங்கள் கிருமிநீக்கத்திற்கான ஏற்பாட்டைச் செய்யுங்கள். ஏனென்றால் தாரா கிருமிநீக்கம் செய்ததில்லை."),
                turn("프엉", "Phuong", "네, 사장님. 알겠습니다.", "Yes, Sajangnim. Understood.", "சரி முதலாளி, புரிந்தது."),
            ]),
        block("barn-cleaning-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 172,
            illustration=illustration("practice/barn-cleaning-answer-me.webp", "Printed page 172 two unanswered comprehension questions about who moves the cows and what Phuong is asked to do."),
            activities=[activity("barn-cleaning-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("barn-cleaning-question-1", text("누가 소들을 다른 우방으로 이동시켜요?", "Who will move the cows to another stall?", learnerTamil="மாடுகளை வேறு தடுப்பறைக்கு யார் மாற்றுவார்கள்?")),
                    question("barn-cleaning-question-2", text("사장님은 프엉 씨에게 무슨 일을 시켰어요?", "What task did Phuong's sajangnim assign to her?", learnerTamil="முதலாளி ஃபுவோங்கிடம் என்ன வேலையைச் செய்யச் சொன்னார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("barn-work-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 172,
            illustration=illustration("practice/barn-work-speaking.webp", "Printed page 172 completed sample dialogue and two speaking cue sets about barn work, beside a drawing of a worker shoveling in a barn with a cow."),
            examples=[text("가: 분뇨를 치울까요?\n나: 아니요, 다라 씨에게 분뇨를 치우게 하세요. 그동안에 프엉 씨는 창고에 가서 바가지를 가져오세요.\n가: 네, 알겠습니다.", learnerEnglish="A: Shall I remove the manure?\nB: No, have Dara remove the manure. In the meantime, Phuong, go to the warehouse and bring the bowl.\nA: Yes, understood.", learnerTamil="அ: சாணத்தை அகற்றட்டுமா?\nஆ: வேண்டாம், தாராவைச் சாணத்தை அகற்ற வையுங்கள். அதற்கிடையில் ஃபுவோங், நீங்கள் கிடங்கிற்குச் சென்று கைப்பிடிக் கிண்ணத்தைக் கொண்டு வாருங்கள்.\nஅ: சரி, புரிந்தது.")],
            activities=[activity("barn-work-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("분뇨를 치우다 · 바가지를 가져오다", learnerEnglish="remove the manure · bring a bowl with a handle", learnerTamil="சாணத்தை அகற்றுதல் · கைப்பிடிக் கிண்ணத்தைக் கொண்டு வருதல்"),
                    text("급수기에 물을 넣다 · 사료를 정리하다", learnerEnglish="put water in the waterer · organize the feed", learnerTamil="நீரூட்டியில் தண்ணீர் ஊற்றுதல் · தீவனத்தை ஒழுங்காக வைத்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-was-everything-okay", "useful-expression", text("어제 별일 없었어요?", "Was everything okay yesterday?", learnerTamil="நேற்று எல்லாம் சரியாக இருந்ததா?"), 7, 172,
            source_note="Printed audio track 256; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/was-everything-okay.webp", "Printed page 172 useful expression 어제 별일 없었어요?, meaning ‘Was everything okay yesterday?’, with a short exchange about overtime work."),
            audio=unavailable_audio(256),
            examples=[
                text("가: 어제 별일 없었어요?", "Was everything okay yesterday?", learnerTamil="அ: நேற்று எல்லாம் சரியாக இருந்ததா?"),
                text("나: 네, 별일 없이 야근 잘했습니다.", "Yes, everything went smoothly, including the overtime.", learnerTamil="ஆ: ஆம், எந்தப் பிரச்சினையும் இல்லாமல் இரவு கூடுதல் நேர வேலையை நன்றாகச் செய்தேன்."),
            ]),
    ]))

pages.append(page(8, 173,
    text("문화와 정보 · 한국의 육류 소비", "CULTURE & INFORMATION · Korea’s Meat Consumption", learnerTamil="கலாச்சாரமும் தகவலும் · கொரியாவின் இறைச்சி நுகர்வு"),
    [
        block("meat-consumption-culture", "culture", text("한국의 육류 소비", "Korea’s Meat Consumption", learnerTamil="கொரியாவின் இறைச்சி நுகர்வு"), 8, 173,
            illustration=illustration("culture/meat-consumption.webp", "Printed page 173 article on meat consumption in Korea, with a photo of fried chicken beside glasses of beer."),
            paragraphs=[
                text(
                    "한국인의 육류 소비량은 지난 몇십 년 동안 크게 증가했습니다. 2023년에 처음으로 1인당 육류 소비량이 60kg을 넘어섰는데, 1인당 쌀 소비량(56.4kg)보다 많은 것입니다.",
                    "The meat consumption per capita in Korea has significantly increased over the past few decades. In 2023, the per capita meat consumption exceeded 60kg for the first time, surpassing the per capita rice consumption (56.4kg).",
                    learnerTamil="கொரியர்களின் இறைச்சி நுகர்வு கடந்த சில பத்தாண்டுகளில் பெரிதும் அதிகரித்துள்ளது. 2023-ஆம் ஆண்டில் முதல் முறையாக ஒருவருக்கான இறைச்சி நுகர்வு 60 கிலோவைத் தாண்டியது; இது ஒருவருக்கான அரிசி நுகர்வைவிட (56.4 கிலோ) அதிகம்.",
                ),
                text(
                    "한국인은 소고기, 닭고기, 돼지고기 등 다양한 육류를 즐깁니다. 그중에서도 한국을 대표하는 음식 중 하나로 삼겹살이 꼽힐 정도로 한국인은 돼지고기를 많이 먹습니다.",
                    "Koreans consume a variety of meats, including beef, chicken, and pork. Among them, pork is particularly popular, with dishes like samgyeopsal being one of the representative foods of Korea.",
                    learnerTamil="கொரியர்கள் மாட்டிறைச்சி, கோழி இறைச்சி, பன்றி இறைச்சி எனப் பலவகை இறைச்சிகளை விரும்பிச் சாப்பிடுகிறார்கள். அவற்றில், கொரியாவின் அடையாள உணவுகளில் ஒன்றாகச் சம்கியோப்சல் (பன்றியின் வயிற்றுப் பகுதி இறைச்சி) கருதப்படும் அளவுக்குக் கொரியர்கள் பன்றி இறைச்சியை அதிகம் சாப்பிடுகிறார்கள்.",
                ),
                text(
                    "그 뒤를 이어 소비량이 많은 것은 닭고기와 소고기입니다. 닭고기는 삼계탕, 찜닭, 닭갈비, 프라이드치킨 등 다양한 요리의 재료로 사용됩니다. 특히 한국의 프라이드치킨은 세계적으로 매우 인기가 있습니다. 대구에서는 매년 여름 치킨과 맥주를 함께 즐기는 ‘치맥(치킨+맥주) 페스티벌’이 열리는데 많은 한국인들이 찾아와 치킨 축제를 즐깁니다. 소고기는 육류 중에서도 가장 고급의 식재료로 인식되어 한국에서 나고 자란 소를 가리키는 ‘한우(한국의 소)’는 고급 육류의 대명사처럼 쓰이고 있습니다.",
                    "After pork, chicken and beef are the next most consumed meats. Chicken is used in a variety of dishes such as samgyetang, jjimdak, dakgalbi, and fried chicken. Korean fried chicken, in particular, is extremely popular worldwide. In Daegu, the annual “Chimaek (chicken + beer) Festival” is held every summer, where many Koreans come to enjoy the chicken festival. Beef is regarded as the premium choice among meats, with hanwoo, cattle raised in Korea, seen as a symbol of high-quality meat.",
                    learnerTamil="அதற்கு அடுத்தபடியாக அதிகம் சாப்பிடப்படுவது கோழி இறைச்சியும் மாட்டிறைச்சியும் ஆகும். கோழி இறைச்சி சம்கியேதாங், ஜிம்தாக், தாக்கால்பி, வறுத்த கோழி போன்ற பல உணவுகளில் பயன்படுத்தப்படுகிறது. குறிப்பாகக் கொரிய வறுத்த கோழி உலகம் முழுவதும் மிகவும் பிரபலம். தேகு நகரில் ஒவ்வொரு கோடைக்காலத்திலும் வறுத்த கோழியையும் பீரையும் சேர்த்து ரசிக்கும் ‘சிமேக் (சிக்கன் + பீர்) திருவிழா’ நடைபெறுகிறது; பல கொரியர்கள் வந்து அதை அனுபவிக்கிறார்கள். மாட்டிறைச்சி இறைச்சிகளிலேயே மிக உயர்தரமான உணவுப் பொருளாகக் கருதப்படுகிறது; கொரியாவில் பிறந்து வளர்ந்த மாடுகளைக் குறிக்கும் ‘ஹன்வு (கொரிய மாடு)’ என்ற சொல் உயர்தர இறைச்சிக்கு மறுபெயர் போலப் பயன்படுத்தப்படுகிறது.",
                ),
                text(
                    "이처럼 한국에서는 육류가 많이 소비되고 있지만, 최근 들어서는 건강과 환경 문제에 대한 관심이 증가하면서 채식주의자나 육류 소비를 줄이는 사람들이 늘고 있습니다. 이에 따라 식물성 고기나 비건 제품에 대한 수요도 증가하고 있습니다.",
                    "Despite the high consumption of meat in Korea, recent concerns about health and environmental issues have led to a rise in the number of vegetarians and people reducing their meat consumption. Consequently, there is also growing demand for plant-based meats and vegan products.",
                    learnerTamil="இவ்வாறு கொரியாவில் இறைச்சி அதிகம் சாப்பிடப்பட்டாலும், அண்மைக் காலத்தில் உடல்நலம், சுற்றுச்சூழல் பிரச்சினைகள் மீதான அக்கறை அதிகரித்து வருவதால் சைவ உணவு உண்பவர்களும் இறைச்சி நுகர்வைக் குறைப்பவர்களும் அதிகரித்து வருகிறார்கள். இதனால் தாவர இறைச்சி, வீகன் பொருட்கள் ஆகியவற்றிற்கான தேவையும் அதிகரித்து வருகிறது.",
                ),
            ]),
        block("livestock-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 173,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 173 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["feeding-methods", "barn-cleaning-procedures", "past-experience"],
            paragraphs=[
                text("사료 급여 방법에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about the methods of feeding livestock.", learnerTamil="கால்நடைகளுக்குத் தீவனம் கொடுக்கும் முறைகளைப் பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("축사 청소 방법 및 순서에 대해 말할 수 있다.", "I can talk about the methods and procedures for cleaning a barn.", learnerTamil="கொட்டிலைச் சுத்தம் செய்யும் முறைகளையும் வரிசையையும் பற்றி என்னால் பேச முடியும்."),
                text("어떤 일의 경험 유무에 대해 이야기할 수 있다.", "I can talk about whether one has experience doing something.", learnerTamil="ஒரு வேலையைச் செய்த அனுபவம் இருக்கிறதா இல்லையா என்பதைப் பற்றி என்னால் பேச முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 내용과 관계있는 그림을 고르십시오.", "Choose the picture related to the following statement.", "பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the passage and choose the statement that matches it.", "பின்வரும் பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text("소입니다.", learnerEnglish="It is a cow.", learnerTamil="இது மாடு.")],
        options=[
            option("reading-question-1-option-1", english="① A brown animal with horns and a long tail.", tamil="① கொம்புகளும் நீண்ட வாலும் உள்ள பழுப்பு நிற விலங்கு."),
            option("reading-question-1-option-2", english="② A white bird with a red comb and tail feathers edged in red.", tamil="② சிவப்புக் கொண்டையும் சிவப்பு விளிம்புள்ள வால் இறகுகளும் கொண்ட வெள்ளைப் பறவை."),
            option("reading-question-1-option-3", english="③ A pink animal with a short curly tail.", tamil="③ சுருண்ட சிறிய வால் உள்ள இளஞ்சிவப்பு விலங்கு."),
            option("reading-question-1-option-4", english="④ A white bird with an orange beak and webbed feet.", tamil="④ ஆரஞ்சு அலகும் சவ்வுக் கால்களும் கொண்ட வெள்ளைப் பறவை."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        options=[
            option("reading-question-2-option-1", "① 저울로 무게를 켰어요.", "① I turned on the weight with a scale.", "① தராசால் எடையை இயக்கினேன்."),
            option("reading-question-2-option-2", "② 박스에 라벨을 치웠어요.", "② I cleared away the label on the box.", "② பெட்டியில் லேபிளை அகற்றினேன்."),
            option("reading-question-2-option-3", "③ 바가지로 사료를 발랐어요.", "③ I smeared the feed with a bowl.", "③ கைப்பிடிக் கிண்ணத்தால் தீவனத்தைப் பூசினேன்."),
            option("reading-question-2-option-4", "④ 분무기로 소독약을 뿌렸어요.", "④ I sprayed disinfectant with a sprayer.", "④ தெளிப்பானால் கிருமிநாசினி தெளித்தேன்."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"축사는 일주일에 한 번씩 {BLANK}을/를 해야 합니다. 그렇지 않으면 가축들이 병이 날 수 있기 때문입니다.", learnerEnglish=f"{BLANK} must be done in the barn once a week. Otherwise, the livestock can get sick.", learnerTamil=f"கொட்டிலில் வாரத்திற்கு ஒருமுறை {BLANK} செய்ய வேண்டும். இல்லாவிட்டால் கால்நடைகளுக்கு நோய் வரலாம்.")],
        options=[
            option("reading-question-3-option-1", "① 소독", "① disinfection", "① கிருமிநீக்கம்"),
            option("reading-question-3-option-2", "② 교체", "② replacement", "② மாற்றியமைத்தல்"),
            option("reading-question-3-option-3", "③ 조립", "③ assembly", "③ பொருத்துதல்"),
            option("reading-question-3-option-4", "④ 이동", "④ movement", "④ இடமாற்றம்"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("축산업의 한 종류로 닭고기 또는 계란을 얻기 위해 닭을 키우는 것입니다.", learnerEnglish="It is a type of livestock industry: raising chickens to get chicken meat or eggs.", learnerTamil="இது கால்நடை வளர்ப்புத் தொழிலின் ஒரு வகை; கோழி இறைச்சி அல்லது முட்டை பெறுவதற்காகக் கோழிகளை வளர்ப்பது.")],
        options=[
            option("reading-question-4-option-1", "① 양우", "① cattle farming", "① மாடு வளர்ப்பு"),
            option("reading-question-4-option-2", "② 양계", "② poultry farming", "② கோழி வளர்ப்பு"),
            option("reading-question-4-option-3", "③ 양돈", "③ pig farming", "③ பன்றி வளர்ப்பு"),
            option("reading-question-4-option-4", "④ 양식", "④ fish or seafood farming", "④ மீன் / கடல் உணவு வளர்ப்பு"),
        ]),
    question("reading-question-5", READING_HEADINGS[4],
        stimulus=[text("한국인은 다양한 육류를 즐기며 돼지고기, 닭고기, 소고기 순으로 육류를 소비합니다. 한국인의 육류 소비량은 예전에 비해 크게 늘었습니다. 2023년에 처음으로 1인당 60kg을 넘어섰는데, 이는 1인당 쌀 소비량인 56.4kg보다 많습니다. 그러나 최근에는 건강과 환경 문제에 대한 관심이 증가하면서 채식을 하거나 육류 소비를 줄이는 사람들이 늘고 있습니다.",
            learnerEnglish="Koreans enjoy a variety of meats and consume pork, chicken, and beef, in that order. Their meat consumption has increased greatly compared to the past. In 2023 it passed 60 kg per person for the first time, which is more than the rice consumption of 56.4 kg per person. Recently, however, as interest in health and environmental issues grows, more people are eating vegetarian food or reducing their meat consumption.",
            learnerTamil="கொரியர்கள் பலவகை இறைச்சிகளை விரும்புகிறார்கள்; பன்றி இறைச்சி, கோழி இறைச்சி, மாட்டிறைச்சி என்ற வரிசையில் அதிகம் சாப்பிடுகிறார்கள். முன்பைவிட அவர்களின் இறைச்சி நுகர்வு பெரிதும் அதிகரித்துள்ளது. 2023-ஆம் ஆண்டில் முதல் முறையாக ஒருவருக்கு 60 கிலோவைத் தாண்டியது; இது ஒருவருக்கான அரிசி நுகர்வான 56.4 கிலோவைவிட அதிகம். ஆனால் அண்மைக் காலத்தில் உடல்நலம், சுற்றுச்சூழல் பிரச்சினைகள் மீதான அக்கறை அதிகரித்து வருவதால் சைவ உணவு உண்பவர்களும் இறைச்சி நுகர்வைக் குறைப்பவர்களும் அதிகரித்து வருகிறார்கள்.")],
        options=[
            option("reading-question-5-option-1", "① 채식을 하는 한국인이 줄고 있습니다.", "① The number of Koreans who eat vegetarian food is falling.", "① சைவ உணவு உண்ணும் கொரியர்கள் குறைந்து வருகிறார்கள்."),
            option("reading-question-5-option-2", "② 한국인은 소고기를 가장 많이 먹습니다.", "② Koreans eat beef the most.", "② கொரியர்கள் மாட்டிறைச்சியைத்தான் மிக அதிகமாகச் சாப்பிடுகிறார்கள்."),
            option("reading-question-5-option-3", "③ 한국인은 예전보다 고기를 많이 먹습니다.", "③ Koreans eat more meat than before.", "③ கொரியர்கள் முன்பைவிட அதிகமாக இறைச்சி சாப்பிடுகிறார்கள்."),
            option("reading-question-5-option-4", "④ 한국인의 1인당 쌀 소비량은 육류 소비량보다 많습니다.", "④ Koreans’ per-person rice consumption is higher than their meat consumption.", "④ கொரியர்களின் ஒருவருக்கான அரிசி நுகர்வு இறைச்சி நுகர்வைவிட அதிகம்."),
        ]),
]
pages.append(page(9, 174,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 174,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 174 EPS-TOPIK reading section with five questions about livestock work and meat consumption, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's picture choices are described for accessibility. In question 2 the final verb of each sentence (켰어요, 치웠어요, 발랐어요, 뿌렸어요) is underlined in print, and its translations are literal. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, வினாவுக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("여자가 이어서 할 행동은 무엇입니까?", "What will the woman do next?", "பெண் அடுத்து என்ன செய்வார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① A person in a blue cap pushing a wheelbarrow with a large bale beside a building.", tamil="① நீலத் தொப்பி அணிந்த ஒருவர் கட்டடத்திற்கு அருகில் பெரிய கட்டு உள்ள தள்ளுவண்டியைத் தள்ளுகிறார்."),
            option("listening-question-1-option-2", english="② A person in a blue helmet moving a wheelbarrow of flat packages beside an open door and stacked boxes.", tamil="② நீலத் தலைக்கவசம் அணிந்த ஒருவர் திறந்த கதவுக்கும் அடுக்கிய பெட்டிகளுக்கும் அருகில் தட்டையான பொதிகள் உள்ள தள்ளுவண்டியை நகர்த்துகிறார்."),
            option("listening-question-1-option-3", english="③ A person with a scoop and a yellow cart in front of a row of cows.", tamil="③ வரிசையாக நிற்கும் மாடுகளுக்கு முன்னால் கரண்டியும் மஞ்சள் வண்டியும் வைத்திருக்கும் ஒருவர்."),
            option("listening-question-1-option-4", english="④ A person with a shovel beside a pile on the ground, with a cow behind.", tamil="④ தரையில் உள்ள குவியலுக்கு அருகில் மண்வாரியுடன் ஒருவர்; பின்னால் ஒரு மாடு."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 오전에 청소했어요.", "① I cleaned in the morning.", "① காலையில் சுத்தம் செய்தேன்."),
            option("listening-question-2-option-2", "② 더러워서 청소했어요.", "② I cleaned because it was dirty.", "② அழுக்காக இருந்ததால் சுத்தம் செய்தேன்."),
            option("listening-question-2-option-3", "③ 다라 씨가 청소했어요.", "③ Dara cleaned.", "③ தாரா சுத்தம் செய்தார்."),
            option("listening-question-2-option-4", "④ 두 시간 동안 청소했어요.", "④ I cleaned for two hours.", "④ இரண்டு மணி நேரம் சுத்தம் செய்தேன்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-3-option-1", "① 작업 지시", "① work instructions", "① வேலை அறிவுறுத்தல்"),
            option("listening-question-3-option-2", "② 작업 순서", "② work order (sequence)", "② வேலை வரிசை"),
            option("listening-question-3-option-3", "③ 작업 도구", "③ work tools", "③ வேலைக் கருவிகள்"),
            option("listening-question-3-option-4", "④ 작업 현황", "④ work status", "④ வேலையின் தற்போதைய நிலை"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-4-option-1", "① 물을 많이 뿌려야겠어요.", "① I should spray a lot of water.", "① தண்ணீரை அதிகமாகத் தெளிக்க வேண்டும்."),
            option("listening-question-4-option-2", "② 그럼 소독할 준비를 할게요.", "② Then I’ll get ready to disinfect.", "② அப்படியானால் கிருமிநீக்கம் செய்யத் தயாராகிறேன்."),
            option("listening-question-4-option-3", "③ 축사가 너무 더러운 것 같아요.", "③ The barn seems too dirty.", "③ கொட்டில் மிகவும் அழுக்காக இருப்பது போலிருக்கிறது."),
            option("listening-question-4-option-4", "④ 소독약을 뿌린 후에 청소를 할게요.", "④ I’ll clean after spraying the disinfectant.", "④ கிருமிநாசினி தெளித்த பிறகு சுத்தம் செய்கிறேன்."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[4],
        options=[
            option("listening-question-5-option-1", "① 사료를 정리합니다.", "① She organizes the feed.", "① தீவனத்தை ஒழுங்காக வைப்பார்."),
            option("listening-question-5-option-2", "② 축사 청소를 합니다.", "② She cleans the barn.", "② கொட்டிலைச் சுத்தம் செய்வார்."),
            option("listening-question-5-option-3", "③ 축사 소독을 합니다.", "③ She disinfects the barn.", "③ கொட்டிலில் கிருமிநீக்கம் செய்வார்."),
            option("listening-question-5-option-4", "④ 소독약을 준비합니다.", "④ She prepares the disinfectant.", "④ கிருமிநாசினியைத் தயார் செய்வார்."),
        ]),
]

listening_script = [
    text("1. 남: 사장님, 이제 뭘 할까요?\n여: 축사에 가서 분뇨 좀 치워 주세요.", learnerEnglish="1. Man: Sajangnim, what shall I do now?\nWoman: Please go to the barn and remove the manure.", learnerTamil="1. ஆண்: முதலாளி, இப்போது என்ன செய்யட்டும்?\nபெண்: கொட்டிலுக்குச் சென்று சாணத்தை அகற்றுங்கள்."),
    text("2. 남: 누가 축사 청소를 했어요?", learnerEnglish="2. Man: Who cleaned the barn?", learnerTamil="2. ஆண்: கொட்டிலை யார் சுத்தம் செய்தார்கள்?"),
    text("3. 남: 축사 청소는 다 했어요?\n여: 아니요, 아직 분뇨를 치우고 있어요.", learnerEnglish="3. Man: Have you finished cleaning the barn?\nWoman: No, I am still removing the manure.", learnerTamil="3. ஆண்: கொட்டிலைச் சுத்தம் செய்து முடித்துவிட்டீர்களா?\nபெண்: இல்லை, இன்னும் சாணத்தை அகற்றிக்கொண்டிருக்கிறேன்."),
    text("4. 남: 물청소를 했으니까 축사 소독을 시작합시다.", learnerEnglish="4. Man: We have washed it with water, so let’s start disinfecting the barn.", learnerTamil="4. ஆண்: தண்ணீரால் கழுவிவிட்டதால் கொட்டிலில் கிருமிநீக்கம் செய்யத் தொடங்குவோம்."),
    text("5. 남: 사료 정리하느라 고생했어요. 내일은 축사 청소한 후에 소독도 할 거니까 준비해 주세요.\n여: 소독이요? 지난주에 했는데 또 소독을 해야 돼요?\n남: 일주일에 한 번씩 해야 소들이 병에 걸리지 않거든요.\n여: 네, 알겠어요. 이따가 창고에 가서 소독약을 준비해 놓을게요.", learnerEnglish="5. Man: Thank you for your hard work organizing the feed. Tomorrow we will also disinfect after cleaning the barn, so please get ready.\nWoman: Disinfect? We did it last week; do we have to disinfect again?\nMan: We have to do it once a week so that the cows don’t get sick.\nWoman: Yes, I understand. Later I’ll go to the warehouse and have the disinfectant ready.", learnerTamil="5. ஆண்: தீவனத்தை ஒழுங்குபடுத்தக் கஷ்டப்பட்டீர்கள், நன்றி. நாளை கொட்டிலைச் சுத்தம் செய்த பிறகு கிருமிநீக்கமும் செய்வோம்; அதனால் தயார் செய்யுங்கள்.\nபெண்: கிருமிநீக்கமா? கடந்த வாரம் செய்தோமே, மறுபடியும் செய்ய வேண்டுமா?\nஆண்: வாரத்திற்கு ஒருமுறை செய்தால்தான் மாடுகளுக்கு நோய் வராது.\nபெண்: சரி, புரிந்தது. பிறகு கிடங்கிற்குச் சென்று கிருமிநாசினியைத் தயாராக எடுத்து வைக்கிறேன்."),
]
pages.append(page(10, 175,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 175,
            source_note="Printed audio track 257; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 175 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(257),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 175,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 175 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 46,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 166–175. The sidecar preserves the opener and objectives, all 35 vocabulary entries from pages 167 and 170 including the six barn-cleaning steps, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the meat consumption article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 253–257 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-46.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-46-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-46.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-46-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
