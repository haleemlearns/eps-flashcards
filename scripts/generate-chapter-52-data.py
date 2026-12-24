"""Generate Chapter 52 learner data and its verified source-book sidecar.

Run generate-chapter-52-assets.py against the supplied 52.pdf first. The PDF
itself is not copied into the repository; reviewed WebP scans and crops are
stored under public/images/chapter-52/.
"""
from pathlib import Path
import json

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "images" / "chapter-52"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-24"
SOURCE_FILE = "52.pdf (user-provided source)"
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
            "src": "/images/chapter-52/" + rel,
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
    image_path = f"/images/chapter-52/source-pages/page-{printed}.webp"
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


# Printed English glosses and Korean vocabulary are transcribed from pp. 227 and 230.
# Tamil meanings, romanization, and flashcard examples are supplementary learner support.
# When the last argument of vocab() is given, it holds the printed English gloss and the
# fourth argument holds a clearer learner-support note.
STOCK = "Handling Stock"
STORAGE = "Food Storage"
SUPPLIES = "Kitchen Supplies"
FRESHNESS_RELATED = "Freshness Words"
FOOD_TYPES = "Food Types"
SAFETY = "Food Safety"
UTENSILS = "Kitchen Utensils"
PREP_RELATED = "Food Prep Words"

vocabulary_source = [
    vocab("주문서를 확인하다", "jumunseoreul hwaginhada", "ஆர்டர் படிவத்தைச் சரிபார்த்தல்.", "to check the order form", STOCK, 227,
          "배달이 오면 주문서를 확인해요.", "Baedari omyeon jumunseoreul hwaginhaeyo.", "பொருட்கள் வந்ததும் ஆர்டர் படிவத்தைச் சரிபார்க்கிறேன்.", "I check the order form when the delivery comes.", "medium"),
    vocab("검수하다", "geomsuhada", "வந்த பொருட்களைப் பரிசோதித்தல்; சரிபார்த்தல்.", "to inspect", STOCK, 227,
          "배달된 채소를 꼼꼼히 검수했어요.", "Baedaldoen chaesoreul kkomkkomhi geomsuhaesseoyo.", "வந்து சேர்ந்த காய்கறிகளைக் கவனமாகப் பரிசோதித்தேன்.", "I inspected the delivered vegetables carefully.", "medium"),
    vocab("개봉하다", "gaebonghada", "பொட்டலத்தைத் திறத்தல்; பிரித்தல்.", "to open", STOCK, 227,
          "소스를 개봉한 날짜를 써 주세요.", "Soseureul gaebonghan naljjareul sseo juseyo.", "சாஸைத் திறந்த தேதியை எழுதுங்கள்.", "Please write the date you opened the sauce.", "medium"),
    vocab("소분하다/나누다", "sobunhada/nanuda", "சிறு பகுதிகளாகப் பிரித்தல்.", "to divide up/separate", STOCK, 227,
          "고기를 조금씩 나누어서 보관해요.", "Gogireul jogeumssik nanueoseo bogwanhaeyo.", "இறைச்சியைச் சிறு சிறு பகுதிகளாகப் பிரித்துச் சேமிக்கிறேன்.", "I divide the meat into small portions and store it.", "medium"),
    vocab("냉장 보관", "naengjang bogwan", "குளிர்சாதனப் பெட்டியில் வைத்துப் பாதுகாத்தல்.", "refrigeration", STORAGE, 227,
          "우유는 냉장 보관을 해야 돼요.", "Uyuneun naengjang bogwaneul haeya dwaeyo.", "பாலைக் குளிர்சாதனப் பெட்டியில் வைக்க வேண்டும்.", "Milk must be kept refrigerated."),
    vocab("냉동 보관", "naengdong bogwan", "உறைய வைத்துப் பாதுகாத்தல்.", "freezing", STORAGE, 227,
          "남은 고기는 냉동 보관을 하세요.", "Nameun gogineun naengdong bogwaneul haseyo.", "மீதமுள்ள இறைச்சியை உறைய வைத்துப் பாதுகாத்திடுங்கள்.", "Please freeze the leftover meat."),
    vocab("밀폐용기", "milpyeyonggi", "காற்று புகாத டப்பா.", "airtight container", STORAGE, 227,
          "김치를 밀폐용기에 담았어요.", "Kimchireul milpyeyonggie damasseoyo.", "கிம்ச்சியைக் காற்று புகாத டப்பாவில் போட்டேன்.", "I put the kimchi in an airtight container.", "medium"),
    vocab("소비 기한", "sobi gihan", "காலாவதித் தேதி; உணவைப் பாதுகாப்பாக உண்ணக்கூடிய கடைசி நாள்.", "expiration date", STORAGE, 227,
          "소비 기한이 지난 우유는 버리세요.", "Sobi gihani jinan uyuneun beoriseyo.", "காலாவதித் தேதி கடந்த பாலை எறிந்துவிடுங்கள்.", "Please throw away milk that is past its expiration date.", "medium"),
    vocab("대용량", "daeyongnyang", "அதிக அளவு; பெரிய அளவுப் பொட்டலம்.", "bulk", STORAGE, 227,
          "대용량 제품은 나누어서 보관하세요.", "Daeyongnyang jepumeun nanueoseo bogwanhaseyo.", "பெரிய அளவுப் பொருட்களைப் பிரித்துச் சேமியுங்கள்.", "Please divide bulk products and store them.", "medium"),
    vocab("소스", "soseu", "சாஸ்.", "sauce", STORAGE, 227,
          "이 소스는 조금 매워요.", "I soseuneun jogeum maewoyo.", "இந்த சாஸ் கொஞ்சம் காரமாக இருக்கிறது.", "This sauce is a little spicy."),
    vocab("통조림", "tongjorim", "டின்னில் அடைத்த உணவு.", "canned food", STORAGE, 227,
          "선반에 통조림이 많이 있어요.", "Seonbane tongjorimi mani isseoyo.", "அலமாரித் தட்டில் டின் உணவுகள் நிறைய இருக்கின்றன.", "There is a lot of canned food on the shelf."),
    vocab("식자재", "sikjajae", "சமையல் மூலப்பொருட்கள்.", "food ingredients", STORAGE, 227,
          "식자재를 선반에 정리했어요.", "Sikjajaereul seonbane jeongnihaesseoyo.", "சமையல் மூலப்பொருட்களை அலமாரித் தட்டில் ஒழுங்காக வைத்தேன்.", "I organized the food ingredients on the shelf."),
    vocab("주방용품", "jubangyongpum", "சமையலறைப் பொருட்கள்.", "kitchen supplies", SUPPLIES, 227,
          "주방용품을 새로 샀어요.", "Jubangyongpumeul saero sasseoyo.", "சமையலறைப் பொருட்களைப் புதிதாக வாங்கினேன்.", "I bought new kitchen supplies."),
    vocab("키친타월", "kichintawol", "சமையலறைக் காகிதத் துண்டு; கிச்சன் டவல்.", "paper towel", SUPPLIES, 227,
          "키친타월로 물기를 닦아요.", "Kichintawollo mulgireul dakkayo.", "காகிதத் துண்டால் ஈரத்தைத் துடைக்கிறேன்.", "I wipe off the moisture with a paper towel."),
    vocab("지퍼백", "jipeobaek", "ஜிப் பை.", "zipper bag", SUPPLIES, 227,
          "채소를 지퍼백에 넣으세요.", "Chaesoreul jipeobaege neoeuseyo.", "காய்கறிகளை ஜிப் பையில் போடுங்கள்.", "Please put the vegetables in a zipper bag."),
    vocab("비닐랩", "binillaep", "உணவைச் சுற்றும் மெல்லிய பிளாஸ்டிக் தாள்.", "plastic wrap", SUPPLIES, 227,
          "그릇을 비닐랩으로 싸 주세요.", "Geureuseul binillaebeuro ssa juseyo.", "பாத்திரத்தைப் பிளாஸ்டிக் தாளால் சுற்றுங்கள்.", "Please cover the bowl with plastic wrap."),
    vocab("위생백", "wisaengbaek", "உணவு வைக்கும் சுத்தமான பிளாஸ்டிக் பை.", "food-safe plastic bag", SUPPLIES, 227,
          "빵을 위생백에 담았어요.", "Ppangeul wisaengbaege damasseoyo.", "ரொட்டியைச் சுத்தமான பிளாஸ்டிக் பையில் போட்டேன்.", "I put the bread in a food-safe plastic bag.", "medium", "sanitary bag"),
    vocab("망", "mang", "வலைப் பை; வலை.", "net", SUPPLIES, 227,
          "양파가 망에 들어 있어요.", "Yangpaga mange deureo isseoyo.", "வெங்காயம் வலைப் பையில் இருக்கிறது.", "The onions are in a net bag."),
    vocab("쿠킹호일", "kukinghoil", "அலுமினியத் தாள்; ஃபாயில்.", "aluminum foil", SUPPLIES, 227,
          "고구마를 쿠킹호일로 쌌어요.", "Gogumareul kukinghoillo ssasseoyo.", "சர்க்கரைவள்ளிக் கிழங்கை அலுமினியத் தாளால் சுற்றினேன்.", "I wrapped the sweet potato in aluminum foil."),
    vocab("썩다", "sseokda", "அழுகுதல்.", "to rot", FRESHNESS_RELATED, 227,
          "마늘이 썩어서 버렸어요.", "Maneuri sseogeoseo beoryeosseoyo.", "பூண்டு அழுகியதால் எறிந்துவிட்டேன்.", "The garlic rotted, so I threw it away."),
    vocab("시들다", "sideulda", "வாடுதல்.", "to wilt", FRESHNESS_RELATED, 227,
          "상추가 시들었어요.", "Sangchuga sideureosseoyo.", "லெட்டூஸ் கீரை வாடிவிட்டது.", "The lettuce wilted."),
    vocab("녹다", "nokda", "உருகுதல்; உறைந்த உணவு இளகுதல்.", "to melt", FRESHNESS_RELATED, 227,
          "아이스크림이 다 녹았어요.", "Aiseukeurimi da nogasseoyo.", "ஐஸ்கிரீம் முழுவதும் உருகிவிட்டது.", "The ice cream melted completely."),
    vocab("싹이 나다", "ssagi nada", "முளை விடுதல்.", "to sprout", FRESHNESS_RELATED, 227,
          "감자에 싹이 났어요.", "Gamjae ssagi nasseoyo.", "உருளைக்கிழங்கில் முளை விட்டிருக்கிறது.", "The potatoes sprouted."),
    vocab("신문지", "sinmunji", "செய்தித்தாள் காகிதம்.", "newspaper", FRESHNESS_RELATED, 227,
          "당근을 신문지에 싸서 두세요.", "Danggeuneul sinmunjie ssaseo duseyo.", "கேரட்டைச் செய்தித்தாளில் சுற்றி வையுங்கள்.", "Please wrap the carrots in newspaper and keep them."),
    vocab("곡류", "gongnyu", "தானியங்கள்.", "grains", FOOD_TYPES, 230,
          "쌀은 곡류예요.", "Ssareun gongnyuyeyo.", "அரிசி ஒரு தானியம்.", "Rice is a grain."),
    vocab("해산물", "haesanmul", "கடல் உணவு.", "seafood", FOOD_TYPES, 230,
          "저는 해산물을 좋아해요.", "Jeoneun haesanmureul joahaeyo.", "எனக்குக் கடல் உணவு பிடிக்கும்.", "I like seafood."),
    vocab("육류", "yungnyu", "இறைச்சி வகைகள்.", "meats", FOOD_TYPES, 230,
          "육류는 냉장고에 넣으세요.", "Yungnyuneun naengjanggoe neoeuseyo.", "இறைச்சி வகைகளைக் குளிர்சாதனப் பெட்டியில் வையுங்கள்.", "Please put the meats in the refrigerator."),
    vocab("유제품", "yujepum", "பால் பொருட்கள்.", "dairy products", FOOD_TYPES, 230,
          "치즈는 유제품이에요.", "Chijeuneun yujepumieyo.", "சீஸ் ஒரு பால் பொருள்.", "Cheese is a dairy product."),
    vocab("실온", "siron", "அறை வெப்பநிலை.", "room temperature", SAFETY, 230,
          "고기를 실온에 오래 두지 마세요.", "Gogireul sirone orae duji maseyo.", "இறைச்சியை அறை வெப்பநிலையில் நீண்ட நேரம் வைக்காதீர்கள்.", "Do not leave meat at room temperature for a long time."),
    vocab("부패하다/상하다", "bupaehada/sanghada", "அழுகுதல்/கெட்டுப்போதல்.", "to rot/spoil", SAFETY, 230,
          "여름에는 음식이 빨리 상해요.", "Yeoreumeneun eumsigi ppalli sanghaeyo.", "கோடைக்காலத்தில் உணவு சீக்கிரம் கெட்டுப்போகும்.", "Food spoils quickly in summer.", "medium"),
    vocab("핏물이 생기다", "pinmuri saenggida", "இறைச்சியிலிருந்து இரத்த நீர் வருதல்.", "bloody liquid comes out of meat", SAFETY, 230,
          "고기에 핏물이 생겼어요.", "Gogie pinmuri saenggyeosseoyo.", "இறைச்சியிலிருந்து இரத்த நீர் வந்திருக்கிறது.", "Bloody liquid came out of the meat.", "medium", "to bleed"),
    vocab("냄새가 나다", "naemsaega nada", "வாசனை வருதல்; துர்நாற்றம் வருதல்.", "to smell", SAFETY, 230,
          "생선에서 이상한 냄새가 나요.", "Saengseoneseo isanghan naemsaega nayo.", "மீனிலிருந்து வித்தியாசமான வாசனை வருகிறது.", "The fish smells strange."),
    vocab("벌레가 생기다", "beollega saenggida", "பூச்சி பிடித்தல்.", "to have bugs", SAFETY, 230,
          "쌀에 벌레가 생겼어요.", "Ssare beollega saenggyeosseoyo.", "அரிசியில் பூச்சி பிடித்துவிட்டது.", "There are bugs in the rice."),
    vocab("곰팡이가 피다", "gompangiga pida", "பூஞ்சை பிடித்தல்; பூசணம் பூத்தல்.", "to grow mold", SAFETY, 230,
          "빵에 곰팡이가 피었어요.", "Ppange gompangiga pieosseoyo.", "ரொட்டியில் பூஞ்சை பிடித்துவிட்டது.", "Mold grew on the bread."),
    vocab("세균이 번식하다", "segyuni beonsikhada", "பாக்டீரியா பெருகுதல்.", "bacteria multiply", SAFETY, 230,
          "더운 곳에서는 세균이 빨리 번식해요.", "Deoun goseseoneun segyuni ppalli beonsikhaeyo.", "வெப்பமான இடத்தில் பாக்டீரியா வேகமாகப் பெருகும்.", "Bacteria multiply quickly in hot places.", "medium", "to produce bacteria"),
    vocab("식중독에 걸리다", "sikjungdoge geollida", "கெட்ட உணவால் நோய் வருதல்; உணவு நச்சுப் பாதிப்பு ஏற்படுதல்.", "to get food poisoning", SAFETY, 230,
          "상한 음식을 먹고 식중독에 걸렸어요.", "Sanghan eumsigeul meokgo sikjungdoge geollyeosseoyo.", "கெட்டுப்போன உணவைச் சாப்பிட்டு உணவு நச்சுப் பாதிப்பு ஏற்பட்டது.", "I ate spoiled food and got food poisoning.", "medium"),
    vocab("주방 도구", "jubang dogu", "சமையல் கருவிகள்.", "kitchen utensils", UTENSILS, 230,
          "주방 도구를 깨끗하게 씻으세요.", "Jubang dogureul kkaekkeuthage ssiseuseyo.", "சமையல் கருவிகளைச் சுத்தமாகக் கழுவுங்கள்.", "Please wash the kitchen utensils clean."),
    vocab("식칼", "sikkal", "சமையலறைக் கத்தி.", "knife", UTENSILS, 230,
          "식칼을 쓸 때는 조심하세요.", "Sikkareul sseul ttaeneun josimhaseyo.", "சமையலறைக் கத்தியைப் பயன்படுத்தும்போது கவனமாக இருங்கள்.", "Be careful when you use a kitchen knife."),
    vocab("도마", "doma", "காய்கறி, இறைச்சி வெட்டும் பலகை.", "cutting board", UTENSILS, 230,
          "도마 위에서 양파를 썰어요.", "Doma wieseo yangpareul sseoreoyo.", "வெட்டும் பலகையின் மேல் வெங்காயத்தை வெட்டுகிறேன்.", "I cut an onion on the cutting board."),
    vocab("국자", "gukja", "குழிக் கரண்டி; அகப்பை.", "ladle", UTENSILS, 230,
          "국자로 국을 떠 주세요.", "Gukjaro gugeul tteo juseyo.", "குழிக் கரண்டியால் சூப்பை எடுத்து ஊற்றுங்கள்.", "Please scoop the soup with a ladle."),
    vocab("강판", "gangpan", "துருவி.", "grater", UTENSILS, 230,
          "강판에 감자를 갈았어요.", "Gangpane gamjareul garasseoyo.", "துருவியில் உருளைக்கிழங்கைத் துருவினேன்.", "I grated potatoes on a grater."),
    vocab("깎기(필러)", "kkakgi (pilleo)", "தோல் சீவி.", "peeler", UTENSILS, 230,
          "필러로 당근 껍질을 벗겨요.", "Pilleoro danggeun kkeopjireul beotgyeoyo.", "தோல் சீவியால் கேரட்டின் தோலை நீக்குகிறேன்.", "I peel the carrot with a peeler."),
    vocab("뒤집개", "dwijipgae", "உணவைத் திருப்பிப் போடும் தட்டைக் கரண்டி.", "spatula", UTENSILS, 230,
          "뒤집개로 생선을 뒤집으세요.", "Dwijipgaero saengseoneul dwijibeuseyo.", "தட்டைக் கரண்டியால் மீனைத் திருப்பிப் போடுங்கள்.", "Please turn the fish over with a spatula."),
    vocab("주걱", "jugeok", "சோற்றுக் கரண்டி.", "rice scoop", UTENSILS, 230,
          "주걱으로 밥을 담아요.", "Jugeogeuro babeul damayo.", "சோற்றுக் கரண்டியால் சோற்றை எடுத்துப் போடுகிறேன்.", "I serve the rice with a rice scoop."),
    vocab("개월", "gaewol", "மாதம் (மாதங்களை எண்ணும்போது).", "month", PREP_RELATED, 230,
          "한국에 온 지 6개월이 됐어요.", "Hanguge on ji yuk gaewori dwaesseoyo.", "கொரியாவுக்கு வந்து ஆறு மாதங்கள் ஆகின்றன.", "It has been six months since I came to Korea."),
    vocab("쌀", "ssal", "அரிசி.", "rice", PREP_RELATED, 230,
          "쌀을 씻어서 밥을 했어요.", "Ssareul ssiseoseo babeul haesseoyo.", "அரிசியைக் கழுவிச் சோறு சமைத்தேன்.", "I washed the rice and cooked it."),
    vocab("조개", "jogae", "மட்டி.", "clam", PREP_RELATED, 230,
          "조개를 소금물에 씻어요.", "Jogaereul sogeummure ssiseoyo.", "மட்டியை உப்பு நீரில் கழுவுகிறேன்.", "I wash the clams in salt water."),
    vocab("치즈", "chijeu", "சீஸ்; பாலாடைக்கட்டி.", "cheese", PREP_RELATED, 230,
          "빵에 치즈를 넣어 먹어요.", "Ppange chijeureul neoeo meogeoyo.", "ரொட்டியில் சீஸ் வைத்துச் சாப்பிடுகிறேன்.", "I eat bread with cheese in it."),
    vocab("손질하다", "sonjilhada", "சமைக்கும் முன் சுத்தம் செய்து, வெட்டித் தயார்படுத்துதல்.", "to clean and trim before cooking", PREP_RELATED, 230,
          "생선을 손질해서 냉장고에 넣었어요.", "Saengseoneul sonjilhaeseo naengjanggoe neoeosseoyo.", "மீனைச் சுத்தம் செய்து வெட்டிக் குளிர்சாதனப் பெட்டியில் வைத்தேன்.", "I cleaned and trimmed the fish and put it in the refrigerator.", "medium", "to trim"),
    vocab("해동하다/녹이다", "haedonghada/nogida", "உறைந்த உணவை இளக வைத்தல்/உருக வைத்தல்.", "to defrost/melt", PREP_RELATED, 230,
          "고기를 냉장고에서 천천히 해동하세요.", "Gogireul naengjanggoeseo cheoncheonhi haedonghaseyo.", "இறைச்சியைக் குளிர்சாதனப் பெட்டியில் மெதுவாக இளக வையுங்கள்.", "Defrost the meat slowly in the refrigerator.", "medium"),
]

