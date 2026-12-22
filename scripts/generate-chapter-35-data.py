"""Regenerate Chapter 35 learner data and its verified source-book sidecar.

The supplied 35.pdf page scans and checked WebP crops live in
public/images/chapter-35/. This script writes the structured chapter data and
the full source-page sidecar under src/data/chapters/.
"""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ASSETS = PUBLIC / "images" / "chapter-35"
CHAPTER_DIR = ROOT / "src" / "data" / "chapters"
REVIEWED_AT = "2026-12-21"


def text(korean=None, sourceEnglish=None, learnerEnglish=None, learnerTamil=None):
    """Keep textbook English and supplementary learner support distinct."""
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
            "src": "/images/chapter-35/" + rel,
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
        "image": f"/images/chapter-35/source-pages/page-{printed}.webp",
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


def option(option_id, korean=None, tamil=None, english=None):
    return {"id": option_id, "text": text(korean=korean, learnerEnglish=english, learnerTamil=tamil)}


def question(question_id, prompt, options=None, stimulus=None):
    result = {"id": question_id, "prompt": prompt}
    if options is not None:
        result["options"] = options
    if stimulus is not None:
        result["stimulus"] = stimulus
    return result


# Printed Korean headwords and English glosses were transcribed from pp.57 and
# 60. Romanization, Tamil meanings, and example sentences are learner support.
vocabulary_source = [
    # Page 57: Workplace Environment Maintenance (illustrated vocabulary).
    ("더럽다", "deoreopda", "அழுக்காக இருத்தல்.", "to be dirty", "Workplace Environment Maintenance", 57,
     "작업장이 너무 더러워요.", "Jageopjangi neomu deoreowoyo.", "பணியிடம் மிகவும் அழுக்காக இருக்கிறது.", "The workplace is very dirty.", "easy"),
    ("엉망이다", "eongmang-ida", "ஒழுங்கில்லாமல் இருத்தல்.", "to be a mess", "Workplace Environment Maintenance", 57,
     "작업대 위가 엉망이에요.", "Jageopdae wiga eongmang-ieyo.", "வேலை மேசை முழுவதும் ஒழுங்கில்லாமல் இருக்கிறது.", "The workbench is a mess.", "easy"),
    ("깨끗하다", "kkaekkeuthada", "சுத்தமாக இருத்தல்.", "to be clean", "Workplace Environment Maintenance", 57,
     "작업장을 깨끗하게 청소합시다.", "Jageopjangeul kkaekkeuthage cheongsohapsida.", "பணியிடத்தைச் சுத்தமாகச் சுத்தம் செய்வோம்.", "Let’s clean the workplace thoroughly.", "easy"),
    ("정리하다", "jeongnihada", "ஒழுங்குபடுத்துதல்.", "to arrange/organize", "Workplace Environment Maintenance", 57,
     "작업 도구를 정리해 주세요.", "Jageop dogureul jeongnihae juseyo.", "வேலைக் கருவிகளை ஒழுங்குபடுத்துங்கள்.", "Please organize the work tools.", "easy"),
    ("냄새가 심하다", "naemsaega simhada", "கடுமையான துர்நாற்றம் வீசுதல்.", "to smell bad", "Workplace Environment Maintenance", 57,
     "쓰레기에서 냄새가 심해요.", "Sseuregieseo naemsaega simhaeyo.", "குப்பையிலிருந்து கடுமையான துர்நாற்றம் வீசுகிறது.", "The garbage smells bad.", "medium"),
    ("소음이 심하다", "soeumi simhada", "அதிக சத்தமாக இருத்தல்.", "to be noisy", "Workplace Environment Maintenance", 57,
     "기계가 많아서 작업장에 소음이 심해요.", "Gigiga manaseo jageopjange soeumi simhaeyo.", "இயந்திரங்கள் அதிகமாக இருப்பதால் பணியிடத்தில் சத்தம் அதிகம்.", "There is a lot of noise in the workplace because there are many machines.", "medium"),
    ("쾌적하다", "kwaejeokhada", "இனிமையான சூழலாக இருத்தல்.", "to be pleasant", "Workplace Environment Maintenance", 57,
     "환기가 잘되는 작업장은 쾌적해요.", "Hwangiga jal doeneun jageopjangeun kwaejeokhaeyo.", "நல்ல காற்றோட்டமுள்ள பணியிடம் இனிமையாக இருக்கும்.", "A well-ventilated workplace is pleasant.", "medium"),
    ("치우다", "chiuda", "அகற்றுதல்; ஒழுங்குபடுத்துதல்.", "to clear up", "Workplace Environment Maintenance", 57,
     "퇴근하기 전에 주변을 치워요.", "Toegeunhagi jeone jubyeoneul chiwoyo.", "வேலை முடிந்து செல்லும் முன் சுற்றுப்புறத்தை ஒழுங்குபடுத்துங்கள்.", "Clear up the area before leaving work.", "easy"),
    ("쓸다", "sseulda", "பெருக்குதல்.", "to sweep", "Workplace Environment Maintenance", 57,
     "먼저 바닥을 쓸어요.", "Meonjeo badageul sseureoyo.", "முதலில் தரையைப் பெருக்குங்கள்.", "Sweep the floor first.", "easy"),
    ("닦다", "dakda", "துடைத்தல்.", "to wipe/mop", "Workplace Environment Maintenance", 57,
     "걸레로 작업대를 닦아요.", "Geollero jageopdaereul dakkayo.", "துணியால் வேலை மேசையைத் துடைக்கிறேன்.", "I wipe the workbench with a cloth.", "easy"),
    ("환기하다", "hwan-gihada", "காற்றோட்டம் ஏற்படுத்துதல்.", "to ventilate", "Workplace Environment Maintenance", 57,
     "창문을 열고 작업장을 환기해요.", "Changmuneul yeolgo jageopjangeul hwan-gihaeyo.", "ஜன்னலைத் திறந்து பணியிடத்தில் காற்றோட்டம் ஏற்படுத்துங்கள்.", "Open the window and ventilate the workplace.", "medium"),
    ("버리다", "beorida", "தூக்கி எறிதல்.", "to throw away", "Workplace Environment Maintenance", 57,
     "쓰레기는 분리해서 버리세요.", "Sseuregi-neun bullihaeseo beoriseyo.", "குப்பையை வகைப்படுத்தித் தூக்கி எறியுங்கள்.", "Sort the garbage before throwing it away.", "easy"),
    # Page 57: the printed related-word strip has no separate pictograms.
    ("작업장", "jageopjang", "பணியிடம்.", "workplace", "Workplace Related Words", 57,
     "작업장에 작업복이 있어요.", "Jageopjange jageopbogi isseoyo.", "பணியிடத்தில் வேலை உடைகள் உள்ளன.", "There are work clothes in the workplace.", "easy"),
    ("작업대", "jageopdae", "வேலை மேசை.", "workbench", "Workplace Related Words", 57,
     "작업대 위에 공구가 있어요.", "Jageopdae wie gongguga isseoyo.", "வேலை மேசையின் மேல் கருவிகள் உள்ளன.", "There are tools on the workbench.", "easy"),
    ("열다", "yeolda", "திறத்தல்.", "to open", "Workplace Related Words", 57,
     "먼저 창문을 열어요.", "Meonjeo changmuneul yeoreoyo.", "முதலில் ஜன்னலைத் திறக்கிறேன்.", "I open the window first.", "easy"),
    ("먼저", "meonjeo", "முதலில்.", "first", "Workplace Related Words", 57,
     "일을 시작하기 전에 먼저 준비해요.", "Ireul sijakhagi jeone meonjeo junbihaeyo.", "வேலையைத் தொடங்குவதற்கு முன் முதலில் தயாராகுங்கள்.", "Prepare first before starting work.", "easy"),
    ("도구", "dogu", "கருவி.", "tool", "Workplace Related Words", 57,
     "필요한 도구를 가져오세요.", "Piryohan dogureul gajyeooseyo.", "தேவையான கருவிகளைக் கொண்டு வாருங்கள்.", "Bring the necessary tools.", "easy"),
    # Page 60: Warehouse Management (illustrated vocabulary).
    ("물류 창고", "mullyu changgo", "சரக்குப் போக்குவரத்துக் கிடங்கு.", "logistics warehouse", "Warehouse Management", 60,
     "물건을 물류 창고에 보관해요.", "Mulgoneul mullyu changgo-e bogwanhaeyo.", "பொருட்களை சரக்குக் கிடங்கில் சேமிக்கிறோம்.", "We store goods in the logistics warehouse.", "medium"),
    ("냉장 창고", "naengjang changgo", "குளிரூட்டப்பட்ட கிடங்கு.", "refrigerated warehouse", "Warehouse Management", 60,
     "식품은 냉장 창고에 보관합니다.", "Sikpumeun naengjang changgo-e bogwanhamnida.", "உணவுப் பொருட்களை குளிரூட்டப்பட்ட கிடங்கில் சேமிக்கிறோம்.", "Food is stored in the refrigerated warehouse.", "medium"),
    ("냉동 창고", "naengdong changgo", "உறைவிப்புக் கிடங்கு.", "freezer warehouse", "Warehouse Management", 60,
     "냉동 창고의 온도는 영하 30도예요.", "Naengdong changgo-ui ondoreun yeongha samsipdoyeyo.", "உறைவிப்புக் கிடங்கின் வெப்பநிலை மைனஸ் 30 டிகிரி.", "The freezer warehouse is at minus 30 degrees.", "medium"),
    ("컨테이너", "keonteineo", "கண்டெய்னர்.", "container", "Warehouse Management", 60,
     "컨테이너에 자재를 실어요.", "Keonteineoe jajaereul sireoyo.", "கண்டெய்னரில் பொருட்களை ஏற்றுகிறோம்.", "We load materials into the container.", "easy"),
    ("자재", "jajae", "பொருட்கள்; மூலப்பொருட்கள்.", "materials", "Warehouse Management", 60,
     "필요한 자재를 확인해요.", "Piryohan jajaereul hwaginhaeyo.", "தேவையான பொருட்களைச் சரிபார்க்கிறோம்.", "We check the materials we need.", "easy"),
    ("관리하다", "gwanrihada", "நிர்வகித்தல்.", "to manage", "Warehouse Management", 60,
     "창고를 잘 관리해 주세요.", "Changgoreul jal gwanrihae juseyo.", "கிடங்கை நன்றாக நிர்வகியுங்கள்.", "Please manage the warehouse well.", "medium"),
    ("재고를 파악하다", "jaegoreul paakhada", "இருப்புச் சரக்குகளைக் கணக்கிடுதல்.", "to check inventory", "Warehouse Management", 60,
     "담당자가 매일 재고를 파악해요.", "Damdangjaga maeil jaegoreul paakhaeyo.", "பொறுப்பாளர் தினமும் இருப்புச் சரக்குகளைச் சரிபார்க்கிறார்.", "The person in charge checks the inventory every day.", "medium"),
    ("보관하다/저장하다", "bogwanhada/jeojanghada", "சேமித்தல்.", "to store", "Warehouse Management", 60,
     "자재를 창고에 보관해요.", "Jajaereul changgo-e bogwanhaeyo.", "பொருட்களை கிடங்கில் சேமிக்கிறோம்.", "We store the materials in the warehouse.", "medium"),
    ("온도를 유지하다", "ondoreul yujihada", "வெப்பநிலையைப் பராமரித்தல்.", "to maintain the temperature", "Warehouse Management", 60,
     "냉동 창고는 온도를 유지해야 해요.", "Naengdong changgoneun ondoreul yujihaya haeyo.", "உறைவிப்புக் கிடங்கில் வெப்பநிலையைப் பராமரிக்க வேண்டும்.", "The freezer warehouse must maintain its temperature.", "medium"),
    ("덮개를 덮다", "deopgaereul deopda", "மூடியால் மூடுதல்.", "to cover", "Warehouse Management", 60,
     "자재에 덮개를 덮어요.", "Jajae-e deopgaereul deopeoyo.", "பொருட்களின் மீது மூடியைப் போடுங்கள்.", "Cover the materials with a cover.", "medium"),
    # Page 60: the second printed related-word strip.
    ("중요하다", "jungyohada", "முக்கியமானதாக இருத்தல்.", "to be important", "Warehouse Related Words", 60,
     "재고 관리도 중요해요.", "Jaego gwallido jungyohaeyo.", "இருப்புச் சரக்கு மேலாண்மையும் முக்கியம்.", "Inventory management is important too.", "easy"),
    ("두다", "duda", "வைத்தல்.", "to place", "Warehouse Related Words", 60,
     "물건을 창고에 두세요.", "Mulgoneul changgo-e duseyo.", "பொருட்களை கிடங்கில் வையுங்கள்.", "Place the goods in the warehouse.", "easy"),
    ("담당자", "damdangja", "பொறுப்பாளர்.", "person in charge", "Warehouse Related Words", 60,
     "담당자가 창고에 있어요.", "Damdangjaga changgo-e isseoyo.", "பொறுப்பாளர் கிடங்கில் இருக்கிறார்.", "The person in charge is in the warehouse.", "medium"),
    ("옮기다", "omgida", "நகர்த்துதல்.", "to move", "Warehouse Related Words", 60,
     "자재를 창고로 옮겨요.", "Jajaereul changgoro omgyeoyo.", "பொருட்களைக் கிடங்கிற்கு நகர்த்துகிறோம்.", "We move the materials to the warehouse.", "easy"),
    ("특히", "teukhi", "குறிப்பாக.", "especially", "Warehouse Related Words", 60,
     "특히 냉동 창고의 온도를 확인하세요.", "Teukhi naengdong changgo-ui ondoreul hwaginhaseyo.", "குறிப்பாக உறைவிப்புக் கிடங்கின் வெப்பநிலையைச் சரிபாருங்கள்.", "Especially check the temperature of the freezer warehouse.", "medium"),
    ("적정 온도", "jeokjeong ondo", "உரிய வெப்பநிலை.", "proper temperature", "Warehouse Related Words", 60,
     "식품은 적정 온도에서 보관해야 해요.", "Sikpumeun jeokjeong ondoeseo bogwanhaeya haeyo.", "உணவுப் பொருட்களை உரிய வெப்பநிலையில் சேமிக்க வேண்டும்.", "Food must be stored at the proper temperature.", "medium"),
    ("곧", "got", "விரைவில்.", "soon", "Warehouse Related Words", 60,
     "담당자가 곧 올 거예요.", "Damdangjaga got ol geoyeyo.", "பொறுப்பாளர் விரைவில் வருவார்.", "The person in charge will come soon.", "easy"),
]

