"""Regenerate Chapter 34 learner data and its verified source-book sidecar.

Run with Python and Pillow installed. The WebP crops from the supplied PDF
are stored in public/images/chapter-34/; this script writes the matching JSON
files under src/data/chapters/.
"""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ASSETS = PUBLIC / "images" / "chapter-34"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"


def text(korean=None, sourceEnglish=None, learnerEnglish=None, learnerTamil=None):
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
    ref = {"pdfPage": pdf, "printedPage": printed, "verification": "verified"}
    if note:
        ref["note"] = note
    return ref


def illustration(rel, alt, caption=None):
    path = ASSETS / rel
    with Image.open(path) as image:
        result = {
            "src": "/images/chapter-34/" + rel,
            "alt": alt,
            "width": image.width,
            "height": image.height,
        }
    if caption:
        result["caption"] = caption
    return result


def block(block_id, kind, title, pdf, printed, source_note=None, **extra):
    result = {
        "id": block_id,
        "kind": kind,
        "title": title,
        "source": source_ref(pdf, printed, source_note),
        **extra,
    }
    return result


def page(pdf, printed, title, blocks, verification_note=None):
    result = {
        "pdfPage": pdf,
        "printedPage": printed,
        "title": title,
        "image": f"/images/chapter-34/source-pages/page-{printed}.webp",
        "verification": "verified",
        "blocks": blocks,
    }
    if verification_note:
        result["verificationNote"] = verification_note
    return result


def activity(activity_id, kind, instructions, prompt_items=None, questions=None, note=None, illustration_obj=None):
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
    if illustration_obj:
        result["illustration"] = illustration_obj
    return result


def option(option_id, korean, tamil=None, english=None):
    return {"id": option_id, "text": text(korean=korean, learnerEnglish=english, learnerTamil=tamil)}


def question(question_id, prompt, options=None, stimulus=None, note=None):
    result = {"id": question_id, "prompt": prompt}
    if options is not None:
        result["options"] = options
    if stimulus is not None:
        result["stimulus"] = stimulus
    if note:
        result["note"] = note
    return result


# Korean labels and English glosses below follow the printed p.47 and p.50
# vocabulary spreads. Tamil, romanization, and example sentences are learner support.
vocabulary_source = [
    ("불쾌감", "bulgwaegam", "அசௌகரிய உணர்வு.", "discomfort", "Sexual Harassment", 47,
     "상사의 농담 때문에 불쾌감을 느꼈어요.", "Sangsaui nongdam ttaemune bulgwaegameul neukkyeosseoyo.", "மேலதிகாரியின் நகைச்சுவையால் எனக்கு அசௌகரிய உணர்வு ஏற்பட்டது.", "I felt uncomfortable because of the boss’s joke.", "medium"),
    ("수치심", "suchisim", "அவமான உணர்வு.", "shame", "Sexual Harassment", 47,
     "상대방은 그 말에 수치심을 느꼈어요.", "Sangdaebangeun geu mare suchisimeul neukkyeosseoyo.", "அந்தப் பேச்சால் மற்ற நபர் அவமானம் உணர்ந்தார்.", "The other person felt shame at that remark.", "medium"),
    ("거부감", "geobugam", "வெறுப்பு உணர்வு.", "a sense of repulsion", "Sexual Harassment", 47,
     "저는 그런 행동에 거부감이 들어요.", "Jeoneun geureon haengdong-e geobugami deureoyo.", "அத்தகைய நடத்தையால் எனக்கு வெறுப்பு உணர்வு ஏற்படுகிறது.", "I feel repelled by that behavior.", "medium"),
    ("성적 농담", "seongjeok nongdam", "பாலியல் சார்ந்த நகைச்சுவை.", "sexual joke", "Sexual Harassment", 47,
     "직장에서는 성적 농담을 하지 마세요.", "Jikjangeseoneun seongjeok nongdameul haji maseyo.", "வேலை இடத்தில் பாலியல் சார்ந்த நகைச்சுவை பேசாதீர்கள்.", "Do not make sexual jokes at work.", "medium"),
    ("성차별적 언어", "seongchabyeoljeok eoneo", "பாலினப் பாகுபாட்டுச் சொற்கள்.", "sexist language", "Sexual Harassment", 47,
     "성차별적 언어를 사용하지 않도록 조심하세요.", "Seongchabyeoljeok eoneoreul sayonghaji antorok josimhaseyo.", "பாலினப் பாகுபாட்டுச் சொற்களைப் பயன்படுத்தாமல் கவனமாக இருங்கள்.", "Be careful not to use sexist language.", "medium"),
    ("성희롱", "seonghuirong", "பாலியல் தொல்லை.", "sexual harassment", "Sexual Harassment", 47,
     "회사에서 성희롱 예방 교육을 받아요.", "Hoesaeseo seonghuirong yebang gyoyugeul badayo.", "நிறுவனத்தில் பாலியல் தொல்லைத் தடுப்புப் பயிற்சி பெறுகிறேன்.", "I receive sexual harassment prevention training at work.", "medium"),
    ("신체 접촉", "sinche jeopchok", "உடல் தொடுதல்.", "physical contact", "Sexual Harassment", 47,
     "원하지 않는 신체 접촉은 하지 마세요.", "Wonhaji anneun sinche jeopchogeun haji maseyo.", "விரும்பாத உடல் தொடுதலைச் செய்யாதீர்கள்.", "Do not make unwanted physical contact.", "medium"),
    ("음담패설", "eumdampaeseol", "ஆபாசமான பேச்சு.", "lewd comments", "Sexual Harassment", 47,
     "동료가 음담패설을 해서 불쾌했어요.", "Dongnyoga eumdampaeseoreul haeseo bulgwaehaesseoyo.", "சக ஊழியர் ஆபாசமாகப் பேசியதால் எனக்கு அசௌகரியமாக இருந்தது.", "I felt uncomfortable because a coworker made lewd comments.", "medium"),
    ("음란물", "eumnanmul", "ஆபாச உள்ளடக்கம்.", "pornography", "Sexual Harassment", 47,
     "직장에서는 음란물을 보면 안 돼요.", "Jikjangeseoneun eumnanmul-eul bomyeon an dwaeyo.", "வேலை இடத்தில் ஆபாச உள்ளடக்கத்தைப் பார்க்கக் கூடாது.", "Pornography should not be viewed at work.", "medium"),
    ("느끼다", "neukkida", "உணர்தல்.", "to feel", "Sexual Harassment", 47,
     "불쾌감을 느끼면 의사를 표현하세요.", "Bulgwaegameul neukkimyeon uisareul pyohyeonhaseyo.", "அசௌகரியத்தை உணர்ந்தால் உங்கள் விருப்பத்தைத் தெரிவியுங்கள்.", "If you feel uncomfortable, express your wishes.", "easy"),
    ("상대방", "sangdaebang", "மற்ற நபர்.", "the other person", "Sexual Harassment", 47,
     "상대방의 말을 주의해서 들으세요.", "Sangdaebangui mareul juuihaeseo deureuseyo.", "மற்ற நபர் கூறுவதைக் கவனமாகக் கேளுங்கள்.", "Listen carefully to the other person.", "easy"),
    ("심하다", "simhada", "கடுமையாக இருத்தல்.", "to be severe", "Sexual Harassment", 47,
     "그 농담은 너무 심했어요.", "Geu nongdameun neomu simhaesseoyo.", "அந்த நகைச்சுவை மிகவும் கடுமையாக இருந்தது.", "That joke was too severe.", "easy"),
    ("아까", "akka", "சற்று முன்பு.", "earlier", "Sexual Harassment", 47,
     "아까 유진 씨를 만났어요.", "Akka Yujin ssireul mannasseoyo.", "சற்று முன்பு யூஜினைச் சந்தித்தேன்.", "I met Yujin earlier.", "easy"),
    ("표정", "pyojeong", "முகபாவனை.", "facial expression", "Sexual Harassment", 47,
     "표정이 안 좋아 보여요.", "Pyojeong-i an joa boyeoyo.", "உங்கள் முகபாவனை நன்றாகத் தெரியவில்லை.", "Your facial expression does not look good.", "easy"),
    ("깜짝", "kkamjjak", "திடுக்கிடும் வகையில்.", "with a startle", "Sexual Harassment", 47,
     "깜짝 놀랐어요.", "Kkamjjak nollasseoyo.", "நான் திடுக்கிட்டு அதிர்ச்சியடைந்தேன்.", "I was startled.", "easy"),
    ("놀라다", "nollada", "அதிர்ச்சியடையுதல்.", "to be shocked", "Sexual Harassment", 47,
     "갑자기 큰 소리가 나서 놀랐어요.", "Gapjagi keun soriga naseo nollasseoyo.", "திடீரெனப் பெரிய சத்தம் கேட்டதால் அதிர்ச்சியடைந்தேன்.", "I was startled by a sudden loud noise.", "easy"),
    ("의도", "uido", "நோக்கம்.", "intention", "Sexual Harassment", 47,
     "그런 의도는 아니었어요.", "Geureon uido-neun anieosseoyo.", "அப்படி ஒரு நோக்கம் எனக்கு இல்லை.", "That was not my intention.", "medium"),
    ("예민하다", "yeminhada", "உணர்வுபூர்வமாக இருத்தல்.", "to be sensitive", "Sexual Harassment", 47,
     "성희롱 문제는 아주 예민한 문제예요.", "Seonghuirong munjeneun aju yeminhang munjeyeyo.", "பாலியல் தொல்லை என்பது மிகவும் நுணுக்கமான பிரச்சினை.", "Sexual harassment is a very sensitive issue.", "medium"),
    ("문제", "munje", "பிரச்சினை.", "problem", "Sexual Harassment", 47,
     "성적 농담은 예민한 문제예요.", "Seongjeok nongdameun yeminhang munjeyeyo.", "பாலியல் நகைச்சுவை ஒரு நுணுக்கமான பிரச்சினை.", "Sexual jokes are a sensitive issue.", "easy"),
    ("조심하다", "josimhada", "கவனமாக இருத்தல்.", "to be careful", "Sexual Harassment", 47,
     "앞으로는 더 조심할게요.", "Apeuroneun deo josimhalkkeyo.", "இனிமேல் அதிகக் கவனமாக இருப்பேன்.", "I’ll be more careful from now on.", "easy"),
    ("성 인지 감수성", "seong inji gamsuseong", "பாலின உணர்திறன்.", "gender sensitivity", "Prevention and Handling of Sexual Harassment", 50,
     "직장에서 성 인지 감수성을 가지고 행동해야 합니다.", "Jikjangeseo seong inji gamsuseongeul gajigo haengdonghaeya hamnida.", "பணியிடத்தில் பாலின உணர்திறனுடன் நடந்து கொள்ள வேண்டும்.", "We should act with gender sensitivity at work.", "medium"),
    ("양성평등", "yangseongpyeongdeung", "பாலின சமத்துவம்.", "gender equality", "Prevention and Handling of Sexual Harassment", 50,
     "양성평등은 모두에게 중요합니다.", "Yangseongpyeongdeungeun moduege jungyohamnida.", "பாலின சமத்துவம் அனைவருக்கும் முக்கியமானது.", "Gender equality is important to everyone.", "medium"),
    ("성별 차이", "seongbyeol chai", "பாலின வேறுபாடு.", "gender difference", "Prevention and Handling of Sexual Harassment", 50,
     "성별 차이를 이해하는 것이 중요해요.", "Seongbyeol chaireul ihaehaneun geosi jungyohaeyo.", "பாலின வேறுபாடுகளைப் புரிந்துகொள்வது முக்கியம்.", "It is important to understand gender differences.", "medium"),
    ("가해자", "gahaeja", "தீங்கு செய்தவர்.", "perpetrator", "Prevention and Handling of Sexual Harassment", 50,
     "가해자는 자신의 행동에 책임져야 해요.", "Gahaejaneun jasinui haengdonge chaegimjyeoya haeyo.", "தீங்கு செய்தவர் தனது செயலுக்குப் பொறுப்பேற்க வேண்டும்.", "The perpetrator should take responsibility for their actions.", "medium"),
    ("피해자", "pihaeja", "பாதிக்கப்பட்டவர்.", "victim", "Prevention and Handling of Sexual Harassment", 50,
     "피해자의 이야기를 존중해야 합니다.", "Pihaejaui iyagireul jonjunghaeya hamnida.", "பாதிக்கப்பட்டவரின் அனுபவத்தை மதிக்க வேண்டும்.", "We should respect the victim’s account.", "medium"),
    ("증거", "jeunggeo", "சான்று.", "evidence", "Prevention and Handling of Sexual Harassment", 50,
     "필요한 증거를 안전하게 확보하세요.", "Piryohan jeunggeoreul anjeonhage hwakbohaseyo.", "தேவையான சான்றுகளைப் பாதுகாப்பாகச் சேகரியுங்கள்.", "Secure the necessary evidence safely.", "medium"),
    ("증인", "jeungin", "சாட்சி.", "witness", "Prevention and Handling of Sexual Harassment", 50,
     "증인이 상황을 설명했습니다.", "Jeungini sanghwangeul seolmyeonghaetseumnida.", "சாட்சி சூழ்நிலையை விளக்கினார்.", "The witness explained the situation.", "medium"),
    ("의사를 표현하다", "uisareul pyohyeonhada", "தன் விருப்பத்தை வெளிப்படுத்துதல்.", "to express one's intention", "Prevention and Handling of Sexual Harassment", 50,
     "불편하면 의사를 분명하게 표현하세요.", "Bulpyeonhamyeon uisareul bunmyeonghage pyohyeonhaseyo.", "அசௌகரியமாக இருந்தால் உங்கள் விருப்பத்தைத் தெளிவாகச் சொல்லுங்கள்.", "If you feel uncomfortable, clearly express your wishes.", "medium"),
    ("신고하다", "singohada", "புகார் அளித்தல்.", "to report", "Prevention and Handling of Sexual Harassment", 50,
     "성희롱을 당했을 때는 신고해야 합니다.", "Seonghuirongeul danghaesseul ttaeneun singohaeya hamnida.", "பாலியல் தொல்லைக்கு ஆளானால் புகார் அளிக்க வேண்டும்.", "If you experience sexual harassment, you should report it.", "medium"),
    ("요구하다", "yoguhada", "கோருதல்.", "to demand", "Prevention and Handling of Sexual Harassment", 50,
     "필요하면 사과를 요구할 수 있어요.", "Piryohamyeon sagwareul yoguhal su isseoyo.", "தேவைப்பட்டால் மன்னிப்பு கோரலாம்.", "You may ask for an apology if needed.", "medium"),
    ("발생하다", "balsaenghada", "நிகழ்தல்.", "to occur", "Prevention and Handling of Sexual Harassment", 50,
     "성범죄가 발생하면 신고하세요.", "Seongbeomjoega balsaenghamyeon singohaseyo.", "பாலியல் குற்றம் நிகழ்ந்தால் புகார் அளியுங்கள்.", "Report a sex crime if one occurs.", "medium"),
    ("이해하다", "ihaehada", "புரிந்துகொள்ளுதல்.", "to understand", "Prevention and Handling of Sexual Harassment", 50,
     "서로의 입장을 이해하려고 노력해요.", "Seoroui ipjangeul ihaeharyeogo noryeokhaeyo.", "ஒருவரின் நிலைப்பாட்டை ஒருவர் புரிந்துகொள்ள முயலுங்கள்.", "Try to understand each other’s position.", "easy"),
    ("행동하다", "haengdonghada", "நடந்துகொள்ளுதல்.", "to act", "Prevention and Handling of Sexual Harassment", 50,
     "직장에서는 서로 존중하며 행동해야 해요.", "Jikjangeseoneun seoro jonjunghamyeo haengdonghaeya haeyo.", "பணியிடத்தில் ஒருவரையொருவர் மதித்து நடக்க வேண்டும்.", "We should act respectfully toward one another at work.", "medium"),
    ("상황", "sanghwang", "சூழ்நிலை.", "situation", "Prevention and Handling of Sexual Harassment", 50,
     "상황을 자세히 설명해 주세요.", "Sanghwangeul jasehi seolmyeonghae juseyo.", "சூழ்நிலையை விரிவாக விளக்குங்கள்.", "Please explain the situation in detail.", "easy"),
    ("알아차리다", "aracharida", "கவனித்தறிதல்.", "to realize", "Prevention and Handling of Sexual Harassment", 50,
     "불편한 행동을 알아차리면 도움을 요청하세요.", "Bulpyeonhan haengdongeul aracharimyeon doumeul yocheonghaseyo.", "அசௌகரியமான நடத்தையைக் கவனித்தால் உதவி கோருங்கள்.", "If you notice uncomfortable behavior, ask for help.", "medium"),
    ("분명하다", "bunmyeonghada", "தெளிவாக இருத்தல்.", "to be clear", "Prevention and Handling of Sexual Harassment", 50,
     "불편한 감정을 분명하게 표현하세요.", "Bulpyeonhan gamjeongeul bunmyeonghage pyohyeonhaseyo.", "அசௌகரிய உணர்வைத் தெளிவாக வெளிப்படுத்துங்கள்.", "Clearly express your discomfort.", "medium"),
    ("당하다", "danghada", "ஆளாகுதல்.", "to suffer", "Prevention and Handling of Sexual Harassment", 50,
     "성희롱을 당했을 때는 도움을 요청하세요.", "Seonghuirongeul danghaesseul ttaeneun doumeul yocheonghaseyo.", "பாலியல் தொல்லைக்கு ஆளானால் உதவி கேளுங்கள்.", "If you experience harassment, seek help.", "medium"),
    ("확보하다", "hwakbohada", "பாதுகாப்பாகப் பெறுதல்.", "to secure", "Prevention and Handling of Sexual Harassment", 50,
     "필요한 증거를 확보하고 신고하세요.", "Piryohan jeunggeoreul hwakbohago singohaseyo.", "தேவையான சான்றுகளைப் பாதுகாத்து புகார் அளியுங்கள்.", "Secure the necessary evidence and report it.", "medium"),
    ("성범죄", "seongbeomjoe", "பாலியல் குற்றம்.", "sex crime", "Prevention and Handling of Sexual Harassment", 50,
     "성범죄 예방 교육에 참석했어요.", "Seongbeomjoe yebang gyoyuge chamseokhaesseoyo.", "பாலியல் குற்றத் தடுப்புப் பயிற்சியில் பங்கேற்றேன்.", "I attended sex-crime prevention training.", "medium"),
    ("성추행", "seongchuhaeng", "பாலியல் தாக்குதல்.", "sexual assault", "Prevention and Handling of Sexual Harassment", 50,
     "원치 않는 신체 접촉은 성추행이 될 수 있어요.", "Wonchi anneun sinche jeopchogeun seongchuhaengi doel su isseoyo.", "விரும்பாத உடல் தொடுதல் பாலியல் தாக்குதலாக இருக்கலாம்.", "Unwanted physical contact may constitute sexual assault.", "medium"),
]

vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    tag = "sexual-harassment" if category == "Sexual Harassment" else "sexual-harassment-prevention"
    vocabulary.append({
        "id": f"ch34-v{index:03d}",
        "chapter": 34,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-34/vocabulary/items/ch34-v{index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-34", tag],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 34,
    "slug": "chapter-34",
    "title": "성희롱 및 성추행 예방",
    "englishTitle": "Sexual Harassment and Assault Prevention",
    "description": "Discuss sexual harassment prevention and response using -던데요 and -(ㄴ)다고/다고 하다.",
    "heroImage": "/images/chapter-34/hero-sexual-harassment-prevention.webp",
    "categoryDescriptions": {
        "Sexual Harassment": "Vocabulary and related words printed on page 47.",
        "Prevention and Handling of Sexual Harassment": "Prevention and response vocabulary and related words printed on page 50.",
    },
    "practicePattern": {
        "korean": "어제 본 영화가 재미있던데요.",
        "romanization": "Eoje bon yeonghwaga jaemiitdeondeyo.",
        "tamilMeaning": "நேற்று பார்த்த திரைப்படம் சுவாரஸ்யமாக இருந்தது.",
        "englishMeaning": "The movie I saw yesterday was interesting.",
        "note": "Printed grammar example from page 48; romanization and Tamil are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "firsthand-observation-deondeyo",
            "koreanPattern": "-던데요",
            "tamilTitle": "நேரில் கண்ட புதிய தகவலைப் பகிரும் -던데요",
            "beginnerSummaryTamil": "பேசுபவர் நேரில் அனுபவித்த புதிய தகவலைக் கூறி, கேட்பவரின் எதிர்வினையை எதிர்பார்க்கும்போது -던데요 பயன்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "வினைச்சொற்களும் பெயரடைகளும்",
                    "formula": "동사·형용사 + -던데요 · 재미있다 → 재미있던데요 · 아름답다 → 아름답던데요",
                    "explanationTamil": "தாம் நேரில் கண்ட அல்லது அனுபவித்த புதிய தகவலைப் பகிரும்போது, கேட்பவர் பதிலளிப்பார் என எதிர்பார்த்து இந்த வடிவத்தைப் பயன்படுத்தலாம்.",
                }
            ],
            "examples": [
                {"korean": "어제 본 영화가 재미있던데요.", "romanization": "Eoje bon yeonghwaga jaemiitdeondeyo.", "tamilMeaning": "நேற்று பார்த்த திரைப்படம் சுவாரஸ்யமாக இருந்தது.", "source": "textbook", "sourcePage": 48},
                {"korean": "오전에 아궁 씨를 봤는데 정장을 입고 있던데요.", "romanization": "Ojeone Agung ssireul bwatneunde jeongjangeul ipgo itdeondeyo.", "tamilMeaning": "காலையில் அகுங்-ஐ பார்த்தேன்; அவர் சூட் அணிந்திருந்தார்.", "source": "textbook", "sourcePage": 48},
                {"korean": "가: 제주도는 어땠어요? 나: 경치가 정말 아름답던데요.", "romanization": "Ga: Jejudoneun eottaesseoyo? Na: Gyeongchiga jeongmal areumdapdeondeyo.", "tamilMeaning": "அ: ஜெஜு தீவு எப்படி இருந்தது? ஆ: அங்குள்ள இயற்கைக் காட்சி மிகவும் அழகாக இருந்தது.", "source": "textbook", "sourcePage": 48},
            ],
            "tipTamil": "-던데요 என்பது நேரில் கண்ட அனுபவத்தைச் சொல்லி, மற்றவரின் கருத்தையோ எதிர்வினையையோ எதிர்பார்க்கும் மென்மையான வடிவம்.",
            "sourcePages": [48],
        },
        {
            "id": "reported-information-dago-hada",
            "koreanPattern": "-(ㄴ)다고/다고 하다",
            "tamilTitle": "மற்றொருவர் கூறிய தகவலைத் தெரிவிக்கும் -(ㄴ)다고/다고 하다",
            "beginnerSummaryTamil": "வேறொருவரிடமிருந்து கேட்ட தகவலை மற்றொருவரிடம் தெரிவிக்க இந்த மேற்கோள் வடிவம் பயன்படுகிறது.",
            "rules": [
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து உள்ள வினைச்சொற்கள்",
                    "formula": "동사 받침 ○ → -는다고 하다 · 먹다 → 먹는다고 하다",
                    "explanationTamil": "வினைச்சொல் வேரில் இறுதி மெய்யெழுத்து இருந்தால் -는다고 하다 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ முடியும் வினைச்சொற்கள்",
                    "formula": "동사 받침 X·ㄹ → -ㄴ다고 하다 · 오다 → 온다고 하다 · 만들다 → 만든다고 하다",
                    "explanationTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்களுடன் -ㄴ다고 하다 பயன்படுத்தப்படுகிறது.",
                },
                {
                    "titleTamil": "பெயரடைகள் மற்றும் பெயர்ச்சொற்கள்",
                    "formula": "형용사 → -다고 하다 · 맛있다 → 맛있다고 하다 · 바쁘다 → 바쁘다고 하다 · 명사 → (이)라고 하다",
                    "explanationTamil": "பெயரடைகளுடன் -다고 하다, பெயர்ச்சொற்களுடன் (이)라고 하다 பயன்படுத்தப்படுகிறது.",
                },
            ],
            "examples": [
                {"korean": "내일 모두 성희롱 예방 교육을 받아야 한다고 해요.", "romanization": "Naeil modu seonghuirong yebang gyoyugeul badaya handago haeyo.", "tamilMeaning": "நாளை அனைவரும் பாலியல் தொல்லைத் தடுப்புப் பயிற்சி பெற வேண்டும் என்று சொல்கிறார்கள்.", "source": "textbook", "sourcePage": 51},
                {"korean": "출퇴근 시간에는 대중교통을 이용하는 것이 편리하다고 해요.", "romanization": "Chultoegeun siganeneun daejunggyotongeul iyonghaneun geosi pyeonrihadago haeyo.", "tamilMeaning": "வேலைக்குச் செல்லும் மற்றும் திரும்பும் நேரங்களில் பொதுப் போக்குவரத்தைப் பயன்படுத்துவது வசதியானது என்று சொல்கிறார்கள்.", "source": "textbook", "sourcePage": 51},
                {"korean": "가: 표영 씨가 피곤해 보였어요. 나: 어제 잠을 못 잤다고 해요.", "romanization": "Ga: Pyoyeong ssiga pigonhae boyeosseoyo. Na: Eoje jameul mot jatdago haeyo.", "tamilMeaning": "அ: பியோயோங் சோர்வாகத் தெரிந்தார். ஆ: நேற்று தூங்க முடியவில்லை என்று சொல்கிறார்.", "source": "textbook", "sourcePage": 51},
            ],
            "tipTamil": "பெயர்ச்சொற்களுடன் பயன்படுத்தும்போது (이)라고 하다 என்ற வடிவம் வரும்.",
            "sourcePages": [51],
        },
    ],
    "source": {
        "file": "34.pdf (user-provided source)",
        "pages": "Printed pages 46–55",
        "notes": "All ten supplied PDF pages were rendered and visually checked. PDF pages 1–10 map in order to printed pages 46–55. The chapter opening, objectives, both vocabulary spreads and related-word strips, both grammar lessons and unanswered practices, the two conversations, pronunciation rule, useful expression, culture article, unmarked self-assessment, five reading questions, five listening questions, and the printed listening script are represented in the book sidecar. Printed Korean and English are transcribed from the source; Tamil, romanization, explanations, and vocabulary examples are supplementary learner support. No answer key or substitute recording has been added.",
        "verificationStatus": "verified",
        "reviewedAt": "2026-12-21",
        "reviewedPages": list(range(46, 56)),
        "limitations": [
            "Tracks 193, 194, 195, 196, and 197 are printed on the supplied pages, but no playable source recordings were supplied or found in repository media or the upload folder. They are marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. Grammar and vocabulary practice, all EPS-TOPIK choices, and the three self-assessment boxes remain unanswered or unmarked.",
            "Tamil translations, romanization, grammar explanations, and vocabulary example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": ["Sexual Harassment", "Prevention and Handling of Sexual Harassment"],
    "vocabulary": vocabulary,
}

unavailable_audio = (
    "The supplied page references track {track}, but no playable recording was supplied or found in the repository media or upload folder. "
    "The track is marked unavailable; no generated speech is presented as textbook audio."
)

pages = []
pages.append(page(1, 46,
    text("성희롱 및 성추행 예방", "Sexual Harassment and Assault Prevention", learnerTamil="பாலியல் தொல்லை மற்றும் தாக்குதலைத் தடுத்தல்"),
    [
        block("chapter-opening", "chapter-intro", text("성희롱 및 성추행 예방", "Sexual Harassment and Assault Prevention", learnerTamil="பாலியல் தொல்லை மற்றும் தாக்குதலைத் தடுத்தல்"), 1, 46,
            illustration=illustration("hero-sexual-harassment-prevention.webp", "Chapter 34 opening photo and the two printed Korean speech bubbles."),
            paragraphs=[
                text("문법: -던데요 · -(ㄴ)다고/다고 하다", "GRAMMAR", learnerEnglish="Grammar: -던데요 · -(ㄴ)다고/다고 하다", learnerTamil="இலக்கணம்: -던데요 · -(ㄴ)다고/다고 하다"),
                text("어휘: 성희롱 관련 어휘 · 성희롱 예방과 대처 방법 관련 어휘", "VOCABULARY · Vocabulary Related to Sexual Harassment · Vocabulary Related to the Prevention and Handling of Sexual Harassment", learnerEnglish="Vocabulary: sexual harassment; prevention and handling", learnerTamil="சொற்கள்: பாலியல் தொல்லை; தடுப்பு மற்றும் கையாளும் முறைகள்"),
                text("문화와 정보: 직장 내 성희롱", "CULTURE & INFORMATION · Workplace Sexual Harassment", learnerEnglish="Culture & Information: workplace sexual harassment", learnerTamil="கலாச்சாரத் தகவல்: பணியிடப் பாலியல் தொல்லை"),
            ],
            examples=[
                text("아까 유진 씨 표정이 안 좋아 보이던데요.", learnerEnglish="Yujin did not seem to be in a good mood earlier.", learnerTamil="சற்று முன்பு யூஜினின் முகபாவனை சரியாகத் தெரியவில்லை."),
                text("마두 씨의 성적 농담 때문에 불쾌했어요.", learnerEnglish="I felt uncomfortable because of Madu’s sexual joke.", learnerTamil="மாதுவின் பாலியல் நகைச்சுவையால் எனக்கு அசௌகரியமாக இருந்தது."),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 46,
            paragraphs=[
                text("성희롱 예방법에 대해 설명할 수 있다.", "Can explain how to prevent sexual harassment.", learnerTamil="பாலியல் தொல்லையைத் தடுக்கும் முறையை விளக்க முடியும்."),
                text("성희롱 대처 방법에 대해 묻고 대답할 수 있다.", "Can talk about how to handle sexual harassment.", learnerTamil="பாலியல் தொல்லையை எவ்வாறு கையாள்வது என்று கேட்டு பதிலளிக்க முடியும்."),
            ]),
    ]))
pages.append(page(2, 47,
    text("어휘 1 · 성희롱 관련 어휘", "Vocabulary 1 · Sexual Harassment", learnerTamil="சொற்கள் 1 · பாலியல் தொல்லை"),
    [
        block("sexual-harassment-vocabulary", "vocabulary", text("성희롱 관련 어휘", "Sexual Harassment", learnerTamil="பாலியல் தொல்லை தொடர்பான சொற்கள்"), 2, 47,
            illustration=illustration("vocabulary/sexual-harassment.webp", "Printed first vocabulary spread about sexual harassment, including all nine illustrated words."),
            vocabularyIds=[item["id"] for item in vocabulary[:9]]),
        block("sexual-harassment-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 47,
            source_note="The page prints these English-glossed related words in a blue strip below the illustrated vocabulary.",
            illustration=illustration("vocabulary/sexual-harassment-related-words.webp", "Printed related-word strip from page 47."),
            vocabularyIds=[item["id"] for item in vocabulary[9:20]]),
        block("sexual-harassment-vocabulary-exercise", "activity", text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 2, 47,
            activities=[activity("sexual-harassment-picture-sentences", "open-response",
                text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences.", learnerTamil="படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("vocabulary-exercise-1", text("1. 상사의 농담을 듣고 __________을/를 느꼈어요.", learnerEnglish="After hearing the boss’s joke, I felt __________.", learnerTamil="மேலதிகாரியின் நகைச்சுவையைக் கேட்டபின் __________ உணர்ந்தேன்.")),
                    question("vocabulary-exercise-2", text("2. 직장에서 __________을/를 보면 안 돼요.", learnerEnglish="You must not view __________ at work.", learnerTamil="வேலை இடத்தில் __________ பார்க்கக் கூடாது.")),
                    question("vocabulary-exercise-3", text("3. 상대방이 수치심을 느낄 수 있는 __________을/를 하면 안 돼요.", learnerEnglish="Do not engage in __________ that could make the other person feel shame.", learnerTamil="மற்ற நபர் அவமானம் உணரக்கூடிய __________ செய்யக் கூடாது.")),
                    question("vocabulary-exercise-4", text("4. __________을/를 자주 하는 동료 때문에 기분이 나빠요.", learnerEnglish="I feel bad because a coworker often makes __________.", learnerTamil="ஒரு சக ஊழியர் அடிக்கடி __________ பேசுவதால் எனக்கு வருத்தமாக உள்ளது.")),
                ],
                note="All four printed sentence blanks remain unanswered; no answer key was supplied.",
                illustration_obj=illustration("practice/sexual-harassment-vocabulary-exercise.webp", "Printed page 47 picture-completion exercise with all four unanswered sentences."))]),
    ]))
pages.append(page(3, 48,
    text("문법 1 · -던데요", "Grammar 1 · -던데요", learnerTamil="இலக்கணம் 1 · -던데요"),
    [
        block("firsthand-deondeyo-grammar", "grammar", text("-던데요", "Grammar 1 · -던데요", learnerTamil="நேரில் கண்ட அனுபவத்தைப் பகிரும் -던데요"), 3, 48,
            illustration=illustration("grammar/firsthand-deondeyo-pattern.webp", "Printed -던데요 grammar explanation and example sentences."),
            paragraphs=[text("‘-던데요’는 동사, 형용사에 붙어 말하는 사람이 직접 경험한 새로운 사실을 전달하면서 듣는 사람의 반응을 기대할 때 사용한다.", "‘-던데요’ is used with verbs and adjectives to convey a newly discovered fact that the speaker experienced firsthand, while expecting a reaction from the listener.", learnerTamil="பேசுபவர் நேரில் அனுபவித்த புதிய தகவலைக் கூறி, கேட்பவரின் எதிர்வினையை எதிர்பார்க்கும்போது வினைச்சொற்கள் அல்லது பெயரடைகளுடன் ‘-던데요’ பயன்படுகிறது.")],
            examples=[
                text("어제 본 영화가 재미있던데요.", learnerEnglish="The movie I saw yesterday was interesting.", learnerTamil="நேற்று பார்த்த திரைப்படம் சுவாரஸ்யமாக இருந்தது."),
                text("오전에 아궁 씨를 봤는데 정장을 입고 있던데요.", learnerEnglish="I saw Agung in the morning; he was wearing a suit.", learnerTamil="காலையில் அகுங்-ஐ பார்த்தேன்; அவர் சூட் அணிந்திருந்தார்."),
                text("가: 제주도는 어땠어요? 나: 경치가 정말 아름답던데요.", learnerEnglish="A: How was Jeju Island? B: The scenery was really beautiful.", learnerTamil="அ: ஜெஜு தீவு எப்படி இருந்தது? ஆ: அங்குள்ள இயற்கைக் காட்சி மிகவும் அழகாக இருந்தது."),
            ]),
        block("firsthand-deondeyo-dialogue-practice", "activity", text("대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."), 3, 48,
            examples=[text("가: 닛차난 씨의 표정이 어둡던데요. 나: 부장님이 성적 농담을 하셨거든요.", learnerEnglish="A: Nitsanan’s expression seemed gloomy. B: It was because the department head made a sexual joke.", learnerTamil="அ: நிட்சனனின் முகபாவனை சோகமாக இருந்ததே. ஆ: துறைத் தலைவர் பாலியல் நகைச்சுவை பேசியதால்." )],
            activities=[activity("deondeyo-dialogue-completion", "open-response",
                text("[보기]와 같이 대화를 완성하세요.", "Complete the conversations as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("deondeyo-dialogue-1", text("(1) 소리를 지르다", learnerEnglish="Cue: to yell", learnerTamil="குறிப்பு: சத்தமாகக் கத்துதல்"), stimulus=[text("가: 자야 씨가 ________________________________.", learnerEnglish="A: Jaya ________________________________."), text("나: 손님이 불쾌한 신체 접촉을 한 것 같아요.", learnerEnglish="B: It seems a customer made unwanted physical contact.")]),
                    question("deondeyo-dialogue-2", text("(2) 화를 내다", learnerEnglish="Cue: to get angry", learnerTamil="குறிப்பு: கோபப்படுதல்"), stimulus=[text("가: 아궁 씨가 ________________________________.", learnerEnglish="A: Agung ________________________________."), text("나: 어떤 직원이 회사에서 음란물을 보고 있었거든요.", learnerEnglish="B: It was because an employee was viewing pornography at work.")]),
                    question("deondeyo-dialogue-3", text("(3) 기분이 나빠 보이다", learnerEnglish="Cue: to look upset", learnerTamil="குறிப்பு: வருத்தமாகத் தோன்றுதல்"), stimulus=[text("가: 유수프 씨가 ________________________________.", learnerEnglish="A: Yusuf ________________________________."), text("나: 동료가 심한 음담패설을 했거든요.", learnerEnglish="B: It was because a coworker made severe lewd comments.")]),
                ],
                note="The printed example is retained; the three practice blanks remain unanswered.",
                illustration_obj=illustration("grammar/firsthand-deondeyo-practice-dialogues.webp", "Printed page 48 dialogue-completion exercise; only the source example is filled."))]),
        block("firsthand-deondeyo-sentence-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 48,
            examples=[text("지난 주말에 해수욕장에 갔어요. 사람이 많던데요.", "I went to the beach last weekend. There were a lot of people.", learnerTamil="கடந்த வார இறுதியில் கடற்கரைக்குச் சென்றேன். அங்கு நிறைய பேர் இருந்தார்கள்.")],
            activities=[activity("deondeyo-sentence-completion", "open-response",
                text("Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[text("노래를 잘하다"), text("시설이 좋다"), text("사람이 많다"), text("별로 맵지 않다")],
                questions=[
                    question("deondeyo-sentence-1", text("(1) 금요일에 칼로 씨하고 노래방에 갔어요. 칼로 씨가 ________________________________.", learnerEnglish="I went to karaoke with Carlo on Friday. Carlo ________________________________.", learnerTamil="வெள்ளிக்கிழமை கார்லோவுடன் கரோக்கே சென்றேன். கார்லோ ________________________________.")),
                    question("deondeyo-sentence-2", text("(2) 어제 김치찌개를 처음 먹어 봤어요. ________________________________.", learnerEnglish="I tried kimchi stew for the first time yesterday. ________________________________.", learnerTamil="நேற்று முதல் முறையாக கிம்ச்சி குழம்பைச் சாப்பிட்டேன். ________________________________.")),
                    question("deondeyo-sentence-3", text("(3) 아미나 씨가 살고 있는 기숙사에 가 봤어요. ________________________________.", learnerEnglish="I visited the dormitory where Amina lives. ________________________________.", learnerTamil="அமினா வசிக்கும் விடுதிக்குச் சென்றேன். ________________________________.")),
                ],
                note="The printed example and option bank are preserved; all three exercise blanks remain unanswered.",
                illustration_obj=illustration("grammar/firsthand-deondeyo-practice-sentences.webp", "Printed page 48 option-bank exercise with three unanswered sentences."))]),
    ]))
pages.append(page(4, 49,
    text("대화 1 · 성희롱 관련 농담", "Conversation 1 · Sexual Harassment", learnerTamil="உரையாடல் 1 · பாலியல் தொல்லை தொடர்பான நகைச்சுவை"),
    [
        block("sexual-harassment-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 49,
            illustration=illustration("conversation/sexual-harassment-dialogue.webp", "Printed dialogue between Jinsu and Madu about a sexual joke and the coworker’s reaction."),
            audio={"track": 193, "status": "unavailable", "note": unavailable_audio.format(track=193)},
            dialogue=[
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("마두 씨, 아까 유진 씨 표정이 많이 안 좋던데요.", "Madu, earlier Yujin didn’t look happy.", learnerTamil="மாது, சற்று முன்பு யூஜினின் முகபாவனை மிகவும் சரியாக இல்லை.")]},
                {"speaker": "마두", "speakerEnglish": "Madu", "lines": [text("네, 저는 친하게 생각해서 한 말인데 유진 씨가 화를 내서 깜짝 놀랐어요.", "Yes, I thought we were close so I said what I said, but then Yujin got angry and I was really surprised.", learnerTamil="ஆம், நாங்கள் நெருக்கமாக இருக்கிறோம் என்று நினைத்துப் பேசினேன்; ஆனால் யூஜின் கோபப்பட்டதால் நான் மிகவும் ஆச்சரியமடைந்தேன்.")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("농담이지만 상대방이 불쾌감이나 수치심을 느끼면 성희롱이 될 수 있어요.", "Even if it’s a joke, it can be sexual harassment if the other person feels discomfort or shame.", learnerTamil="அது நகைச்சுவையாக இருந்தாலும், மற்ற நபர் அசௌகரியம் அல்லது அவமானம் உணர்ந்தால் அது பாலியல் தொல்லையாக இருக்கலாம்.")]},
                {"speaker": "마두", "speakerEnglish": "Madu", "lines": [text("그래요? 그런 의도는 아니었는데…….", "Really? That wasn’t my intention…", learnerTamil="அப்படியா? எனக்கு அப்படி ஒரு நோக்கம் இல்லை…….")]},
                {"speaker": "진수", "speakerEnglish": "Jinsu", "lines": [text("다른 사람이 오해할 수 있는 농담은 안 하는 게 좋아요. 성적 농담은 아주 예민한 문제거든요.", "It’s best not to make jokes that others might misunderstand. Sexual jokes are a very sensitive issue.", learnerTamil="மற்றவர்கள் தவறாகப் புரிந்துகொள்ளக்கூடிய நகைச்சுவைகளைப் பேசாமல் இருப்பது நல்லது. பாலியல் நகைச்சுவை மிகவும் நுணுக்கமான பிரச்சினை.")]},
                {"speaker": "마두", "speakerEnglish": "Madu", "lines": [text("네, 앞으로는 조심할게요.", "Yes, I’ll be more careful in the future.", learnerTamil="ஆம், இனிமேல் கவனமாக இருப்பேன்.")]},
            ]),
        block("sexual-harassment-conversation-questions", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 49,
            activities=[activity("sexual-harassment-conversation-comprehension", "open-response",
                text("Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("conversation-question-1", text("1. 어떤 경우에 농담이 성희롱이 될 수 있어요?", "In what situation can a joke become sexual harassment?", learnerTamil="எந்தச் சூழலில் ஒரு நகைச்சுவை பாலியல் தொல்லையாக மாறலாம்?")),
                    question("conversation-question-2", text("2. 진수 씨는 마두 씨에게 어떤 조언을 해 줬어요?", "What advice did Jinsu give to Madu?", learnerTamil="மாது-வுக்கு ஜின்சு என்ன அறிவுரை கூறினார்?")),
                ],
                note="The two printed comprehension questions remain unanswered.",
                illustration_obj=illustration("practice/sexual-harassment-answer-me.webp", "Printed page 49 Answer Me box with two unanswered conversation questions."))]),
        block("sexual-harassment-speaking-practice", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 49,
            examples=[
                text("표정이 안 좋다 · 농담을 하다 · 짜증을 내다 · 불쾌감을 느낄 수 있는 농담", learnerTamil="முகபாவனை சரியில்லை · நகைச்சுவை பேசுதல் · எரிச்சலடையுதல் · அசௌகரியத்தை ஏற்படுத்தக்கூடிய நகைச்சுவை"),
                text("기분이 나빠 보이다 · 어깨를 만지다 · 화를 내다 · 수치심을 느낄 수 있는 신체 접촉", learnerTamil="வருத்தமாகத் தோன்றுதல் · தோளைத் தொடுதல் · கோபப்படுதல் · அவமானத்தை ஏற்படுத்தக்கூடிய உடல் தொடுதல்"),
                text("가: 아까 유진 씨 표정이 안 좋던데요. 나: 네, 친하게 생각해서 농담을 했는데 유진 씨가 짜증을 내서 깜짝 놀랐어요. 가: 상대방이 불쾌감을 느낄 수 있는 농담은 안 하는 게 좋아요.", learnerEnglish="A: Yujin didn’t seem happy earlier. B: Yes, I joked because I thought we were close, but Yujin got irritated and I was startled. A: It’s best not to make jokes that could make the other person uncomfortable.", learnerTamil="அ: சற்று முன்பு யூஜின் மகிழ்ச்சியாகத் தெரியவில்லை. ஆ: ஆம், நெருக்கமாக இருக்கிறோம் என்று நினைத்து நகைச்சுவை பேசினேன்; யூஜின் எரிச்சலடைந்ததால் திடுக்கிட்டேன். அ: மற்றவருக்கு அசௌகரியம் தரக்கூடிய நகைச்சுவைகளைப் பேசாமல் இருப்பது நல்லது."),
            ],
            activities=[activity("sexual-harassment-speaking-cues", "speaking",
                text("Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்திப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[text("표정이 안 좋다 · 농담을 하다 · 짜증을 내다 · 불쾌감을 느낄 수 있는 농담"), text("기분이 나빠 보이다 · 어깨를 만지다 · 화를 내다 · 수치심을 느낄 수 있는 신체 접촉")],
                note="The printed sample exchange is retained as an example; no additional responses are supplied.",
                illustration_obj=illustration("practice/sexual-harassment-speaking.webp", "Printed page 49 speaking practice with prompt expressions, source photo, and sample exchange."))]),
        block("consonant-tensing-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 49,
            illustration=illustration("pronunciation/tensing-after-k-pattern.webp", "Printed pronunciation rule and six examples from page 49."),
            audio={"track": 194, "status": "unavailable", "note": unavailable_audio.format(track=194)},
            paragraphs=[text("받침 ‘ㄱ, ㄲ, ㅋ’ 뒤에 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’가 연결되는 경우, 앞자음은 파열되지 않은 [ㄱ]으로 발음하고, 뒷자음은 된소리로 발음한다.", "When the consonants ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’ are preceded by ‘ㄱ, ㄲ, ㅋ’, the preceding consonant is pronounced as an unreleased [ㄱ] and the following consonant is pronounced as a tense sound.", learnerTamil="받침 ㄱ, ㄲ, ㅋ-க்கு பின் ㄱ, ㄷ, ㅂ, ㅅ, ㅈ வந்தால், முன் மெய் வெடிப்பில்லாத [ㄱ] போலவும் அடுத்த மெய் வலியொலியாகவும் உச்சரிக்கப்படுகிறது.")],
            examples=[text("(1) 국밥 [국빱] · 약국 [약꾹] · 국수 [국쑤]", learnerEnglish="(1) gukbap [gukppap] · yakguk [yakkuk] · guksu [gukssu]", learnerTamil="(1) எடுத்துக்காட்டுகள்: 국밥 [국빱] · 약국 [약꾹] · 국수 [국쑤]."), text("(2) 밖도 [박또] · 부엌도 [부억또] · 낚습니다 [낙씀니다]", learnerEnglish="(2) bakdo [bak tto] · bueokdo [bueok tto] · nakseumnida [nak sseumnida]", learnerTamil="(2) எடுத்துக்காட்டுகள்: 밖도 [박또] · 부엌도 [부억또] · 낚습니다 [낙씀니다].")]),
    ]))
pages.append(page(5, 50,
    text("어휘 2 · 성희롱 예방과 대처 방법 관련 어휘", "Vocabulary 2 · Prevention and Handling of Sexual Harassment", learnerTamil="சொற்கள் 2 · பாலியல் தொல்லைத் தடுப்பு மற்றும் கையாளுதல்"),
    [
        block("prevention-handling-vocabulary", "vocabulary", text("성희롱 예방과 대처 방법 관련 어휘", "Prevention and Handling of Sexual Harassment", learnerTamil="பாலியல் தொல்லைத் தடுப்பு மற்றும் கையாளுதல் தொடர்பான சொற்கள்"), 5, 50,
            illustration=illustration("vocabulary/prevention-handling.webp", "Printed second vocabulary spread about preventing and handling sexual harassment, with ten illustrated terms."),
            vocabularyIds=[item["id"] for item in vocabulary[20:30]]),
        block("prevention-handling-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 50,
            source_note="The page prints these English-glossed related words in a blue strip below the illustrated vocabulary.",
            illustration=illustration("vocabulary/prevention-handling-related-words.webp", "Printed related-word strip from page 50."),
            vocabularyIds=[item["id"] for item in vocabulary[30:40]]),
        block("prevention-handling-vocabulary-exercise", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 5, 50,
            examples=[text("성범죄가 발생하면 신고하세요.", learnerEnglish="If a sex crime occurs, report it.", learnerTamil="பாலியல் குற்றம் நிகழ்ந்தால் புகார் அளியுங்கள்.")],
            activities=[activity("prevention-handling-picture-sentences", "open-response",
                text("그림을 보고 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("prevention-exercise-1", text("(1) 상대방의 말이나 행동 때문에 불쾌감을 느끼면 __________________ (으)세요.", learnerEnglish="If another person’s words or actions make you uncomfortable, __________________.", learnerTamil="மற்ற நபரின் பேச்சு அல்லது நடத்தையால் அசௌகரியமாக உணர்ந்தால் __________________.")),
                    question("prevention-exercise-2", text("(2) __________________ 이/가 있어야 직장 내 성희롱을 예방할 수 있어요.", learnerEnglish="__________________ is needed to prevent sexual harassment in the workplace.", learnerTamil="பணியிடப் பாலியல் தொல்லையைத் தடுக்க __________________ தேவை.")),
                    question("prevention-exercise-3", text("(3) 남자와 여자 사이에는 __________________ 이/가 있어요.", learnerEnglish="There is __________________ between men and women.", learnerTamil="ஆணுக்கும் பெண்ணுக்கும் இடையில் __________________ உள்ளது.")),
                ],
                note="The source example is preserved; the three printed exercise blanks remain unanswered.",
                illustration_obj=illustration("practice/prevention-handling-vocabulary-exercise.webp", "Printed page 50 picture-completion exercise with one example and three unanswered sentences."))]),
    ]))
pages.append(page(6, 51,
    text("문법 2 · -(ㄴ)다고/다고 하다", "Grammar 2 · -(ㄴ)다고/다고 하다", learnerTamil="இலக்கணம் 2 · -(ㄴ)다고/다고 하다"),
    [
        block("reported-speech-grammar", "grammar", text("-(ㄴ)다고/다고 하다", "Grammar 2 · -(ㄴ)다고/다고 하다", learnerTamil="மற்றொருவர் கூறிய தகவலைத் தெரிவிக்கும் வடிவம்"), 6, 51,
            illustration=illustration("grammar/reported-speech-pattern.webp", "Printed reported-speech explanation, conjugation table, and examples from page 51."),
            paragraphs=[
                text("‘-(ㄴ)다고/다고 하다’는 동사, 형용사에 붙여 다른 사람에게서 들은 어떤 사실을 전달할 때 사용한다.", "‘-(ㄴ)다고/다고 하다’ is used with verbs and adjectives to convey a fact heard from someone else.", learnerTamil="மற்றொருவரிடமிருந்து கேட்ட தகவலைப் பிறரிடம் தெரிவிக்க வினைச்சொற்கள் மற்றும் பெயரடைகளுடன் ‘-(ㄴ)다고/다고 하다’ பயன்படுத்தப்படுகிறது."),
                text("명사와 함께 사용할 때는 ‘(이)라고 하다’로 형태가 바뀐다.", "When used with nouns, it takes the form ‘(이)라고 하다’.", learnerTamil="பெயர்ச்சொற்களுடன் பயன்படுத்தும்போது ‘(이)라고 하다’ என்ற வடிவம் வருகிறது."),
                text("동사 받침 ○: -는다고 하다 · 먹다 → 먹는다고 하다 · 동사 받침 X, 받침 ㄹ: -ㄴ다고 하다 · 오다 → 온다고 하다 · 만들다 → 만든다고 하다", learnerEnglish="Verbs with a final consonant use -는다고 하다; verbs without one or ending in ㄹ use -ㄴ다고 하다.", learnerTamil="இறுதி மெய்யெழுத்து உள்ள வினைச்சொற்களுடன் -는다고 하다; இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்களுடன் -ㄴ다고 하다 சேர்க்கப்படுகிறது."),
                text("형용사: -다고 하다 · 맛있다 → 맛있다고 하다 · 바쁘다 → 바쁘다고 하다 · 명사: (이)라고 하다", learnerEnglish="Adjectives use -다고 하다; nouns use (이)라고 하다.", learnerTamil="பெயரடைகளுடன் -다고 하다, பெயர்ச்சொற்களுடன் (이)라고 하다 பயன்படுத்தப்படுகிறது."),
            ],
            examples=[
                text("내일 모두 성희롱 예방 교육을 받아야 한다고 해요.", learnerEnglish="They say everyone has to attend sexual harassment prevention training tomorrow.", learnerTamil="நாளை அனைவரும் பாலியல் தொல்லைத் தடுப்புப் பயிற்சி பெற வேண்டும் என்று சொல்கிறார்கள்."),
                text("출퇴근 시간에는 대중교통을 이용하는 것이 편리하다고 해요.", learnerEnglish="They say it is convenient to use public transportation during commute times.", learnerTamil="வேலைக்குச் செல்லும் மற்றும் திரும்பும் நேரங்களில் பொதுப் போக்குவரத்தைப் பயன்படுத்துவது வசதியானது என்று சொல்கிறார்கள்."),
                text("가: 표영 씨가 피곤해 보였어요. 나: 어제 잠을 못 잤다고 해요.", learnerEnglish="A: Pyo-yeong looked tired. B: They say Pyo-yeong could not sleep yesterday.", learnerTamil="அ: பியோயோங் சோர்வாகத் தெரிந்தார். ஆ: நேற்று தூங்க முடியவில்லை என்று சொல்கிறார்கள்."),
            ]),
        block("reported-speech-sentence-practice", "activity", text("[보기]와 같이 문장을 바꾸세요.", "Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."), 6, 51,
            examples=[text("칼로: ‘다음 달에 이사해요.’ → 칼로 씨가 다음 달에 이사한다고 해요.", learnerEnglish="Carlo: ‘I’m moving next month.’ → Carlo says that he is moving next month.", learnerTamil="கார்லோ: ‘அடுத்த மாதம் வீடு மாறுகிறேன்.’ → கார்லோ அடுத்த மாதம் வீடு மாறுவதாகச் சொல்கிறார்.")],
            activities=[activity("reported-speech-sentence-transformation", "open-response",
                text("Change the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல வாக்கியங்களை மாற்றுங்கள்."),
                questions=[
                    question("reported-speech-1", text("(1) 아미나: ‘내일 성희롱 예방 교육을 들어요.’ → ________________________________________________.", learnerEnglish="Amina: ‘I’m attending sexual harassment prevention training tomorrow.’ → ________________________________________________.", learnerTamil="அமினா: ‘நாளை பாலியல் தொல்லைத் தடுப்புப் பயிற்சியில் பங்கேற்கிறேன்.’ → ________________________________________________.")),
                    question("reported-speech-2", text("(2) 프엉: ‘심한 농담은 안 하는 게 좋아요.’ → ________________________________________________.", learnerEnglish="Phuong: ‘It is better not to make offensive jokes.’ → ________________________________________________.", learnerTamil="புவோங்: ‘புண்படுத்தும் நகைச்சுவைகளைப் பேசாமல் இருப்பது நல்லது.’ → ________________________________________________.")),
                    question("reported-speech-3", text("(3) 진수: ‘내일이 마두 씨 생일이에요.’ → ________________________________________________.", learnerEnglish="Jinsu: ‘Tomorrow is Madu’s birthday.’ → ________________________________________________.", learnerTamil="ஜின்சு: ‘நாளை மாதுவின் பிறந்தநாள்.’ → ________________________________________________.")),
                    question("reported-speech-4", text("(4) 마두: ‘요즘 공장에 일이 많아요.’ → ________________________________________________.", learnerEnglish="Madu: ‘There is a lot of work at the factory these days.’ → ________________________________________________.", learnerTamil="மாது: ‘இந்த நாட்களில் தொழிற்சாலையில் நிறைய வேலை இருக்கிறது.’ → ________________________________________________.")),
                ],
                note="The printed example is retained; all four sentence-transformation responses remain unanswered.",
                illustration_obj=illustration("grammar/reported-speech-practice-sentences.webp", "Printed page 51 reported-speech sentence transformation with one example and four unanswered prompts."))]),
        block("reported-speech-lecture-practice", "activity", text("아궁 씨가 강연을 들었어요. [보기]와 같이 들은 내용을 말해 보세요.", "Agung took a lecture. Say what he heard as shown in the example.", learnerTamil="அகுங் ஒரு சொற்பொழிவைக் கேட்டார். எடுத்துக்காட்டைப் போல அவர் கேட்டதைச் சொல்லுங்கள்."), 6, 51,
            examples=[text("강연자: 직장 내 성희롱, 성추행 발생을 조심해야 합니다. → 아궁: 직장 내 성희롱, 성추행 발생을 조심해야 한다고 해요.", learnerEnglish="Lecturer: Be careful about the occurrence of workplace sexual harassment and sexual assault. → Agung: They say we should be careful about workplace sexual harassment and sexual assault.", learnerTamil="விரிவுரையாளர்: பணியிடப் பாலியல் தொல்லை மற்றும் தாக்குதல் நிகழ்வதைத் தவிர்க்க கவனமாக இருக்க வேண்டும். → அகுங்: பணியிடப் பாலியல் தொல்லை மற்றும் தாக்குதல் குறித்து கவனமாக இருக்க வேண்டும் என்று சொல்கிறார்கள்.")],
            activities=[activity("reported-speech-lecture-recall", "open-response",
                text("Say what Agung heard using the reported-speech pattern.", learnerTamil="மற்றொருவர் கூறிய தகவலைத் தெரிவிக்கும் இலக்கண வடிவத்தைப் பயன்படுத்தி அகுங் கேட்டதைச் சொல்லுங்கள்."),
                questions=[
                    question("lecture-recall-1", text("(1) 우리 모두가 피해자도, 가해자도 될 수 있습니다. 우리는 양성평등과 성별 차이를 이해해야 합니다.", learnerEnglish="We can all be victims or perpetrators. We should understand gender equality and gender differences.", learnerTamil="நாம் அனைவரும் பாதிக்கப்பட்டவராகவோ தீங்கு செய்தவராகவோ இருக்கலாம். பாலின சமத்துவத்தையும் பாலின வேறுபாடுகளையும் நாம் புரிந்துகொள்ள வேண்டும்.")),
                    question("lecture-recall-2", text("(2) 나는 농담으로 말했는데 상대방은 불쾌감, 수치심을 느낄 수 있습니다.", learnerEnglish="I meant it as a joke, but the other person may feel discomfort or shame.", learnerTamil="நான் நகைச்சுவையாகச் சொன்னாலும், மற்றவர் அசௌகரியம் அல்லது அவமானம் உணரலாம்.")),
                    question("lecture-recall-3", text("(3) 성적 농담은 아주 예민한 문제입니다.", learnerEnglish="Sexual jokes are a very sensitive issue.", learnerTamil="பாலியல் நகைச்சுவை மிகவும் நுணுக்கமான பிரச்சினை.")),
                ],
                note="The printed example and lecture statements are preserved; the three reported-speech responses remain unanswered.",
                illustration_obj=illustration("grammar/reported-speech-lecture-practice.webp", "Printed page 51 lecture-recall exercise with an example and three source statements."))]),
    ]))
pages.append(page(7, 52,
    text("대화 2 · 성희롱 예방과 대처 방법", "Conversation 2 · Prevention and Handling", learnerTamil="உரையாடல் 2 · பாலியல் தொல்லையைத் தடுக்கும் மற்றும் கையாளும் முறைகள்"),
    [
        block("gender-sensitivity-lecture", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 52,
            illustration=illustration("conversation/prevention-lecture.webp", "Printed lecture text and speaker photo about workplace gender sensitivity, prevention, and response."),
            audio={"track": 195, "status": "unavailable", "note": unavailable_audio.format(track=195)},
            dialogue=[
                {"speaker": "강연자", "speakerEnglish": "Lecturer", "lines": [text("우리는 직장에서 성 인지 감수성을 가지고 행동해야 됩니다.", "In the workplace we must act with gender sensitivity.", learnerTamil="பணியிடத்தில் நாம் பாலின உணர்திறனுடன் நடந்து கொள்ள வேண்டும்.")]},
                {"speaker": "강연자", "speakerEnglish": "Lecturer", "lines": [text("성 인지 감수성이란 양성평등과 성별 차이를 이해하고, 일상생활에서 성차별적 언어나 행동을 알아차리는 것을 말합니다. 성 인지 감수성은 직장 내 성희롱을 예방할 수 있습니다.", "Gender sensitivity means understanding gender equality and gender differences, and noticing discriminatory language or behavior in daily life. Gender sensitivity can prevent sexual harassment in the workplace.", learnerTamil="பாலின உணர்திறன் என்பது பாலின சமத்துவத்தையும் பாலின வேறுபாடுகளையும் புரிந்துகொண்டு, அன்றாட வாழ்வில் பாகுபாடான மொழி அல்லது நடத்தையைக் கவனிப்பதாகும். இது பணியிடப் பாலியல் தொல்லையைத் தடுக்க உதவும்.")]},
                {"speaker": "강연자", "speakerEnglish": "Lecturer", "lines": [text("상대방의 말이나 행동에 불쾌감을 느끼면 불쾌한 감정을 분명하게 표현하는 것이 중요합니다. 또한 성희롱이나 성추행을 당했을 때는 증거를 확보하고 신고해야 됩니다.", "It is important to clearly express discomfort when another person’s words or actions are unpleasant. Also, when subjected to sexual harassment or a sexual assault, evidence should be secured and reported.", learnerTamil="மற்ற நபரின் பேச்சு அல்லது நடத்தையால் அசௌகரியமாக இருந்தால், அந்த உணர்வைத் தெளிவாக வெளிப்படுத்துவது முக்கியம். பாலியல் தொல்லை அல்லது தாக்குதலுக்கு ஆளானால் சான்றுகளைப் பாதுகாத்து புகார் அளிக்க வேண்டும்.")]},
            ]),
        block("gender-sensitivity-lecture-questions", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 52,
            activities=[activity("gender-sensitivity-comprehension", "open-response",
                text("Answer the questions using the lecture.", learnerTamil="விரிவுரையை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("lecture-question-1", text("1. 성 인지 감수성이 뭐예요?", "What is gender sensitivity?", learnerTamil="பாலின உணர்திறன் என்றால் என்ன?")),
                    question("lecture-question-2", text("2. 성희롱이나 성추행을 당했을 때는 어떻게 해야 돼요?", "What should someone do if they experience sexual harassment or sexual assault?", learnerTamil="பாலியல் தொல்லை அல்லது தாக்குதலுக்கு ஆளானால் என்ன செய்ய வேண்டும்?")),
                ],
                note="The two printed comprehension questions remain unanswered.",
                illustration_obj=illustration("practice/prevention-lecture-answer-me.webp", "Printed page 52 Answer Me box with two unanswered lecture questions."))]),
        block("gender-sensitivity-speaking-practice", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 52,
            examples=[
                text("직장에서 성 인지 감수성을 가지고 행동해야 되다 · 성 인지 감수성이 아주 중요하다", learnerTamil="பணியிடத்தில் பாலின உணர்திறனுடன் நடந்து கொள்ள வேண்டும் · பாலின உணர்திறன் மிகவும் முக்கியம்"),
                text("성희롱을 당했을 때는 불쾌감을 표현해야 되다 · 사과도 요구하는 것이 좋다", learnerTamil="பாலியல் தொல்லைக்கு ஆளானால் அசௌகரியத்தை வெளிப்படுத்த வேண்டும் · மன்னிப்பும் கோருவது நல்லது"),
                text("가: 어제 직장 내 ‘성범죄 예방과 대처 방법’ 강연을 들었어요. 나: 그래요? 무슨 내용이었어요? 가: 직장에서 성 인지 감수성을 가지고 행동해야 된다고 해요. 성 인지 감수성이 아주 중요하다고 해요.", learnerEnglish="A: I attended a lecture yesterday on ‘Preventing and Handling Sex Crimes in the Workplace.’ B: Really? What was it about? A: They said we should act with gender sensitivity at work. They said gender sensitivity is very important.", learnerTamil="அ: நேற்று ‘பணியிடப் பாலியல் குற்றங்களைத் தடுக்கும் மற்றும் கையாளும் முறைகள்’ என்ற சொற்பொழிவைக் கேட்டேன். ஆ: அப்படியா? என்ன சொல்லப்பட்டது? அ: பணியிடத்தில் பாலின உணர்திறனுடன் நடந்து கொள்ள வேண்டும் என்றும் அது மிகவும் முக்கியம் என்றும் சொன்னார்கள்."),
            ],
            activities=[activity("gender-sensitivity-speaking-cues", "speaking",
                text("Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்திப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[text("직장에서 성 인지 감수성을 가지고 행동해야 되다 · 성 인지 감수성이 아주 중요하다"), text("성희롱을 당했을 때는 불쾌감을 표현해야 되다 · 사과도 요구하는 것이 좋다")],
                note="The printed sample exchange is retained as an example; no additional responses are supplied.",
                illustration_obj=illustration("practice/prevention-lecture-speaking.webp", "Printed page 52 speaking practice with lecture photo, phrase prompts, and sample dialogue."))]),
        block("useful-expression-attention", "useful-expression", text("유용한 표현", "USEFUL EXPRESSION", learnerTamil="பயனுள்ள சொற்றொடர்"), 7, 52,
            illustration=illustration("useful-expression/attention.webp", "Printed useful expression ‘신경 좀 써 주세요’ and its packaging example."),
            audio={"track": 196, "status": "unavailable", "note": unavailable_audio.format(track=196)},
            examples=[
                text("신경 좀 써 주세요.", "Please pay attention.", learnerTamil="தயவுசெய்து கவனமாகப் பாருங்கள்."),
                text("가: 포장 박스가 비 안 맞게 신경 좀 써 주세요. 나: 네, 알겠습니다.", "A: Please pay attention so that the packaging box doesn’t get wet in the rain. B: Yes, I understand.", learnerTamil="அ: பொதியிடும் பெட்டி மழையில் நனையாமல் கவனித்துக் கொள்ளுங்கள். ஆ: சரி, புரிந்தது."),
            ]),
    ]))
pages.append(page(8, 53,
    text("직장 내 성희롱", "Workplace Sexual Harassment", learnerTamil="பணியிடப் பாலியல் தொல்லை"),
    [
        block("workplace-sexual-harassment-culture", "culture", text("직장 내 성희롱", "Workplace Sexual Harassment", learnerTamil="பணியிடப் பாலியல் தொல்லை"), 8, 53,
            illustration=illustration("culture/workplace-sexual-harassment.webp", "Printed page 53 workplace sexual harassment article and illustrations."),
            paragraphs=[
                text("직장 내 성희롱은 성에 관련된 말과 행동으로 상대방에게 불쾌감이나 굴욕감 등을 주거나 고용상 불이익을 주는 등의 피해를 입히는 행위를 말합니다. 성희롱에는 음란한 농담, 외모에 대한 비유나 평가 등의 언어적 행위뿐만 아니라 음란한 사진이나 그림, 낙서 등을 게시하거나 보여 주는 등의 시각적 행위, 회식이나 야유회 자리에서 술을 따르도록 강요하는 행위 등이 모두 포함됩니다.", "Sexual harassment in the workplace refers to acts that cause discomfort or humiliation to another person or cause employment disadvantage through words or actions of a sexual nature. Sexual harassment includes not only verbal acts such as making obscene jokes or comparing or commenting about someone’s appearance, but also visual acts such as displaying or showing obscene photos, drawings, or graffiti, or forcing someone to pour alcohol at a company dinner (hoesik) or outing.", learnerTamil="பணியிடப் பாலியல் தொல்லை என்பது பாலியல் சார்ந்த பேச்சு அல்லது செயலால் மற்றவருக்கு அசௌகரியம் அல்லது அவமானம் ஏற்படுத்துவது, அல்லது வேலைவாய்ப்பில் பாதிப்பை உண்டாக்குவது போன்ற செயல்களைக் குறிக்கிறது. ஆபாச நகைச்சுவை, ஒருவரின் தோற்றத்தைப் பற்றி ஒப்பிடுதல் அல்லது மதிப்பிடுதல் போன்ற பேச்சு; ஆபாசப் படங்கள், ஓவியங்கள் அல்லது சுவரெழுத்துகளைக் காட்டுதல்; நிறுவன விருந்து அல்லது சுற்றுலாவில் மது ஊற்றுமாறு கட்டாயப்படுத்துதல் ஆகியவையும் இதில் அடங்கும்."),
                text("직장 내 성희롱을 예방하기 위해서는 서로 존중하고 예의를 지키며, 성적인 언어나 행동을 삼가야 합니다. 상대방의 동의 없이 성적인 언어나 행동으로 상대방을 모욕하거나 불편하게 만드는 행위를 해서는 안 됩니다. 성희롱은 상대방의 인격과 존엄성을 침해하는 행위로 이를 예방하는 것은 안전한 근무 환경을 조성하는 데 도움이 됩니다.", "To prevent workplace sexual harassment, mutual respect and courtesy must be maintained, and sexual language or behavior should be avoided. Sexual language or behavior without the consent of others can be insulting or make them uncomfortable, and therefore must not be done. Sexual harassment infringes on the dignity and humanity of others, and preventing it helps create a safe working environment.", learnerTamil="பணியிடப் பாலியல் தொல்லையைத் தடுக்க ஒருவரையொருவர் மதித்து மரியாதையுடன் நடந்து கொள்ளவும், பாலியல் சார்ந்த பேச்சு அல்லது நடத்தையைத் தவிர்க்கவும் வேண்டும். மற்றவரின் சம்மதமின்றி அவரை அவமதிக்கும் அல்லது அசௌகரியப்படுத்தும் பாலியல் பேச்சும் நடத்தையும் கூடாது. இது பிறரின் கண்ணியத்தைப் பாதிப்பதால், தடுப்பு பாதுகாப்பான பணிச்சூழலை உருவாக்க உதவுகிறது."),
                text("직장 내 성희롱이 발생하면, 절차에 따라 신고한 후 피해자는 보호하고 가해자는 적절히 조치해야 합니다. 가해자는 형사 처벌이나 손해배상과 같은 법적 처벌을 받게 될 뿐만 아니라 도덕적 비난이나 명예 손상과 같은 사회적 처벌을 받을 수 있습니다. 또한 직장에서는 경고나 감봉, 직위 해제, 해고 등과 같은 처벌을 받게 됩니다.", "When workplace sexual harassment occurs, the victim should report it according to the relative procedures, and the perpetrator should be appropriately dealt with. The perpetrator may face criminal penalties or may pay compensation for damages, as well as face social punishment such as moral criticism or damage to their reputation. In addition, the workplace may impose punishments such as warnings, pay cuts, demotion, or dismissal.", learnerTamil="பணியிடப் பாலியல் தொல்லை நிகழ்ந்தால், நடைமுறைக்கேற்ப புகார் அளித்து, பாதிக்கப்பட்டவரைப் பாதுகாத்து, குற்றம் செய்தவருக்கு உரிய நடவடிக்கை எடுக்க வேண்டும். குற்றம் செய்தவர் சட்டரீதியான தண்டனை அல்லது இழப்பீடு மட்டுமல்லாமல், சமூக விமர்சனம் அல்லது நற்பெயர் பாதிப்பு போன்ற விளைவுகளையும் எதிர்கொள்ளலாம். பணியிடத்தில் எச்சரிக்கை, ஊதியக் குறைப்பு, பதவி நீக்கம் அல்லது பணிநீக்கம் போன்ற நடவடிக்கைகளும் இருக்கலாம்."),
            ]),
        block("workplace-sexual-harassment-self-assessment", "self-assessment", text("확인해요", "self assessment", learnerTamil="சுய மதிப்பீடு"), 8, 53,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 53 self-assessment statements with all three boxes unmarked."),
            selfAssessmentIds=["explain-prevention", "describe-response", "convey-heard-facts"],
            paragraphs=[
                text("성희롱 예방법에 대해 설명할 수 있다.", "I can explain how to prevent sexual harassment.", learnerTamil="பாலியல் தொல்லையைத் தடுக்கும் முறையை விளக்க முடியும்."),
                text("성희롱 대처 방법에 대해 말할 수 있다.", "I can talk about how to handle sexual harassment.", learnerTamil="பாலியல் தொல்லையை எவ்வாறு கையாள்வது என்று கூற முடியும்."),
                text("직접 들은 사실을 사람들에게 전달할 수 있다.", "I can convey facts I have heard firsthand to others.", learnerTamil="நேரடியாகக் கேட்ட தகவலை மற்றவர்களிடம் தெரிவிக்க முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1", text("1. 다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence with the correctly underlined part.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."), options=[
        option("reading-question-1-option-1", "① 오늘 성희롱 예방 교육이 있다고 합니다.", "① இன்று பாலியல் தொல்லைத் தடுப்புப் பயிற்சி இருப்பதாகச் சொல்கிறார்கள்."),
        option("reading-question-1-option-2", "② 불필요한 신체 접촉을 하면 안 된다고 합니다.", "② தேவையற்ற உடல் தொடுதல் செய்யக்கூடாது என்கிறார்கள்."),
        option("reading-question-1-option-3", "③ 나의 농담에 상대방은 불쾌감을 느낄 수 있다고 합니다.", "③ என் நகைச்சுவையால் மற்றவர் அசௌகரியம் உணரலாம் என்கிறார்கள்."),
        option("reading-question-1-option-4", "④ 직장 내 성희롱 예방을 위해 성 인지 감수성이 필요하다고 합니다.", "④ பணியிடப் பாலியல் தொல்லையைத் தடுக்க பாலின உணர்திறன் தேவை என்கிறார்கள்."),
    ], note="Printed underlining is visible in the source-page illustration and is preserved there; no option is marked as the answer."),
    question("reading-question-2", text("2. 빈칸에 들어갈 알맞은 단어를 고르십시오.", learnerEnglish="Choose the appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."), stimulus=[text("상대방이 불쾌감을 느낄 수 있는 __________을/를 하면 안 됩니다.", learnerEnglish="You must not make __________ that could make the other person uncomfortable.", learnerTamil="மற்ற நபருக்கு அசௌகரியம் தரக்கூடிய __________ செய்யக்கூடாது.")], options=[
        option("reading-question-2-option-1", "① 규칙", "① விதி"), option("reading-question-2-option-2", "② 농담", "② நகைச்சுவை"), option("reading-question-2-option-3", "③ 초대", "③ அழைப்பு"), option("reading-question-2-option-4", "④ 이사", "④ வீடு மாறுதல்"),
    ]),
    question("reading-question-3", text("3. 빈칸에 들어갈 알맞은 단어를 고르십시오.", learnerEnglish="Choose the appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."), stimulus=[text("성희롱을 당했을 때는 __________을/를 확보하고 신고해야 합니다.", learnerEnglish="If you experience sexual harassment, you should secure __________ and report it.", learnerTamil="பாலியல் தொல்லைக்கு ஆளானால் __________ பாதுகாத்து புகார் அளிக்க வேண்டும்.")], options=[
        option("reading-question-3-option-1", "① 장비", "① உபகரணம்"), option("reading-question-3-option-2", "② 시간", "② நேரம்"), option("reading-question-3-option-3", "③ 증거", "③ சான்று"), option("reading-question-3-option-4", "④ 재료", "④ பொருள்"),
    ]),
    question("reading-question-4", text("4. 빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate expression for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுக்கவும்."), stimulus=[text("직장 동료에게 농담을 했습니다. 그런데 내 농담을 듣고 직장 동료의 표정이 안 좋았습니다. 내 농담이 불쾌하다고 해서 __________.", learnerEnglish="I made a joke to a coworker at work. The coworker’s expression looked unhappy after hearing it. Since they said my joke was uncomfortable, __________.", learnerTamil="பணியிடச் சக ஊழியரிடம் நகைச்சுவை பேசினேன். அதைக் கேட்ட பிறகு அவரது முகபாவனை சரியாக இல்லை. என் நகைச்சுவை அசௌகரியமாக இருந்ததாகச் சொன்னதால் __________.")], options=[
        option("reading-question-4-option-1", "① 빨리 사과했습니다.", "① விரைவாக மன்னிப்பு கேட்டேன்."),
        option("reading-question-4-option-2", "② 먼저 준비했습니다.", "② முதலில் தயார் செய்தேன்."),
        option("reading-question-4-option-3", "③ 미리 예방했습니다.", "③ முன்கூட்டியே தடுத்தேன்."),
        option("reading-question-4-option-4", "④ 자주 화를 냈습니다.", "④ அடிக்கடி கோபப்பட்டேன்."),
    ]),
    question("reading-question-5", text("5. 다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."), stimulus=[text("직장 내 성희롱은 직장에서 발생하는 성적인 괴롭힘이나 성적인 강요를 말합니다. 이는 성적인 언어나 행동, 원치 않는 신체 접촉 등을 포함합니다. 성희롱은 피해자에게 심각한 정신적 고통을 줄 수 있으며, 직장 분위기를 나쁘게 만듭니다. 이를 예방하기 위해 회사는 성희롱 예방 교육을 실시하고 있습니다.", learnerEnglish="Workplace sexual harassment means sexual bullying or coercion that occurs at work. It includes sexual language or behavior and unwanted physical contact. Sexual harassment can cause serious psychological distress to victims and worsen the workplace atmosphere. To prevent it, companies conduct sexual harassment prevention training.", learnerTamil="பணியிடப் பாலியல் தொல்லை என்பது வேலை இடத்தில் நிகழும் பாலியல் துன்புறுத்தல் அல்லது கட்டாயப்படுத்துதலைக் குறிக்கிறது. பாலியல் பேச்சு அல்லது நடத்தை, விரும்பாத உடல் தொடுதல் ஆகியவை இதில் அடங்கும். இது பாதிக்கப்பட்டவர்களுக்கு கடுமையான மனவேதனையை ஏற்படுத்தி, பணியிடச் சூழலை மோசமாக்கலாம். இதைத் தடுக்க நிறுவனங்கள் பாலியல் தொல்லைத் தடுப்புப் பயிற்சி நடத்துகின்றன.")], options=[
        option("reading-question-5-option-1", "① 성희롱은 신체 접촉만 포함합니다.", "① பாலியல் தொல்லையில் உடல் தொடுதல் மட்டுமே அடங்கும்."),
        option("reading-question-5-option-2", "② 성희롱은 피해자에게 정신적 고통을 줄 수 있습니다.", "② பாலியல் தொல்லை பாதிக்கப்பட்டவருக்கு மனவேதனை அளிக்கலாம்."),
        option("reading-question-5-option-3", "③ 성희롱 문제가 발생하면 성희롱 예방 교육을 합니다.", "③ பாலியல் தொல்லை பிரச்சினை ஏற்பட்டால் தடுப்புப் பயிற்சி நடத்துகிறார்கள்."),
        option("reading-question-5-option-4", "④ 직장 분위기가 나쁘면 성희롱이 발생할 수 있습니다.", "④ பணியிடச் சூழல் மோசமாக இருந்தால் பாலியல் தொல்லை ஏற்படலாம்."),
    ]),
]
pages.append(page(9, 54,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 54,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed EPS-TOPIK reading page with all five questions and choices; no answer is marked."),
            paragraphs=[
                text("다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.", learnerEnglish="Choose the sentence with the correctly underlined part.", learnerTamil="அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 빈칸에 들어갈 알맞은 단어를 고르십시오.", learnerEnglish="[Questions 2–3] Choose the appropriate word for each blank.", learnerTamil="[வினாக்கள் 2–3] ஒவ்வொரு காலியிடத்திற்கும் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
                text("빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate expression for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுக்கவும்."),
                text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions and choices remain unanswered. The p.54 printed underlines are preserved in the source image; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1", text("1.", learnerEnglish="Question 1", learnerTamil="வினா 1"), options=[
        option("listening-question-1-option-1", "① 농담이 심했어요.", "① நகைச்சுவை மிகையாக இருந்தது."),
        option("listening-question-1-option-2", "② 성적인 농담을 했어요.", "② பாலியல் சார்ந்த நகைச்சுவை பேசினார்."),
        option("listening-question-1-option-3", "③ 마두 씨가 농담을 했어요.", "③ மாது நகைச்சுவை பேசினார்."),
        option("listening-question-1-option-4", "④ 푸깜 씨도 같이 들었어요.", "④ பூகாமும் சேர்ந்து கேட்டார்."),
    ]),
    question("listening-question-2", text("2.", learnerEnglish="Question 2", learnerTamil="வினா 2"), options=[
        option("listening-question-2-option-1", "① 서로 이해해야 돼요.", "① ஒருவரையொருவர் புரிந்துகொள்ள வேண்டும்."),
        option("listening-question-2-option-2", "② 피해자를 찾아보세요.", "② பாதிக்கப்பட்டவரைத் தேடிப் பாருங்கள்."),
        option("listening-question-2-option-3", "③ 저는 잘 모르는 일이에요.", "③ எனக்கு இது பற்றி நன்றாகத் தெரியாது."),
        option("listening-question-2-option-4", "④ 우선 윗사람하고 상의해 보세요.", "④ முதலில் மேலதிகாரியுடன் ஆலோசித்துப் பாருங்கள்."),
    ]),
    question("listening-question-3", text("3.", learnerEnglish="Question 3", learnerTamil="வினா 3"), options=[
        option("listening-question-3-option-1", "① 잊지 않고 가도록 하겠습니다.", "① மறக்காமல் செல்ல முயற்சிப்பேன்."),
        option("listening-question-3-option-2", "② 성희롱 예방 교육을 준비해 주세요.", "② பாலியல் தொல்லைத் தடுப்புப் பயிற்சியைத் தயார் செய்யுங்கள்."),
        option("listening-question-3-option-3", "③ 성희롱 예방 교육에서 많이 배웠어요.", "③ தடுப்புப் பயிற்சியில் நிறைய கற்றுக்கொண்டேன்."),
        option("listening-question-3-option-4", "④ 성희롱 예방 교육을 받은 적이 있어요.", "④ தடுப்புப் பயிற்சி பெற்ற அனுபவம் உள்ளது."),
    ]),
    question("listening-question-4", text("4.", learnerEnglish="Question 4", learnerTamil="வினா 4"), options=[
        option("listening-question-4-option-1", "① 제가 돕겠습니다.", "① நான் உதவுகிறேன்."),
        option("listening-question-4-option-2", "② 사과를 요구하겠습니다.", "② மன்னிப்பு கோருவேன்."),
        option("listening-question-4-option-3", "③ 의사를 표현하겠습니다.", "③ என் விருப்பத்தைத் தெரிவிப்பேன்."),
        option("listening-question-4-option-4", "④ 앞으로는 조심하겠습니다.", "④ இனிமேல் கவனமாக இருப்பேன்."),
    ]),
    question("listening-question-5", text("5. 여자가 불쾌감을 느낀 이유는 무엇입니까?", learnerEnglish="Why did the woman feel uncomfortable?", learnerTamil="பெண் அசௌகரியமாக உணர்ந்ததற்குக் காரணம் என்ன?"), options=[
        option("listening-question-5-option-1", "① 옷차림이 불편해서", "① உடை வசதியாக இல்லாததால்"),
        option("listening-question-5-option-2", "② 어제 회의를 많이 해서", "② நேற்று பல கூட்டங்களில் பங்கேற்றதால்"),
        option("listening-question-5-option-3", "③ 옷차림에 대한 농담을 들어서", "③ உடை பற்றிய நகைச்சுவையைக் கேட்டதால்"),
        option("listening-question-5-option-4", "④ 김 대리님이 기분이 안 좋아서", "④ உதவி மேலாளர் கிம் மனநிலையில் சரியில்லாததால்"),
    ]),
]
listening_script = [
    text("1. 여: 마두 씨가 무슨 농담을 했어요?", "1. Woman: What joke did Madu make?", learnerTamil="1. பெண்: மாது என்ன நகைச்சுவை பேசினார்?"),
    text("2. 여: 성희롱 때문에 너무 기분 나쁜데 어떻게 해야 될지 모르겠어요.", "2. Woman: I feel so upset because of sexual harassment, but I don’t know what to do.", learnerTamil="2. பெண்: பாலியல் தொல்லையால் மிகவும் வருத்தமாக இருக்கிறது; என்ன செய்வது என்று தெரியவில்லை."),
    text("3. 남: 오늘 성희롱 예방 교육이 있으니까 꼭 참석하세요.", "3. Man: There is sexual harassment prevention training today, so be sure to attend.", learnerTamil="3. ஆண்: இன்று பாலியல் தொல்லைத் தடுப்புப் பயிற்சி இருப்பதால் கண்டிப்பாகப் பங்கேற்கவும்."),
    text("4. 여: 푸깜 씨, 그런 말은 상대방에게 불쾌감을 줄 수 있어요.", "4. Woman: Pukam, words like that can make the other person uncomfortable.", learnerTamil="4. பெண்: பூகாம், அத்தகைய பேச்சு மற்றவருக்கு அசௌகரியம் தரலாம்."),
    text("5. 여: 어제 회의 중에 김 대리님이 제 옷차림에 대해 농담을 했어요. 남: 그랬어요? 불쾌하다고 말했어요? 여: 네, 김 대리님은 농담이라고 말했지만 기분이 안 좋았어요. 남: 다음에 그런 농담을 또 하면 회사에 바로 이야기하세요.", "5. Woman: Yesterday during a meeting, Assistant Manager Kim joked about my clothes. Man: Really? Did you tell him you felt uncomfortable? Woman: Yes. Assistant Manager Kim said it was a joke, but I felt bad. Man: If he makes that kind of joke again, tell the company right away.", learnerTamil="5. பெண்: நேற்று கூட்டத்தின்போது உதவி மேலாளர் கிம் என் உடை பற்றி நகைச்சுவை பேசினார். ஆண்: அப்படியா? உங்களுக்கு அசௌகரியமாக இருந்ததாகச் சொன்னீர்களா? பெண்: ஆம். அது நகைச்சுவைதான் என்று அவர் சொன்னார்; ஆனாலும் எனக்கு வருத்தமாக இருந்தது. ஆண்: அடுத்த முறை அப்படிப் பேசினால் உடனே நிறுவனத்திடம் தெரிவியுங்கள்."),
]
pages.append(page(10, 55,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 55,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed EPS-TOPIK listening questions 1–5 and all answer choices; none is marked."),
            audio={"track": 197, "status": "unavailable", "note": unavailable_audio.format(track=197)},
            paragraphs=[
                text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the appropriate answer to the question.", learnerTamil="கேட்டு, வினாவிற்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("[2~4] 다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="[Questions 2–4] Listen and choose the most appropriate continuation.", learnerTamil="[வினாக்கள் 2–4] கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions and choices remain unanswered. The source recording is unavailable; no option is selected.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 55,
            source_note="The printed page includes the five-item listening script below the questions. It is transcribed here; no playable source recording was supplied.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed listening script for all five listening items on page 55."),
            paragraphs=listening_script),
    ]))

limitations = chapter_content["source"]["limitations"]
book = {
    "chapter": 34,
    "sourceFile": "34.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": "2026-12-21",
    "verificationNote": "All ten supplied PDF pages were rendered and visually checked. PDF pages 1–10 map in order to printed pages 46–55. Printed page 53 includes the workplace sexual-harassment article and three unmarked self-assessment checkboxes. The printed p.55 listening script is transcribed in the sidecar; no playable source audio was supplied.",
    "limitations": limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-34.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-34-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote chapter-34.json with {len(vocabulary)} vocabulary entries and chapter-34-book.json with {len(pages)} pages / {sum(len(p['blocks']) for p in pages)} source blocks.")