category_descriptions = {
    STOCK: "Checking, inspecting, opening, and dividing food, from the page 227 drawing.",
    STORAGE: "Eight labels for storing food from the page 227 storeroom drawing.",
    SUPPLIES: "The kitchen supplies heading and six items pictured on page 227.",
    FRESHNESS_RELATED: "Five useful words printed in the page 227 related-word strip.",
    FOOD_TYPES: "Four types of food pictured on page 230.",
    SAFETY: "Room temperature and seven food problems pictured on page 230.",
    UTENSILS: "The kitchen utensils heading and seven tools pictured on page 230.",
    PREP_RELATED: "Six useful words printed in the page 230 related-word strip.",
}
categories = list(category_descriptions)
category_tags = {
    STOCK: "handling-stock",
    STORAGE: "food-storage",
    SUPPLIES: "kitchen-supplies",
    FRESHNESS_RELATED: "freshness-related-words",
    FOOD_TYPES: "food-types",
    SAFETY: "food-safety",
    UTENSILS: "kitchen-utensils",
    PREP_RELATED: "food-prep-related-words",
}


vocabulary = []
for item_index, record in enumerate(vocabulary_source, start=1):
    (
        korean, romanization, tamil_meaning, english_meaning, category, source_page,
        example_korean, example_romanization, example_tamil, example_english,
        difficulty, source_english,
    ) = record
    vocabulary.append({
        "id": f"ch52-v{item_index:03d}",
        "chapter": 52,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil_meaning,
        "englishMeaning": english_meaning,
        "sourceEnglish": source_english,
        "category": category,
        "image": f"/images/chapter-52/vocabulary/items/ch52-v{item_index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-52", category_tags[category]],
        "sourcePage": source_page,
    })

grammar_lessons = [
    {
        "id": "regret-ateoya-haenneunde",
        "koreanPattern": "-았어야/었어야 했는데",
        "tamilTitle": "செய்யாததற்கு வருந்துதல்: ‘…செய்திருக்க வேண்டும்; ஆனால்…’",
        "beginnerSummaryTamil": "செய்திருக்க வேண்டிய ஒன்றைச் செய்யாமல் விட்டதற்கான வருத்தத்தையோ, எதிர்பார்த்தபடி அமையாததற்கான ஏமாற்றத்தையோ சொல்ல, வினைச்சொல் அல்லது பண்புச்சொல்லுடன் -았어야/었어야 했는데 சேர்க்கப்படுகிறது. உண்மையில் அந்தச் செயல் நடக்கவில்லை என்பதே இதன் பொருள்.",
        "rules": [
            {
                "titleTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ அல்லது ㅗ",
                "formula": "ㅏ, ㅗ → -았어야 했는데 · 가다 → 갔어야 했는데",
                "explanationTamil": "இறந்தகால வடிவமான 갔- உடன் 어야 했는데 சேர்ந்தது என்று நினைவில் கொள்ளலாம்.",
            },
            {
                "titleTamil": "மற்ற உயிரெழுத்துகள்",
                "formula": "ㅓ, ㅜ, ㅣ… → -었어야 했는데 · 마시다 → 마셨어야 했는데",
                "explanationTamil": "வேரின் கடைசி உயிரெழுத்து ㅏ, ㅗ அல்லாமல் வேறு எழுத்து என்றால் -었어야 했는데 சேர்க்கவும்.",
            },
            {
                "titleTamil": "-하다 வினைகள்",
                "formula": "-하다 → -했어야 했는데 · 청소하다 → 청소했어야 했는데",
                "explanationTamil": "하다 எப்போதும் 했어야 했는데 என்று மாறும்.",
            },
            {
                "titleTamil": "வாக்கியத்தை முடிக்காமல் விடலாம்",
                "formula": "미리 예약했어야 했는데…….",
                "explanationTamil": "பின்னால் நடந்ததையோ காரணத்தையோ சொல்லலாம்; அல்லது 했는데……. என்று நிறுத்தி, வருத்தத்தை மட்டும் காட்டலாம்.",
            },
        ],
        "examples": [
            {
                "korean": "모임에 갔어야 했는데 몸이 안 좋아서 못 갔어요.",
                "romanization": "Moime gasseoya haenneunde momi an joaseo mot gasseoyo.",
                "tamilMeaning": "கூட்டத்திற்குப் போயிருக்க வேண்டும்; ஆனால் உடல்நிலை சரியில்லாததால் போக முடியவில்லை.",
                "source": "textbook",
                "sourcePage": 228,
            },
            {
                "korean": "한국에 오기 전에 부모님과 같이 시간을 많이 가졌어야 했는데 그러지 못해서 아쉬워요.",
                "romanization": "Hanguge ogi jeone bumonimgwa gachi siganeul mani gajyeosseoya haenneunde geureoji mothaeseo aswiwoyo.",
                "tamilMeaning": "கொரியாவுக்கு வருவதற்கு முன் பெற்றோருடன் அதிக நேரம் செலவிட்டிருக்க வேண்டும்; அப்படிச் செய்யாதது வருத்தமாக இருக்கிறது.",
                "source": "textbook",
                "sourcePage": 228,
            },
            {
                "korean": "미안해요. 미리 예약했어야 했는데…….",
                "romanization": "Mianhaeyo. Miri yeyakhaesseoya haenneunde…….",
                "tamilMeaning": "மன்னிக்கவும். முன்கூட்டியே முன்பதிவு செய்திருக்க வேண்டும்……",
                "source": "textbook",
                "sourcePage": 228,
            },
        ],
        "tipTamil": "11-ஆம் பாடத்தின் -아야/어야 되다 ‘செய்ய வேண்டும்’ என்று இனிமேல் செய்ய வேண்டியதைச் சொல்கிறது. -았어야/었어야 했는데 ‘செய்திருக்க வேண்டும்’ என்று செய்யாமல் விட்டதைச் சொல்கிறது.",
        "sourcePages": [228],
    },
    {
        "id": "time-since-eun-ji",
        "koreanPattern": "-(으)ㄴ 지",
        "tamilTitle": "ஒரு செயல் நடந்து எவ்வளவு காலம் ஆகிறது: ‘…செய்து … ஆகிறது’",
        "beginnerSummaryTamil": "ஒரு செயலைச் செய்த பிறகு எவ்வளவு நேரம் கடந்துவிட்டது என்று சொல்ல வினைச்சொல்லுடன் -(으)ㄴ 지 சேர்க்கப்படுகிறது. அந்தச் செயல் நடந்த நேரத்திலிருந்து காலம் கணக்கிடப்படுகிறது.",
        "rules": [
            {
                "titleTamil": "வேர் மெய்யெழுத்தில் முடிந்தால்",
                "formula": "받침 ○ → -은 지 · 먹다 → 먹은 지",
                "explanationTamil": "வேரின் கடைசியில் மெய்யெழுத்து இருந்தால் -은 지 சேர்க்கவும்.",
            },
            {
                "titleTamil": "வேர் உயிரெழுத்தில் முடிந்தால்",
                "formula": "받침 × → -ㄴ 지 · 일하다 → 일한 지",
                "explanationTamil": "வேரின் கடைசி எழுத்துக்குக் கீழே ㄴ சேர்த்து, பிறகு 지 எழுதவும்.",
            },
            {
                "titleTamil": "வேர் ㄹ-இல் முடிந்தால்",
                "formula": "받침 ‘ㄹ’ → -ㄴ 지 · 만들다 → 만든 지",
                "explanationTamil": "வேரின் கடைசி ㄹ மறைந்து, அதன் இடத்தில் ㄴ வரும்.",
            },
            {
                "titleTamil": "பின்னால் வரும் காலச் சொல்",
                "formula": "-(으)ㄴ 지 + 세 시간이 지나다 / 두 달이 되다 / 이 년이 넘다",
                "explanationTamil": "지-க்குப் பின் கால அளவும், 지나다 (கடத்தல்), 되다 (ஆதல்), 넘다 (தாண்டுதல்) போன்ற வினைகளும் வரும்.",
            },
        ],
        "examples": [
            {
                "korean": "점심을 먹은 지 세 시간이 지났습니다.",
                "romanization": "Jeomsimeul meogeun ji se sigani jinatseumnida.",
                "tamilMeaning": "மதிய உணவு சாப்பிட்டு மூன்று மணி நேரம் ஆகிவிட்டது.",
                "source": "textbook",
                "sourcePage": 231,
            },
            {
                "korean": "한국에 온 지 두 달이 됐습니다.",
                "romanization": "Hanguge on ji du dari dwaetseumnida.",
                "tamilMeaning": "கொரியாவுக்கு வந்து இரண்டு மாதங்கள் ஆகின்றன.",
                "source": "textbook",
                "sourcePage": 231,
            },
            {
                "korean": "부산에 산 지 이 년이 넘었습니다.",
                "romanization": "Busane san ji i nyeoni neomeotseumnida.",
                "tamilMeaning": "பூசானில் வசிக்கத் தொடங்கி இரண்டு ஆண்டுகளுக்கு மேல் ஆகிவிட்டது.",
                "source": "textbook",
                "sourcePage": 231,
            },
        ],
        "tipTamil": "-(으)ㄴ 지 என்பதில் 지-க்கு முன் இடைவெளி விட வேண்டும். 22-ஆம் பாடத்தின் -(으)ㄴ 후에 ‘செய்த பிறகு என்ன செய்கிறோம்’ என்று சொல்கிறது; -(으)ㄴ 지 ‘செய்து எவ்வளவு காலம் ஆகிறது’ என்று மட்டும் சொல்கிறது.",
        "sourcePages": [231],
    },
]