vocabulary = []
for index, entry in enumerate(vocabulary_source, start=1):
    (korean, romanization, tamil, english, category, printed_page,
     example_korean, example_romanization, example_tamil, example_english, difficulty) = entry
    category_tag = "workplace-environment" if "Workplace" in category else "warehouse-management"
    if "Related Words" in category:
        category_tag += "-related-words"
    vocabulary.append({
        "id": f"ch35-v{index:03d}",
        "chapter": 35,
        "korean": korean,
        "romanization": romanization,
        "tamilMeaning": tamil,
        "englishMeaning": english,
        "sourceEnglish": english,
        "category": category,
        "image": f"/images/chapter-35/vocabulary/items/ch35-v{index:03d}.webp",
        "audio": None,
        "exampleSentence": {
            "korean": example_korean,
            "romanization": example_romanization,
            "tamilMeaning": example_tamil,
            "englishMeaning": example_english,
            "source": "guided-practice",
        },
        "difficulty": difficulty,
        "tags": ["chapter-35", category_tag],
        "sourcePage": printed_page,
    })

chapter_content = {
    "chapter": 35,
    "slug": "chapter-35",
    "title": "작업장 관리",
    "englishTitle": "Workplace Management",
    "description": "Talk about managing the workplace environment and explain precautions for materials-warehouse management using -(으)ㅂ시다 and -(으)ㄹ.",
    "heroImage": "/images/chapter-35/hero-workplace-management.webp",
    "categoryDescriptions": {
        "Workplace Environment Maintenance": "The 12 illustrated workplace-environment terms printed on page 57.",
        "Workplace Related Words": "Five related words printed in the page 57 blue strip.",
        "Warehouse Management": "The 10 illustrated warehouse-management terms printed on page 60.",
        "Warehouse Related Words": "Seven related words printed in the page 60 blue strip.",
    },
    "practicePattern": {
        "korean": "작업장을 정리합시다.",
        "romanization": "Jageopjangeul jeongnihapsida.",
        "tamilMeaning": "பணியிடத்தை ஒழுங்குபடுத்துவோம்.",
        "englishMeaning": "Let’s organize the workplace.",
        "note": "Printed grammar example from page 58; romanization and Tamil are supplementary learner support.",
    },
    "grammarLessons": [
        {
            "id": "proposing-actions-eupsida",
            "koreanPattern": "-(으)ㅂ시다",
            "tamilTitle": "ஒரு செயலைக் கூட்டாக முன்மொழியும் -(으)ㅂ시다",
            "beginnerSummaryTamil": "முறையான சூழலில் ஒன்றாகச் செயலைச் செய்வோம் என்று முன்மொழிய வினைச்சொல்லுடன் -(으)ㅂ시다 சேர்க்கப்படுகிறது. மேலதிகாரியிடமோ வயதில் மூத்தவரிடமோ மரியாதையாகப் பேசும்போது இதைப் பயன்படுத்த முடியாது.",
            "rules": [
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து உள்ள வினைச்சொற்கள்",
                    "formula": "동사 받침 ○ → -읍시다 · 먹다 → 먹읍시다",
                    "explanationTamil": "வினைச்சொல் வேரில் இறுதி மெய்யெழுத்து இருந்தால் -읍시다 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்கள்",
                    "formula": "동사 받침 X·ㄹ → -ㅂ시다 · 보다 → 봅시다 · 만들다 → 만듭시다",
                    "explanationTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்களுடன் -ㅂ시다 பயன்படுகிறது.",
                },
            ],
            "examples": [
                {"korean": "작업할 때는 반드시 작업복을 입읍시다.", "romanization": "Jageopal ttaeneun bandeusi jageopbogeul ibeupsida.", "tamilMeaning": "வேலை செய்யும்போது கண்டிப்பாக வேலை உடையை அணிவோம்.", "source": "textbook", "sourcePage": 58},
                {"korean": "작업이 끝나면 작업장을 정리합시다.", "romanization": "Jageobi kkeunnamyeon jageopjangeul jeongnihapsida.", "tamilMeaning": "வேலை முடிந்ததும் பணியிடத்தை ஒழுங்குபடுத்துவோம்.", "source": "textbook", "sourcePage": 58},
                {"korean": "주말에 다 같이 고향 음식을 만들어 먹읍시다.", "romanization": "Jumare da gachi gohyang eumsigeul mandeureo meogeupsida.", "tamilMeaning": "வார இறுதியில் எல்லோரும் சேர்ந்து சொந்த ஊர் உணவைச் செய்து சாப்பிடுவோம்.", "source": "textbook", "sourcePage": 58},
                {"korean": "가: 이제 퇴근해도 될까요? 나: 네, 이제 그만 퇴근합시다.", "romanization": "Ga: Ije toegeunhaedo doelkkayo? Na: Ne, ije geuman toegeunhapsida.", "tamilMeaning": "அ: இப்போது வேலை முடிந்து செல்லலாமா? ஆ: ஆம், இத்துடன் வேலை முடித்துச் செல்வோம்.", "source": "textbook", "sourcePage": 58},
            ],
            "tipTamil": "윗사람이나 나이가 많은 사람에게 ‘반장님, 일하러 갑시다’처럼 말하는 것은 적절하지 않습니다. ‘-(으)ㄹ까요?’ என்ற கேள்விக்குப் பதிலாகவும் -(으)ㅂ시다 பயன்படுத்தப்படலாம்.",
            "sourcePages": [58],
        },
        {
            "id": "future-noun-modifier-eul",
            "koreanPattern": "-(으)ㄹ",
            "tamilTitle": "பெயர்ச்சொல்லை எதிர்காலச் செயலால் விவரிக்கும் -(으)ㄹ",
            "beginnerSummaryTamil": "வினைச்சொல் அல்லது பெயரடையுடன் -(으)ㄹ சேர்த்து அடுத்துவரும் பெயர்ச்சொல்லை விவரிக்கலாம். இது எதிர்காலத்தில் நிகழவிருக்கும் செயல், ஊகம் அல்லது நோக்கத்தைக் குறிக்கும்.",
            "rules": [
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து உள்ள வேர்கள்",
                    "formula": "받침 ○ → -을 · 담다 → 담을",
                    "explanationTamil": "இறுதி மெய்யெழுத்து உள்ள வேருடன் -을 சேர்க்கப்படுகிறது.",
                },
                {
                    "titleTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வேர்கள்",
                    "formula": "받침 X·ㄹ → -ㄹ · 주다 → 줄 · 만들다 → 만들",
                    "explanationTamil": "இறுதி மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வேருடன் -ㄹ சேர்க்கப்படுகிறது.",
                },
            ],
            "examples": [
                {"korean": "제품을 담을 상자가 필요해요.", "romanization": "Jepumeul dameul sangjaga piryohaeyo.", "tamilMeaning": "பொருட்களை வைக்க ஒரு பெட்டி தேவை.", "source": "textbook", "sourcePage": 61},
                {"korean": "작업에 사용할 공구를 가져오세요.", "romanization": "Jageobe sayonghal gonggureul gajyeooseyo.", "tamilMeaning": "வேலைக்குப் பயன்படுத்த வேண்டிய கருவியைக் கொண்டு வாருங்கள்.", "source": "textbook", "sourcePage": 61},
                {"korean": "동생과 같이 살 집을 찾고 있어요.", "romanization": "Dongsaenggwa gachi sal jibeul chatgo isseoyo.", "tamilMeaning": "தம்பி அல்லது தங்கையுடன் சேர்ந்து வாழ ஒரு வீட்டைத் தேடுகிறேன்.", "source": "textbook", "sourcePage": 61},
            ],
            "tipTamil": "இங்கு -(으)ㄹ என்பது பெயர்ச்சொல்லுக்கு முன் வந்து, இன்னும் நிகழாத செயல் அல்லது நோக்கத்தைக் காட்டுகிறது.",
            "sourcePages": [61],
        },
    ],
    "source": {
        "file": "35.pdf (user-provided source)",
        "pages": "Printed pages 56–65",
        "notes": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 56–65. The chapter opening and objectives, both complete vocabulary spreads and related-word strips, both grammar lessons and exercises, both conversations, pronunciation lesson, speaking practice, useful expression, culture article, unmarked self-assessment, five reading questions, five listening questions, and all five printed listening-script items are represented in the book sidecar. Printed Korean and English remain source content; Tamil, romanization, grammar summaries, and vocabulary example sentences are supplementary learner support. Source illustrations and page scans are stored locally as WebP files.",
        "verificationStatus": "verified",
        "reviewedAt": REVIEWED_AT,
        "reviewedPages": list(range(56, 66)),
        "limitations": [
            "Tracks 198, 199, 200, 201, and 202 are printed on the supplied pages, but no playable source recordings were supplied or found in repository media or the upload directory. Each is marked unavailable; no generated speech is presented as textbook audio.",
            "The supplied pages contain no answer key. All practice blanks, reading/listening choices, and the three self-assessment boxes remain unanswered or unmarked; only examples already printed in the source are filled.",
            "Tamil translations, romanization, grammar explanations, and vocabulary example sentences are supplementary learner support, not printed textbook content.",
        ],
    },
    "categories": [
        "Workplace Environment Maintenance",
        "Workplace Related Words",
        "Warehouse Management",
        "Warehouse Related Words",
    ],
    "vocabulary": vocabulary,
}

unavailable_audio = (
    "The supplied page references track {track}, but no playable recording was supplied or found in repository media or the upload directory. "
    "The track is marked unavailable; no generated speech is presented as textbook audio."
)

pages = []
pages.append(page(1, 56,
    text("작업장 관리", "Workplace Management", learnerTamil="பணியிட மேலாண்மை"),
    [
        block("chapter-opening", "chapter-intro", text("작업장 관리", "Workplace Management", learnerTamil="பணியிட மேலாண்மை"), 1, 56,
            illustration=illustration("hero-workplace-management.webp", "Chapter 35 opening photo and printed workplace-management title."),
            paragraphs=[
                text("문법: -(으)ㅂ시다 · -(으)ㄹ", learnerEnglish="Grammar: -(으)ㅂ시다 · -(으)ㄹ", learnerTamil="இலக்கணம்: -(으)ㅂ시다 · -(으)ㄹ"),
                text("어휘: 작업장 환경 관리 관련 어휘 · 자재 창고 관리 관련 어휘", learnerEnglish="Vocabulary: workplace-environment maintenance · warehouse management", learnerTamil="சொற்கள்: பணியிடச் சூழல் பராமரிப்பு · கிடங்கு மேலாண்மை"),
                text("문화와 정보: 한국의 산업 구조", learnerEnglish="Culture & Information: Korea’s Industry Structure", learnerTamil="கலாச்சாரத் தகவல்: கொரியாவின் தொழில் அமைப்பு"),
            ]),
        block("learning-objectives", "learning-objectives", text("학습 목표", "LEARNING OBJECTIVES", learnerTamil="கற்றல் நோக்கங்கள்"), 1, 56,
            paragraphs=[
                text("작업장 환경 관리에 대해 말할 수 있다.", "Can talk about managing the workplace environment.", learnerTamil="பணியிடச் சூழலை நிர்வகிப்பது பற்றி பேச முடியும்."),
                text("자재 창고 관리에 대해 묻고 대답할 수 있다.", "Can ask and answer questions about warehouse management.", learnerTamil="கிடங்கு மேலாண்மை பற்றி கேள்வி கேட்டு பதிலளிக்க முடியும்."),
                text("행동을 제안하는 표현을 사용할 수 있다.", "Can use expressions to suggest actions.", learnerTamil="செயல்களை முன்மொழியும் சொற்றொடர்களைப் பயன்படுத்த முடியும்."),
            ]),
    ]))