source_limitations = [
    "Tracks 283, 284, 285, 286, and 287 are printed in the supplied pages. No playable recordings were supplied or found in the repository or user-upload directory, so they are marked unavailable; no generated speech is presented as textbook audio.",
    "The supplied pages contain no answer key. Fill-in, conversation-completion, sentence-completion, and matching exercises, speaking prompts, EPS-TOPIK reading and listening questions, and all three self-assessment boxes remain unanswered or unmarked; only examples already completed in the source are preserved.",
    "The five related words on page 227 and the six related words on page 230 are printed without a picture, so their flashcards show the printed word instead of a photo.",
    "Some flashcard pictures cut from the crowded page 227 storeroom drawing also show the edge of a neighboring label.",
    "‘Sanitary bag’ (위생백), ‘to bleed’ (핏물이 생기다), ‘to produce bacteria’ (세균이 번식하다), and ‘to trim’ (손질하다) are kept as Textbook English, with clearer meanings added as learner support.",
    "In Conversation 2 on page 232, the Korean asks how many hours have passed since defrosting started, while the printed English says ‘since the meat was defrosted’. Both are kept as printed.",
    "The page 233 English prints ‘the ‘buldak’ flavor varieties has solidified its presence’; it is kept as printed.",
    "Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.",
]

chapter_content = {
    "chapter": 52,
    "slug": "chapter-52",
    "title": "음식 조리",
    "englishTitle": "Food Preparation",
    "description": "Learn vocabulary for storing ingredients, kitchen supplies, kitchen utensils, and food safety, express regret with -았어야/었어야 했는데, say how much time has passed with -(으)ㄴ 지, and read about the K-food industry.",
    "heroImage": "/images/chapter-52/hero-food-preparation.webp",
    "categoryDescriptions": category_descriptions,
    "practicePattern": {
        "korean": "고기를 해동한 지 얼마나 되었어요?",
        "romanization": "Gogireul haedonghan ji eolmana doeeosseoyo?",
        "tamilMeaning": "இறைச்சியை இளக வைத்து எவ்வளவு நேரம் ஆகிறது?",
        "englishMeaning": "How long has it been since you defrosted the meat?",
        "note": "The Korean sentence is printed in the chapter-opening speech bubble. English, romanization, and Tamil are learner support.",
    },
    "grammarLessons": grammar_lessons,
    "source": {
        "file": SOURCE_FILE,
        "pages": "Printed pages 226–235",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 226–235. The source-book sidecar preserves the opener and objectives, the page 227 storeroom and kitchen supplies vocabulary with its unanswered fill-in exercise, the page 230 food types, food safety, and kitchen utensils vocabulary with its unanswered matching exercise, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the K-food industry article, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(226, 236)),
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
SPEAK_LIKE_EXAMPLE = text("[보기]와 같이 대화해 보세요.", "Practice speaking as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடிப் பயிற்சி செய்யுங்கள்.")


def unavailable_audio(track):
    return {"track": track, "status": "unavailable", "note": AUDIO_NOTE}


def turn(speaker, speaker_english, korean, printed_english, tamil):
    return {"speaker": speaker, "speakerEnglish": speaker_english, "lines": [text(korean, printed_english, learnerTamil=tamil)]}


def vocabulary_ids(first, last):
    return [f"ch52-v{i:03d}" for i in range(first, last + 1)]


pages = []
pages.append(page(1, 226,
    text("음식 조리", "Food Preparation", learnerTamil="உணவு சமைத்தல்"),
    [
        block("chapter-opening", "chapter-intro", text("음식 조리", "Food Preparation", learnerTamil="உணவு சமைத்தல்"), 1, 226,
            illustration=illustration("hero-food-preparation.webp", "Printed page 226 Chapter 52 opener showing a cook placing a metal tray of raw meat on a kitchen counter, plus two speech bubbles about how long the meat has been defrosting."),
            paragraphs=[
                text("문법: -았어야/었어야 했는데 · -(으)ㄴ 지", learnerEnglish="Grammar: -았어야/었어야 했는데 · -(으)ㄴ 지", learnerTamil="இலக்கணம்: -았어야/었어야 했는데 · -(으)ㄴ 지"),
                text("식재료 관리 관련 어휘", "Vocabulary Related to Managing Ingredients", learnerTamil="சமையல் மூலப்பொருட்களைப் பராமரித்தல் தொடர்பான சொற்கள்"),
                text("음식 안전 관리 관련 어휘", "Vocabulary Related to Food Safety Management", learnerTamil="உணவுப் பாதுகாப்பு தொடர்பான சொற்கள்"),
                text("문화와 정보: K-푸드 산업", "Culture & Information: K-Food Industry", learnerTamil="கலாச்சாரமும் தகவலும்: கொரிய உணவுத் தொழில் (K-Food)"),
            ],
            examples=[
                text("고기를 해동한 지 얼마나 되었어요?", learnerEnglish="How long has it been since you defrosted the meat?", learnerTamil="இறைச்சியை இளக வைத்து எவ்வளவு நேரம் ஆகிறது?"),
                text("세 시간이 되었습니다.", learnerEnglish="It has been three hours.", learnerTamil="மூன்று மணி நேரம் ஆகிறது."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 226,
            paragraphs=[
                text("식재료 관리 방법에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about how to manage ingredients.", learnerTamil="சமையல் மூலப்பொருட்களைப் பராமரிக்கும் முறை பற்றிக் கேட்டுப் பதிலளிக்க முடியும்."),
                text("음식을 안전하게 보관하는 방법에 대해 설명할 수 있다.", "Can explain how to store food safely.", learnerTamil="உணவைப் பாதுகாப்பாகச் சேமிக்கும் முறையை விளக்க முடியும்."),
            ]),
    ]))

CHOOSE_WORDS = text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(2, 227,
    text("어휘 1 · 식재료 관리 관련 어휘", "VOCABULARY 1 · Managing Ingredients", learnerTamil="சொற்கள் 1 · சமையல் மூலப்பொருட்களைப் பராமரித்தல்"),
    [
        block("storeroom-vocabulary", "vocabulary", text("식재료 관리 관련 어휘", "Managing Ingredients", learnerTamil="சமையல் மூலப்பொருட்களைப் பராமரித்தல் தொடர்பான சொற்கள்"), 2, 227,
            source_note="The twelve labels are printed around one drawing. The cards list the four actions first, then the eight storage words.",
            illustration=illustration("vocabulary/storeroom-and-ingredients.webp", "Printed page 227 labeled drawing of kitchen workers in a storeroom with a refrigerator, a delivery truck at the door, shelves of containers and sauces, a date label, and a chef opening a package."),
            vocabularyIds=vocabulary_ids(1, 12)),
        block("kitchen-supplies-vocabulary", "vocabulary", text("주방용품", "kitchen supplies", learnerTamil="சமையலறைப் பொருட்கள்"), 2, 227,
            source_note="The first card shows the whole kitchen supplies box.",
            illustration=illustration("vocabulary/kitchen-supplies.webp", "Printed page 227 six labeled photos of paper towels, zipper bags, plastic wrap, sanitary bags, a net bag, and aluminum foil, with a strip of five related words below."),
            vocabularyIds=vocabulary_ids(13, 19)),
        block("managing-ingredients-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 227,
            source_note="The blue strip below the kitchen supplies contains five related words.",
            vocabularyIds=vocabulary_ids(20, 24)),
        block("ingredient-storage-sentence-practice", "activity", CHOOSE_WORDS, 2, 227,
            illustration=illustration("practice/ingredient-storage-sentences.webp", "Printed page 227 four-item word bank and four photos of sliced green onions, napa cabbages, lettuce leaves, and onions, each beside a sentence with one unanswered blank."),
            paragraphs=[text("망 · 비닐랩 · 키친타월 · 밀폐용기", learnerEnglish="Word bank: net · plastic wrap · paper towel · airtight container", learnerTamil="சொற்கள்: வலைப் பை · பிளாஸ்டிக் தாள் · சமையலறைக் காகிதத் துண்டு · காற்று புகாத டப்பா")],
            activities=[activity("ingredient-storage-sentence-completion", "open-response", CHOOSE_WORDS,
                questions=[
                    question("ingredient-storage-sentence-1", text(f"(1) 파는 {BLANK}에 넣어서 냉장 보관하세요.", learnerEnglish=f"(1) Put the green onions in {BLANK} and keep them refrigerated.", learnerTamil=f"(1) வெங்காயத்தாளை {BLANK} இல் போட்டுக் குளிர்சாதனப் பெட்டியில் வையுங்கள்.")),
                    question("ingredient-storage-sentence-2", text(f"(2) 배추는 씻은 후에 {BLANK}에 싸서 두세요.", learnerEnglish=f"(2) After washing the napa cabbage, wrap it in {BLANK} and keep it.", learnerTamil=f"(2) சீன முட்டைக்கோஸைக் கழுவிய பிறகு {BLANK} இல் சுற்றி வையுங்கள்.")),
                    question("ingredient-storage-sentence-3", text(f"(3) 쌈 채소는 {BLANK}(으)로 싸서 지퍼백에 보관하세요.", learnerEnglish=f"(3) Wrap the leafy vegetables for ssam with {BLANK} and keep them in a zipper bag.", learnerTamil=f"(3) உணவைச் சுற்றிச் சாப்பிடும் இலைக் காய்கறிகளை {BLANK} ஆல் சுற்றி, ஜிப் பையில் வையுங்கள்.")),
                    question("ingredient-storage-sentence-4", text(f"(4) 양파는 {BLANK}에 넣어서 서늘한 곳에 두세요.", learnerEnglish=f"(4) Put the onions in {BLANK} and keep them in a cool place.", learnerTamil=f"(4) வெங்காயத்தை {BLANK} இல் போட்டுக் குளிர்ச்சியான இடத்தில் வையுங்கள்.")),
                ],
                note="All four blanks remain unanswered.")]),
    ]))

COMPLETE_CONVERSATIONS = text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.")
COMPLETE_SENTENCES = text("[보기]와 같이 문장을 완성하세요.", "Complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.")
pages.append(page(3, 228,
    text("문법 1 · -았어야/었어야 했는데", "GRAMMAR 1 · -았어야/었어야 했는데", learnerTamil="இலக்கணம் 1 · -았어야/었어야 했는데"),
    [
        block("should-have-grammar", "grammar", text(korean="-았어야/었어야 했는데", learnerEnglish="Grammar: -았어야/었어야 했는데", learnerTamil="செய்யாமல் விட்டதற்கான வருத்தத்தைக் காட்டும் -았어야/었어야 했는데"), 3, 228,
            illustration=illustration("grammar/should-have-pattern.webp", "Printed page 228 explanation of -았어야/었어야 했는데 in Korean and English, with a three-row table, two example sentences, and a short example conversation."),
            paragraphs=[
                text("‘-았어야/었어야 했는데’는 동사, 형용사에 붙어 어떤 행위를 하지 못한 후회, 또는 만족하지 못한 아쉬움을 나타낸다.", "‘-았어야/었어야 했는데’ is attached to verbs or adjectives to express regret over not being able to do something or disappointment for something that wasn’t satisfactory.", learnerTamil="‘-았어야/었어야 했는데’ வினைச்சொல் அல்லது பண்புச்சொல்லுடன் சேர்ந்து, ஒரு செயலைச் செய்ய முடியாமல் போனதற்கான வருத்தத்தையோ, மனநிறைவு கிடைக்காததற்கான ஏமாற்றத்தையோ காட்டுகிறது."),
                text("ㅏ, ㅗ: -았어야 했는데 (가다 → 갔어야 했는데)\nㅓ, ㅜ, ㅣ…: -었어야 했는데 (마시다 → 마셨어야 했는데)\n-하다: -했어야 했는데 (청소하다 → 청소했어야 했는데)", learnerEnglish="Use -았어야 했는데 after ㅏ or ㅗ, -었어야 했는데 after ㅓ, ㅜ, ㅣ and other vowels, and -했어야 했는데 for -하다 verbs.", learnerTamil="ㅏ, ㅗ-க்குப் பின் -았어야 했는데; ㅓ, ㅜ, ㅣ போன்றவற்றுக்குப் பின் -었어야 했는데; -하다 இல் முடியும் வினைகளுக்கு -했어야 했는데."),
            ],
            examples=[
                text("모임에 갔어야 했는데 몸이 안 좋아서 못 갔어요.", learnerEnglish="I should have gone to the gathering, but I couldn't go because I wasn't feeling well.", learnerTamil="கூட்டத்திற்குப் போயிருக்க வேண்டும்; ஆனால் உடல்நிலை சரியில்லாததால் போக முடியவில்லை."),
                text("한국에 오기 전에 부모님과 같이 시간을 많이 가졌어야 했는데 그러지 못해서 아쉬워요.", learnerEnglish="I should have spent a lot of time with my parents before coming to Korea, and I'm sad that I couldn't.", learnerTamil="கொரியாவுக்கு வருவதற்கு முன் பெற்றோருடன் அதிக நேரம் செலவிட்டிருக்க வேண்டும்; அப்படிச் செய்யாதது வருத்தமாக இருக்கிறது."),
                text("가: 식당 예약을 아직 안 했어요?\n나: 미안해요. 미리 예약했어야 했는데…….", learnerEnglish="A: Haven't you booked the restaurant yet?\nB: I'm sorry. I should have booked it in advance...", learnerTamil="அ: உணவகத்தில் இன்னும் முன்பதிவு செய்யவில்லையா?\nஆ: மன்னிக்கவும். முன்கூட்டியே முன்பதிவு செய்திருக்க வேண்டும்……"),
            ]),
        block("should-have-conversation-practice", "activity", COMPLETE_CONVERSATIONS, 3, 228,
            illustration=illustration("practice/should-have-conversations.webp", "Printed page 228 one completed example and three short conversations, each with one unanswered blank and a phrase in brackets."),
            examples=[text("가: 식자재 놓는 선반에 얼룩이 있으니까 좀 닦아 주세요.\n나: 죄송합니다. 미리 닦았어야 했는데 시간이 없었어요. (미리 닦다)", learnerEnglish="A: There is a stain on the shelf where we put the ingredients, so please wipe it.\nB: I'm sorry. I should have wiped it earlier, but I didn't have time. (wipe in advance)", learnerTamil="அ: சமையல் மூலப்பொருட்கள் வைக்கும் அலமாரித் தட்டில் கறை இருப்பதால் கொஞ்சம் துடையுங்கள்.\nஆ: மன்னிக்கவும். முன்கூட்டியே துடைத்திருக்க வேண்டும்; ஆனால் நேரம் இல்லை. (முன்கூட்டியே துடைத்தல்)")],
            activities=[activity("should-have-conversation-completion", "open-response", COMPLETE_CONVERSATIONS,
                questions=[
                    question("should-have-conversation-1", text(f"(1) 가: 배달된 채소가 시든 것 같아요.\n나: 죄송합니다. {BLANK} 못 봤어요. (꼼꼼히 검수하다)", learnerEnglish=f"(1) A: The delivered vegetables seem to have wilted.\nB: I'm sorry. {BLANK} I didn't see it. (inspect carefully)", learnerTamil=f"(1) அ: வந்து சேர்ந்த காய்கறிகள் வாடியிருப்பது போலத் தெரிகிறது.\nஆ: மன்னிக்கவும். {BLANK} கவனிக்கவில்லை. (கவனமாகப் பரிசோதித்தல்)")),
                    question("should-have-conversation-2", text(f"(2) 가: 식재료를 개봉하고 다시 보관할 때는 개봉 날짜를 써 주세요.\n나: 죄송해요. {BLANK} 잊어버렸어요. (개봉 날짜를 쓰다)", learnerEnglish=f"(2) A: When you open ingredients and store them again, please write the opening date.\nB: I'm sorry. {BLANK} I forgot. (write the opening date)", learnerTamil=f"(2) அ: சமையல் மூலப்பொருட்களைத் திறந்துவிட்டு மீண்டும் சேமிக்கும்போது, திறந்த தேதியை எழுதுங்கள்.\nஆ: மன்னிக்கவும். {BLANK} மறந்துவிட்டேன். (திறந்த தேதியை எழுதுதல்)")),
                    question("should-have-conversation-3", text(f"(3) 가: 씻은 양파를 보관할 때는 키친타월에 싸서 지퍼백에 넣으세요.\n나: 미안합니다. {BLANK} 깜빡했어요. (키친타월에 싸다)", learnerEnglish=f"(3) A: When you store washed onions, wrap them in a paper towel and put them in a zipper bag.\nB: I'm sorry. {BLANK} it slipped my mind. (wrap in a paper towel)", learnerTamil=f"(3) அ: கழுவிய வெங்காயத்தைச் சேமிக்கும்போது, காகிதத் துண்டில் சுற்றி ஜிப் பையில் போடுங்கள்.\nஆ: மன்னிக்கவும். {BLANK} மறந்துபோனேன். (காகிதத் துண்டில் சுற்றுதல்)")),
                ],
                note="Only the printed example is complete; the other three blanks remain unanswered.")]),
        block("should-have-speaking-practice", "activity", SPEAK_LIKE_EXAMPLE, 3, 228,
            illustration=illustration("practice/should-have-speaking.webp", "Printed page 228 drawing of a worried cook with a whisk and a man holding a paper in a kitchen, with one completed example and three boxes of speaking cues."),
            examples=[text("식재료가 아직 도착을 안 했다 / 미리 주문하다\n가: 식재료가 아직 도착을 안 했어요.\n나: 미리 주문했어야 했는데…….", learnerEnglish="the ingredients haven't arrived yet / order in advance\nA: The ingredients haven't arrived yet.\nB: I should have ordered them in advance...", learnerTamil="சமையல் மூலப்பொருட்கள் இன்னும் வரவில்லை / முன்கூட்டியே ஆர்டர் செய்தல்\nஅ: சமையல் மூலப்பொருட்கள் இன்னும் வரவில்லை.\nஆ: முன்கூட்டியே ஆர்டர் செய்திருக்க வேண்டும்……")],
            activities=[activity("should-have-speaking-cues", "speaking", SPEAK_LIKE_EXAMPLE,
                prompt_items=[
                    text("(1) 대용량 제품이라서 사용하기 불편하다 / 나누어서 보관하다", learnerEnglish="(1) it is a bulk product, so it is inconvenient to use / divide it and store it", learnerTamil="(1) பெரிய அளவுப் பொருள் என்பதால் பயன்படுத்த வசதியாக இல்லை / பிரித்துச் சேமித்தல்"),
                    text("(2) 창고에 있는 소스의 소비 기한이 지났다 / 날짜를 확인하다", learnerEnglish="(2) the sauce in the storeroom is past its expiration date / check the date", learnerTamil="(2) சேமிப்பு அறையில் உள்ள சாஸின் காலாவதித் தேதி கடந்துவிட்டது / தேதியைச் சரிபார்த்தல்"),
                    text("(3) 마늘이 썩어서 사용할 수 없다 / 바람이 잘 통하는 곳에 두다", learnerEnglish="(3) the garlic has rotted, so it can't be used / keep it in a well-ventilated place", learnerTamil="(3) பூண்டு அழுகியதால் பயன்படுத்த முடியாது / நல்ல காற்றோட்டமுள்ள இடத்தில் வைத்தல்"),
                ],
                note="Only the printed example is complete; the other three boxes remain speaking cues.")]),
    ]))

pages.append(page(4, 229,
    text("대화 1", "CONVERSATION 1", learnerEnglish="Storing ingredients and expired food", learnerTamil="உரையாடல் 1 · மூலப்பொருட்களைச் சேமித்தலும் காலாவதியான உணவும்"),
    [
        block("expired-ingredients-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 4, 229,
            source_note="Printed audio track 283; no playable recording was supplied or found.",
            illustration=illustration("conversation/expired-ingredients-dialogue.webp", "Printed page 229 conversation between Dillova and her boss about storing vegetables and expired ingredients, with a photo of two workers in white caps beside a box of vegetables."),
            audio=unavailable_audio(283),
            dialogue=[
                turn("딜로바", "Dillova", "사장님, 토마토와 당근은 신문지를 덮어서 서늘한 곳에 뒀어요.", "Sajangnim, I covered the tomatoes and carrots with newspaper and put them in a cool place.", "முதலாளி, தக்காளியையும் கேரட்டையும் செய்தித்தாளால் மூடிக் குளிர்ச்சியான இடத்தில் வைத்தேன்."),
                turn("사장님", "Sajangnim", "나머지 채소는 씻은 후에 랩에 싸서 냉장고에 넣었어요?", "Did you wrap the remaining vegetables in plastic wrap after washing them and put them in the fridge?", "மீதிக் காய்கறிகளைக் கழுவிய பிறகு பிளாஸ்டிக் தாளில் சுற்றிக் குளிர்சாதனப் பெட்டியில் வைத்தீர்களா?"),
                turn("딜로바", "Dillova", "네. 다른 식재료들은 선반에 정리할까요?", "Yes. Should I organize the other ingredients on the shelves?", "ஆம். மற்ற மூலப்பொருட்களை அலமாரித் தட்டுகளில் ஒழுங்காக வைக்கட்டுமா?"),
                turn("사장님", "Sajangnim", "잠깐만요. 여기 소비 기한이 지난 재료들이 있어서 이것부터 버려야 될 것 같아요. 미리 날짜를 확인했어야 했는데…….", "Wait a minute. There are some expired ingredients here, so I think we need to throw these away first. We should have checked the dates earlier...", "கொஞ்சம் பொறுங்கள். இங்கே காலாவதித் தேதி கடந்த பொருட்கள் இருப்பதால், முதலில் இவற்றை எறிய வேண்டும் என்று நினைக்கிறேன். முன்கூட்டியே தேதியைச் சரிபார்த்திருக்க வேண்டும்……"),
                turn("딜로바", "Dillova", "저도 찾아볼게요. 날짜만 확인하면 돼요?", "I’ll look too. Should I just check the dates?", "நானும் தேடிப் பார்க்கிறேன். தேதியை மட்டும் சரிபார்த்தால் போதுமா?"),
                turn("사장님", "Sajangnim", "맞아요. 소비 기한이 지난 것은 바로 버리세요. 그리고 기한이 얼마 남지 않은 것은 선반 앞쪽에 두고 기한이 많이 남은 것은 뒤쪽에 두세요.", "That’s right. Immediately throw away anything past its expiration date. And for items that are close to expiring, put them at the front of the shelf. For items that will still last a long time, put them in the back.", "ஆம். காலாவதித் தேதி கடந்ததை உடனே எறிந்துவிடுங்கள். தேதி நெருங்கியவற்றை அலமாரித் தட்டின் முன்பக்கத்திலும், இன்னும் அதிக நாள் இருப்பவற்றைப் பின்பக்கத்திலும் வையுங்கள்."),
            ]),
        block("expired-ingredients-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 229,
            illustration=illustration("practice/expired-ingredients-answer-me.webp", "Printed page 229 two unanswered comprehension questions about putting vegetables in the fridge and what Dillova will do now."),
            activities=[activity("expired-ingredients-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("expired-ingredients-question-1", text("채소를 냉장고에 넣을 때 어떻게 해야 돼요?", "What should they do when putting vegetables in the fridge?", learnerTamil="காய்கறிகளைக் குளிர்சாதனப் பெட்டியில் வைக்கும்போது என்ன செய்ய வேண்டும்?")),
                    question("expired-ingredients-question-2", text("딜로바 씨는 지금 뭘 할 거예요?", "What is Dillova going to do now?", learnerTamil="திலோபா இப்போது என்ன செய்யப் போகிறார்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("food-problem-speaking", "activity", SPEAK_INSTRUCTIONS, 4, 229,
            illustration=illustration("practice/food-problem-speaking.webp", "Printed page 229 completed sample dialogue and two speaking cue sets, beside a photo of sprouting potatoes."),
            examples=[text("가: 감자에 싹이 나서 사용할 수 없을 것 같아요.\n나: 큰일이네요. 지금 주문해도 배달이 안 될 텐데…….\n가: 어두운 곳에 뒀어야 했는데 죄송해요.", learnerEnglish="A: The potatoes have sprouted, so I don't think we can use them.\nB: That's a problem. Even if we order now, they probably won't be delivered...\nA: I should have kept them in a dark place. I'm sorry.", learnerTamil="அ: உருளைக்கிழங்கில் முளை விட்டதால் பயன்படுத்த முடியாது போலிருக்கிறது.\nஆ: பெரிய பிரச்சினையாகிவிட்டதே. இப்போது ஆர்டர் செய்தாலும் டெலிவரி கிடைக்காதே……\nஅ: இருட்டான இடத்தில் வைத்திருக்க வேண்டும்; மன்னிக்கவும்.")],
            activities=[activity("food-problem-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("감자에 싹이 나다, 주문해도 배달이 안 되다, 어두운 곳에 두다", learnerEnglish="potatoes sprout, can't be delivered even if ordered, keep in a dark place", learnerTamil="உருளைக்கிழங்கில் முளை விடுதல், ஆர்டர் செய்தாலும் டெலிவரி கிடைக்காமல் இருத்தல், இருட்டான இடத்தில் வைத்தல்"),
                    text("냉동고가 고장나다, 수리해도 냉동식품이 녹다, 미리 점검을 하다", learnerEnglish="the freezer breaks down, the frozen food melts even if it is repaired, check it in advance", learnerTamil="உறைவிப்பான் பழுதாகுதல், பழுது பார்த்தாலும் உறைந்த உணவு உருகுதல், முன்கூட்டியே பரிசோதித்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("palatalized-final-consonants-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 229,
            source_note="Printed audio track 284; no playable recording was supplied or found.",
            illustration=illustration("pronunciation/palatalized-final-consonants.webp", "Printed page 229 pronunciation rule for final ㄷ and ㅌ said as ㅈ and ㅊ before ㅣ, with five example words and their pronunciation in brackets."),
            audio=unavailable_audio(284),
            paragraphs=[text("받침 ‘ㄷ, ㅌ’이 조사나 접미사의 모음 ‘ㅣ’와 결합되는 경우, [ㅈ, ㅊ]로 바꾸어서 뒤 음절 첫소리로 옮겨 발음한다.", "When the final consonants ‘ㄷ, ㅌ’ are combined with the vowel ‘ㅣ’ of a particle or suffix, they are pronounced as [ㅈ, ㅊ] in the initial consonant of the next syllable.", learnerTamil="இறுதி மெய்யெழுத்துகளான ‘ㄷ, ㅌ’ வேற்றுமை உருபிலோ பின்னொட்டிலோ உள்ள ‘ㅣ’ உயிரெழுத்துடன் சேரும்போது, அவை [ㅈ, ㅊ] என்று மாறி, அடுத்த அசையின் முதல் ஒலியாக உச்சரிக்கப்படுகின்றன.")],
            examples=[
                text("(1) 맏이[마지], 굳이[구지], 미닫이[미다지]", learnerEnglish="the eldest child, insistently (going out of one's way), sliding door", learnerTamil="மூத்த பிள்ளை, வேண்டுமென்றே (அவசியமில்லாமல்), பக்கவாட்டில் நகர்த்தும் கதவு"),
                text("(2) 같이[가치], 밭이[바치]", learnerEnglish="together, field (밭 with the subject particle 이)", learnerTamil="சேர்ந்து, வயல் (밭 உடன் 이 உருபு)"),
            ]),
    ]))


STORAGE_METHODS = text("각 식재료에 맞는 보관 방법을 찾아 연결하세요.", "Connect the ingredient with its related storage method.", learnerTamil="ஒவ்வொரு மூலப்பொருளுக்கும் ஏற்ற சேமிப்பு முறையைக் கண்டுபிடித்து இணைக்கவும்.")
pages.append(page(5, 230,
    text("어휘 2 · 음식 안전 관리 관련 어휘", "VOCABULARY 2 · Food Safety Management", learnerTamil="சொற்கள் 2 · உணவுப் பாதுகாப்பு"),
    [
        block("food-safety-vocabulary", "vocabulary", text("음식 안전 관리 관련 어휘", "Food Safety Management", learnerTamil="உணவுப் பாதுகாப்பு தொடர்பான சொற்கள்"), 5, 230,
            illustration=illustration("vocabulary/food-types-and-safety.webp", "Printed page 230 twelve captioned pictures: grains, seafood, meats, dairy products, a room temperature display, spoiled vegetables, raw meat in a bowl, a man smelling food, bugs in rice, moldy bread, bacteria under a magnifying glass, and germs around food."),
            vocabularyIds=vocabulary_ids(25, 36)),
        block("kitchen-utensils-vocabulary", "vocabulary", text("주방 도구", "kitchen utensils", learnerTamil="சமையல் கருவிகள்"), 5, 230,
            source_note="The first card shows the whole kitchen utensils box.",
            illustration=illustration("vocabulary/kitchen-utensils.webp", "Printed page 230 seven labeled photos of a knife, a cutting board, a ladle, a grater, a peeler, a spatula, and a rice scoop, with a strip of six related words below."),
            vocabularyIds=vocabulary_ids(37, 44)),
        block("food-safety-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 230,
            source_note="The blue strip below the kitchen utensils contains six related words.",
            vocabularyIds=vocabulary_ids(45, 50)),
        block("food-storage-matching-practice", "activity", STORAGE_METHODS, 5, 230,
            illustration=illustration("practice/food-storage-matching.webp", "Printed page 230 four food types to match with four storage methods; none is connected."),
            activities=[activity("food-storage-matching", "matching", STORAGE_METHODS,
                prompt_items=[
                    text("(1) 육류", learnerEnglish="(1) meats", learnerTamil="(1) இறைச்சி வகைகள்"),
                    text("(2) 곡류", learnerEnglish="(2) grains", learnerTamil="(2) தானியங்கள்"),
                    text("(3) 유제품", learnerEnglish="(3) dairy products", learnerTamil="(3) பால் பொருட்கள்"),
                    text("(4) 해산물", learnerEnglish="(4) seafood", learnerTamil="(4) கடல் உணவு"),
                    text("냉장고 문 쪽은 온도가 높아 우유나 치즈를 두면 안 돼요. 냉장실 안쪽에 보관해야 돼요.", learnerEnglish="The refrigerator door area is warmer, so you must not keep milk or cheese there. You have to keep them deep inside the refrigerator.", learnerTamil="குளிர்சாதனப் பெட்டியின் கதவுப் பக்கத்தில் வெப்பநிலை அதிகம் என்பதால், பாலையோ சீஸையோ அங்கே வைக்கக் கூடாது. பெட்டியின் உள்பக்கத்தில் வைக்க வேண்டும்."),
                    text("쌀은 실온에 두면 벌레가 생기니까 냉장 보관해야 돼요.", learnerEnglish="Rice gets bugs if you leave it at room temperature, so you have to keep it refrigerated.", learnerTamil="அரிசியை அறை வெப்பநிலையில் வைத்தால் பூச்சி பிடிக்கும் என்பதால், குளிர்சாதனப் பெட்டியில் வைக்க வேண்டும்."),
                    text("소고기는 냉장실에 넣고 닭고기는 삶아서 냉동실에 넣어야 돼요.", learnerEnglish="You have to put beef in the refrigerator, and boil chicken and put it in the freezer.", learnerTamil="மாட்டிறைச்சியைக் குளிர்சாதனப் பெட்டியில் வைக்க வேண்டும்; கோழியிறைச்சியை வேகவைத்து உறைவிப்பானில் வைக்க வேண்டும்."),
                    text("조개는 소금물에 씻은 후에 밀폐용기에 담아 냉동실에 보관해야 돼요.", learnerEnglish="After washing clams in salt water, you have to put them in an airtight container and keep them in the freezer.", learnerTamil="மட்டியை உப்பு நீரில் கழுவிய பிறகு, காற்று புகாத டப்பாவில் போட்டு உறைவிப்பானில் வைக்க வேண்டும்."),
                ],
                note="The four food types and four storage methods are printed in source order; no matching lines are drawn and no matches are assigned.")]),
    ]))

pages.append(page(6, 231,
    text("문법 2 · -(으)ㄴ 지", "GRAMMAR 2 · -(으)ㄴ 지", learnerTamil="இலக்கணம் 2 · -(으)ㄴ 지"),
    [
        block("time-since-grammar", "grammar", text(korean="-(으)ㄴ 지", learnerEnglish="Grammar: -(으)ㄴ 지", learnerTamil="ஒரு செயல் நடந்து எவ்வளவு காலம் ஆகிறது என்று காட்டும் -(으)ㄴ 지"), 6, 231,
            illustration=illustration("grammar/time-since-pattern.webp", "Printed page 231 explanation of -(으)ㄴ 지 in Korean and English, with a two-row table and three example sentences."),
            paragraphs=[
                text("‘-(으)ㄴ 지’는 동사에 붙어 ‘어떤 행위를 한 후에’의 의미를 나타내며, 그 행위는 경과된 시간의 기준 시점이 된다.", "‘-(으)ㄴ 지’ is attached to verbs to mean ‘since doing something’, and the action becomes the reference point for the time that has passed.", learnerTamil="‘-(으)ㄴ 지’ வினைச்சொல்லுடன் சேர்ந்து ‘ஒரு செயலைச் செய்த பிறகு’ என்ற பொருளைத் தருகிறது; கடந்த காலத்தைக் கணக்கிட அந்தச் செயலே தொடக்கப் புள்ளியாக அமைகிறது."),
                text("받침 ○: -은 지 (먹다 → 먹은 지)\n받침 ×, 받침 ‘ㄹ’: -ㄴ 지 (일하다 → 일한 지, 만들다 → 만든 지)", learnerEnglish="Use -은 지 after a final consonant, and -ㄴ 지 after a vowel or final ㄹ, which drops.", learnerTamil="இறுதி மெய்யெழுத்துக்குப் பின் -은 지; உயிரெழுத்துக்குப் பின்னும் ㄹ-க்குப் பின்னும் -ㄴ 지 (ㄹ மறைந்துவிடும்)."),
            ],
            examples=[
                text("점심을 먹은 지 세 시간이 지났습니다.", learnerEnglish="Three hours have passed since I ate lunch.", learnerTamil="மதிய உணவு சாப்பிட்டு மூன்று மணி நேரம் ஆகிவிட்டது."),
                text("한국에 온 지 두 달이 됐습니다.", learnerEnglish="It has been two months since I came to Korea.", learnerTamil="கொரியாவுக்கு வந்து இரண்டு மாதங்கள் ஆகின்றன."),
                text("부산에 산 지 이 년이 넘었습니다.", learnerEnglish="I have been living in Busan for more than two years.", learnerTamil="பூசானில் வசிக்கத் தொடங்கி இரண்டு ஆண்டுகளுக்கு மேல் ஆகிவிட்டது."),
            ]),
        block("time-since-sentence-practice", "activity", COMPLETE_SENTENCES, 6, 231,
            illustration=illustration("practice/time-since-sentences.webp", "Printed page 231 one completed example and four verb and time cues, each beside a sentence with one unanswered blank."),
            examples=[text("소독하다, 20분 ➡ 칼과 도마를 소독한 지 20분이 되었어요.", learnerEnglish="disinfect, 20 minutes ➡ It has been 20 minutes since I disinfected the knife and cutting board.", learnerTamil="கிருமி நீக்குதல், 20 நிமிடம் ➡ கத்தியையும் வெட்டும் பலகையையும் கிருமி நீக்கி 20 நிமிடங்கள் ஆகின்றன.")],
            activities=[activity("time-since-sentence-completion", "open-response", COMPLETE_SENTENCES,
                questions=[
                    question("time-since-sentence-1", text(f"(1) 입원하다, 이틀\n➡ 식중독에 걸려 병원에 {BLANK}이 되었어요.", learnerEnglish=f"(1) be hospitalized, two days\n➡ I got food poisoning, and it has been {BLANK} in the hospital.", learnerTamil=f"(1) மருத்துவமனையில் அனுமதிக்கப்படுதல், இரண்டு நாட்கள்\n➡ உணவு நச்சுப் பாதிப்பால் மருத்துவமனையில் {BLANK} ஆகிறது.")),
                    question("time-since-sentence-2", text(f"(2) 만들다, 2~3일\n➡ 떡은 {BLANK}이 지나면 상하기 시작해요.", learnerEnglish=f"(2) make, two to three days\n➡ Rice cakes begin to spoil when {BLANK} have passed.", learnerTamil=f"(2) செய்தல், 2–3 நாட்கள்\n➡ அரிசி மாவு கேக் {BLANK} கடந்தால் கெட்டுப்போகத் தொடங்கும்.")),
                    question("time-since-sentence-3", text(f"(3) 구입하다, 6개월\n➡ {BLANK}이 지난 치즈는 버리세요.", learnerEnglish=f"(3) purchase, six months\n➡ Throw away cheese when {BLANK} have passed.", learnerTamil=f"(3) வாங்குதல், 6 மாதங்கள்\n➡ {BLANK} கடந்த சீஸை எறிந்துவிடுங்கள்.")),
                    question("time-since-sentence-4", text(f"(4) 개봉하다, 10일\n➡ 냉장 보관한 우유도 {BLANK}이 지나면 부패해요.", learnerEnglish=f"(4) open, ten days\n➡ Even refrigerated milk spoils when {BLANK} have passed.", learnerTamil=f"(4) திறத்தல், 10 நாட்கள்\n➡ குளிர்சாதனப் பெட்டியில் வைத்த பாலும் {BLANK} கடந்தால் கெட்டுப்போகும்.")),
                ],
                note="Only the printed example is complete; the other four blanks remain unanswered.")]),
        block("time-since-speaking-practice", "activity", SPEAK_LIKE_EXAMPLE, 6, 231,
            illustration=illustration("practice/time-since-speaking.webp", "Printed page 231 drawing of a surprised cook and a woman in an apron talking about bugs in the rice, with one example cue box and three other cue boxes."),
            examples=[text("쌀에 벌레가 생겼다 / 냉장 창고에서 꺼내다 / 2개월\n가: 쌀에 벌레가 생겼어요.\n나: 큰일이네요. 냉장 창고에서 꺼낸 지 얼마나 되었지요?\n가: 2개월이 되었어요.", learnerEnglish="there are bugs in the rice / take out of the refrigerated storeroom / 2 months\nA: There are bugs in the rice.\nB: That's a problem. How long has it been since you took it out of the refrigerated storeroom?\nA: It has been two months.", learnerTamil="அரிசியில் பூச்சி பிடித்துவிட்டது / குளிரூட்டப்பட்ட கிடங்கிலிருந்து எடுத்தல் / 2 மாதங்கள்\nஅ: அரிசியில் பூச்சி பிடித்துவிட்டது.\nஆ: பெரிய பிரச்சினையாகிவிட்டதே. குளிரூட்டப்பட்ட கிடங்கிலிருந்து எடுத்து எவ்வளவு காலம் ஆகிறது?\nஅ: இரண்டு மாதங்கள் ஆகின்றன.")],
            activities=[activity("time-since-speaking-cues", "speaking", SPEAK_LIKE_EXAMPLE,
                prompt_items=[
                    text("(1) 빵에 곰팡이가 피었다 / 빵을 만들다 / 일주일", learnerEnglish="(1) mold grew on the bread / make the bread / one week", learnerTamil="(1) ரொட்டியில் பூஞ்சை பிடித்துவிட்டது / ரொட்டி செய்தல் / ஒரு வாரம்"),
                    text("(2) 채소가 시들었다 / 창고에 보관하다 / 5일", learnerEnglish="(2) the vegetables wilted / keep in the storeroom / 5 days", learnerTamil="(2) காய்கறிகள் வாடிவிட்டன / சேமிப்பு அறையில் வைத்தல் / 5 நாட்கள்"),
                    text("(3) 고기에 핏물이 아직도 있다 / 핏물을 빼다 / 1시간", learnerEnglish="(3) there is still bloody liquid in the meat / drain the bloody liquid / 1 hour", learnerTamil="(3) இறைச்சியில் இரத்த நீர் இன்னும் இருக்கிறது / இரத்த நீரை நீக்குதல் / 1 மணி நேரம்"),
                ],
                note="Only the printed example is complete; the other three boxes remain speaking cues.")]),
    ]))

pages.append(page(7, 232,
    text("대화 2", "CONVERSATION 2", learnerEnglish="Preparing seafood and defrosting meat", learnerTamil="உரையாடல் 2 · கடல் உணவைத் தயார்படுத்துதலும் இறைச்சியை இளக வைத்தலும்"),
    [
        block("defrosting-meat-dialogue", "conversation", text("대화", "CONVERSATION", learnerTamil="உரையாடல்"), 7, 232,
            source_note="Printed audio track 285; no playable recording was supplied or found. The Korean asks how many hours have passed since defrosting started, while the printed English says ‘since the meat was defrosted’; both are kept.",
            illustration=illustration("conversation/defrosting-meat-dialogue.webp", "Printed page 232 conversation between Dillova and the chef about storing seafood and defrosting meat, with a photo of a cook washing vegetables and mushrooms in a metal tray."),
            audio=unavailable_audio(285),
            dialogue=[
                turn("딜로바", "Dillova", "방금 배달된 해산물을 어떻게 할까요?", "What should we do with the seafood that was just delivered?", "இப்போதுதான் வந்து சேர்ந்த கடல் உணவை என்ன செய்யட்டும்?"),
                turn("주방장님", "Chef", "이건 모두 손질이 되어 있네요. 오후에 사용해야 되니까 찬물에 씻은 후에 랩으로 싸서 냉장고에 넣어 두세요. 그리고 냉장고에 있는 고기를 좀 꺼내 주세요.", "It’s all been prepared. We’ll need it in the afternoon, so rinse it in cold water, wrap it in plastic wrap, and put it in the fridge. Also, could you take out the meat from the fridge?", "இவை எல்லாம் ஏற்கெனவே சுத்தம் செய்து தயார்படுத்தப்பட்டிருக்கின்றன. பிற்பகலில் பயன்படுத்த வேண்டும் என்பதால், குளிர்ந்த நீரில் கழுவிய பிறகு பிளாஸ்டிக் தாளால் சுற்றிக் குளிர்சாதனப் பெட்டியில் வையுங்கள். குளிர்சாதனப் பெட்டியில் இருக்கும் இறைச்சியையும் கொஞ்சம் எடுத்துக் கொடுங்கள்."),
                turn("딜로바", "Dillova", "네, 알겠습니다. 주방장님, 고기가 덜 녹은 것 같아요.", "Sure, I got it. Chef, the meat seems a bit frozen.", "சரி, புரிந்தது. தலைமைச் சமையல்காரரே, இறைச்சி இன்னும் முழுவதும் இளகவில்லை போலிருக்கிறது."),
                turn("주방장님", "Chef", "해동하기 시작한 지 몇 시간이 지났어요?", "How long has it been since the meat was defrosted?", "இளக வைக்கத் தொடங்கி எத்தனை மணி நேரம் ஆகிறது?"),
                turn("딜로바", "Dillova", "오전에 냉장실로 옮겨 두었는데……. 빨리 녹게 밖에 둘까요?", "I moved it to the fridge this morning... Should I take it out so it defrosts faster?", "காலையில் குளிர்சாதனப் பெட்டிக்கு மாற்றி வைத்தேன்…… சீக்கிரம் இளகும்படி வெளியே வைக்கட்டுமா?"),
                turn("주방장님", "Chef", "아니요, 고기는 냉장고에서 천천히 녹여야 세균 번식을 막을 수 있어요. 그래야 식중독도 예방이 되고요.", "No, you should let it defrost slowly in the fridge to prevent bacteria from growing. That way you also prevent food poisoning.", "வேண்டாம், இறைச்சியைக் குளிர்சாதனப் பெட்டியில் மெதுவாக இளக வைத்தால்தான் பாக்டீரியா பெருகுவதைத் தடுக்க முடியும். அப்போதுதான் உணவு நச்சுப் பாதிப்பையும் தடுக்கலாம்."),
            ]),
        block("defrosting-meat-answer-me", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 232,
            illustration=illustration("practice/defrosting-meat-answer-me.webp", "Printed page 232 two unanswered comprehension questions about what Dillova should do now and why meat should be defrosted in the fridge."),
            activities=[activity("defrosting-meat-comprehension", "open-response", ANSWER_INSTRUCTIONS,
                questions=[
                    question("defrosting-meat-question-1", text("딜로바 씨는 지금부터 뭘 해야 돼요?", "What should Dillova do now?", learnerTamil="திலோபா இப்போதிலிருந்து என்ன செய்ய வேண்டும்?")),
                    question("defrosting-meat-question-2", text("고기는 왜 냉장실에서 해동해야 돼요?", "Why should meat be defrosted in the fridge?", learnerTamil="இறைச்சியை ஏன் குளிர்சாதனப் பெட்டியில் இளக வைக்க வேண்டும்?")),
                ],
                note="Both printed comprehension questions remain unanswered.")]),
        block("food-delivery-speaking", "activity", SPEAK_INSTRUCTIONS, 7, 232,
            illustration=illustration("practice/food-delivery-speaking.webp", "Printed page 232 completed sample dialogue and two speaking cue sets, beside a photo of eggs, vegetables, mushrooms, fish, and meat."),
            examples=[text("가: 이 고기가 언제 배달되었어요?\n나: 배달된 지 30분 정도 되었어요.\n가: 실온에 두면 상하니까 바로 냉장고에 넣으세요.", learnerEnglish="A: When was this meat delivered?\nB: It has been about 30 minutes since it was delivered.\nA: It will spoil if you leave it at room temperature, so put it in the refrigerator right away.", learnerTamil="அ: இந்த இறைச்சி எப்போது வந்து சேர்ந்தது?\nஆ: வந்து சேர்ந்து சுமார் 30 நிமிடங்கள் ஆகின்றன.\nஅ: அறை வெப்பநிலையில் வைத்தால் கெட்டுப்போகும் என்பதால், உடனே குளிர்சாதனப் பெட்டியில் வையுங்கள்.")],
            activities=[activity("food-delivery-speaking-cues", "speaking", SPEAK_INSTRUCTIONS,
                prompt_items=[
                    text("고기, 배달되다, 상하다, 냉장고에 넣다", learnerEnglish="meat, be delivered, spoil, put in the refrigerator", learnerTamil="இறைச்சி, வந்து சேர்தல், கெட்டுப்போதல், குளிர்சாதனப் பெட்டியில் வைத்தல்"),
                    text("해산물, 도착하다, 세균이 생기다, 손질해서 냉동 보관하다", learnerEnglish="seafood, arrive, bacteria form, clean and trim it and keep it frozen", learnerTamil="கடல் உணவு, வந்து சேர்தல், பாக்டீரியா உண்டாகுதல், சுத்தம் செய்து உறைய வைத்துப் பாதுகாத்தல்"),
                ],
                note="The first printed dialogue is a completed example; both cue sets remain speaking prompts.")]),
        block("useful-expression-seems-like-it-needs-to-be-fixed", "useful-expression", text("손 좀 봐야 할 것 같아요.", "Seems like it needs to be fixed.", learnerTamil="கொஞ்சம் பழுது பார்க்க வேண்டும் போலிருக்கிறது."), 7, 232,
            source_note="Printed audio track 286; no playable recording was supplied or found.",
            illustration=illustration("useful-expression/seems-like-it-needs-to-be-fixed.webp", "Printed page 232 useful expression 손 좀 봐야 할 것 같아요., meaning ‘Seems like it needs to be fixed.’, with a short exchange about an air conditioner."),
            audio=unavailable_audio(286),
            examples=[
                text("가: 에어컨을 켜도 별로 시원하지 않네요.", "Even with the air conditioning on, it's not getting that cool.", learnerTamil="அ: குளிரூட்டியை இயக்கினாலும் அவ்வளவாகக் குளிர்ச்சியாக இல்லையே."),
                text("나: 네, 손 좀 봐야 할 것 같아요.", "Yes, it seems like it needs to be fixed.", learnerTamil="ஆ: ஆம், கொஞ்சம் பழுது பார்க்க வேண்டும் போலிருக்கிறது."),
            ]),
    ]))

pages.append(page(8, 233,
    text("문화와 정보 · K-푸드 산업", "CULTURE & INFORMATION · K-Food Industry", learnerTamil="கலாச்சாரமும் தகவலும் · கொரிய உணவுத் தொழில் (K-Food)"),
    [
        block("k-food-industry-culture", "culture", text("K-푸드 산업", "K-Food Industry", learnerTamil="கொரிய உணவுத் தொழில் (K-Food)"), 8, 233,
            source_note="The second English paragraph is printed with ‘the ‘buldak’ flavor varieties has solidified its presence’; it is kept. The poster in the picture is labeled in Korean only.",
            illustration=illustration("culture/k-food-industry.webp", "Printed page 233 article on the K-food industry in Korean and English, with a hand-drawn poster of ten Korean food export items and a photo of smiling people in chef hats at a cooking table."),
            paragraphs=[
                text(
                    "한국 음식에 대한 세계인의 관심이 높아지면서 최근 들어 한국의 식품 산업은 크게 성장하고 있습니다. 김치, 불고기, 비빔밥, 떡볶이 외에도 한국의 라면, 만두, 김 등의 수출이 꾸준히 증가하며 K-푸드 산업이 큰 주목을 받고 있습니다.",
                    "With the increasing global interest in Korean cuisine, Korea’s food industry has recently seen significant growth. Beyond traditional dishes like kimchi, bulgogi, bibimbap, and tteokbokki, exports of Korean ramen, dumplings, and dried seaweed are steadily rising, drawing considerable attention to the K-food industry.",
                    learnerTamil="கொரிய உணவின் மீது உலக மக்களின் ஆர்வம் அதிகரித்து வருவதால், அண்மைக் காலத்தில் கொரியாவின் உணவுத் தொழில் பெரிய அளவில் வளர்ந்து வருகிறது. கிம்ச்சி, புல்கோகி, பிபிம்பாப், தொக்பொக்கி ஆகியவை தவிர, கொரிய ராம்யான், மண்டூ, கிம் (உலர்ந்த கடற்பாசி) போன்றவற்றின் ஏற்றுமதியும் தொடர்ந்து அதிகரித்து, கொரிய உணவுத் தொழில் பெரும் கவனத்தைப் பெற்றுள்ளது.",
                ),
                text(
                    "한국의 라면은 현지인의 입맛에 맞는 다양한 맛과 종류로 글로벌 인지도를 높이고 있습니다. 2024년에는 수출액이 처음으로 10억 달러를 돌파하였습니다. 영화 ‘기생충’에 나왔던 ‘짜파구리’가 상품으로 출시되기도 하였고, ‘불닭’ 라면 시리즈는 SNS의 ‘불닭 챌린지’의 확산 등에 힘입어 해외 시장에서 입지를 굳혔습니다.",
                    "Korean ramen has been gaining global recognition with its diverse flavors and varieties tailored to local tastes. In 2024, exports surpassed $1 billion for the first time. The ‘ram-don (jjapaguri)’ featured in the movie ‘Parasite’ even had a product release, while the ‘buldak’ flavor varieties has solidified its presence in international markets, bolstered by the spread of the ‘Fire Noodle Challenge’ on social media.",
                    learnerTamil="கொரிய ராம்யான், அந்தந்த நாட்டு மக்களின் சுவைக்கேற்ற பல்வேறு சுவைகளாலும் வகைகளாலும் உலக அளவில் புகழ் பெற்று வருகிறது. 2024-ஆம் ஆண்டில் அதன் ஏற்றுமதி மதிப்பு முதல்முறையாக 100 கோடி டாலரைத் தாண்டியது. ‘பாரசைட்’ திரைப்படத்தில் வந்த ‘ஜப்பாகுரி’ ஒரு விற்பனைப் பொருளாகவும் வெளியானது. ‘புல்தாக்’ ராம்யான் வகைகள், சமூக வலைதளங்களில் ‘புல்தாக் சவால்’ பரவியதன் உதவியால் வெளிநாட்டுச் சந்தைகளில் தங்கள் இடத்தை உறுதிப்படுத்திக்கொண்டன.",
                ),
                text(
                    "한편, 한국의 김도 세계인의 사랑을 받고 있습니다. 2023년에는 수출액이 1조 원을 넘어 단일 수산식품으로는 역대 최대의 성과를 거두었습니다. 한국의 김은 얇고 바삭하여 식감이 좋으며, 건강식으로 인식되고 있습니다. 최근에는 미국, 중국, 일본 외에도 중동, 남미 등으로도 수출되고 있습니다.",
                    "Meanwhile, Korean dried seaweed (kim) is also enjoying global popularity. In 2023, exports exceeded 1 trillion won, marking the highest achievement ever for a single seafood product. Korean kim is known for its thin, crispy texture and has been recognized as a health food. Recently, it has been exported not only to the U.S., China, and Japan but also to the Middle East and South America.",
                    learnerTamil="மறுபுறம், கொரியக் கிம்மும் (உலர்ந்த கடற்பாசி) உலக மக்களால் விரும்பப்படுகிறது. 2023-ஆம் ஆண்டில் அதன் ஏற்றுமதி மதிப்பு 1 இலட்சம் கோடி வோனைத் தாண்டி, ஒரே கடல் உணவுப் பொருளுக்கு இதுவரை கிடைத்த மிகப் பெரிய சாதனையாக அமைந்தது. கொரியக் கிம் மெல்லியதாகவும் மொறுமொறுப்பாகவும் இருப்பதால் சாப்பிட இனிமையாக உள்ளது; ஆரோக்கிய உணவாகவும் கருதப்படுகிறது. அண்மையில் அமெரிக்கா, சீனா, ஜப்பான் தவிர மத்திய கிழக்கு, தென் அமெரிக்கா போன்ற இடங்களுக்கும் ஏற்றுமதி செய்யப்படுகிறது.",
                ),
                text(
                    "한국의 레토르트 식품(retort food)도 큰 관심을 받고 있습니다. 레토르트 식품은 미리 조리된 음식을 오래 보관할 수 있도록 만든 것인데, 몇 분 정도만 데우면 금방 먹을 수 있어 조리 시간을 절약하게 해 줍니다. 한국의 레토르트 식품은 삼계탕, 갈비탕, 찌개 등 종류가 매우 다양하고 한국 음식을 간편하게 맛볼 수 있다는 점 때문에 점점 인기가 높아지고 있습니다.",
                    "Korean ‘retort food’ is also receiving significant attention. Retort food refers to pre-cooked meals that are designed to be stored for a long time and can be quickly heated up in just a few minutes which saves cooking time. There are a wide variety of Korean retort foods, including ‘samgyetang’ (ginseng chicken soup), ‘galbitang’ (beef rib soup), and ‘jjigae’ (stew), and their convenience and ability to easily offer authentic Korean flavors are contributing to their growing popularity.",
                    learnerTamil="கொரிய ரிட்டோர்ட் உணவும் (retort food) பெரும் ஆர்வத்தைப் பெற்றுள்ளது. ரிட்டோர்ட் உணவு என்பது முன்கூட்டியே சமைத்த உணவை நீண்ட நாள் சேமிக்கும்படி தயாரித்தது; சில நிமிடங்கள் சூடாக்கினாலே உடனே சாப்பிடலாம் என்பதால் சமைக்கும் நேரம் மிச்சமாகிறது. சம்க்யேதாங், கல்பிதாங், ஜிகே (ஸ்டூ) என்று கொரிய ரிட்டோர்ட் உணவில் பல வகைகள் உள்ளன; கொரிய உணவை எளிதாகச் சுவைக்க முடிவதால் அதன் புகழ் மேலும் மேலும் அதிகரித்து வருகிறது.",
                ),
            ],
            examples=[text("농식품 수출 10대 유망품목: 김치 · 고추장 · 떡볶이 · 라면 · 가정간편식 · 과자류 · 음료 · 채식제품 · 인삼류 · 신선과일", learnerEnglish="Poster: ten promising agri-food export items: kimchi · gochujang · tteokbokki · ramen · ready-to-cook meals · snacks · beverages · vegetarian products · ginseng products · fresh fruit", learnerTamil="சுவரொட்டி: ஏற்றுமதிக்கு நல்ல வாய்ப்புள்ள பத்து வேளாண் உணவுப் பொருட்கள்: கிம்ச்சி · கொச்சுஜாங் (மிளகாய் விழுது) · தொக்பொக்கி · ராம்யான் · வீட்டில் எளிதாகத் தயாரிக்கும் உணவு · சிற்றுண்டி வகைகள் · பானங்கள் · சைவ உணவுப் பொருட்கள் · ஜின்செங் வகைகள் · புதிய பழங்கள்")]),
        block("food-preparation-self-assessment", "self-assessment", text("확인해요 · self assessment", "SELF ASSESSMENT", learnerTamil="சுய மதிப்பீடு"), 8, 233,
            source_note="All three printed self-assessment checkboxes are empty and unmarked.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 233 three self-assessment statements with all checkboxes blank."),
            selfAssessmentIds=["food-preparation-precautions", "managing-ingredients", "storing-food-safely"],
            paragraphs=[
                text("음식을 조리할 때의 주의 사항을 말할 수 있다.", "I can talk about precautions when preparing food.", learnerTamil="உணவு சமைக்கும்போது கவனிக்க வேண்டியவற்றை என்னால் சொல்ல முடியும்."),
                text("식재료 관리 방법에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about how to manage ingredients.", learnerTamil="சமையல் மூலப்பொருட்களைப் பராமரிக்கும் முறை பற்றி என்னால் கேட்டுப் பதிலளிக்க முடியும்."),
                text("음식을 안전하게 보관하는 방법에 대해 설명할 수 있다.", "I can explain how to store food safely.", learnerTamil="உணவைப் பாதுகாப்பாகச் சேமிக்கும் முறையை என்னால் விளக்க முடியும்."),
            ]),
    ]))


def heading(korean, english, tamil):
    return text(korean, learnerEnglish=english, learnerTamil=tamil)


READING_HEADINGS = [
    heading("다음 그림과 관계있는 내용은 무엇입니까?", "What is related to the following picture?", "பின்வரும் படத்துடன் தொடர்புடையது எது?"),
    heading("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", "Choose the sentence in which the underlined part is correct.", "அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", "Choose the most suitable word for the blank.", "வெற்றிடத்திற்கு மிகவும் பொருத்தமானதைத் தேர்ந்தெடுக்கவும்."),
    heading("다음은 무엇에 대한 설명입니까?", "What does the following describe?", "பின்வருவது எதைப் பற்றிய விளக்கம்?"),
    heading("다음 글을 읽고 내용과 같은 것을 고르십시오.", "Read the passage and choose the statement that matches it.", "பின்வரும் உரையைப் படித்து, அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
]
reading_questions = [
    question("reading-question-1", READING_HEADINGS[0],
        stimulus=[text(learnerEnglish="Picture: a metal kitchen tool with a black and silver handle and a flat surface full of small holes.", learnerTamil="படம்: கருப்பும் வெள்ளியும் கலந்த கைப்பிடியும், சிறிய துளைகள் நிறைந்த தட்டையான பரப்பும் கொண்ட உலோகச் சமையல் கருவி.")],
        options=[
            option("reading-question-1-option-1", "① 강판 - 채소를 갈아요.", "① grater - It grates vegetables.", "① துருவி - காய்கறிகளைத் துருவும்."),
            option("reading-question-1-option-2", "② 강판 - 국물을 담아요.", "② grater - It holds broth.", "② துருவி - சூப்பை எடுத்து ஊற்றும்."),
            option("reading-question-1-option-3", "③ 국자 - 채소를 갈아요.", "③ ladle - It grates vegetables.", "③ குழிக் கரண்டி - காய்கறிகளைத் துருவும்."),
            option("reading-question-1-option-4", "④ 국자 - 국물을 담아요.", "④ ladle - It holds broth.", "④ குழிக் கரண்டி - சூப்பை எடுத்து ஊற்றும்."),
        ]),
    question("reading-question-2", READING_HEADINGS[1],
        options=[
            option("reading-question-2-option-1", "① 계약서를 쓰는 지 1주일이 지났어요.", "① One week has passed: writing the contract.", "① ஒரு வாரம் கடந்துவிட்டது: ஒப்பந்தம் எழுதுதல்."),
            option("reading-question-2-option-2", "② 식당에서 일하는 지 1년이 되었어요.", "② It has been one year: working at a restaurant.", "② ஓர் ஆண்டு ஆகிறது: உணவகத்தில் வேலை செய்தல்."),
            option("reading-question-2-option-3", "③ 고기를 꺼내 놓은 지 10분이 지났어요.", "③ Ten minutes have passed: taking out the meat.", "③ பத்து நிமிடங்கள் கடந்துவிட்டன: இறைச்சியை வெளியே எடுத்து வைத்தல்."),
            option("reading-question-2-option-4", "④ 작업 지시를 듣은 지 한 시간이 되었어요.", "④ It has been one hour: hearing the work instructions.", "④ ஒரு மணி நேரம் ஆகிறது: வேலை அறிவுறுத்தலைக் கேட்டல்."),
        ]),
    question("reading-question-3", READING_HEADINGS[2],
        stimulus=[text(f"저는 우유로 만든 {BLANK}은/는 무엇이든 잘 먹습니다. 특히 치즈와 버터를 좋아해서 매일 빵과 함께 먹습니다.", learnerEnglish=f"I eat any {BLANK} made from milk. I especially like cheese and butter, so I eat them with bread every day.", learnerTamil=f"பாலில் செய்த {BLANK} எதுவாக இருந்தாலும் நன்றாகச் சாப்பிடுவேன். குறிப்பாகச் சீஸும் வெண்ணெயும் பிடிக்கும் என்பதால், தினமும் ரொட்டியுடன் சேர்த்துச் சாப்பிடுகிறேன்.")],
        options=[
            option("reading-question-3-option-1", "① 육류", "① meats", "① இறைச்சி வகைகள்"),
            option("reading-question-3-option-2", "② 곡류", "② grains", "② தானியங்கள்"),
            option("reading-question-3-option-3", "③ 해산물", "③ seafood", "③ கடல் உணவு"),
            option("reading-question-3-option-4", "④ 유제품", "④ dairy products", "④ பால் பொருட்கள்"),
        ]),
    question("reading-question-4", READING_HEADINGS[3],
        stimulus=[text("고기와 생선을 구매한 후 오랫동안 두고 신선하게 먹기 위해서 -18℃ 이하에서 보관해야 합니다.", learnerEnglish="After buying meat and fish, you have to store them at -18℃ or below in order to keep them for a long time and eat them fresh.", learnerTamil="இறைச்சியையும் மீனையும் வாங்கிய பிறகு, நீண்ட நாள் வைத்துப் புதியதாகச் சாப்பிட -18℃ அல்லது அதற்கும் குறைவான வெப்பநிலையில் சேமிக்க வேண்டும்.")],
        options=[
            option("reading-question-4-option-1", "① 냉동 보관", "① freezing", "① உறைய வைத்துப் பாதுகாத்தல்"),
            option("reading-question-4-option-2", "② 냉장 보관", "② refrigeration", "② குளிர்சாதனப் பெட்டியில் வைத்துப் பாதுகாத்தல்"),
            option("reading-question-4-option-3", "③ 실온 보관", "③ storage at indoor room temperature", "③ அறை வெப்பநிலையில் வைத்துப் பாதுகாத்தல்"),
            option("reading-question-4-option-4", "④ 상온 보관", "④ storage at normal temperature", "④ சாதாரண வெப்பநிலையில் வைத்துப் பாதுகாத்தல்"),
        ]),
    question("reading-question-5", READING_HEADINGS[4],
        stimulus=[text("한국의 라면, 김 등의 수출이 증가하면서 K-푸드 산업이 큰 주목을 받고 있습니다. 이 중 라면은 현지인의 입맛에 맞게 맛과 종류를 변화시켜 2024년 수출액이 처음으로 10억 달러를 돌파했습니다. 특히 ‘짜파구리’는 영화에 나온 후 인기를 얻으면서 상품으로 출시되었고, ‘불닭’ 라면 시리즈는 SNS의 ‘불닭 챌린지’의 확산에 힘입어 해외 시장에서 더 많이 팔리고 있습니다.",
            learnerEnglish="As exports of Korean ramen, dried seaweed, and other foods increase, the K-food industry is drawing a lot of attention. Among these, ramen changed its flavors and varieties to suit local tastes, and in 2024 its exports passed 1 billion dollars for the first time. In particular, ‘jjapaguri’ became popular after appearing in a movie and was released as a product, and the ‘buldak’ ramen series is selling more in overseas markets thanks to the spread of the ‘buldak challenge’ on social media.",
            learnerTamil="கொரிய ராம்யான், கிம் (உலர்ந்த கடற்பாசி) போன்றவற்றின் ஏற்றுமதி அதிகரித்து, கொரிய உணவுத் தொழில் பெரும் கவனத்தைப் பெற்றுள்ளது. இவற்றில் ராம்யான், அந்தந்த நாட்டு மக்களின் சுவைக்கேற்பச் சுவையையும் வகையையும் மாற்றியதால், 2024-ஆம் ஆண்டில் அதன் ஏற்றுமதி மதிப்பு முதல்முறையாக 100 கோடி டாலரைத் தாண்டியது. குறிப்பாக, ‘ஜப்பாகுரி’ திரைப்படத்தில் வந்த பிறகு பிரபலமாகி விற்பனைப் பொருளாக வெளியானது; ‘புல்தாக்’ ராம்யான் வகைகள், சமூக வலைதளங்களில் ‘புல்தாக் சவால்’ பரவியதன் உதவியால் வெளிநாட்டுச் சந்தைகளில் மேலும் அதிகமாக விற்பனையாகின்றன.")],
        options=[
            option("reading-question-5-option-1", "① ‘불닭 챌린지’를 했지만 ‘불닭’ 라면은 잘 팔리지 않습니다.", "① There was a ‘buldak challenge’, but ‘buldak’ ramen does not sell well.", "① ‘புல்தாக் சவால்’ நடந்தாலும் ‘புல்தாக்’ ராம்யான் நன்றாக விற்பனையாகவில்லை."),
            option("reading-question-5-option-2", "② ‘짜파구리’는 영화에 나오기 전부터 한국에서 판매되었습니다.", "② ‘Jjapaguri’ was sold in Korea even before it appeared in the movie.", "② ‘ஜப்பாகுரி’ திரைப்படத்தில் வருவதற்கு முன்பிருந்தே கொரியாவில் விற்பனையானது."),
            option("reading-question-5-option-3", "③ 해외에서 먹는 라면의 맛과 한국에서 먹는 라면의 맛은 같습니다.", "③ The ramen eaten overseas and the ramen eaten in Korea taste the same.", "③ வெளிநாட்டில் சாப்பிடும் ராம்யானின் சுவையும் கொரியாவில் சாப்பிடும் ராம்யானின் சுவையும் ஒன்றே."),
            option("reading-question-5-option-4", "④ 라면의 수출액은 2024년 전까지 10억 달러를 넘기지 못했습니다.", "④ Ramen exports did not pass 1 billion dollars before 2024.", "④ 2024-ஆம் ஆண்டுக்கு முன்பு வரை ராம்யானின் ஏற்றுமதி மதிப்பு 100 கோடி டாலரைத் தாண்டவில்லை."),
        ]),
]
pages.append(page(9, 234,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 234,
            source_note="Question 2 underlines 쓰는 지, 일하는 지, 꺼내 놓은 지, and 듣은 지 in choices ① to ④; the choices are transcribed exactly as printed.",
            illustration=illustration("reading/eps-topik-reading.webp", "Printed page 234 EPS-TOPIK reading section with five questions about kitchen tools, food storage, and Korean ramen, and no marked answers."),
            paragraphs=READING_HEADINGS,
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. Question 1's picture is described for accessibility. Question 2's learner translations give only the topic of each choice, because the underlined grammar is what the question tests. No option is selected.")]),
    ]))

LISTENING_HEADINGS = [
    heading("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", "Listen and choose the picture related to what you hear.", "கேட்ட தகவலுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
    heading("다음을 듣고 물음에 알맞은 대답을 고르십시오.", "Listen and choose the answer that fits the question.", "கேட்டு, கேள்விக்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
    heading("두 사람은 무엇에 대해 말하고 있습니까?", "What are the two people talking about?", "இருவரும் எதைப் பற்றிப் பேசிக்கொண்டிருக்கிறார்கள்?"),
    heading("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", "Listen and choose the most appropriate continuation.", "கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
    heading("남자가 지적한 여자의 잘못된 행동은 무엇입니까?", "What mistake of the woman's did the man point out?", "பெண் செய்த எந்தத் தவறை ஆண் சுட்டிக்காட்டினார்?"),
]
listening_questions = [
    question("listening-question-1", LISTENING_HEADINGS[0],
        options=[
            option("listening-question-1-option-1", english="① A woman walking with a net bag of onions in each arm.", tamil="① ஒரு பெண் இரண்டு கைகளிலும் வெங்காய வலைப் பைகளை எடுத்துக்கொண்டு நடக்கிறார்."),
            option("listening-question-1-option-2", english="② A woman slicing an onion with a knife on a cutting board.", tamil="② ஒரு பெண் வெட்டும் பலகையின் மேல் கத்தியால் வெங்காயத்தை வெட்டுகிறார்."),
            option("listening-question-1-option-3", english="③ A woman at a sink with onions and pieces of onion skin.", tamil="③ ஒரு பெண் சிங்க் தொட்டியின் அருகே, வெங்காயங்களுடனும் வெங்காயத் தோல்களுடனும் நிற்கிறார்."),
            option("listening-question-1-option-4", english="④ A woman holding an onion beside a bag of onions on a table.", tamil="④ ஒரு பெண் மேசை மேல் உள்ள வெங்காயப் பையின் அருகே ஒரு வெங்காயத்தைப் பிடித்திருக்கிறார்."),
        ]),
    question("listening-question-2", LISTENING_HEADINGS[1],
        options=[
            option("listening-question-2-option-1", "① 큰 것만 있어요.", "① There are only big ones.", "① பெரியவை மட்டும்தான் இருக்கின்றன."),
            option("listening-question-2-option-2", "② 열 장 정도 있어요.", "② There are about ten.", "② சுமார் பத்து இருக்கின்றன."),
            option("listening-question-2-option-3", "③ 선반 위에 있어요.", "③ They are on the shelf.", "③ அலமாரித் தட்டின் மேல் இருக்கின்றன."),
            option("listening-question-2-option-4", "④ 당근을 넣고 있어요.", "④ I am putting carrots in.", "④ கேரட்டை உள்ளே போட்டுக்கொண்டிருக்கிறேன்."),
        ]),
    question("listening-question-3", LISTENING_HEADINGS[2],
        options=[
            option("listening-question-3-option-1", "① 보관 순서", "① storage order", "① சேமிக்கும் வரிசை"),
            option("listening-question-3-option-2", "② 보관 종류", "② types of storage", "② சேமிப்பு வகைகள்"),
            option("listening-question-3-option-3", "③ 보관 방법", "③ storage method", "③ சேமிக்கும் முறை"),
            option("listening-question-3-option-4", "④ 보관 날짜", "④ storage date", "④ சேமித்த தேதி"),
        ]),
    question("listening-question-4", LISTENING_HEADINGS[3],
        options=[
            option("listening-question-4-option-1", "① 내일부터는 일찍 올게요.", "① I'll come early from tomorrow.", "① நாளையிலிருந்து சீக்கிரம் வருகிறேன்."),
            option("listening-question-4-option-2", "② 너무 힘들면 도와줄게요.", "② If it's too hard, I'll help you.", "② மிகவும் கடினமாக இருந்தால் உதவுகிறேன்."),
            option("listening-question-4-option-3", "③ 다른 칼로 바꿔서 할게요.", "③ I'll change to a different knife.", "③ வேறு கத்திக்கு மாற்றிச் செய்கிறேன்."),
            option("listening-question-4-option-4", "④ 손질할 것이 많아서 바빠요.", "④ I'm busy because there is a lot to clean and trim.", "④ சுத்தம் செய்து தயார்படுத்த வேண்டியது நிறைய இருப்பதால் வேலை அதிகமாக இருக்கிறது."),
        ]),
    question("listening-question-5", LISTENING_HEADINGS[4],
        options=[
            option("listening-question-5-option-1", "① 상추를 씻지 않았습니다.", "① She did not wash the lettuce.", "① லெட்டூஸைக் கழுவவில்லை."),
            option("listening-question-5-option-2", "② 상추를 잘못 보관했습니다.", "② She stored the lettuce incorrectly.", "② லெட்டூஸைத் தவறாகச் சேமித்தார்."),
            option("listening-question-5-option-3", "③ 상추를 배송하지 않았습니다.", "③ She did not deliver the lettuce.", "③ லெட்டூஸை அனுப்பி வைக்கவில்லை."),
            option("listening-question-5-option-4", "④ 상추를 냉장고에 넣지 않았습니다.", "④ She did not put the lettuce in the refrigerator.", "④ லெட்டூஸைக் குளிர்சாதனப் பெட்டியில் வைக்கவில்லை."),
        ]),
]

listening_script = [
    text("1. 남: 딜로바 씨가 지금 무슨 일을 하고 있어요?\n여: 양파를 다듬고 있어요.", learnerEnglish="1. Man: What is Dillova doing now?\nWoman: She is trimming onions.", learnerTamil="1. ஆண்: திலோபா இப்போது என்ன வேலை செய்துகொண்டிருக்கிறார்?\nபெண்: வெங்காயத்தைச் சுத்தம் செய்துகொண்டிருக்கிறார்."),
    text("2. 남: 지퍼백이 얼마나 있어요?", learnerEnglish="2. Man: How many zipper bags are there?", learnerTamil="2. ஆண்: ஜிப் பைகள் எத்தனை இருக்கின்றன?"),
    text("3. 여: 며칠 전에 만든 빵인데 벌써 곰팡이가 폈어요.\n남: 빵은 실온에 오래 두면 안 돼요. 밀봉해서 냉동실에 보관해야 돼요.", learnerEnglish="3. Woman: This bread was made a few days ago, but it is already moldy.\nMan: You must not leave bread at room temperature for a long time. You have to seal it and keep it in the freezer.", learnerTamil="3. பெண்: சில நாட்களுக்கு முன் செய்த ரொட்டி இது; ஆனால் அதற்குள் பூஞ்சை பிடித்துவிட்டது.\nஆண்: ரொட்டியை அறை வெப்பநிலையில் நீண்ட நேரம் வைக்கக் கூடாது. காற்று புகாமல் மூடி உறைவிப்பானில் வைக்க வேண்டும்."),
    text("4. 여: 채소를 썬 칼로 고기를 손질하면 안 돼요.", learnerEnglish="4. Woman: You must not trim meat with a knife that was used to cut vegetables.", learnerTamil="4. பெண்: காய்கறி வெட்டிய கத்தியால் இறைச்சியைச் சுத்தம் செய்து வெட்டக் கூடாது."),
    text("5. 남: 오전에 배달된 상추는 어디에 있어요?\n여: 씻어서 바구니에 담아 냉장고에 넣어 두었습니다.\n남: 씻은 상추는 밀폐용기에 담아서 보관해야 돼요.\n여: 몰랐습니다. 다음부터 주의하겠습니다.", learnerEnglish="5. Man: Where is the lettuce that was delivered this morning?\nWoman: I washed it, put it in a basket, and put it in the refrigerator.\nMan: Washed lettuce has to be kept in an airtight container.\nWoman: I didn't know that. I'll be more careful next time.", learnerTamil="5. ஆண்: காலையில் வந்து சேர்ந்த லெட்டூஸ் எங்கே இருக்கிறது?\nபெண்: கழுவிக் கூடையில் போட்டுக் குளிர்சாதனப் பெட்டியில் வைத்திருக்கிறேன்.\nஆண்: கழுவிய லெட்டூஸைக் காற்று புகாத டப்பாவில் போட்டுச் சேமிக்க வேண்டும்.\nபெண்: எனக்குத் தெரியாது. இனிமேல் கவனமாக இருப்பேன்."),
]
pages.append(page(10, 235,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 235,
            source_note="Printed audio track 287; no playable recording was supplied or found.",
            illustration=illustration("listening/eps-topik-listening.webp", "Printed page 235 EPS-TOPIK listening section with four picture choices, four multiple-choice groups, and no marked answers."),
            audio=unavailable_audio(287),
            paragraphs=LISTENING_HEADINGS,
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தெரிவுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. Question 1's picture choices are described for accessibility; no option is selected and no substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 235,
            source_note="The source page prints a five-item listening script below the questions. It is transcribed here, but is not a playable recording.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed page 235 five-item listening script; the source script is not a playable recording."),
            paragraphs=listening_script),
    ]))

book = {
    "chapter": 52,
    "sourceFile": SOURCE_FILE,
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 226–235. The sidecar preserves the opener and objectives, all 50 vocabulary entries from pages 227 and 230, the unanswered fill-in and matching exercises, both grammar explanations and unanswered exercises, both conversations and speaking prompts, the pronunciation rule and examples, the useful expression, the K-food industry article and poster labels, all three unmarked self-assessment statements, five unanswered reading questions, five unanswered listening questions, and all five printed listening-script items. Tracks 283–287 are marked unavailable after checking the repository and user-upload directory; no substitute speech is provided.",
    "limitations": source_limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-52.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-52-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(
    f"Wrote chapter-52.json with {len(vocabulary)} vocabulary entries and "
    f"chapter-52-book.json with {len(pages)} pages / "
    f"{sum(len(page_record['blocks']) for page_record in pages)} source blocks."
)