pages.append(page(2, 57,
    text("어휘 1 · 작업장 환경 관리", "Vocabulary 1 · Workplace Environment Maintenance", learnerTamil="சொற்கள் 1 · பணியிடச் சூழல் பராமரிப்பு"),
    [
        block("workplace-environment-vocabulary", "vocabulary", text("작업장 환경 관리 관련 어휘", "Workplace Environment Maintenance", learnerTamil="பணியிடச் சூழல் பராமரிப்புச் சொற்கள்"), 2, 57,
            illustration=illustration("vocabulary/workplace-environment-maintenance.webp", "Printed workplace-environment vocabulary spread with twelve illustrated terms."),
            vocabularyIds=[item["id"] for item in vocabulary[:12]]),
        block("workplace-environment-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 2, 57,
            source_note="These five Korean terms and their English glosses appear in the printed blue related-word strip; they have no separate pictograms.",
            illustration=illustration("vocabulary/workplace-environment-related-words.webp", "Printed page 57 related-word strip, preserved locally."),
            vocabularyIds=[item["id"] for item in vocabulary[12:17]]),
        block("workplace-environment-vocabulary-exercise", "activity", text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 2, 57,
            activities=[activity("workplace-environment-vocabulary-practice", "open-response",
                text("알맞은 것을 골라 문장을 완성하세요.", "Complete the sentences with the correct options.", learnerTamil="பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[text("더럽다"), text("깨끗하다"), text("냄새가 심하다"), text("소음이 심하다")],
                questions=[
                    question("workplace-vocabulary-1", text("(1) 작업장을 청소하고 도구를 정리했어요. 그래서 지금은 __________.")),
                    question("workplace-vocabulary-2", text("(2) 환풍기가 고장 나서 환기가 안 돼요. 그래서 작업장에 __________.")),
                    question("workplace-vocabulary-3", text("(3) 작업장 청소를 못 했어요. 그래서 작업장이 __________.")),
                    question("workplace-vocabulary-4", text("(4) 작업장에 기계가 많아요. 그래서 __________.")),
                ],
                note="All four printed exercise blanks are unanswered; the option bank is reproduced in source order.",
                illustration_obj=illustration("practice/workplace-environment-vocabulary-exercise.webp", "Printed page 57 workplace-environment sentence-completion exercise with four unanswered blanks."))]),
    ]))

pages.append(page(3, 58,
    text("문법 1 · -(으)ㅂ시다", "Grammar 1 · -(으)ㅂ시다", learnerTamil="இலக்கணம் 1 · -(으)ㅂ시다"),
    [
        block("proposing-actions-grammar", "grammar", text("-(으)ㅂ시다", "Grammar 1 · -(으)ㅂ시다", learnerTamil="ஒன்றாகச் செயலை முன்மொழியும் -(으)ㅂ시다"), 3, 58,
            illustration=illustration("grammar/proposing-actions-pattern.webp", "Printed -(으)ㅂ시다 rule, conjugation table, usage note, and examples."),
            paragraphs=[
                text("‘-(으)ㅂ시다’는 동사에 붙여 격식적 상황에서 어떤 일을 함께 하자고 제안할 때 사용한다.", "‘-(으)ㅂ시다’ is attached to verbs and is used when suggesting doing something together in formal situations.", learnerTamil="முறையான சூழலில் ஒன்றாகச் செயலைச் செய்யலாம் என்று முன்மொழிய வினைச்சொல்லுடன் ‘-(으)ㅂ시다’ சேர்க்கப்படுகிறது."),
                text("동사 받침 ○: -읍시다 · 먹다 → 먹읍시다 · 동사 받침 X, 받침 ㄹ: -ㅂ시다 · 보다 → 봅시다 · 만들다 → 만듭시다", learnerEnglish="Verbs with a final consonant take -읍시다; verbs without a final consonant, and verbs ending in ㄹ, take -ㅂ시다.", learnerTamil="இறுதி மெய்யெழுத்து உள்ள வினைச்சொற்களுக்கு -읍시다; மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வினைச்சொற்களுக்கு -ㅂ시다 சேர்க்கப்படுகிறது."),
                text("자신보다 윗사람이나 나이가 많은 사람에게 예의를 갖추어 말하는 상황에서는 사용할 수 없다. 예: 반장님, 일하러 갑시다. (X)", "It cannot be used when speaking politely to a superior or an older person. Example: 반장님, 일하러 갑시다. (X)", learnerTamil="மேலதிகாரியிடமோ வயதில் மூத்தவரிடமோ மரியாதையுடன் பேசும்போது இதைப் பயன்படுத்த முடியாது. எடுத்துக்காட்டு: ‘반장님, 일하러 갑시다.’ (X)."),
                text("‘-(으)ㄹ까요?’가 사용된 질문에 대한 대답으로 ‘-(으)ㅂ시다’가 사용되기도 한다.", "In response to questions using ‘-(으)ㄹ까요?’, ‘-(으)ㅂ시다’ can also be used.", learnerTamil="‘-(으)ㄹ까요?’ என்று கேட்கப்பட்ட கேள்விக்குப் பதிலாகவும் ‘-(으)ㅂ시다’ பயன்படுத்தப்படலாம்."),
            ],
            examples=[
                text("작업할 때는 반드시 작업복을 입읍시다.", learnerEnglish="Let’s be sure to wear work clothes when working.", learnerTamil="வேலை செய்யும்போது கண்டிப்பாக வேலை உடையை அணிவோம்."),
                text("작업이 끝나면 작업장을 정리합시다.", learnerEnglish="Let’s organize the workplace when the work is finished.", learnerTamil="வேலை முடிந்ததும் பணியிடத்தை ஒழுங்குபடுத்துவோம்."),
                text("주말에 다 같이 고향 음식을 만들어 먹읍시다.", learnerEnglish="Let’s make and eat hometown food together on the weekend.", learnerTamil="வார இறுதியில் எல்லோரும் சேர்ந்து சொந்த ஊர் உணவைச் செய்து சாப்பிடுவோம்."),
                text("가: 이제 퇴근해도 될까요? 나: 네, 이제 그만 퇴근합시다.", learnerEnglish="A: May we leave work now? B: Yes, let’s call it a day.", learnerTamil="அ: இப்போது வேலை முடிந்து செல்லலாமா? ஆ: ஆம், இத்துடன் வேலை முடித்துச் செல்வோம்."),
            ]),
        block("proposing-actions-picture-practice", "activity", text("그림을 보고 [보기]와 같이 문장을 쓰세요.", "Look at the pictures and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை எழுதுங்கள்."), 3, 58,
            examples=[text("물건이 너무 많아요. 작업장을 치웁시다.", learnerEnglish="There are too many things. Let’s clear up the workplace.", learnerTamil="பொருட்கள் மிகவும் அதிகம். பணியிடத்தை ஒழுங்குபடுத்துவோம்.")],
            activities=[activity("proposing-actions-picture-sentences", "open-response",
                text("그림을 보고 [보기]와 같이 문장을 쓰세요.", "Look at the pictures and write the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை எழுதுங்கள்."),
                questions=[
                    question("proposing-picture-1", text("(1) 냄새가 심해요. ________________________________.")),
                    question("proposing-picture-2", text("(2) 바닥이 더러워요. ________________________________.")),
                    question("proposing-picture-3", text("(3) 작업대가 엉망이에요. ________________________________.")),
                    question("proposing-picture-4", text("(4) 쓰레기가 많아요. ________________________________.")),
                ],
                note="Only the printed example is completed; all four sentence-writing prompts remain blank.",
                illustration_obj=illustration("grammar/proposing-actions-picture-sentence-practice.webp", "Printed page 58 picture-based -(으)ㅂ시다 practice; four prompts are unanswered."))]),
        block("proposing-actions-option-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.", "Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 3, 58,
            examples=[text("상대방이 불쾌감을 느낄 수 있으니까 행동을 조심합시다.", learnerEnglish="Let’s be careful with our behavior because the other person may feel uncomfortable.", learnerTamil="மற்றவர் அசௌகரியமாக உணரக்கூடும் என்பதால் நமது நடத்தையில் கவனமாக இருப்போம்.")],
            activities=[activity("proposing-actions-option-sentences", "open-response",
                text("Complete the sentences with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[text("행동을 조심하다"), text("규칙을 지키다"), text("친하게 지내다"), text("존댓말을 하다"), text("성실하게 일하다")],
                questions=[
                    question("proposing-option-1", text("(1) 직장 동료들과 서로 위해 주며 ________________________________.")),
                    question("proposing-option-2", text("(2) 직장에서는 반말을 하지 말고 서로 ________________________________.")),
                    question("proposing-option-3", text("(3) 출근 시간과 퇴근 시간을 잘 지키면서 ________________________________.")),
                    question("proposing-option-4", text("(4) 기숙사는 많은 사람들이 함께 생활하는 곳이니까 ________________________________.")),
                ],
                note="The printed option bank and example are retained; all four exercise responses remain unanswered.",
                illustration_obj=illustration("grammar/proposing-actions-option-sentence-practice.webp", "Printed page 58 option-bank practice with one source example and four unanswered sentences."))]),
    ]))

pages.append(page(4, 59,
    text("대화 1 · 작업장 청소", "Conversation 1 · Workplace Cleaning", learnerTamil="உரையாடல் 1 · பணியிடத்தைச் சுத்தம் செய்தல்"),
    [
        block("workplace-cleaning-conversation", "conversation", text("대화 1", "Conversation 1", learnerTamil="உரையாடல் 1"), 4, 59,
            illustration=illustration("conversation/workplace-cleaning-dialogue.webp", "Printed conversation between Zahara and Madhu about cleaning the workplace."),
            audio={"track": 198, "status": "unavailable", "note": unavailable_audio.format(track=198)},
            dialogue=[
                {"speaker": "자하라", "speakerEnglish": "Zahara", "lines": [text("작업장이 너무 엉망이네요. 냄새도 심하고요.", "The workplace is such a mess, and it smells bad too.", learnerTamil="பணியிடம் மிகவும் ஒழுங்கில்லாமல் இருக்கிறது. துர்நாற்றமும் அதிகம்.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("어제 늦게까지 작업을 했어요. 너무 피곤해서 정리를 하나도 못 하고 퇴근했어요.", "We worked late last night. We were too tired to clean up before leaving.", learnerTamil="நேற்று இரவு தாமதமாக வேலை செய்தோம். மிகவும் சோர்வாக இருந்ததால் ஒழுங்குபடுத்தாமல் வேலை முடிந்து சென்றோம்.")]},
                {"speaker": "자하라", "speakerEnglish": "Zahara", "lines": [text("일하기 전에 먼저 청소부터 합시다.", "Let’s clean up first before we start working.", learnerTamil="வேலை தொடங்குவதற்கு முன் முதலில் சுத்தம் செய்வோம்.")]},
                {"speaker": "마두", "speakerEnglish": "Madhu", "lines": [text("네, 제가 얼른 가서 걸레를 가져올게요.", "Okay. I’ll go get a rag right away.", learnerTamil="சரி, நான் உடனே சென்று ஒரு துடைப்புத் துணியைக் கொண்டு வருகிறேன்.")]},
                {"speaker": "자하라", "speakerEnglish": "Zahara", "lines": [text("그럼 저는 작업장을 쓸고 있을게요.", "Then I’ll start sweeping the workplace.", learnerTamil="அப்படியானால் நான் பணியிடத்தைப் பெருக்கிக் கொண்டிருப்பேன்.")]},
            ]),
        block("workplace-cleaning-comprehension", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 4, 59,
            activities=[activity("workplace-cleaning-answer-me", "open-response",
                text("Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("workplace-cleaning-question-1", text("① 작업장은 지금 어때요?", "What is the condition of the workplace right now?", learnerTamil="இப்போது பணியிடம் எப்படி இருக்கிறது?")),
                    question("workplace-cleaning-question-2", text("② 자하라 씨와 마두 씨는 무엇을 할 거예요?", "What are Zahara and Madhu going to do?", learnerTamil="ஜஹாராவும் மாதுவும் என்ன செய்யப் போகிறார்கள்?")),
                ],
                note="The two printed comprehension questions remain unanswered.",
                illustration_obj=illustration("practice/workplace-cleaning-answer-me.webp", "Printed page 59 Answer Me box with two unanswered questions."))]),
        block("workplace-cleaning-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 4, 59,
            examples=[text("가: 작업장이 엉망이에요. 나: 냄새도 심하네요. 가: 일을 시작하기 전에 청소부터 해야겠어요. 나: 네, 먼저 창문을 열고 환기를 합시다.", learnerEnglish="A: The workplace is a mess. B: It smells bad too. A: We should clean up before starting work. B: Yes, let’s open the window and ventilate first.", learnerTamil="அ: பணியிடம் ஒழுங்கில்லாமல் இருக்கிறது. ஆ: துர்நாற்றமும் அதிகம். அ: வேலையைத் தொடங்கும் முன் சுத்தம் செய்ய வேண்டும். ஆ: ஆம், முதலில் ஜன்னலைத் திறந்து காற்றோட்டம் ஏற்படுத்துவோம்.")],
            activities=[activity("workplace-cleaning-speaking-cues", "speaking",
                text("Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்திப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[text("냄새도 심하다 · 창문을 열고 환기를 하다"), text("바닥도 더럽다 · 바닥을 쓸고 닦다")],
                note="The printed sample dialogue and two cue sets are preserved; no additional responses are supplied.",
                illustration_obj=illustration("practice/workplace-cleaning-speaking.webp", "Printed page 59 speaking practice with workplace photo, two cue sets, and a source example."))]),
        block("p-tensing-pronunciation", "pronunciation", text("발음", "PRONUNCIATION", learnerTamil="உச்சரிப்பு"), 4, 59,
            illustration=illustration("pronunciation/b-tensing-pattern.webp", "Printed pronunciation rule for final ㅍ followed by ㄱ, ㄷ, ㅂ, ㅅ, or ㅈ, with six examples."),
            audio={"track": 199, "status": "unavailable", "note": unavailable_audio.format(track=199)},
            paragraphs=[text("받침 ‘ㅍ’ 뒤에 ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’가 연결되는 경우, 앞 자음은 파열되지 않은 [ㅂ]으로 발음하고 뒤 자음은 된소리로 발음한다.", "When the final consonant ‘ㅍ’ is followed by ‘ㄱ, ㄷ, ㅂ, ㅅ, ㅈ’, the preceding consonant is pronounced as an unreleased [ㅂ], and the following consonant is pronounced as a tense sound.", learnerTamil="받침 ㅍ-க்கு பின் ㄱ, ㄷ, ㅂ, ㅅ, ㅈ வந்தால், முன் மெய் வெடிப்பில்லாத [ㅂ] போலவும் அடுத்த மெய் வலியொலியாகவும் உச்சரிக்கப்படுகிறது.")],
            examples=[
                text("(1) 덮밥 [덥빱] · 옆집 [엽찝] · 앞뒤 [압띠]", learnerEnglish="(1) 덮밥 [덥빱] · 옆집 [엽찝] · 앞뒤 [압띠]", learnerTamil="(1) உச்சரிப்பு எடுத்துக்காட்டுகள்: 덮밥 [덥빱] · 옆집 [엽찝] · 앞뒤 [압띠]."),
                text("(2) 숲속 [숩쏙] · 잎새 [입쌔] · 앞다리 [압따리]", learnerEnglish="(2) 숲속 [숩쏙] · 잎새 [입쌔] · 앞다리 [압따리]", learnerTamil="(2) உச்சரிப்பு எடுத்துக்காட்டுகள்: 숲속 [숩쏙] · 잎새 [입쌔] · 앞다리 [압따리]."),
            ]),
    ]))

pages.append(page(5, 60,
    text("어휘 2 · 자재 창고 관리", "Vocabulary 2 · Warehouse Management", learnerTamil="சொற்கள் 2 · கிடங்கு மேலாண்மை"),
    [
        block("warehouse-management-vocabulary", "vocabulary", text("자재 창고 관리 관련 어휘", "Warehouse Management", learnerTamil="கிடங்கு மேலாண்மைச் சொற்கள்"), 5, 60,
            illustration=illustration("vocabulary/warehouse-management.webp", "Printed page 60 warehouse-management vocabulary spread with ten illustrated terms."),
            vocabularyIds=[item["id"] for item in vocabulary[17:27]]),
        block("warehouse-management-related-words", "related-words", text("관련 어휘", learnerEnglish="Related words", learnerTamil="தொடர்புடைய சொற்கள்"), 5, 60,
            source_note="These seven Korean terms and their English glosses appear in the printed blue related-word strip; they have no separate pictograms.",
            illustration=illustration("vocabulary/warehouse-management-related-words.webp", "Printed page 60 related-word strip, preserved locally."),
            vocabularyIds=[item["id"] for item in vocabulary[27:34]]),
        block("warehouse-management-vocabulary-exercise", "activity", text("그림을 보고 [보기]와 같이 문장을 완성하세요.", "Look at the pictures and complete the sentences as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல படங்களைப் பார்த்து வாக்கியங்களை நிறைவு செய்யுங்கள்."), 5, 60,
            examples=[text("기숙사 생활에서는 규칙을 지키는 게 중요해요.", learnerEnglish="It is important to follow the rules in dormitory life.", learnerTamil="விடுதி வாழ்க்கையில் விதிகளைப் பின்பற்றுவது முக்கியம்.")],
            activities=[activity("warehouse-management-importance-practice", "open-response",
                text("Complete the sentences using the picture cues.", learnerTamil="படக் குறிப்புகளைப் பயன்படுத்தி வாக்கியங்களை நிறைவு செய்யுங்கள்."),
                questions=[
                    question("warehouse-importance-1", text("(1) 창고를 관리할 때는 ________________________________는 게 중요해요.")),
                    question("warehouse-importance-2", text("(2) 냉동 창고는 ________________________________는 게 중요해요.")),
                    question("warehouse-importance-3", text("(3) 자재를 밖에 둘 때는 ________________________________는 게 중요해요.")),
                ],
                note="The printed example is retained; all three picture-cued sentence blanks remain unanswered.",
                illustration_obj=illustration("practice/warehouse-management-vocabulary-exercise.webp", "Printed page 60 picture-cued sentence completion about warehouse management; three blanks remain unanswered."))]),
    ]))

pages.append(page(6, 61,
    text("문법 2 · -(으)ㄹ", "Grammar 2 · -(으)ㄹ", learnerTamil="இலக்கணம் 2 · -(으)ㄹ"),
    [
        block("future-noun-modifier-grammar", "grammar", text("-(으)ㄹ", "Grammar 2 · -(으)ㄹ", learnerTamil="பெயர்ச்சொல்லை எதிர்காலச் செயலால் விவரிக்கும் -(으)ㄹ"), 6, 61,
            illustration=illustration("grammar/future-noun-modifier-pattern.webp", "Printed -(으)ㄹ noun-modifier explanation, conjugation table, and examples."),
            paragraphs=[
                text("‘-(으)ㄹ’은 동사, 형용사에 붙어 뒤에 오는 명사를 꾸며 주면서 어떤 일이 앞으로 일어날 일임을 나타내거나 일어나지 않은 일에 대한 추측, 의도의 의미를 나타낸다.", "‘-(으)ㄹ’ is attached to verbs and adjectives to modify the following noun. It indicates that the action or event will happen in the future, or suggests speculation or intention about an event that has not yet occurred.", learnerTamil="‘-(으)ㄹ’ என்பது வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து அடுத்துவரும் பெயர்ச்சொல்லை விவரிக்கும். இது எதிர்காலச் செயல், ஊகம் அல்லது இன்னும் நிகழாத ஒன்றின் நோக்கத்தைக் குறிக்கும்."),
                text("받침 ○: -을 · 담다 → 담을 · 받침 ×, 받침 ‘ㄹ’: -ㄹ · 주다 → 줄 · 만들다 → 만들", learnerEnglish="Stems with a final consonant take -을; stems without a final consonant, or ending in ㄹ, take -ㄹ.", learnerTamil="இறுதி மெய்யெழுத்து உள்ள வேருடன் -을; மெய்யெழுத்து இல்லாத அல்லது ㄹ-இல் முடியும் வேருடன் -ㄹ சேர்க்கப்படுகிறது."),
            ],
            examples=[
                text("제품을 담을 상자가 필요해요.", learnerEnglish="We need a box to put the products in.", learnerTamil="பொருட்களை வைக்க ஒரு பெட்டி தேவை."),
                text("작업에 사용할 공구를 가져오세요.", learnerEnglish="Please bring the tools to use for the work.", learnerTamil="வேலைக்குப் பயன்படுத்த வேண்டிய கருவிகளைக் கொண்டு வாருங்கள்."),
                text("동생과 같이 살 집을 찾고 있어요.", learnerEnglish="I’m looking for a house to live in with my younger sibling.", learnerTamil="என் இளைய உடன்பிறப்புடன் வாழ ஒரு வீட்டைத் தேடுகிறேன்."),
            ]),
        block("future-noun-modifier-dialogue-practice", "activity", text("알맞은 것을 골라 [보기]와 같이 대화를 완성하세요.", "Complete the conversations with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."), 6, 61,
            examples=[text("가: 자재 창고 담당자가 바뀐다고 해요. 나: 맞아요. 내일부터 창고를 관리할 담당자는 마두 씨예요.", learnerEnglish="A: They say the person in charge of the materials warehouse is changing. B: That’s right. The person who will manage the warehouse from tomorrow is Madhu.", learnerTamil="அ: பொருட்கள் கிடங்கின் பொறுப்பாளர் மாறுவதாகச் சொல்கிறார்கள். ஆ: சரி. நாளை முதல் கிடங்கை நிர்வகிக்கும் பொறுப்பாளர் மாது." )],
            activities=[activity("future-noun-modifier-dialogue-completion", "open-response",
                text("Complete the conversations with the correct options as shown in the example.", learnerTamil="எடுத்துக்காட்டைப் போல பொருத்தமானதைத் தேர்ந்தெடுத்து உரையாடல்களை நிறைவு செய்யுங்கள்."),
                prompt_items=[text("관리하다"), text("닦다"), text("덮다"), text("옮기다")],
                questions=[
                    question("future-dialogue-1", text("(1)"), stimulus=[text("가: 곧 비가 올 것 같아요."), text("나: 빨리 자재를 __________________ 덮개를 가져옵시다.")]),
                    question("future-dialogue-2", text("(2)"), stimulus=[text("가: 이 자재들을 창고에 보관해야 돼요."), text("나: 그럼 자재를 창고로 __________________ 사람들을 데려올게요.")]),
                    question("future-dialogue-3", text("(3)"), stimulus=[text("가: 작업대가 너무 지저분하네요."), text("나: 제가 작업대를 __________________ 걸레를 가져올게요.")]),
                ],
                note="The source example and four-option word bank are preserved; all three dialogue blanks remain unanswered.",
                illustration_obj=illustration("grammar/future-noun-modifier-dialogue-practice.webp", "Printed page 61 -(으)ㄹ dialogue-completion practice with one example and three unanswered prompts."))]),
        block("future-noun-modifier-text-practice", "activity", text("그림을 보고 글을 완성하세요.", "Look at the picture and complete the text.", learnerTamil="படத்தைப் பார்த்து உரையை நிறைவு செய்யுங்கள்."), 6, 61,
            paragraphs=[text("우리가 일하는 작업장이니까 깨끗하게 청소합시다.", learnerEnglish="Let’s keep the workplace where we work clean.", learnerTamil="நாம் வேலை செய்யும் பணியிடம் என்பதால் சுத்தமாகச் சுத்தம் செய்வோம்.")],
            activities=[activity("future-noun-modifier-text-completion", "open-response",
                text("Look at the picture and complete the text.", learnerTamil="படத்தைப் பார்த்து உரையை நிறைவு செய்யுங்கள்."),
                prompt_items=[
                    text("금요일에 작업장 청소를 할 거예요."),
                    text("닛차난: 작업 도구를 정리하다"),
                    text("아궁: 유리창을 닦다"),
                    text("아미나: 쓰레기를 버리다"),
                    text("마두: 바닥을 쓸다"),
                ],
                questions=[
                    question("future-text-1", text("작업 도구를 (1) __________________ 사람은 닛차난 씨예요.")),
                    question("future-text-2", text("유리창을 (2) __________________ 사람은 아궁 씨예요.")),
                    question("future-text-3", text("쓰레기를 (3) __________________ 사람은 아미나 씨예요.")),
                    question("future-text-4", text("그리고 바닥을 (4) __________________ 사람은 마두 씨예요.")),
                ],
                note="The posted Friday cleaning assignments are transcribed; all four -(으)ㄹ responses remain blank.",
                illustration_obj=illustration("grammar/future-noun-modifier-text-practice.webp", "Printed page 61 Friday cleaning assignment board with four unanswered text-completion blanks."))]),
    ]))

pages.append(page(7, 62,
    text("대화 2 · 창고 관리", "Conversation 2 · Warehouse Management", learnerTamil="உரையாடல் 2 · கிடங்கு மேலாண்மை"),
    [
        block("warehouse-management-conversation", "conversation", text("대화 2", "Conversation 2", learnerTamil="உரையாடல் 2"), 7, 62,
            illustration=illustration("conversation/warehouse-management-dialogue.webp", "Printed conversation between Agung and the department manager about warehouse duties."),
            audio={"track": 200, "status": "unavailable", "note": unavailable_audio.format(track=200)},
            dialogue=[
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("안녕하세요? 내일부터 창고 관리를 담당할 아궁이라고 합니다.", "Hello, I’m Agung, and I will be in charge of managing the warehouse starting tomorrow.", learnerTamil="வணக்கம். நாளை முதல் கிடங்கு மேலாண்மைக்குப் பொறுப்பாக இருக்கும் அகுங் நான்.")]},
                {"speaker": "부장님", "speakerEnglish": "Department manager", "lines": [text("반갑습니다. 창고 관리를 해 봤어요?", "Nice to meet you. Have you ever managed a warehouse before?", learnerTamil="சந்தித்ததில் மகிழ்ச்சி. முன்பு கிடங்கை நிர்வகித்திருக்கிறீர்களா?")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("아니요, 안 해 봤지만 열심히 하겠습니다.", "No, I haven’t, but I’ll work hard.", learnerTamil="இல்லை, முன்பு செய்ததில்லை; ஆனால் கடினமாக உழைப்பேன்.")]},
                {"speaker": "부장님", "speakerEnglish": "Department manager", "lines": [text("창고 관리에서는 재고를 파악하는 게 중요해요. 그리고 냉동 창고는 적정 온도를 유지하는 게 아주 중요하고요.", "Checking inventory is important in warehouse management. And maintaining the proper temperature in the freezer warehouse is also very important.", learnerTamil="கிடங்கு மேலாண்மையில் இருப்புச் சரக்குகளைச் சரிபார்ப்பது முக்கியம். உறைவிப்புக் கிடங்கில் உரிய வெப்பநிலையைப் பராமரிப்பதும் மிகவும் முக்கியம்.")]},
                {"speaker": "아궁", "speakerEnglish": "Agung", "lines": [text("네, 알겠습니다.", "Yes, understood.", learnerTamil="சரி, புரிந்துகொண்டேன்.")]},
                {"speaker": "부장님", "speakerEnglish": "Department manager", "lines": [text("내일 창고로 들어올 물건이 많아요. 잘 정리해 주세요. 앞으로 잘 부탁해요.", "There will be a lot of goods arriving at the warehouse tomorrow. Please organize them well. I look forward to working with you.", learnerTamil="நாளை கிடங்கிற்கு நிறைய பொருட்கள் வரும். அவற்றை நன்றாக ஒழுங்குபடுத்துங்கள். இனி உங்களுடன் நன்றாகப் பணியாற்ற விரும்புகிறேன்.")]},
            ]),
        block("warehouse-management-comprehension", "activity", text("대답해 봐요!", "ANSWER ME!", learnerTamil="பதிலளியுங்கள்!"), 7, 62,
            activities=[activity("warehouse-management-answer-me", "open-response",
                text("Answer the questions using the conversation.", learnerTamil="உரையாடலை அடிப்படையாகக் கொண்டு வினாக்களுக்கு பதிலளியுங்கள்."),
                questions=[
                    question("warehouse-question-1", text("① 아궁 씨는 내일부터 무슨 일을 할 거예요?", "What will Agung do starting tomorrow?", learnerTamil="நாளை முதல் அகுங் என்ன வேலை செய்யப் போகிறார்?")),
                    question("warehouse-question-2", text("② 냉동 창고를 관리할 때 중요한 것이 뭐예요?", "What is important when managing the freezer warehouse?", learnerTamil="உறைவிப்புக் கிடங்கை நிர்வகிக்கும்போது எது முக்கியம்?")),
                ],
                note="The two printed comprehension questions remain unanswered.",
                illustration_obj=illustration("practice/warehouse-management-answer-me.webp", "Printed page 62 Answer Me box with two unanswered conversation questions."))]),
        block("warehouse-management-speaking", "activity", text("제시된 표현을 활용하여 대화해 보세요.", "Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்."), 7, 62,
            examples=[text("가: 이건 뭐예요? 나: 작업장에서 사용할 물건이에요. 가: 이건 물류 창고에 보관해야 돼요. 나: 그럼 제가 옮겨 놓을게요.", learnerEnglish="A: What is this? B: It’s something to use at the workplace. A: This needs to be stored in the logistics warehouse. B: Then I’ll move it there.", learnerTamil="அ: இது என்ன? ஆ: இது பணியிடத்தில் பயன்படுத்த வேண்டிய பொருள். அ: இதை சரக்குக் கிடங்கில் சேமிக்க வேண்டும். ஆ: அப்படியானால் நான் இதை அங்கே நகர்த்தி வைக்கிறேன்.")],
            activities=[activity("warehouse-management-speaking-cues", "speaking",
                text("Practice speaking using the provided expressions.", learnerTamil="கொடுக்கப்பட்ட சொற்றொடர்களைப் பயன்படுத்திப் பேசிப் பயிற்சி செய்யுங்கள்."),
                prompt_items=[
                    text("작업장에서 사용하다 · 물건 · 물류 창고에 보관하다"),
                    text("구내식당에서 쓰다 · 음식 재료 · 냉장 창고에 저장하다"),
                ],
                note="The printed sample dialogue and two expression sets are preserved; no additional responses are supplied.",
                illustration_obj=illustration("practice/warehouse-management-speaking.webp", "Printed page 62 warehouse speaking practice with two expression sets and a source example."))]),
        block("useful-expression-agreement", "useful-expression", text("유용한 표현", "USEFUL EXPRESSION", learnerTamil="பயனுள்ள சொற்றொடர்"), 7, 62,
            illustration=illustration("useful-expression/i-think-so-too.webp", "Printed useful expression 제 생각에도 그래요 and its example."),
            audio={"track": 201, "status": "unavailable", "note": unavailable_audio.format(track=201)},
            examples=[
                text("제 생각에도 그래요.", "I think so too.", learnerTamil="எனக்கும் அதே எண்ணம்தான்."),
                text("가: 회식도 회사 생활에서 중요한 일인 것 같아요. 나: 제 생각에도 그래요.", "A: Company dinners seem to be an important part of work life. B: I think so too.", learnerTamil="அ: நிறுவன இரவு விருந்துகளும் வேலை வாழ்க்கையில் முக்கியமானவை என நினைக்கிறேன். ஆ: எனக்கும் அதே எண்ணம்தான்."),
            ]),
    ]))

pages.append(page(8, 63,
    text("한국의 산업 구조", "Korea’s Industry Structure", learnerTamil="கொரியாவின் தொழில் அமைப்பு"),
    [
        block("koreas-industry-structure", "culture", text("한국의 산업 구조", "Korea’s Industry Structure", learnerTamil="கொரியாவின் தொழில் அமைப்பு"), 8, 63,
            illustration=illustration("culture/koreas-industry-structure.webp", "Printed bilingual culture article about Korea’s industrial structure, with an image of warehouse automation."),
            paragraphs=[
                text("한국의 산업 구조는 기술 혁신과 글로벌화에 따라 지속적으로 변화하고 있습니다. 과거에는 농업과 경공업 중심의 산업 구조였지만, 현재는 제조업과 서비스업 등 고부가가치 산업의 비중이 높아졌습니다.", "Korea’s industrial structure has been continuously changing with technological innovation and globalization. In the past, it was centered around agriculture and light industries, but now the proportion of high value-added industries such as manufacturing and services has increased.", learnerTamil="தொழில்நுட்பப் புதுமையும் உலகமயமாக்கலும் காரணமாக கொரியாவின் தொழில் அமைப்பு தொடர்ந்து மாறி வருகிறது. முன்பு வேளாண்மையும் இலகுத் தொழில்களும் முதன்மையாக இருந்தன; இப்போது உற்பத்தி மற்றும் சேவை போன்ற அதிக மதிப்புக் கூட்டும் தொழில்களின் பங்கு உயர்ந்துள்ளது."),
                text("농업, 어업, 임업 등의 1차 산업은 한국의 전체 GDP에서 차지하는 비중이 상대적으로 낮지만, 국민의 기본생활에 필요한 농산물, 수산물, 임산물 등의 생산에서 여전히 중요한 역할을 하고 있습니다.", "Primary industries such as agriculture, fishing, and forestry account for a relatively small portion of Korea’s total GDP, but they still play an important role in the production of agricultural, marine, and forestry products essential for people’s basic livelihoods.", learnerTamil="வேளாண்மை, மீன்பிடி, வனத்துறை போன்ற முதன்மைத் தொழில்கள் கொரியாவின் மொத்த உள்நாட்டு உற்பத்தியில் ஒப்பீட்டளவில் குறைந்த பங்கைக் கொண்டுள்ளன. இருப்பினும் மக்களின் அடிப்படை வாழ்விற்கு தேவையான வேளாண், கடல் மற்றும் வனப் பொருட்களின் உற்பத்தியில் அவை இன்னும் முக்கிய பங்கு வகிக்கின்றன."),
                text("현재 한국은 전자, 자동차, 조선, 화학 산업 등에서 세계적인 경쟁력을 가지고 있습니다. 특히 삼성, 현대, LG와 같은 대기업들이 글로벌 시장에서 중요한 위치를 차지하고 있습니다. 또한 IT와 소프트웨어 산업의 발전을 바탕으로 금융, 교육, 의료, 관광 등의 서비스 산업이 한국의 디지털 경제 발전을 이끌고 있습니다. 그리고 한국의 K-pop, 드라마, 영화 등의 세계적 인기에 힘입어 문화 콘텐츠 산업도 큰 주목을 받고 있습니다.", "Currently, Korea has global competitiveness in industries such as electronics, automobiles, shipbuilding, and chemicals. In particular, large corporations like Samsung, Hyundai, and LG hold significant positions in the global market. Additionally, based on the development of the IT and software industries, service industries such as finance, education, healthcare, and tourism are driving the growth of Korea’s digital economy. Moreover, the cultural content industry is gaining great attention, fueled by the worldwide popularity of K-pop, dramas, and films.", learnerTamil="தற்போது மின்னணுவியல், வாகனங்கள், கப்பல் கட்டுதல், இரசாயனத் தொழில் போன்ற துறைகளில் கொரியா உலகளாவிய போட்டித்திறன் கொண்டுள்ளது. சாம்சங், ஹூண்டாய், எல்ஜி போன்ற பெரிய நிறுவனங்கள் உலகச் சந்தையில் முக்கிய இடம் வகிக்கின்றன. தகவல் தொழில்நுட்பம் மற்றும் மென்பொருள் வளர்ச்சியால் நிதி, கல்வி, சுகாதாரம், சுற்றுலா போன்ற சேவைத்துறைகள் டிஜிட்டல் பொருளாதார வளர்ச்சியை முன்னெடுக்கின்றன. கே-பாப், நாடகங்கள், திரைப்படங்களின் உலகளாவிய பிரபலத்தால் கலாச்சார உள்ளடக்கத் துறையும் கவனம் பெறுகிறது."),
                text("최근에는 4차 산업 혁명 시대를 대비하여 인공지능, 빅데이터, 자율주행차, 로봇 등의 기술 개발에 많은 투자를 하고 있으며, 이를 통해 새로운 성장 동력을 찾고자 노력하고 있습니다. 이러한 산업 구조의 변화는 한국 경제의 국제 경쟁력을 높이는 데 기여하고 있습니다.", "Recently, significant investments have been made in the development of technologies such as artificial intelligence, big data, autonomous vehicles, and robotics in preparation for the Fourth Industrial Revolution. Through these efforts, Korea is making efforts to find new growth engines. These changes in the industrial structure are contributing to enhancing the international competitiveness of the Korean economy.", learnerTamil="நான்காவது தொழில்துறைப் புரட்சிக்குத் தயாராக செயற்கை நுண்ணறிவு, பெரிய தரவு, தானியங்கி வாகனங்கள், ரோபோக்கள் போன்ற தொழில்நுட்பங்களை உருவாக்க அண்மையில் பெரும் முதலீடுகள் செய்யப்பட்டுள்ளன. இதன் மூலம் புதிய வளர்ச்சி இயக்கிகளைத் தேடுகின்றனர். தொழில் அமைப்பின் இம்மாற்றங்கள் கொரியப் பொருளாதாரத்தின் சர்வதேசப் போட்டித்திறனை உயர்த்த உதவுகின்றன."),
            ]),
        block("industry-structure-self-assessment", "self-assessment", text("확인해요", "self assessment", learnerTamil="சுய மதிப்பீடு"), 8, 63,
            source_note="All three printed self-assessment checkboxes are unmarked in the source.",
            illustration=illustration("practice/self-assessment.webp", "Printed page 63 self-assessment statements with all three checkboxes unmarked."),
            selfAssessmentIds=["talk-workplace-environment", "ask-about-warehouse", "suggest-actions"],
            paragraphs=[
                text("작업장의 환경 관리에 대해 말할 수 있다.", "I can talk about managing the workplace environment.", learnerTamil="பணியிடச் சூழல் மேலாண்மை பற்றி பேச முடியும்."),
                text("자재 창고 관리에 대해 묻고 대답할 수 있다.", "I can ask and answer questions about warehouse management.", learnerTamil="கிடங்கு மேலாண்மை பற்றி கேள்வி கேட்டு பதிலளிக்க முடியும்."),
                text("행동을 제안하는 표현을 사용할 수 있다.", "I can use expressions to suggest actions.", learnerTamil="செயல்களை முன்மொழியும் சொற்றொடர்களைப் பயன்படுத்த முடியும்."),
            ]),
    ]))

reading_questions = [
    question("reading-question-1",
        text("1. 다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-1-option-1", english="① A person wiping a workbench.", tamil="① ஒருவர் வேலை மேசையைத் துடைக்கிறார்."),
            option("reading-question-1-option-2", english="② A person carrying boxes.", tamil="② ஒருவர் பெட்டிகளைச் சுமக்கிறார்."),
            option("reading-question-1-option-3", english="③ A worker inspecting goods in a warehouse.", tamil="③ ஒரு தொழிலாளர் கிடங்கில் பொருட்களைச் சரிபார்க்கிறார்."),
            option("reading-question-1-option-4", english="④ A person covering a stack of materials.", tamil="④ ஒருவர் பொருட்களின் குவியலை மூடுகிறார்."),
        ],
        stimulus=[text("덮개를 덮고 있습니다.", learnerEnglish="Someone is covering the materials with a cover.", learnerTamil="ஒருவர் பொருட்களின் மீது மூடியைப் போடுகிறார்.")]),
    question("reading-question-2",
        text("2. 빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-2-option-1", "① 걸레", "① துடைப்புத் துணி"),
            option("reading-question-2-option-2", "② 빗자루", "② விளக்குமாறு"),
            option("reading-question-2-option-3", "③ 쓰레기", "③ குப்பை"),
            option("reading-question-2-option-4", "④ 쓰레받기", "④ குப்பை அள்ளும் தட்டு"),
        ],
        stimulus=[text("작업장이 엉망입니다. __________로 바닥을 쓸어야겠습니다.", learnerEnglish="The workplace is a mess. I should sweep the floor with a __________.", learnerTamil="பணியிடம் ஒழுங்கில்லாமல் உள்ளது. __________ கொண்டு தரையைப் பெருக்க வேண்டும்.")]),
    question("reading-question-3",
        text("3. 빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="Choose the most appropriate word for the blank.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-3-option-1", "① 열고", "① திறந்து"),
            option("reading-question-3-option-2", "② 닫고", "② மூடி"),
            option("reading-question-3-option-3", "③ 잠그고", "③ பூட்டி"),
            option("reading-question-3-option-4", "④ 두드리고", "④ தட்டி"),
        ],
        stimulus=[text("작업장에 냄새가 심합니다. 창문을 __________ 환기를 합시다.", learnerEnglish="The workplace smells bad. Let’s __________ the window and ventilate.", learnerTamil="பணியிடத்தில் துர்நாற்றம் அதிகம். ஜன்னலை __________ காற்றோட்டம் ஏற்படுத்துவோம்.")]),
    question("reading-question-4",
        text("4. 빈칸에 들어갈 알맞은 표현을 골라 문장을 완성하십시오.", learnerEnglish="Choose the appropriate expression for the blank and complete the sentence.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுத்து வாக்கியத்தை நிறைவு செய்யுங்கள்."),
        options=[
            option("reading-question-4-option-1", "① 물품을 판매하는 것입니다", "① பொருட்களை விற்பதாகும்"),
            option("reading-question-4-option-2", "② 온도를 유지하는 것입니다", "② வெப்பநிலையைப் பராமரிப்பதாகும்"),
            option("reading-question-4-option-3", "③ 재고를 파악하는 것입니다", "③ இருப்புச் சரக்குகளைச் சரிபார்ப்பதாகும்"),
            option("reading-question-4-option-4", "④ 자재를 운반하는 것입니다", "④ பொருட்களை எடுத்துச் செல்வதாகும்"),
        ],
        stimulus=[text("자재 창고에는 많은 물품이 들어오고 나갑니다. 그래서 매일 물품을 세어서 맞는지 확인해야 합니다. 자재 창고 관리에서 가장 중요한 일은 ________________________________.", learnerEnglish="Many goods enter and leave the materials warehouse. Therefore, the goods should be counted each day to check that the numbers are correct. The most important task in materials-warehouse management is ________________________________.", learnerTamil="பொருட்கள் கிடங்கிற்கு நிறைய பொருட்கள் வந்து செல்கின்றன. ஆகவே தினமும் அவற்றை எண்ணி சரியாக உள்ளனவா எனச் சரிபார்க்க வேண்டும். கிடங்கு மேலாண்மையில் மிக முக்கியமான பணி ________________________________. ")]),
    question("reading-question-5",
        text("5. 다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("reading-question-5-option-1", "① 과거 한국의 산업 구조는 금융, 교육, 의료 중심이었습니다.", "① முன்பு கொரியத் தொழில் அமைப்பு நிதி, கல்வி, மருத்துவத்தை மையமாகக் கொண்டிருந்தது."),
            option("reading-question-5-option-2", "② 한국의 금융, 교육, 의료 산업은 아직 발전하지 못하였습니다.", "② கொரியாவின் நிதி, கல்வி, மருத்துவத் தொழில்கள் இன்னும் வளர்ச்சியடையவில்லை."),
            option("reading-question-5-option-3", "③ 한국의 농업과 경공업은 세계적인 경쟁력을 가지고 있습니다.", "③ கொரியாவின் வேளாண்மையும் இலகுத் தொழிலும் உலகளாவிய போட்டித்திறன் கொண்டவை."),
            option("reading-question-5-option-4", "④ 한국의 K-pop과 드라마는 세계적으로 인기를 얻고 있습니다.", "④ கொரியாவின் கே-பாப் மற்றும் நாடகங்கள் உலகளாவிய பிரபலத்தைப் பெற்றுள்ளன."),
        ],
        stimulus=[text("한국의 산업 구조는 과거에는 농업과 경공업 중심이었지만 현재는 전자, 자동차, 조선 등에서 세계적인 경쟁력을 가지고 있습니다. 또한 IT와 소프트웨어 산업의 발전을 바탕으로 금융, 교육, 의료, 관광 등의 서비스 산업이 한국의 디지털 경제 발전을 이끌고 있습니다. 그리고 한국의 K-pop, 드라마, 영화 등의 세계적 인기에 힘입어 문화 콘텐츠 산업도 큰 주목을 받고 있습니다.", learnerEnglish="Korea’s industrial structure was formerly centered on agriculture and light industries, but today it has global competitiveness in electronics, automobiles, shipbuilding, and other fields. The development of IT and software is also driving service industries such as finance, education, healthcare, and tourism, and thus Korea’s digital economy. The worldwide popularity of Korean K-pop, dramas, and films has also brought significant attention to the cultural-content industry.", learnerTamil="முன்பு கொரியாவின் தொழில் அமைப்பு வேளாண்மை மற்றும் இலகுத் தொழில்களை மையமாகக் கொண்டிருந்தது; தற்போது மின்னணுவியல், வாகனங்கள், கப்பல் கட்டுதல் போன்ற துறைகளில் உலகளாவிய போட்டித்திறன் உள்ளது. தகவல் தொழில்நுட்பம் மற்றும் மென்பொருள் வளர்ச்சியால் நிதி, கல்வி, மருத்துவம், சுற்றுலா போன்ற சேவைத்துறைகள் டிஜிட்டல் பொருளாதார வளர்ச்சியை முன்னெடுக்கின்றன. கொரிய கே-பாப், நாடகங்கள், திரைப்படங்களின் உலகளாவிய புகழால் கலாச்சார உள்ளடக்கத் துறையும் கவனம் பெறுகிறது.")]),
]
pages.append(page(9, 64,
    text("읽기 · EPS-TOPIK", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"),
    [
        block("eps-topik-reading", "reading", text("읽기", "READING · EPS-TOPIK", learnerTamil="வாசிப்பு · EPS-TOPIK"), 9, 64,
            illustration=illustration("reading/eps-topik-reading.webp", "Printed EPS-TOPIK reading page with all five questions, picture choices, options, and passage; no answer is marked."),
            paragraphs=[
                text("다음 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Choose the picture related to the following statement.", learnerTamil="பின்வரும் கூற்றுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("[2~3] 빈칸에 들어갈 가장 알맞은 것을 고르십시오.", learnerEnglish="[Questions 2–3] Choose the most appropriate word for each blank.", learnerTamil="[வினாக்கள் 2–3] ஒவ்வொரு காலியிடத்திற்கும் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்."),
                text("빈칸에 들어갈 알맞은 표현을 골라 문장을 완성하십시오.", learnerEnglish="Choose the appropriate expression for the blank and complete the sentence.", learnerTamil="காலியிடத்திற்குப் பொருத்தமான சொற்றொடரைத் தேர்ந்தெடுத்து வாக்கியத்தை நிறைவு செய்யுங்கள்."),
                text("다음 글을 읽고 내용과 같은 것을 고르십시오.", learnerEnglish="Read the passage and choose the statement that matches it.", learnerTamil="பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-reading-questions", "select-one",
                text("Review the five printed reading questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=reading_questions,
                note="All five printed reading questions remain unanswered. The four picture choices for question 1 are retained in the source image; no option is selected.")]),
    ]))

listening_questions = [
    question("listening-question-1",
        text("1. 다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்டதுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-1-option-1", english="① A worker wiping the floor with a mop.", tamil="① ஒரு தொழிலாளர் துடைப்பத்தால் தரையைத் துடைக்கிறார்."),
            option("listening-question-1-option-2", english="② A worker sorting waste into bins.", tamil="② ஒரு தொழிலாளர் குப்பையைத் தொட்டிகளில் வகைப்படுத்துகிறார்."),
            option("listening-question-1-option-3", english="③ A person opening a window.", tamil="③ ஒருவர் ஜன்னலைத் திறக்கிறார்."),
            option("listening-question-1-option-4", english="④ A worker stacking boxes.", tamil="④ ஒரு தொழிலாளர் பெட்டிகளை அடுக்குகிறார்."),
        ]),
    question("listening-question-2",
        text("2. 다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the appropriate answer to the question.", learnerTamil="கேட்டு, வினாவிற்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-2-option-1", "① 네, 아주 조용해요.", "① ஆம், மிகவும் அமைதியாக இருக்கிறது."),
            option("listening-question-2-option-2", "② 네, 냄새가 심해요.", "② ஆம், துர்நாற்றம் அதிகம்."),
            option("listening-question-2-option-3", "③ 아니요, 시끄럽지 않아요.", "③ இல்லை, சத்தமாக இல்லை."),
            option("listening-question-2-option-4", "④ 아니요, 쾌적하지 않아요.", "④ இல்லை, இனிமையான சூழல் இல்லை."),
        ]),
    question("listening-question-3",
        text("3. 두 사람은 무엇에 대해 말하고 있습니까?", learnerEnglish="What are the two people talking about?", learnerTamil="இருவரும் எதைப் பற்றி பேசுகிறார்கள்?"),
        options=[
            option("listening-question-3-option-1", "① 업무 변경", "① வேலை மாற்றம்"),
            option("listening-question-3-option-2", "② 주의 사항", "② கவனிக்க வேண்டியவை"),
            option("listening-question-3-option-3", "③ 작업 순서", "③ வேலை வரிசை"),
            option("listening-question-3-option-4", "④ 정리 정돈", "④ ஒழுங்குபடுத்துதல்"),
        ]),
    question("listening-question-4",
        text("4. 다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
        options=[
            option("listening-question-4-option-1", "① 사람들을 불러서 옮기겠습니다.", "① ஆட்களை அழைத்து நகர்த்துவேன்."),
            option("listening-question-4-option-2", "② 오염되지 않도록 주의하겠습니다.", "② மாசுபடாதபடி கவனமாக இருப்பேன்."),
            option("listening-question-4-option-3", "③ 작동이 잘 되는지 점검하겠습니다.", "③ சரியாக இயங்குகிறதா எனச் சரிபார்ப்பேன்."),
            option("listening-question-4-option-4", "④ 크기별로 분류해서 포장하겠습니다.", "④ அளவின்படி வகைப்படுத்திப் பொதியிடுவேன்."),
        ]),
    question("listening-question-5",
        text("5. 다음 중 들은 내용과 같은 것은 무엇입니까?", learnerEnglish="Which statement matches what you heard?", learnerTamil="கேட்ட தகவலுடன் பொருந்தும் கூற்று எது?"),
        options=[
            option("listening-question-5-option-1", "① 남자는 어제 늦게 퇴근했습니다.", "① ஆண் நேற்று தாமதமாக வேலை முடித்துச் சென்றார்."),
            option("listening-question-5-option-2", "② 여자는 청소 도구를 가져올 것입니다.", "② பெண் சுத்தம் செய்யும் கருவிகளைக் கொண்டு வருவார்."),
            option("listening-question-5-option-3", "③ 작업장이 깨끗하게 청소되어 있습니다.", "③ பணியிடம் சுத்தமாகத் துப்புரவு செய்யப்பட்டுள்ளது."),
            option("listening-question-5-option-4", "④ 두 사람은 오늘 페인트 작업을 할 것입니다.", "④ இருவரும் இன்று வண்ணம் பூசும் வேலையைச் செய்வார்கள்."),
        ]),
]

listening_script = [
    text("1. 여: 작업장 청소 좀 해야겠어요. 남: 그럼 저는 바닥을 닦을게요.", learnerEnglish="1. Woman: We should clean the workplace. Man: Then I’ll mop the floor.", learnerTamil="1. பெண்: பணியிடத்தைச் சுத்தம் செய்ய வேண்டும். ஆண்: அப்படியானால் நான் தரையைத் துடைக்கிறேன்."),
    text("2. 여: 작업장 소음이 심해요?", learnerEnglish="2. Woman: Is the workplace noisy?", learnerTamil="2. பெண்: பணியிடத்தில் சத்தம் அதிகமாக இருக்கிறதா?"),
    text("3. 남: 왜 온도를 자주 확인하세요? 여: 식품 창고는 온도 유지가 중요해요. 온도가 올라가면 안 되니까 자주 확인해야 돼요.", learnerEnglish="3. Man: Why do you check the temperature so often? Woman: Maintaining the temperature is important in a food warehouse. The temperature must not rise, so it needs to be checked often.", learnerTamil="3. ஆண்: ஏன் வெப்பநிலையை அடிக்கடி சரிபார்க்கிறீர்கள்? பெண்: உணவுக் கிடங்கில் வெப்பநிலையைப் பராமரிப்பது முக்கியம். வெப்பநிலை உயரக் கூடாது என்பதால் அடிக்கடி சரிபார்க்க வேண்டும்."),
    text("4. 남: 이 자재들은 밖에 두면 안 돼요. 창고에 보관해야 돼요.", learnerEnglish="4. Man: These materials must not be left outside. They need to be stored in the warehouse.", learnerTamil="4. ஆண்: இந்தப் பொருட்களை வெளியே வைக்கக் கூடாது. கிடங்கில் சேமிக்க வேண்டும்."),
    text("5. 여: 작업장이 엉망이네요. 냄새도 많이 나고요. 남: 어제 페인트 작업을 했거든요. 너무 늦어서 청소를 못 하고 퇴근했어요. 여: 일 시작하기 전에 환기부터 해야겠어요. 아궁 씨는 청소 도구 좀 가져오세요.", learnerEnglish="5. Woman: The workplace is a mess. It smells bad too. Man: We painted yesterday. It was too late, so I left work without cleaning. Woman: We should ventilate before starting work. Agung, please bring the cleaning tools.", learnerTamil="5. பெண்: பணியிடம் மிகவும் ஒழுங்கில்லாமல் இருக்கிறது. துர்நாற்றமும் அதிகம். ஆண்: நேற்று வண்ணம் பூசினோம். மிகவும் தாமதமாகிவிட்டதால் சுத்தம் செய்யாமல் வேலை முடிந்து சென்றேன். பெண்: வேலையைத் தொடங்குவதற்கு முன் முதலில் காற்றோட்டம் ஏற்படுத்த வேண்டும். அகுங், சுத்தம் செய்யும் கருவிகளைக் கொண்டு வாருங்கள்."),
]
pages.append(page(10, 65,
    text("듣기 · EPS-TOPIK", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"),
    [
        block("eps-topik-listening", "listening", text("듣기", "LISTENING · EPS-TOPIK", learnerTamil="கேட்டல் · EPS-TOPIK"), 10, 65,
            illustration=illustration("listening/eps-topik-listening.webp", "Printed EPS-TOPIK listening page with all five questions, picture choices, and text options; none is marked."),
            audio={"track": 202, "status": "unavailable", "note": unavailable_audio.format(track=202)},
            paragraphs=[
                text("다음을 듣고 들은 내용과 관계있는 그림을 고르십시오.", learnerEnglish="Listen and choose the picture related to what you heard.", learnerTamil="கேட்டதுடன் தொடர்புடைய படத்தைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 물음에 알맞은 대답을 고르십시오.", learnerEnglish="Listen and choose the appropriate answer to the question.", learnerTamil="கேட்டு, வினாவிற்குப் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்."),
                text("다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.", learnerEnglish="Listen and choose the most appropriate continuation.", learnerTamil="கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்."),
            ],
            activities=[activity("eps-topik-listening-questions", "select-one",
                text("Review the five printed listening questions and choices.", learnerTamil="அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்."),
                questions=listening_questions,
                note="All five printed listening questions remain unanswered. The picture choices for question 1 are retained in the source image. Track 202 is unavailable; no answer or substitute recording is provided.")]),
        block("printed-listening-script", "listening", text("듣기지문", learnerEnglish="Printed listening script", learnerTamil="அச்சிடப்பட்ட கேட்புப் பகுதி உரை"), 10, 65,
            source_note="The source page prints a five-item listening script beneath the questions. The script is transcribed here; no playable source recording was supplied.",
            illustration=illustration("listening/printed-listening-script.webp", "Printed listening script for all five EPS-TOPIK listening items on page 65."),
            paragraphs=listening_script),
    ]))

limitations = chapter_content["source"]["limitations"]
book = {
    "chapter": 35,
    "sourceFile": "35.pdf (user-provided source)",
    "verificationStatus": "verified",
    "reviewedAt": REVIEWED_AT,
    "verificationNote": "All ten supplied PDF pages were rendered and visually reviewed. PDF pages 1–10 map in order to printed pages 56–65. The sidecar preserves the chapter opening and objectives, both vocabulary spreads and their related-word strips, both grammar lessons and unanswered exercises, both conversations, pronunciation, speaking practice, the useful expression, Korea’s industry-structure article, the three unmarked self-assessment statements, all five reading questions, all five listening questions, and all five printed listening-script items. Tracks 198–202 are marked unavailable because playable recordings were not supplied; no textbook recording is invented or replaced.",
    "limitations": limitations,
    "pages": pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / "chapter-35.json").write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(CHAPTER_DIR / "chapter-35-book.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote chapter-35.json with {len(vocabulary)} vocabulary entries and chapter-35-book.json with {len(pages)} pages / {sum(len(p['blocks']) for p in pages)} source blocks.")
