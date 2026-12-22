"""Regenerate the Chapter 33 chapter data and source-book sidecar.

Run from any working directory with Python and Pillow installed. The source
image crops are kept under public/images/chapter-33/; this script writes the
corresponding JSON files under src/data/chapters/.
"""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'
ASSETS = PUBLIC / 'images' / 'chapter-33'
CHAPTER_DIR = ROOT / 'src' / 'data' / 'chapters'


def txt(korean=None, sourceEnglish=None, learnerEnglish=None, learnerTamil=None):
    # A few source activity helpers are naturally drafted with Tamil as the third
    # positional translation; normalize those to the correctly named field.
    tamil_chars = lambda value: isinstance(value, str) and any('\u0b80' <= ch <= '\u0bff' for ch in value)
    if tamil_chars(learnerEnglish) and (learnerTamil is None or learnerTamil == learnerEnglish):
        learnerTamil = learnerEnglish
        learnerEnglish = None
    return {k: v for k, v in {
        'korean': korean,
        'sourceEnglish': sourceEnglish,
        'learnerEnglish': learnerEnglish,
        'learnerTamil': learnerTamil,
    }.items() if v is not None}


def source_ref(pdf, printed, note=None):
    ref = {'pdfPage': pdf, 'printedPage': printed, 'verification': 'verified'}
    if note:
        ref['note'] = note
    return ref


def illustration(rel, alt, caption=None):
    path = ASSETS / rel
    with Image.open(path) as im:
        obj = {
            'src': '/images/chapter-33/' + rel,
            'alt': alt,
            'width': im.width,
            'height': im.height,
        }
    if caption:
        obj['caption'] = caption
    return obj


def block(block_id, kind, title, pdf, printed, **extra):
    return {
        'id': block_id,
        'kind': kind,
        'title': title,
        'source': source_ref(pdf, printed),
        **extra,
    }


def page(pdf, printed, title, blocks, verification_note=None):
    obj = {
        'pdfPage': pdf,
        'printedPage': printed,
        'title': title,
        'image': f'/images/chapter-33/source-pages/page-{printed}.webp',
        'verification': 'verified',
        'blocks': blocks,
    }
    if verification_note:
        obj['verificationNote'] = verification_note
    return obj


def activity(activity_id, kind, instructions, prompt_items=None, questions=None, note=None, illustration_obj=None):
    obj = {
        'id': activity_id,
        'kind': kind,
        'instructions': instructions,
        'answerKeyStatus': 'not-provided',
    }
    if prompt_items is not None:
        obj['promptItems'] = prompt_items
    if questions is not None:
        obj['questions'] = questions
    if note:
        obj['note'] = note
    if illustration_obj:
        obj['illustration'] = illustration_obj
    return obj


def option(option_id, korean, tamil=None, english=None):
    return {'id': option_id, 'text': txt(korean=korean, learnerEnglish=english, learnerTamil=tamil)}


# All printed English headword glosses are retained verbatim in sourceEnglish.
# Tamil meanings, romanization, and the example sentences are learner support.
source_vocab = [
    ('동료', 'dongnyo', 'சக ஊழியர்.', 'colleague', 'Workplace Atmosphere', 37,
     '동료와 함께 점심을 먹어요.', 'Dongnyowa hamkke jeomsimeul meogeoyo.', 'சக ஊழியருடன் சேர்ந்து மதிய உணவு சாப்பிடுகிறேன்.', 'I eat lunch with a colleague.', 'easy'),
    ('상사', 'sangsa', 'மேலதிகாரி.', 'boss', 'Workplace Atmosphere', 37,
     '상사에게 인사해요.', 'Sangsage insahaeyo.', 'மேலதிகாரியிடம் வணக்கம் சொல்கிறேன்.', 'I greet my boss.', 'easy'),
    ('부하', 'buha', 'கீழ்நிலை ஊழியர்.', 'subordinate', 'Workplace Atmosphere', 37,
     '부하 직원에게 일을 설명해요.', 'Buha jigwonege ireul seolmyeonghaeyo.', 'கீழ்நிலை ஊழியருக்கு வேலையை விளக்குகிறேன்.', 'I explain the task to my subordinate.', 'medium'),
    ('사이가 좋다', 'saiga jota', 'நல்ல உறவில் இருக்குதல்.', 'to have a good relationship', 'Workplace Atmosphere', 37,
     '저는 동료와 사이가 좋아요.', 'Jeoneun dongnyowa saiga joayo.', 'நான் சக ஊழியருடன் நல்ல உறவில் இருக்கிறேன்.', 'My colleague and I get along well.', 'medium'),
    ('사이가 나쁘다', 'saiga nappeuda', 'மோசமான உறவில் இருக்குதல்.', 'to have a bad relationship', 'Workplace Atmosphere', 37,
     '그 두 동료는 사이가 나빠요.', 'Geu du dongnyoneun saiga nappayo.', 'அந்த இரண்டு சக ஊழியர்களும் நல்ல உறவில் இல்லை.', 'Those two colleagues have a bad relationship.', 'medium'),
    ('가깝다', 'gakkapda', 'நெருக்கமாக இருத்தல்.', 'to be close', 'Workplace Atmosphere', 37,
     '저는 동료와 가까워요.', 'Jeoneun dongnyowa gakkawoyo.', 'நான் சக ஊழியருடன் நெருக்கமாக இருக்கிறேன்.', 'I am close to my colleague.', 'easy'),
    ('친하다', 'chinhada', 'நெருங்கிப் பழகுதல்.', 'to be close (friends)', 'Workplace Atmosphere', 37,
     '두 사람은 오래전부터 친해요.', 'Du sarameun oraejeonbuteo chinhaeyo.', 'அந்த இருவரும் நீண்ட காலமாக நெருங்கிப் பழகுகிறார்கள்.', 'Those two have been close for a long time.', 'easy'),
    ('격려하다', 'gyeongnyeohada', 'ஊக்குவித்தல்.', 'to encourage', 'Workplace Atmosphere', 37,
     '동료가 저를 격려해 줬어요.', 'Dongnyoga jeoreul gyeongnyeohae jwosseoyo.', 'சக ஊழியர் என்னை ஊக்குவித்தார்.', 'My colleague encouraged me.', 'medium'),
    ('서로 위해 주다', 'seoro wihae juda', 'ஒருவருக்கொருவர் அக்கறை காட்டுதல்.', 'to care for each other', 'Workplace Atmosphere', 37,
     '우리는 서로 위해 줘요.', 'Urineun seoro wihae jwoyo.', 'நாங்கள் ஒருவருக்கொருவர் அக்கறை காட்டுகிறோம்.', 'We care for each other.', 'medium'),
    ('분위기가 좋다', 'bunwigiga jota', 'சூழ்நிலை நன்றாக இருத்தல்.', 'to have a good atmosphere', 'Workplace Atmosphere', 37,
     '우리 부서는 분위기가 좋아요.', 'Uri buseoneun bunwigiga joayo.', 'எங்கள் பிரிவின் சூழ்நிலை நன்றாக உள்ளது.', 'Our department has a good atmosphere.', 'medium'),
    ('분위기가 나쁘다', 'bunwigiga nappeuda', 'சூழ்நிலை மோசமாக இருத்தல்.', 'to have a bad atmosphere', 'Workplace Atmosphere', 37,
     '갈등이 있으면 분위기가 나빠질 수 있어요.', 'Galdeungi isseumyeon bunwigiga nappajil su isseoyo.', 'கருத்து வேறுபாடு இருந்தால் சூழ்நிலை மோசமாகலாம்.', 'If there is conflict, the atmosphere can become bad.', 'medium'),
    ('자유롭다', 'jayuropda', 'சுதந்திரமாக; கட்டுப்பாடுகள் குறைவாக இருத்தல்.', 'to be free/lenient', 'Workplace Atmosphere', 37,
     '이 회사는 근무 분위기가 자유로워요.', 'I hoesaneun geunmu bunwigiga jayurowoyo.', 'இந்த நிறுவனத்தின் பணிச்சூழல் சுதந்திரமாக உள்ளது.', 'The work atmosphere at this company is free and flexible.', 'medium'),
    ('규율이 엄격하다', 'gyuyuri eomgyeokhada', 'விதிமுறைகள் கடுமையாக இருத்தல்.', 'to have strict rules', 'Workplace Atmosphere', 37,
     '이 공장은 규율이 엄격해요.', 'I gongjangeun gyuyuri eomgyeokhaeyo.', 'இந்தத் தொழிற்சாலையில் விதிமுறைகள் கடுமையாக உள்ளன.', 'This factory has strict rules.', 'medium'),
    ('잘하다', 'jalhada', 'நன்றாகச் செய்தல்.', 'to do well', 'Workplace Atmosphere', 37,
     '저는 맡은 일을 잘해요.', 'Jeoneun mateun ireul jalhaeyo.', 'எனக்கு ஒதுக்கப்பட்ட வேலையை நன்றாகச் செய்கிறேன்.', 'I do my assigned work well.', 'easy'),
    ('힘내다', 'himnaeda', 'மனம் தளராமல் இருத்தல்; தைரியமாக இருத்தல்.', 'to stay strong', 'Workplace Atmosphere', 37,
     '힘내세요, 곧 끝나요.', 'Himnaeseyo, got kkeunnayo.', 'மனம் தளராதீர்கள்; விரைவில் முடிந்துவிடும்.', 'Stay strong; it will be over soon.', 'easy'),
    ('정도', 'jeongdo', 'அளவு; தோராயமான அளவு.', 'degree', 'Workplace Atmosphere', 37,
     '일주일에 두 번 정도 만나요.', 'Iljuire du beon jeongdo mannayo.', 'வாரத்திற்கு சுமார் இரண்டு முறை சந்திக்கிறோம்.', 'We meet about twice a week.', 'easy'),
    ('지내다', 'jinaeda', 'காலம் கழித்தல்; வாழ்தல்.', 'to spend time', 'Workplace Atmosphere', 37,
     '동료들과 잘 지내요.', 'Dongnyodeulgwa jal jinaeyo.', 'சக ஊழியர்களுடன் நன்றாகப் பழகுகிறேன்.', 'I get along well with my colleagues.', 'easy'),
    ('모두', 'modu', 'அனைவரும்; எல்லோரும்.', 'everyone', 'Workplace Atmosphere', 37,
     '모두 함께 회의실에 갔어요.', 'Modu hamkke hoeuisire gasseoyo.', 'அனைவரும் சேர்ந்து கூட்ட அறைக்குச் சென்றோம்.', 'Everyone went to the meeting room together.', 'easy'),
    ('윗분', 'witbun', 'மேலதிகாரி; உயர்ந்த பதவியிலுள்ளவர்.', 'superior', 'Workplace Atmosphere', 37,
     '윗분께 먼저 인사했어요.', 'Witbunkke meonjeo insahaesseoyo.', 'மேலதிகாரியிடம் முதலில் வணக்கம் சொன்னேன்.', 'I greeted my superior first.', 'medium'),
    ('믿다', 'mitda', 'நம்புதல்.', 'to trust', 'Colleague Relationships', 40,
     '저는 제 동료를 믿어요.', 'Jeoneun je dongnyoreul mideoyo.', 'என் சக ஊழியரை நான் நம்புகிறேன்.', 'I trust my colleague.', 'easy'),
    ('의지하다', 'uijihada', 'சார்ந்திருத்தல்; நம்பி உதவி பெறுதல்.', 'to rely on', 'Colleague Relationships', 40,
     '힘든 일이 있으면 동료에게 의지해요.', 'Himdeun iri isseumyeon dongnyoege uijihaeyo.', 'சிரமம் ஏற்பட்டால் சக ஊழியரைச் சார்ந்திருப்பேன்.', 'When something is difficult, I rely on a colleague.', 'medium'),
    ('아끼다', 'akkida', 'அன்பாகப் பேணுதல்; மதித்துப் போற்றுதல்.', 'to cherish', 'Colleague Relationships', 40,
     '그는 동료들을 많이 아껴요.', 'Geuneun dongnyodeureul mani akkyeoyo.', 'அவர் சக ஊழியர்களை மிகவும் மதித்துப் போற்றுகிறார்.', 'He cherishes his colleagues.', 'medium'),
    ('따르다', 'ttareuda', 'பின்பற்றுதல்.', 'to follow', 'Colleague Relationships', 40,
     '저는 상사의 조언을 따라요.', 'Jeoneun sangsaui joeoneul ttarayo.', 'மேலதிகாரியின் ஆலோசனையைப் பின்பற்றுகிறேன்.', 'I follow my boss’s advice.', 'easy'),
    ('화를 내다', 'hwareul naeda', 'கோபப்படுதல்.', 'to get angry', 'Colleague Relationships', 40,
     '상사에게 함부로 화를 내지 않아요.', 'Sangsage hamburo hwareul naji anayo.', 'மேலதிகாரியிடம் காரணமின்றிக் கோபப்படுவதில்லை.', 'I do not get angry at my boss without cause.', 'medium'),
    ('짜증을 내다', 'jjajeungeul naeda', 'எரிச்சல் அடைதல்.', 'to get irritated', 'Colleague Relationships', 40,
     '기다리면서 짜증을 내지 마세요.', 'Gidarimyeonseo jjajeungeul naji maseyo.', 'காத்திருக்கும்போது எரிச்சலடையாதீர்கள்.', 'Do not get irritated while waiting.', 'medium'),
    ('말다툼을 하다', 'maldateumeul hada', 'வாக்குவாதம் செய்தல்.', 'to argue', 'Colleague Relationships', 40,
     '동료와 작은 일로 말다툼을 했어요.', 'Dongnyowa jageun illo maldateumeul haesseoyo.', 'சிறிய விஷயத்திற்காக சக ஊழியருடன் வாக்குவாதம் செய்தேன்.', 'I argued with a colleague over a small matter.', 'medium'),
    ('소리를 지르다', 'sorireul jireuda', 'கத்துதல்; சத்தமாகக் கூப்பிடுதல்.', 'to yell', 'Colleague Relationships', 40,
     '회의 중에 소리를 지르지 마세요.', 'Hoeui jung-e sorireul jireuji maseyo.', 'கூட்டத்தின்போது கத்தாதீர்கள்.', 'Do not yell during the meeting.', 'medium'),
    ('오해하다', 'ohaehada', 'தவறாகப் புரிந்துகொள்ளுதல்.', 'to misunderstand', 'Colleague Relationships', 40,
     '설명을 듣고도 뜻을 오해했어요.', 'Seolmyeongeul deutgodo tteuseul ohaehaesseoyo.', 'விளக்கத்தைக் கேட்டும் பொருளைத் தவறாகப் புரிந்துகொண்டேன்.', 'I misunderstood the meaning even after hearing the explanation.', 'medium'),
    ('사과하다', 'sagwahada', 'மன்னிப்பு கோருதல்.', 'to apologize', 'Colleague Relationships', 40,
     '실수한 후에 동료에게 사과했어요.', 'Silsuhan hue dongnyoege sagwahaesseoyo.', 'தவறு செய்த பிறகு சக ஊழியரிடம் மன்னிப்பு கேட்டேன்.', 'I apologized to my colleague after making a mistake.', 'easy'),
    ('화해하다', 'hwahaehada', 'சமாதானம் செய்தல்; மீண்டும் நல்லுறவு கொள்ளுதல்.', 'to reconcile', 'Colleague Relationships', 40,
     '두 사람은 이야기를 나누고 화해했어요.', 'Du sarameun iyagireul nanugo hwahaehaesseoyo.', 'அந்த இருவரும் பேசிக்கொண்டு சமாதானமானார்கள்.', 'The two people talked and reconciled.', 'medium'),
    ('에게/한테', 'ege/hante', 'ஒருவருக்கு; ஒருவரிடம் (சூழலுக்கு ஏற்ப).', 'to (someone)', 'Colleague Relationships', 40,
     '동료에게 메시지를 보냈어요.', 'Dongnyoege mesijireul bonaesseoyo.', 'சக ஊழியருக்கு செய்தி அனுப்பினேன்.', 'I sent a message to my colleague.', 'medium'),
    ('자꾸', 'jakku', 'திரும்பத் திரும்ப; அடிக்கடி மீண்டும்.', 'repeatedly', 'Colleague Relationships', 40,
     '그는 같은 질문을 자꾸 해요.', 'Geuneun gateun jilmun-eul jakku haeyo.', 'அவர் அதே கேள்வியைத் திரும்பத் திரும்பக் கேட்கிறார்.', 'He keeps asking the same question.', 'easy'),
    ('부장', 'bujang', 'துறைத் தலைவர்; துறை மேலாளர்.', 'bujang (department head)', 'Colleague Relationships', 40,
     '부장님께 보고서를 드렸어요.', 'Bujangnimkke bogoseoreul deuryeosseoyo.', 'துறைத் தலைவரிடம் அறிக்கையை அளித்தேன்.', 'I gave the report to the department head.', 'medium'),
    ('생각하다', 'saenggakhada', 'நினைத்தல்; சிந்தித்தல்.', 'to think', 'Colleague Relationships', 40,
     '동료의 입장에서 생각해 보세요.', 'Dongnyoui ipjangeseo saenggakhae boseyo.', 'சக ஊழியரின் பார்வையில் இருந்து யோசித்துப் பாருங்கள்.', 'Try thinking from your colleague’s point of view.', 'easy'),
    ('놀리다', 'nollida', 'கேலி செய்தல்.', 'to tease', 'Colleague Relationships', 40,
     '친구를 놀리지 마세요.', 'Chingureul nolliji maseyo.', 'நண்பரைக் கேலி செய்யாதீர்கள்.', 'Do not tease your friend.', 'easy'),
    ('잔소리하다', 'jansorihada', 'நச்சரித்தல்; திரும்பத் திரும்பக் குறை கூறுதல்.', 'to nag', 'Colleague Relationships', 40,
     '그는 동료에게 자꾸 잔소리해요.', 'Geuneun dongnyoege jakku jansorihaeyo.', 'அவர் சக ஊழியரைத் திரும்பத் திரும்ப நச்சரிக்கிறார்.', 'He keeps nagging his colleague.', 'medium'),
    ('그래도', 'geuraedo', 'இருந்தாலும்; அப்படியிருந்தும்.', 'still, even then', 'Colleague Relationships', 40,
     '힘들어요. 그래도 계속 노력해요.', 'Himdeureoyo. Geuraedo gyesok noryeokhaeyo.', 'சிரமமாக இருக்கிறது. இருந்தாலும் தொடர்ந்து முயற்சி செய்கிறேன்.', 'It is difficult. Still, I keep trying.', 'easy'),
    ('가끔', 'gakkeum', 'சில நேரங்களில்; அவ்வப்போது.', 'sometimes', 'Colleague Relationships', 40,
     '가끔 동료들과 커피를 마셔요.', 'Gakkeum dongnyodeulgwa keopireul masyeoyo.', 'சில நேரங்களில் சக ஊழியர்களுடன் காபி குடிக்கிறேன்.', 'Sometimes I drink coffee with my colleagues.', 'easy'),
    ('무섭다', 'museopda', 'பயமாக இருத்தல்; பயமுறுத்துதல்.', 'to be scary', 'Colleague Relationships', 40,
     '그 영화는 조금 무서워요.', 'Geu yeonghwaneun jogeum museowoyo.', 'அந்தத் திரைப்படம் சற்றுப் பயமாக இருக்கிறது.', 'That movie is a little scary.', 'easy'),
    ('사고가 나다', 'sagoga nada', 'விபத்து நேரிடுதல்.', 'to have an accident', 'Colleague Relationships', 40,
     '회사 앞에서 사고가 났어요.', 'Hoesa apeseo sagoga nasseoyo.', 'நிறுவனத்திற்கு முன்புறத்தில் விபத்து நடந்தது.', 'There was an accident in front of the company.', 'medium'),
]

vocabulary = []
for index, row in enumerate(source_vocab, 1):
    korean, romanization, tamil, english, category, source_page, ex_ko, ex_rom, ex_ta, ex_en, difficulty = row
    tags = ['chapter-33', 'colleague-relationships']
    if category == 'Workplace Atmosphere':
        tags.append('workplace-atmosphere')
    else:
        tags.append('colleague-relationships-vocabulary')
    if index in list(range(14, 20)) + list(range(31, 41)):
        tags.append('related-words')
    vocabulary.append({
        'id': f'ch33-v{index:03d}',
        'chapter': 33,
        'korean': korean,
        'romanization': romanization,
        'tamilMeaning': tamil,
        'englishMeaning': english,
        'sourceEnglish': english,
        'category': category,
        'image': f'/images/chapter-33/vocabulary/items/ch33-v{index:03d}.webp',
        'audio': None,
        'exampleSentence': {
            'korean': ex_ko,
            'romanization': ex_rom,
            'tamilMeaning': ex_ta,
            'englishMeaning': ex_en,
            'source': 'guided-practice',
        },
        'difficulty': difficulty,
        'tags': tags,
        'sourcePage': source_page,
    })

chapter_content = {
    'chapter': 33,
    'slug': 'chapter-33',
    'title': '동료와의 관계',
    'englishTitle': 'Colleague Relationships',
    'description': 'Talk about workplace atmosphere and colleague relationships with -는/(으)ㄴ 편이다 and -거든요.',
    'heroImage': '/images/chapter-33/hero-colleague-relationships.webp',
    'categoryDescriptions': {
        'Workplace Atmosphere': 'Workplace relationship terms and the related-word strip transcribed from printed page 37.',
        'Colleague Relationships': 'Colleague relationship terms and the related-word strip transcribed from printed page 40.',
    },
    'practicePattern': {
        'korean': '우리 회사는 분위기가 좋은 편이에요.',
        'romanization': 'Uri hoesaneun bunwigiga joeun pyeonieyo.',
        'tamilMeaning': 'எங்கள் நிறுவனத்தின் பணிச்சூழல் பொதுவாக நல்லதாக உள்ளது.',
        'englishMeaning': 'The atmosphere at our company is generally good.',
        'note': 'Printed grammar example from page 38; romanization and Tamil are supplementary learner support.',
    },
    'grammarLessons': [
        {
            'id': 'typicality-pyeonida',
            'koreanPattern': '-는/(으)ㄴ 편이다',
            'tamilTitle': 'ஒன்றின் பொதுவான நிலை அல்லது வகையைச் சுட்டும் -는/(으)ㄴ 편이다',
            'beginnerSummaryTamil': 'ஒரு செயல் அல்லது நிலையைத் திட்டவட்டமாகக் கூறாமல், பொதுவாக எந்தப் பக்கம் அல்லது வகையைச் சேர்ந்தது எனச் சொல்ல -는/(으)ㄴ 편이다 பயன்படுத்தப்படுகிறது.',
            'rules': [
                {
                    'titleTamil': 'வினைச்சொற்களுடன் சேர்த்தல்',
                    'formula': '동사, 있다/없다 + -는 편이다 · 잘하다 → 잘하는 편이다 · 맛있다 → 맛있는 편이다',
                    'explanationTamil': 'வினைச்சொற்களுடனும் 있다/없다 வடிவங்களுடனும் -는 편이다 சேர்க்கப்படுகிறது.',
                },
                {
                    'titleTamil': '받침 உள்ள பெயரடைகள்',
                    'formula': '받침 ○ → -은 편이다 · 많다 → 많은 편이다',
                    'explanationTamil': 'பெயரடை வேரில் இறுதி மெய்யெழுத்து இருந்தால் -은 편이다 சேர்க்கவும்.',
                },
                {
                    'titleTamil': '받침 இல்லாத அல்லது ㄹ 받침 கொண்ட பெயரடைகள்',
                    'formula': '받침 X, 받침 ㄹ → -ㄴ 편이다 · 크다 → 큰 편이다 · 힘들다 → 힘든 편이다',
                    'explanationTamil': 'பெயரடை வேரில் 받침 இல்லாவிட்டாலும் அல்லது ㄹ 받침 இருந்தாலும் -ㄴ 편이다 பயன்படுத்தப்படுகிறது.',
                },
            ],
            'examples': [
                {
                    'korean': '저는 고향에 자주 가는 편이에요.',
                    'romanization': 'Jeoneun gohyang-e jaju ganeun pyeonieyo.',
                    'tamilMeaning': 'நான் சொந்த ஊருக்கு அடிக்கடி செல்வது வழக்கம்.',
                    'source': 'textbook',
                    'sourcePage': 38,
                },
                {
                    'korean': '우리 회사는 분위기가 좋은 편이에요.',
                    'romanization': 'Uri hoesaneun bunwigiga joeun pyeonieyo.',
                    'tamilMeaning': 'எங்கள் நிறுவனத்தின் பணிச்சூழல் பொதுவாக நல்லதாக உள்ளது.',
                    'source': 'textbook',
                    'sourcePage': 38,
                },
                {
                    'korean': '가: 이 식당은 값이 비싼 편이네요. 나: 네, 좋은 재료를 써서 좀 비싼 것 같아요.',
                    'romanization': 'Ga: I sikdangeun gabs-i bissan pyeonineyo. Na: Ne, joeun jaeryoreul sseoseo jom bissan geot gatayo.',
                    'tamilMeaning': 'அ: இந்த உணவகத்தின் விலை சற்று அதிகமாக இருக்கிறது. ஆ: ஆம், நல்ல பொருட்களைப் பயன்படுத்துவதால் கொஞ்சம் விலை அதிகமாக இருக்கும் போலிருக்கிறது.',
                    'source': 'textbook',
                    'sourcePage': 38,
                },
            ],
            'tipTamil': '-는/(으)ㄴ 편이다 என்பது ஒரு நிலையை பொதுவாக அல்லது ஓரளவு அப்படியே உள்ளது என்று மென்மையாகக் கூறுகிறது.',
            'sourcePages': [38],
        },
        {
            'id': 'reason-information-geodeunyo',
            'koreanPattern': '-거든요',
            'tamilTitle': 'காரணம் அல்லது கேட்பவருக்குத் தெரியாத தகவலைக் கூறும் -거든요',
            'beginnerSummaryTamil': 'முன்னர் கூறிய தகவலுக்கான காரணத்தை விளக்கவும், கேட்பவருக்குத் தெரியாது என்று பேச்சாளர் கருதும் தகவலைச் சொல்லவும் -거든요 பயன்படுத்தப்படுகிறது.',
            'rules': [
                {
                    'titleTamil': 'வினை அல்லது பெயரடை வேருடன் சேர்த்தல்',
                    'formula': '동사/형용사 어간 + -거든요 · 맛있다 → 맛있거든요 · 좋다 → 좋거든요',
                    'explanationTamil': 'வினைச்சொல் அல்லது பெயரடை வேருடன் -거든요 சேர்க்கவும்.',
                },
                {
                    'titleTamil': 'முன்னர் கூறிய தகவலுக்குக் காரணம் கூறுதல்',
                    'formula': '앞서 나온 내용의 이유 + -거든요',
                    'explanationTamil': 'முன்னர் கூறிய நிலை அல்லது செயலுக்கான காரணத்தை விளக்க இந்த வடிவம் பயன்படுகிறது.',
                },
                {
                    'titleTamil': 'கேட்பவருக்குத் தெரியாத தகவலை விளக்குதல்',
                    'formula': '듣는 사람이 잘 모를 수 있는 사실 + -거든요',
                    'explanationTamil': 'கேட்பவருக்குத் தெரியாது என்று பேச்சாளர் நினைக்கும் உண்மையைத் தெரிவிக்கவும் இதைப் பயன்படுத்தலாம்.',
                },
            ],
            'examples': [
                {
                    'korean': '이 식당은 인기가 많아요. 음식이 싸고 맛있거든요.',
                    'romanization': 'I sikdangeun ingiga manayo. Eumsigi ssago masitgeodeunyo.',
                    'tamilMeaning': 'இந்த உணவகம் பிரபலமானது. இங்குள்ள உணவு மலிவாகவும் சுவையாகவும் இருக்கிறது.',
                    'source': 'textbook',
                    'sourcePage': 41,
                },
                {
                    'korean': '회사 동료들이 모두 아궁 씨를 좋아해요. 아궁 씨가 성격이 좋거든요.',
                    'romanization': 'Hoesa dongnyodeuri modu Agung ssireul joahaeyo. Agung ssiga seonggyeogi jokkeodeunyo.',
                    'tamilMeaning': 'நிறுவனத்தின் சக ஊழியர்கள் அனைவருக்கும் அகுங் பிடிக்கும். அகுங் நல்ல குணமுடையவர்.',
                    'source': 'textbook',
                    'sourcePage': 41,
                },
                {
                    'korean': '가: 방이 정말 깨끗하네요. 나: 네, 아침에 청소를 했거든요.',
                    'romanization': 'Ga: Bangi jeongmal kkaekkeuthaneyo. Na: Ne, achime cheongsoreul haetgeodeunyo.',
                    'tamilMeaning': 'அ: அறை மிகவும் சுத்தமாக இருக்கிறது. ஆ: ஆம், காலையில் சுத்தம் செய்தேன்.',
                    'source': 'textbook',
                    'sourcePage': 41,
                },
            ],
            'tipTamil': 'பேச்சாளர் முன்பு சொன்ன தகவலுக்கான காரணத்தைச் சேர்க்கும்போது அல்லது புதிய தகவலை விளக்கும்போது -거든요 பயன்படுத்துகிறார்.',
            'sourcePages': [41],
        },
    ],
    'source': {
        'file': '33.pdf (user-provided source)',
        'pages': 'Printed pages 36–45',
        'notes': 'All ten supplied PDF pages were rendered and visually checked. PDF pages 1–10 map in order to printed pages 36–45; printed page 42 is intentionally blank and retains the publisher revision notice. The chapter overview and objectives, both vocabulary lists and related-word strips, both grammar explanations and examples with unanswered activities, the conversation and speaking practice, pronunciation rule, culture text, unmarked self-assessment, five reading questions, five listening questions, and the printed listening script are represented in the book sidecar. Printed Korean and English are source text; Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support. No source answer or recording was added.',
        'verificationStatus': 'verified',
        'reviewedAt': '2026-12-21',
        'reviewedPages': list(range(36, 46)),
        'limitations': [
            'Tracks 188, 189, and 192 are printed on supplied pages, but no playable source recordings were supplied or found in the repository media files or upload folder. They are marked unavailable; no generated speech is presented as textbook audio.',
            'The supplied pages contain no answer key. Vocabulary and grammar exercise blanks, EPS-TOPIK answer choices, and all three self-assessment boxes remain unanswered or unmarked.',
            'Printed page 42 is intentionally blank except for a textbook revision notice; no chapter content has been invented for it.',
            'Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.',
        ],
    },
    'categories': ['Workplace Atmosphere', 'Colleague Relationships'],
    'vocabulary': vocabulary,
}

# Source-derived chapter book transcript. Unknown answers remain absent and every
# printed listening choice stays unselected.
pages = []

# Printed p.36: chapter cover, outline, speech bubbles, and learning objectives.
pages.append(page(1, 36,
    txt('동료와의 관계', 'Colleague Relationships', learnerTamil='சக ஊழியர்களுடனான உறவுகள்'),
    [
        block('chapter-opening', 'chapter-intro', txt('동료와의 관계', 'Colleague Relationships', learnerTamil='சக ஊழியர்களுடனான உறவுகள்'), 1, 36,
            paragraphs=[
                txt('문법: -는/(으)ㄴ 편이다 · -거든요', 'GRAMMAR', 'Grammar: -는/(으)ㄴ 편이다 · -거든요', 'இலக்கணம்: -는/(으)ㄴ 편이다 · -거든요'),
                txt('어휘: 직장의 분위기 관련 어휘 · 동료와의 관계 관련 어휘', 'VOCABULARY · Vocabulary Related to Workplace Atmosphere · Vocabulary Related to Colleague Relationships', 'Vocabulary: workplace atmosphere · colleague relationships', 'சொற்கள்: பணியிடச் சூழல் மற்றும் சக ஊழியர் உறவுகள்'),
                txt('문화와 정보: 한국의 회식 문화', 'CULTURE & INFORMATION · Korea’s Hoesik (Company Dinner) Culture', 'Culture & Information: Korea’s Hoesik (Company Dinner) Culture', 'கலாச்சாரத் தகவல்: கொரியாவின் நிறுவன இரவு விருந்து கலாச்சாரம்'),
            ],
            examples=[
                txt('회사 분위기는 어때요?', learnerEnglish='How is the atmosphere at your company?', learnerTamil='உங்கள் நிறுவனத்தின் சூழ்நிலை எப்படி இருக்கிறது?'),
                txt('좋은 편이에요.', learnerEnglish='It is generally good.', learnerTamil='பொதுவாக நன்றாக இருக்கிறது.'),
            ],
            illustration=illustration('hero-colleague-relationships.webp', 'Printed Chapter 33 cover photo showing two smiling coworkers in hard hats and high-visibility workwear, with the original speech bubbles.'),
            source={'pdfPage': 1, 'printedPage': 36, 'verification': 'verified', 'note': 'The two printed speech bubbles have no speaker labels.'}),
        block('learning-objectives', 'learning-objectives', txt('학습 목표', 'LEARNING OBJECTIVES', learnerTamil='கற்றல் இலக்குகள்'), 1, 36,
            paragraphs=[
                txt('직장의 분위기에 대해 말할 수 있다.', 'Can talk about the atmosphere at the workplace.', learnerTamil='பணியிடத்தின் சூழ்நிலையைப் பற்றிப் பேச முடியும்.'),
                txt('동료와의 관계에 대해 말할 수 있다.', 'Can talk about colleague relationships.', learnerTamil='சக ஊழியர்களுடனான உறவுகளைப் பற்றிப் பேச முடியும்.'),
            ]),
    ]))

# Printed p.37: the workplace-atmosphere word set, related strip, and blank dialogue practice.
pages.append(page(2, 37,
    txt('직장의 분위기 관련 어휘', 'Vocabulary Related to Workplace Atmosphere', learnerTamil='பணியிடச் சூழல் தொடர்பான சொற்கள்'),
    [
        block('workplace-atmosphere-vocabulary', 'vocabulary', txt('직장의 분위기 관련 어휘', 'Workplace Atmosphere', learnerTamil='பணியிடச் சூழல் தொடர்பான சொற்கள்'), 2, 37,
            illustration=illustration('vocabulary/workplace-atmosphere.webp', 'Printed workplace-atmosphere vocabulary illustrations and their Korean and English labels.'),
            vocabularyIds=[f'ch33-v{i:03d}' for i in range(1, 14)]),
        block('workplace-atmosphere-related-words', 'related-words', txt(learnerEnglish='Related words', learnerTamil='தொடர்புடைய சொற்கள்'), 2, 37,
            source=source_ref(2, 37, 'The blue strip contains six unillustrated related words; each vocabulary card uses a unique crop of its exact Korean/English entry.'),
            illustration=illustration('vocabulary/workplace-related-words.webp', 'Printed blue related-word strip: 잘하다, 힘내다, 정도, 지내다, 모두, 윗분.'),
            vocabularyIds=[f'ch33-v{i:03d}' for i in range(14, 20)]),
        block('workplace-atmosphere-picture-exercise', 'activity', txt('그림을 보고 [보기]와 같이 대화를 완성하세요.', 'Look at the pictures and complete the conversations as shown in the example.', learnerTamil='படங்களைப் பார்த்து மாதிரியைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.'), 2, 37,
            illustration=illustration('practice/workplace-atmosphere-exercise.webp', 'Printed picture-dialogue exercise with its example and three answer blanks left empty.'),
            activities=[activity('workplace-atmosphere-dialogue-completion', 'writing',
                txt('그림을 보고 [보기]와 같이 대화를 완성하세요.', 'Look at the pictures and complete the conversations as shown in the example.', 'படங்களைப் பார்த்து மாதிரியைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.', 'படங்களைப் பார்த்து மாதிரியைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.'),
                prompt_items=[
                    txt('[보기] 가: 어떤 회사에서 일하고 싶어요? / 나: 분위기가 좋은 회사에서 일하고 싶어요.', learnerEnglish='[Example] A: What kind of company would you like to work at? B: I would like to work at a company with a good atmosphere.', learnerTamil='[மாதிரி] அ: எந்த வகையான நிறுவனத்தில் வேலை செய்ய விரும்புகிறீர்கள்? ஆ: நல்ல சூழ்நிலை உள்ள நிறுவனத்தில் வேலை செய்ய விரும்புகிறேன்.'),
                    txt('(1) 가: 일이 힘들지 않아요? / 나: 동료들이 __________ 아서/어서 힘들지 않아요.', learnerEnglish='(1) A: Isn’t the work difficult? B: It is not difficult because my colleagues __________.', learnerTamil='(1) அ: வேலை சிரமமாக இல்லையா? ஆ: சக ஊழியர்கள் __________ என்பதால் சிரமமாக இல்லை.'),
                    txt('(2) 가: 회사에 티셔츠를 입고 가도 돼요? / 나: 네, 우리 회사는 분위기가 __________ 아서/어서 티셔츠를 입어도 돼요.', learnerEnglish='(2) A: May I wear a T-shirt to work? B: Yes, our company’s atmosphere is __________, so I can wear a T-shirt.', learnerTamil='(2) அ: நிறுவனத்திற்கு டி-சர்ட் அணிந்து செல்லலாமா? ஆ: ஆம், எங்கள் நிறுவனச் சூழ்நிலை __________ என்பதால் டி-சர்ட் அணியலாம்.'),
                    txt('(3) 가: 아궁 씨, 잘하고 있어요. 힘내요! / 나: 반장님, __________ 아/어 주셔서 감사합니다.', learnerEnglish='(3) A: Agung, you are doing well. Keep it up! B: Banjangnim, thank you for __________ me.', learnerTamil='(3) அ: அகுங், நன்றாகச் செய்கிறீர்கள். மனம் தளராதீர்கள்! ஆ: தலைவரே, எனக்கு __________ செய்ததற்கு நன்றி.'),
                ],
                note='The printed example is retained; all three practice responses remain blank.',
                illustration_obj=illustration('practice/workplace-atmosphere-exercise.webp', 'Printed picture-dialogue exercise; the three numbered answer blanks are empty.'))]),
    ]))

# Printed p.38: -는/(으)ㄴ 편이다 and two unanswered activities.
pages.append(page(3, 38,
    txt('문법 1 · -는/(으)ㄴ 편이다', 'Grammar 1 · -는/(으)ㄴ 편이다', learnerTamil='இலக்கணம் 1 · -는/(으)ㄴ 편이다'),
    [
        block('typicality-pyeonida-grammar', 'grammar', txt('-는/(으)ㄴ 편이다', 'Grammar 1 · -는/(으)ㄴ 편이다', learnerTamil='பொதுவான நிலையைச் சுட்டும் -는/(으)ㄴ 편이다'), 3, 38,
            illustration=illustration('grammar/typicality-pattern.webp', 'Printed -는/(으)ㄴ 편이다 explanation, conjugation table, and example sentences.'),
            paragraphs=[
                txt('‘-는/(으)ㄴ 편이다’는 동사, 형용사에 붙어 어떤 사실을 단정적으로 말하기보다 대체로 어느 쪽에 가깝거나 어느 부류에 속함을 나타낸다.', '‘-는/(으)ㄴ 편이다’ is attached to verbs or adjectives and shows that generally something is some way or usually in some category, rather than stating it more definitively.', '‘-는/(으)ㄴ 편이다’ என்பது வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, ஒன்றைத் திட்டவட்டமாகச் சொல்லாமல் பொதுவாக எந்த நிலை அல்லது வகைக்கு அருகில் உள்ளது என்பதைக் காட்டுகிறது.'),
            ],
            examples=[
                txt('동사, 있다/없다: -는 편이다 · 잘하다 → 잘하는 편이다 · 맛있다 → 맛있는 편이다', learnerEnglish='Verbs and 있다/없다 use -는 편이다; for example, 잘하다 → 잘하는 편이다 and 맛있다 → 맛있는 편이다.', learnerTamil='வினைச்சொற்கள் மற்றும் 있다/없다 உடன் -는 편이다 பயன்படுத்தப்படுகிறது; எடுத்துக்காட்டு: 잘하다 → 잘하는 편이다, 맛있다 → 맛있는 편이다.'),
                txt('형용사: 받침 ○ → -은 편이다 · 많다 → 많은 편이다', learnerEnglish='Adjectives with a final consonant use -은 편이다; 많다 → 많은 편이다.', learnerTamil='받침 உள்ள பெயரடைகளுடன் -은 편이다 சேர்க்கப்படுகிறது; 많다 → 많은 편이다.'),
                txt('형용사: 받침 X, 받침 ‘ㄹ’ → -ㄴ 편이다 · 크다 → 큰 편이다 · 힘들다 → 힘든 편이다', learnerEnglish='Adjectives without a final consonant or with final ㄹ use -ㄴ 편이다; 크다 → 큰 편이다 and 힘들다 → 힘든 편이다.', learnerTamil='받침 இல்லாத அல்லது ㄹ 받침 கொண்ட பெயரடைகளுடன் -ㄴ 편이다 சேர்க்கப்படுகிறது; 크다 → 큰 편이다, 힘들다 → 힘든 편이다.'),
                txt('저는 고향에 자주 가는 편이에요.', learnerEnglish='I tend to visit my hometown often.', learnerTamil='நான் சொந்த ஊருக்கு அடிக்கடி செல்வது வழக்கம்.'),
                txt('우리 회사는 분위기가 좋은 편이에요.', learnerEnglish='The atmosphere at our company is generally good.', learnerTamil='எங்கள் நிறுவனத்தின் பணிச்சூழல் பொதுவாக நல்லதாக உள்ளது.'),
                txt('가: 이 식당은 값이 비싼 편이네요. / 나: 네, 좋은 재료를 써서 좀 비싼 것 같아요.', learnerEnglish='A: This restaurant is rather expensive. / B: Yes, it seems a little expensive because they use good ingredients.', learnerTamil='அ: இந்த உணவகத்தின் விலை சற்று அதிகமாக இருக்கிறது. / ஆ: ஆம், நல்ல பொருட்களைப் பயன்படுத்துவதால் கொஞ்சம் விலை அதிகமாக இருக்கும் போலிருக்கிறது.'),
            ]),
        block('typicality-pyeonida-practice', 'activity', txt(learnerEnglish='Sentence-completion and speaking practice', learnerTamil='வாக்கிய நிறைவு மற்றும் பேச்சுப் பயிற்சி'), 3, 38,
            illustration=illustration('grammar/typicality-practice.webp', 'Printed -는/(으)ㄴ 편이다 exercises with the three writing blanks empty and the printed speaking example retained.'),
            activities=[
                activity('pyeonida-word-choice', 'writing',
                    txt('알맞은 것을 골라 [보기]와 같이 문장을 완성하세요.', 'Complete the sentences with the correct options as shown in the example.', 'சரியான சொல்லைத் தேர்ந்தெடுத்து மாதிரியைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.', 'சரியான சொல்லைத் தேர்ந்தெடுத்து மாதிரியைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.'),
                    prompt_items=[
                        txt('[보기] 읽다 · 가깝다 · 싸다 · 작다'),
                        txt('[보기] 이 농구 선수는 키가 작은 편이에요.', learnerEnglish='[Example] This basketball player is rather short.', learnerTamil='[மாதிரி] இந்தக் கூடைப்பந்து வீரர் சற்றுக் குறைவான உயரம் உடையவர்.'),
                        txt('(1) 저는 책을 많이 __________.'),
                        txt('(2) 회사가 집에서 __________.'),
                        txt('(3) 이 커피숍은 커피 값이 __________.'),
                    ],
                    note='The printed example is retained; all three numbered sentence blanks remain unanswered.',
                    illustration_obj=illustration('grammar/typicality-practice.webp', 'Printed word-bank exercise with its example and three empty answer lines.')),
                activity('pyeonida-picture-speaking', 'speaking',
                    txt('그림을 보고 [보기]와 같이 대화해 보세요.', 'Look at the pictures and practice speaking as shown in the example.', 'படங்களைப் பார்த்து மாதிரியைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்.', 'படங்களைப் பார்த்து மாதிரியைப் போலப் பேசிப் பயிற்சி செய்யுங்கள்.'),
                    prompt_items=[
                        txt('[보기] 동료들이 서로 친하다 / 가: 직장 분위기가 어때요? / 나: 동료들이 서로 친한 편이에요.', learnerEnglish='[Example] Colleagues are close friends. / A: How is the workplace atmosphere? / B: The colleagues are generally close.', learnerTamil='[மாதிரி] சக ஊழியர்கள் ஒருவருக்கொருவர் நெருங்கியவர்கள். / அ: பணியிடச் சூழ்நிலை எப்படி? / ஆ: சக ஊழியர்கள் பொதுவாக நெருக்கமாக இருக்கிறார்கள்.'),
                        txt('(1) 규율이 엄격하다'),
                        txt('(2) 동료와 가깝게 지내다'),
                        txt('(3) 분위기가 나쁘다'),
                    ],
                    note='The printed example is retained; no responses are supplied for the three picture prompts.',
                    illustration_obj=illustration('grammar/typicality-practice.webp', 'Printed speaking prompts for strict rules, staying close to a colleague, and a bad atmosphere; only the source example is completed.')),
            ]),
    ]))

# Printed p.39: conversation track 188, conversation questions, speaking model, and track 189 pronunciation.
pages.append(page(4, 39,
    txt('대화 1 · 직장 분위기', 'Conversation 1 · Workplace Atmosphere', learnerTamil='உரையாடல் 1 · பணியிடச் சூழ்நிலை'),
    [
        block('colleague-atmosphere-conversation', 'conversation', txt('대화 1', 'Conversation 1', learnerTamil='உரையாடல் 1'), 4, 39,
            illustration=illustration('conversation/colleague-atmosphere-conversation.webp', 'Printed dialogue between Agung and Yusuf, with the two unanswered comprehension questions.'),
            audio={'track': 188, 'status': 'unavailable', 'note': 'The printed page references track 188, but no playable source recording was supplied or found in repository media files or the upload folder. No generated speech is presented as textbook audio.'},
            dialogue=[
                {'speaker': '아궁', 'speakerEnglish': 'Agung', 'lines': [txt('유수프 씨 회사는 분위기가 어때요?', 'Yusuf, how is the atmosphere at your company?', learnerTamil='யூசுப், உங்கள் நிறுவனத்தின் சூழ்நிலை எப்படி இருக்கிறது?')]},
                {'speaker': '유수프', 'speakerEnglish': 'Yusuf', 'lines': [txt('좋은 편이에요. 서로 생일도 챙겨 주고 같이 맛있는 것도 자주 먹으러 가요.', 'It’s pretty good. We celebrate each other’s birthdays and often go out to eat together.', learnerTamil='பொதுவாக நன்றாக இருக்கிறது. ஒருவருக்கொருவர் பிறந்தநாளைக் கொண்டாடி, ஒன்றாகச் சுவையான உணவைச் சாப்பிட அடிக்கடி வெளியே செல்கிறோம்.')]},
                {'speaker': '아궁', 'speakerEnglish': 'Agung', 'lines': [txt('윗분들은 어떠세요?', 'How are your superiors?', learnerTamil='உங்கள் மேலதிகாரிகள் எப்படி இருக்கிறார்கள்?')]},
                {'speaker': '유수프', 'speakerEnglish': 'Yusuf', 'lines': [txt('모두 친절하세요. 아궁 씨 회사는 어때요?', 'They’re all kind. How is your company, Agung?', learnerTamil='அனைவரும் அன்பாக இருக்கிறார்கள். அகுங், உங்கள் நிறுவனம் எப்படி?')]},
                {'speaker': '아궁', 'speakerEnglish': 'Agung', 'lines': [txt('우리 회사는 모임이 별로 없어요. 그런데 회사에서 외국인 근로자들을 많이 격려하고 배려해 줘요. 아플 때는 반장님이 병원에 같이 가 주세요.', 'There aren’t many gatherings at our company. But the company is very supportive and considerate towards foreign workers. When I’m sick, my banjangnim even goes to the hospital with me.', learnerTamil='எங்கள் நிறுவனத்தில் கூட்டங்கள் அதிகம் இல்லை. ஆனால் நிறுவனம் வெளிநாட்டுத் தொழிலாளர்களை மிகவும் ஊக்குவித்து அக்கறையுடன் நடத்துகிறது. நான் உடல்நலமில்லாதபோது, என் குழுத் தலைவரும் என்னுடன் மருத்துவமனைக்கு வருகிறார்.')]},
            ],
            activities=[activity('colleague-atmosphere-comprehension', 'open-response',
                txt('대답해 봐요!', 'Answer me!', 'பதிலளியுங்கள்!', 'பதிலளியுங்கள்!'),
                prompt_items=[
                    txt('(1) 유수프 씨 회사 분위기는 어때요?', 'How is the atmosphere at Yusuf’s company?', 'யூசுப் நிறுவனத்தின் சூழ்நிலை எப்படி இருக்கிறது?', 'யூசுப் நிறுவனத்தின் சூழ்நிலை எப்படி இருக்கிறது?'),
                    txt('(2) 아궁 씨 회사는 모임이 많아요?', 'Does Agung’s company have many gatherings?', 'அகுங் நிறுவனத்தில் பல சந்திப்புகள் நடைபெறுகின்றனவா?', 'அகுங் நிறுவனத்தில் பல சந்திப்புகள் நடைபெறுகின்றனவா?'),
                ],
                note='Both printed comprehension questions remain unanswered.')]),
        block('colleague-atmosphere-speaking-practice', 'activity', txt('제시된 표현을 활용하여 대화해 보세요.', 'Practice speaking using the provided expressions.', learnerTamil='கொடுக்கப்பட்டுள்ள சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்.'), 4, 39,
            illustration=illustration('practice/colleague-atmosphere-speaking.webp', 'Printed workplace conversation model and two expression groups for speaking practice.'),
            activities=[activity('colleague-atmosphere-speaking-model', 'speaking',
                txt('제시된 표현을 활용하여 대화해 보세요.', 'Practice speaking using the provided expressions.', 'கொடுக்கப்பட்டுள்ள சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்.', 'கொடுக்கப்பட்டுள்ள சொற்றொடர்களைப் பயன்படுத்தி உரையாடிப் பயிற்சி செய்யுங்கள்.'),
                prompt_items=[
                    txt('• 좋다 · 동료들이 서로 위해 주다 · 동료들 사이가 가깝다 · 모임이 자주 있다', learnerEnglish='• good · colleagues care for each other · colleagues are close · gatherings are frequent', learnerTamil='• நன்றாக இருத்தல் · சக ஊழியர்கள் ஒருவருக்கொருவர் அக்கறை காட்டுதல் · சக ஊழியர்கள் நெருக்கமாக இருத்தல் · அடிக்கடி சந்திப்புகள் நடைபெறுதல்'),
                    txt('• 자유롭다 · 일하면서 음악을 들을 수 있다 · 규율이 엄격하다 · 지켜야 하는 규칙이 많다', learnerEnglish='• free/flexible · can listen to music while working · strict rules · many rules to follow', learnerTamil='• சுதந்திரமாக இருத்தல் · வேலை செய்யும்போது இசை கேட்க முடிதல் · விதிமுறைகள் கடுமையாக இருத்தல் · பின்பற்ற வேண்டிய விதிகள் பல இருத்தல்'),
                    txt('[보기] 가: 유수프 씨 회사는 분위기가 어때요? / 나: 좋은 편이에요. 동료들이 서로 위해 줘요. 아궁 씨 회사는 어때요? / 가: 동료들 사이가 가까운 편이에요. 모임이 자주 있어요.', learnerEnglish='[Example] A: How is the atmosphere at Yusuf’s company? / B: It is generally good. Colleagues care for one another. How is Agung’s company? / A: The colleagues are generally close. There are frequent gatherings.', learnerTamil='[மாதிரி] அ: யூசுப் நிறுவனத்தின் சூழ்நிலை எப்படி? / ஆ: பொதுவாக நன்றாக இருக்கிறது. சக ஊழியர்கள் ஒருவருக்கொருவர் அக்கறை காட்டுகிறார்கள். அகுங் நிறுவனத்தின் நிலை எப்படி? / அ: சக ஊழியர்கள் பொதுவாக நெருக்கமாக இருக்கிறார்கள். அடிக்கடி சந்திப்புகள் நடைபெறுகின்றன.'),
                ],
                note='The printed sample dialogue is retained; no additional learner responses are supplied.',
                illustration_obj=illustration('practice/colleague-atmosphere-speaking.webp', 'Printed speaking prompts and completed source example; no extra answers added.'))]),
        block('final-consonant-lateralization', 'pronunciation', txt('발음', 'PRONUNCIATION', learnerEnglish='Pronunciation · ㄹ nasalization after ㄱ/ㅂ', learnerTamil='உச்சரிப்பு · ㄱ/ㅂ க்குப் பின் வரும் ㄹ ஒலி'), 4, 39,
            illustration=illustration('pronunciation/final-consonant-lateralization.webp', 'Printed pronunciation rule and six examples for ㄱ/ㅂ followed by ㄹ.'),
            audio={'track': 189, 'status': 'unavailable', 'note': 'The printed page references track 189, but no playable source recording was supplied or found in repository media files or the upload folder. No generated speech is presented as textbook audio.'},
            paragraphs=[txt('받침 ‘ㄱ, ㅂ’ 뒤에 연결되는 ‘ㄹ’는 [ㄴ]로 발음하고, ‘ㄱ’은 [ㅇ]으로, ‘ㅂ’은 [ㅁ]으로 발음한다.', 'When ‘ㄱ, ㅂ’ are followed by ‘ㄹ’, ‘ㄹ’ is pronounced as [ㄴ], ‘ㄱ’ as [ㅇ], and ‘ㅂ’ as [ㅁ].', '‘ㄱ, ㅂ’ இறுதி மெய்யெழுத்துகளுக்குப் பின் வரும் ‘ㄹ’, [ㄴ] எனவும், ‘ㄱ’ [ㅇ] எனவும், ‘ㅂ’ [ㅁ] எனவும் உச்சரிக்கப்படும்.')],
            examples=[
                txt('(1) 국립[국닙 → 궁닙]'),
                txt('국력[국녁 → 궁녁]'),
                txt('확률[확뉼 → 황뉼]'),
                txt('(2) 협력[협녁 → 혐녁]'),
                txt('입력[입녁 → 임녁]'),
                txt('압력[압녁 → 암녁]'),
            ]),
    ]))

# Printed p.40: colleague-relationship terms and the blank picture exercise.
pages.append(page(5, 40,
    txt('동료와의 관계 관련 어휘', 'Vocabulary Related to Colleague Relationships', learnerTamil='சக ஊழியர் உறவுகள் தொடர்பான சொற்கள்'),
    [
        block('colleague-relationships-vocabulary', 'vocabulary', txt('동료와의 관계 관련 어휘', 'Colleague Relationships', learnerTamil='சக ஊழியர் உறவுகள் தொடர்பான சொற்கள்'), 5, 40,
            illustration=illustration('vocabulary/colleague-relationships.webp', 'Printed colleague-relationship vocabulary illustrations and their Korean and English labels.'),
            vocabularyIds=[f'ch33-v{i:03d}' for i in range(20, 31)]),
        block('colleague-relationships-related-words', 'related-words', txt(learnerEnglish='Related words', learnerTamil='தொடர்புடைய சொற்கள்'), 5, 40,
            source=source_ref(5, 40, 'The blue strip contains ten unillustrated related words; each vocabulary card uses a unique crop of its exact Korean/English entry.'),
            illustration=illustration('vocabulary/colleague-related-words.webp', 'Printed two-row blue related-word strip: 에게/한테, 자꾸, 부장, 생각하다, 놀리다, 잔소리하다, 그래도, 가끔, 무섭다, 사고가 나다.'),
            vocabularyIds=[f'ch33-v{i:03d}' for i in range(31, 41)]),
        block('colleague-relationships-picture-exercise', 'activity', txt('그림을 보고 [보기]와 같이 문장을 완성하세요.', 'Look at the pictures and complete the sentences as shown in the example.', learnerTamil='படங்களைப் பார்த்து மாதிரியைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.'), 5, 40,
            illustration=illustration('practice/colleague-relationships-exercise.webp', 'Printed picture exercise with its example and three answer blanks left empty.'),
            activities=[activity('colleague-relationships-picture-sentences', 'writing',
                txt('그림을 보고 [보기]와 같이 문장을 완성하세요.', 'Look at the pictures and complete the sentences as shown in the example.', 'படங்களைப் பார்த்து மாதிரியைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.', 'படங்களைப் பார்த்து மாதிரியைப் போல வாக்கியங்களை நிறைவு செய்யுங்கள்.'),
                prompt_items=[
                    txt('[보기] 닛차난 씨는 제가 의지하는 동료예요.', learnerEnglish='[Example] Nitsanan is a colleague I rely on.', learnerTamil='[மாதிரி] நிட்சனன் நான் சார்ந்திருக்கும் சக ஊழியர்.'),
                    txt('(1) 그런데 어제 닛차난 씨가 실수를 해서 제가 __________.'),
                    txt('(2) 우리는 __________.'),
                    txt('(3) 저는 미안해서 오늘 아침 닛차난 씨에게 __________.'),
                ],
                note='The printed example is retained; all three numbered answer blanks remain empty.',
                illustration_obj=illustration('practice/colleague-relationships-exercise.webp', 'Printed picture exercise; the three numbered answer blanks are empty.'))]),
    ]))

# Printed p.41: -거든요 and two unanswered grammar activities.
pages.append(page(6, 41,
    txt('문법 2 · -거든요', 'Grammar 2 · -거든요', learnerTamil='இலக்கணம் 2 · -거든요'),
    [
        block('reason-information-geodeunyo-grammar', 'grammar', txt('-거든요', 'Grammar 2 · -거든요', learnerTamil='காரணம் அல்லது தகவலைக் கூறும் -거든요'), 6, 41,
            illustration=illustration('grammar/reasoning-geodeunyo-pattern.webp', 'Printed -거든요 heading, Korean and English explanation, and three Korean example sentences.'),
            paragraphs=[txt('‘-거든요’는 동사, 형용사에 붙어 앞서 나온 내용에 대한 이유나 말하는 사람만이 알고 있는 어떤 사실을 듣는 사람이 잘 모른다고 생각하고 가르쳐 주듯이 말할 때 사용한다.', '‘-거든요’ is attached to verbs or adjectives and is used when explaining a reason or when the speaker provides information they believe the listener doesn’t know.', '‘-거든요’ என்பது வினைச்சொல் அல்லது பெயரடையுடன் சேர்ந்து, முன்பு கூறியதற்கான காரணத்தையோ கேட்பவருக்குத் தெரியாது என்று பேச்சாளர் கருதும் தகவலையோ விளக்கப் பயன்படுகிறது.')],
            examples=[
                txt('이 식당은 인기가 많아요. 음식이 싸고 맛있거든요.', learnerEnglish='This restaurant is popular. The food is inexpensive and delicious.', learnerTamil='இந்த உணவகம் பிரபலமானது. இங்குள்ள உணவு மலிவாகவும் சுவையாகவும் இருக்கிறது.'),
                txt('회사 동료들이 모두 아궁 씨를 좋아해요. 아궁 씨가 성격이 좋거든요.', learnerEnglish='All the company colleagues like Agung. Agung has a good personality.', learnerTamil='நிறுவனத்தின் சக ஊழியர்கள் அனைவருக்கும் அகுங் பிடிக்கும். அகுங் நல்ல குணமுடையவர்.'),
                txt('가: 방이 정말 깨끗하네요. / 나: 네, 아침에 청소를 했거든요.', learnerEnglish='A: The room is really clean. / B: Yes, I cleaned it in the morning.', learnerTamil='அ: அறை மிகவும் சுத்தமாக இருக்கிறது. / ஆ: ஆம், காலையில் சுத்தம் செய்தேன்.'),
            ]),
        block('reason-information-geodeunyo-practice', 'activity', txt(learnerEnglish='Sentence-completion and dialogue practice', learnerTamil='வாக்கிய நிறைவு மற்றும் உரையாடல் பயிற்சி'), 6, 41,
            illustration=illustration('grammar/reasoning-geodeunyo-practice.webp', 'Printed -거든요 word-bank and picture-dialogue exercises; all three numbered writing blanks remain empty.'),
            activities=[
                activity('geodeunyo-word-choice', 'writing',
                    txt('알맞은 것을 골라 [보기]와 같이 문장을 쓰세요.', 'Write the sentences with the correct options as shown in the example.', 'சரியான சொல்லைத் தேர்ந்தெடுத்து மாதிரியைப் போல வாக்கியங்களை எழுதுங்கள்.', 'சரியான சொல்லைத் தேர்ந்தெடுத்து மாதிரியைப் போல வாக்கியங்களை எழுதுங்கள்.'),
                    prompt_items=[
                        txt('[보기] 분위기가 좋다 · 오늘은 특별한 날이다 · 물건값이 싸다 · 감기에 걸리다'),
                        txt('[보기] 저는 보통 시장에서 장을 봐요. 물건값이 싸거든요.', learnerEnglish='[Example] I usually shop at the market. The prices are low.', learnerTamil='[மாதிரி] நான் வழக்கமாகச் சந்தையில் பொருட்கள் வாங்குவேன். பொருட்களின் விலை மலிவாக இருக்கிறது.'),
                        txt('(1) 저는 우리 회사가 좋아요. __________.'),
                        txt('(2) 약을 먹어야 해요. __________.'),
                        txt('(3) 친구에게 줄 꽃을 샀어요. __________.'),
                    ],
                    note='The printed example is retained; all three numbered sentence blanks remain unanswered.',
                    illustration_obj=illustration('grammar/reasoning-geodeunyo-practice.webp', 'Printed word-bank exercise with example and three empty answer lines.')),
                activity('geodeunyo-picture-dialogue', 'writing',
                    txt('그림을 보고 [보기]와 같이 대화를 완성하세요.', 'Look at the pictures and complete the conversations as shown in the example.', 'படங்களைப் பார்த்து மாதிரியைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.', 'படங்களைப் பார்த்து மாதிரியைப் போல உரையாடல்களை நிறைவு செய்யுங்கள்.'),
                    prompt_items=[
                        txt('[보기] 성실하다 / 가: 공장장님은 마두 씨를 아끼시는 것 같아요. / 나: 네, 마두 씨가 아주 성실하거든요.', learnerEnglish='[Example] diligent / A: I think the factory manager cares for Madhu. / B: Yes, Madhu is very diligent.', learnerTamil='[மாதிரி] நேர்மையாக உழைத்தல் / அ: தொழிற்சாலை மேலாளர் மாதுவை மிகவும் மதிப்பதாக நினைக்கிறேன். / ஆ: ஆம், மாது மிகவும் நேர்மையாக உழைக்கிறார்.'),
                        txt('(1) 믿다 / 가: 아궁 씨는 동료들에게 많이 의지하는 것 같아요. / 나: 네, 저는 제 동료들을 __________.'),
                        txt('(2) 오해하다 / 가: 다라 씨에게 왜 사과했어요? / 나: 제가 다라 씨를 __________.'),
                        txt('(3) 짜증을 내다 / 가: 왕민 씨하고 왜 말다툼을 했어요? / 나: 왕민 씨가 저에게 __________.'),
                    ],
                    note='The printed example is retained; all three dialogue responses remain blank.',
                    illustration_obj=illustration('grammar/reasoning-geodeunyo-practice.webp', 'Printed picture-dialogue exercise with the example retained and three dialogue response blanks left empty.')),
            ]),
    ]))

# Printed p.42 is intentionally blank apart from the publisher's revision notice.
blank_notice = '※ 본 페이지는 교재 내용 정비를 위해 삭제(공란 처리)되었습니다. 교재 이용에 참고하시기 바랍니다.(\'26. 6.)'
pages.append(page(7, 42,
    txt('공란 처리 안내', learnerEnglish='Blank-page notice', learnerTamil='பக்கம் காலியாக வைக்கப்பட்டதற்கான அறிவிப்பு'),
    [block('blank-page-notice', 'chapter-intro', txt('공란 처리 안내', learnerEnglish='Blank-page notice', learnerTamil='பக்கம் காலியாக வைக்கப்பட்டதற்கான அறிவிப்பு'), 7, 42,
        paragraphs=[txt(blank_notice, learnerEnglish='This page has been deleted (treated as blank) to revise the textbook contents. Please refer to this notice when using the textbook. (June 2026.)', learnerTamil='பாடப்புத்தக உள்ளடக்கத்தைச் சீரமைப்பதற்காக இந்தப் பக்கம் நீக்கப்பட்டு (காலிப் பக்கமாக வைக்கப்பட்டு) உள்ளது. புத்தகத்தைப் பயன்படுத்தும்போது இதைக் கவனத்தில் கொள்ளவும். (ஜூன் 2026.)')],
        source={'pdfPage': 7, 'printedPage': 42, 'verification': 'verified', 'note': 'Printed p.42 is intentionally blank apart from this revision notice; no chapter content is supplied or inferred.'})],
    verification_note='The supplied PDF page is blank except for the publisher notice that the page was deleted/left blank for textbook revision (dated “26. 6.”).'))

# Printed p.43: source culture article and three unmarked self-assessment items.
pages.append(page(8, 43,
    txt('한국의 회식 문화', 'Korea’s Hoesik (Company Dinner) Culture', learnerTamil='கொரியாவின் நிறுவன இரவு விருந்து கலாச்சாரம்'),
    [
        block('hoesik-culture', 'culture', txt('한국의 회식 문화', 'Korea’s Hoesik (Company Dinner) Culture', learnerTamil='கொரியாவின் நிறுவன இரவு விருந்து கலாச்சாரம்'), 8, 43,
            illustration=illustration('culture/hoesik-culture.webp', 'Printed bilingual article about Korea’s hoesik company-dinner culture, including its photos and small illustrations.'),
            paragraphs=[
                txt('회식은 직장에서 동료들 간에 유대감을 형성하고 친밀감을 도모하기 위해 갖는 식사 모임으로 보통 하루 업무가 끝난 저녁 시간에 진행됩니다. 회식에서는 참석한 회사 사람들과 함께 음식을 먹으며 즐겁게 시간을 보냅니다.', 'Hoesik (company dinner) is a social gathering held to build camaraderie and strengthen bonds among colleagues, typically taking place after work in the evening. During a Hoesik, workers spend an enjoyable time with their colleagues eating a meal together.', 'நிறுவன இரவு விருந்து என்பது சக ஊழியர்களிடையே தோழமையையும் நெருக்கத்தையும் வளர்க்கும் உணவு சந்திப்பாகும். இது பொதுவாக ஒரு நாள் வேலை முடிந்த மாலை நேரத்தில் நடைபெறும். இதில் நிறுவனத்தினருடன் உணவு உண்டு மகிழ்ச்சியாக நேரம் செலவிடுகிறார்கள்.'),
                txt('회식 자리에서는 보통 업무와 관련된 대화보다는 개인적인 이야기나 취미, 일상생활에 관한 대화를 나눕니다. 이러한 한국의 회식 문화는 직장 내에서 구성원 간의 관계를 강화하고 팀워크를 다지는 중요한 사회적 활동입니다.', 'At a hoesik, conversations typically revolve around personal topics, hobbies, and everyday life rather than work-related matters. This aspect of Korean dining culture is an important social activity that helps strengthen relationships among colleagues and builds teamwork within the workplace.', 'நிறுவன விருந்து நேரத்தில் வேலை தொடர்பான உரையாடல்களைவிட தனிப்பட்ட விஷயங்கள், பொழுதுபோக்குகள், அன்றாட வாழ்க்கை பற்றிப் பேசுவது வழக்கம். இந்தக் கொரிய நிறுவன விருந்து கலாச்சாரம் பணியிடத்தில் உறவுகளை வலுப்படுத்தவும் குழு ஒற்றுமையை உருவாக்கவும் உதவும் முக்கியமான சமூகச் செயல்பாடாகும்.'),
                txt('회식에서는 대개 식사와 함께 술이 제공되며, 상사나 동료의 권유로 술잔을 함께 나누는 것이 예의로 여겨지기도 합니다. 그러나 종교적인 이유 등으로 술을 마시지 않는 경우에는 예의를 지켜 거절해도 됩니다. 요즘 들어서는 회식을 점심시간에 하기도 하고, 음주보다는 다양한 활동이나 식사 중심의 회식으로 변화하는 추세이며, 개인적인 상황이나 선호도에 따라 회식에 참여하는 정도가 다르기도 합니다.', 'During a hoesik, it is common for meals to be accompanied by alcohol, and it is considered polite to share a drink with superiors or colleagues when offered one. However, if you do not drink for religious beliefs or other reasons, it is acceptable to politely decline. Recently, there has been a trend toward holding hoesik during lunch hours and focusing more on various activities or meals rather than alcohol. Participation in hoesik can vary depending on personal circumstances and preferences.', 'நிறுவன விருந்துகளில் பொதுவாக உணவுடன் மதுபானமும் வழங்கப்படும்; மேலதிகாரி அல்லது சக ஊழியர் வழங்கும்போது சேர்ந்து குடிப்பது மரியாதையாகக் கருதப்படலாம். ஆனால் மதம் உள்ளிட்ட காரணங்களால் குடிக்காதவர்கள் மரியாதையுடன் மறுக்கலாம். அண்மையில் மதிய நேரத்தில் நிறுவன விருந்து நடத்துவதும், மதுபானத்தைவிட பல்வேறு செயல்பாடுகள் அல்லது உணவை மையமாகக் கொள்வதும் அதிகரித்து வருகிறது. தனிப்பட்ட சூழ்நிலை மற்றும் விருப்பத்தைப் பொறுத்து பங்கேற்பும் மாறுபடும்.'),
                txt('술과 함께하는 한국의 회식 문화에 익숙하지 않은 외국인 근로자들은 비슷한 문화권에서 온 근로자들끼리 별도의 모임을 열어서 음식과 차를 나누며 즐거운 회식을 하기도 합니다.', 'Foreign workers who are not accustomed to the Korean drinking culture at company dinners sometimes organize separate gatherings with colleagues from similar cultural backgrounds. At these gatherings they may eat a meal or drink tea together, making it like a hoesik itself.', 'கொரிய நிறுவன விருந்துகளில் மதுபானம் அருந்தும் வழக்கத்திற்குப் பழக்கமில்லாத வெளிநாட்டுத் தொழிலாளர்கள், ஒத்த கலாச்சாரப் பின்னணியிலுள்ளவர்களுடன் தனியாகச் சந்தித்து உணவு அல்லது தேநீரைப் பகிர்ந்து மகிழ்ச்சியான விருந்தை நடத்தவும் செய்கிறார்கள்.'),
            ]),
        block('hoesik-self-assessment', 'self-assessment', txt('확인해요 · self assessment', 'Self-assessment', learnerTamil='சுய மதிப்பீடு'), 8, 43,
            source=source_ref(8, 43, 'All three printed self-assessment checkboxes are unmarked.'),
            illustration=illustration('practice/self-assessment.webp', 'Three printed self-assessment statements with all checkboxes left unmarked.'),
            paragraphs=[
                txt('직장의 분위기에 대해 말할 수 있다.', 'I can talk about the atmosphere in the workplace.', 'பணியிடச் சூழ்நிலையைப் பற்றிப் பேச முடியும்.'),
                txt('동료와의 관계에 대해 말할 수 있다.', 'I can talk about colleague relationships.', 'சக ஊழியர் உறவுகளைப் பற்றிப் பேச முடியும்.'),
                txt('앞서 나온 내용에 대한 이유를 설명할 수 있다.', 'I can explain reasons for something previously mentioned.', 'முன்பு கூறிய தகவலுக்கான காரணத்தை விளக்க முடியும்.'),
            ]),
    ]))

# Printed p.44: all five reading items, their options, and associated stimuli, without answers.
reading_questions = [
    {
        'id': 'reading-question-1',
        'prompt': txt('1. 다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.', learnerEnglish='Choose the sentence with the correctly underlined part.', learnerTamil='அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்.'),
        'options': [
            option('reading-question-1-option-1', '① 나는 동료들과 사이가 좋아요.'),
            option('reading-question-1-option-2', '② 기숙사에서는 규칙을 나오세요.'),
            option('reading-question-1-option-3', '③ 너무 더워서 짜증이 질렸어요.'),
            option('reading-question-1-option-4', '④ 작업복을 입을 때는 지퍼를 매세요.'),
        ],
        'note': 'The printed underlines are preserved in the source-page image. No option is marked as the answer.',
    },
    {
        'id': 'reading-question-2',
        'prompt': txt('2. 빈칸에 들어갈 가장 알맞은 것을 고르십시오.', learnerEnglish='Choose the most appropriate expression for the blank.', learnerTamil='காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்.'),
        'stimulus': [txt('우리 회사는 티셔츠를 입고 출근해도 됩니다. 우리 회사는 분위기가 __________.', learnerEnglish='At our company, it is okay to come to work wearing a T-shirt. The atmosphere at our company is __________.', learnerTamil='எங்கள் நிறுவனத்தில் டி-சர்ட் அணிந்து வேலைக்கு வரலாம். எங்கள் நிறுவனத்தின் சூழ்நிலை __________.')],
        'options': [
            option('reading-question-2-option-1', '① 엄격합니다', '① கடுமையானது.'),
            option('reading-question-2-option-2', '② 딱딱합니다', '② இறுக்கமானது.'),
            option('reading-question-2-option-3', '③ 자유롭습니다', '③ சுதந்திரமானது.'),
            option('reading-question-2-option-4', '④ 까다롭습니다', '④ கடுமையான கட்டுப்பாடுகள் கொண்டது.'),
        ],
    },
    {
        'id': 'reading-question-3',
        'prompt': txt('3. 다음 글을 읽고 내용과 같은 것을 고르십시오.', learnerEnglish='Read the following message and choose the statement that matches it.', learnerTamil='பின்வரும் செய்தியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்.'),
        'stimulus': [
            txt('아궁: 자하라 씨, 어제 화내서 미안해요.', learnerEnglish='Agung: Zahara, I am sorry I got angry yesterday.', learnerTamil='அகுங்: ஜஹாரா, நேற்று கோபப்பட்டதற்கு மன்னிக்கவும்.'),
            txt('자하라: 아궁 씨, 나도 화내서 미안해요. 내일 내가 커피 살게요. 우리 같이 커피 마셔요.', learnerEnglish='Zahara: Agung, I am sorry I got angry too. I will buy coffee tomorrow. Let’s have coffee together.', learnerTamil='ஜஹாரா: அகுங், நானும் கோபப்பட்டதற்கு மன்னிக்கவும். நாளை நான் காபி வாங்கித் தருகிறேன். நாம் சேர்ந்து காபி குடிப்போம்.'),
        ],
        'options': [
            option('reading-question-3-option-1', '① 두 사람은 어제 싸웠습니다.', '① அந்த இருவரும் நேற்று சண்டையிட்டனர்.'),
            option('reading-question-3-option-2', '② 여자가 먼저 사과를 했습니다.', '② பெண் முதலில் மன்னிப்பு கேட்டார்.'),
            option('reading-question-3-option-3', '③ 남자는 아직도 화를 내고 있습니다.', '③ ஆண் இன்னும் கோபமாக இருக்கிறார்.'),
            option('reading-question-3-option-4', '④ 두 사람은 오늘 커피숍에서 만날 겁니다.', '④ அந்த இருவரும் இன்று காபி கடையில் சந்திப்பார்கள்.'),
        ],
    },
    {
        'id': 'reading-question-4',
        'prompt': txt('4. 빈칸에 들어갈 알맞은 표현을 골라 문장을 완성하십시오.', learnerEnglish='Choose the appropriate expression for the blank and complete the sentence.', learnerTamil='காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுத்து வாக்கியத்தை நிறைவு செய்யுங்கள்.'),
        'stimulus': [txt('좋은 직장 분위기를 만들기 위해서는 모든 사람의 노력이 필요합니다. 서로 웃는 얼굴로 이야기하는 것이 좋습니다. 그리고 상대방을 배려하는 마음을 갖는다면 __________.', learnerEnglish='Everyone’s effort is needed to create a good workplace atmosphere. It is good to talk to each other with a smile. And if you are considerate of others, __________.', learnerTamil='நல்ல பணியிடச் சூழலை உருவாக்க அனைவரின் முயற்சியும் தேவை. ஒருவருக்கொருவர் புன்னகையுடன் பேசுவது நல்லது. மற்றவர்களைப் பற்றிக் கரிசனையுடன் இருந்தால் __________.')],
        'options': [
            option('reading-question-4-option-1', '① 즐거운 일이 없어질 것입니다', '① மகிழ்ச்சியான விஷயங்கள் இல்லாமல் போகும்.'),
            option('reading-question-4-option-2', '② 가깝게 지내지 않을 것입니다', '② நெருக்கமாகப் பழக மாட்டார்கள்.'),
            option('reading-question-4-option-3', '③ 화내는 일이 없어질 것입니다', '③ கோபப்படும் நிகழ்வுகள் இல்லாமல் போகும்.'),
            option('reading-question-4-option-4', '④ 분위기가 좋아지지 않을 것입니다', '④ சூழ்நிலை மேம்படாது.'),
        ],
    },
    {
        'id': 'reading-question-5',
        'prompt': txt('5. 다음 글을 읽고 내용과 같은 것을 고르십시오.', learnerEnglish='Read the passage and choose the statement that matches it.', learnerTamil='பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்.'),
        'stimulus': [txt('회식은 보통 하루 업무가 끝난 저녁 시간에 진행됩니다. 회식 자리에서는 업무와 관련된 대화보다는 개인적인 이야기나 취미, 일상생활에 관한 대화를 나눕니다. 회식에서는 대개 식사와 함께 술이 제공되지만 술을 마시지 않는 경우에는 예의를 지켜 거절해도 됩니다. 요즘은 회식을 점심시간에 하기도 하며, 음주보다는 다양한 활동을 하는 것으로 변화하는 추세입니다.', learnerEnglish='Hoesik usually takes place in the evening after work. People talk about personal matters, hobbies, and daily life rather than work. Alcohol is often served, but those who do not drink may politely decline. These days, hoesik is sometimes held at lunchtime, and the trend is shifting toward various activities rather than drinking.', learnerTamil='நிறுவன விருந்து பொதுவாக ஒரு நாள் வேலை முடிந்த மாலை நேரத்தில் நடைபெறும். அங்கு வேலை தொடர்பான உரையாடல்களைவிட தனிப்பட்ட விஷயங்கள், பொழுதுபோக்குகள், அன்றாட வாழ்க்கை பற்றி பேசுகிறார்கள். உணவுடன் மதுபானம் வழங்கப்படலாம்; குடிக்காதவர்கள் மரியாதையுடன் மறுக்கலாம். இப்போது மதிய நேரத்திலும் நிறுவன விருந்து நடத்தப்படுகிறது; மதுபானத்தைவிட பல்வேறு செயல்பாடுகளை மையமாகக் கொள்வதற்கான போக்கு உள்ளது.')],
        'options': [
            option('reading-question-5-option-1', '① 회식에서 개인적인 이야기를 하면 안 됩니다.', '① நிறுவன விருந்தில் தனிப்பட்ட விஷயங்களைப் பேசக்கூடாது.'),
            option('reading-question-5-option-2', '② 회식에서는 주로 업무와 관련된 대화를 나눕니다.', '② நிறுவன விருந்தில் பெரும்பாலும் வேலை தொடர்பான உரையாடல்களை நடத்துகிறார்கள்.'),
            option('reading-question-5-option-3', '③ 회식에서 반드시 술을 마셔야 하는 것은 아닙니다.', '③ நிறுவன விருந்தில் கட்டாயமாக மதுபானம் அருந்த வேண்டும் என்பதில்லை.'),
            option('reading-question-5-option-4', '④ 회식은 주로 점심시간에 하지만 요즘은 저녁에도 합니다.', '④ நிறுவன விருந்து பெரும்பாலும் மதிய நேரத்தில் நடைபெறுகிறது; இப்போது மாலையிலும் நடத்துகிறார்கள்.'),
        ],
    },
]
pages.append(page(9, 44,
    txt('읽기', 'READING · EPS-TOPIK', learnerTamil='வாசிப்பு · EPS-TOPIK'),
    [block('eps-topik-reading', 'reading', txt('읽기', 'READING · EPS-TOPIK', learnerTamil='வாசிப்பு · EPS-TOPIK'), 9, 44,
        illustration=illustration('reading/eps-topik-reading.webp', 'Printed EPS-TOPIK reading page with all five questions and options; no answer is marked.'),
        paragraphs=[txt('다음 중 밑줄 친 부분이 맞는 문장을 고르십시오.', learnerEnglish='Choose the sentence with the correctly underlined part.', learnerTamil='அடிக்கோடிட்ட பகுதி சரியாக உள்ள வாக்கியத்தைத் தேர்ந்தெடுக்கவும்.'),
                    txt('빈칸에 들어갈 가장 알맞은 것을 고르십시오.', learnerEnglish='Choose the most appropriate expression for the blank.', learnerTamil='காலியிடத்திற்குப் பொருத்தமான சொல்லைத் தேர்ந்தெடுக்கவும்.'),
                    txt('다음 글을 읽고 내용과 같은 것을 고르십시오.', learnerEnglish='Read the passage and choose the statement that matches it.', learnerTamil='பகுதியைப் படித்து அதனுடன் பொருந்தும் கூற்றைத் தேர்ந்தெடுக்கவும்.')],
        activities=[activity('eps-topik-reading-questions', 'select-one',
            txt(learnerEnglish='Review the five printed reading questions and choices.', learnerTamil='அச்சிடப்பட்ட ஐந்து வாசிப்பு வினாக்களையும் தேர்வுகளையும் பாருங்கள்.'),
            questions=reading_questions,
            note='All five printed reading questions and choices are preserved. No answer key is provided and no option is selected.')]),
]))

# Printed p.45: all listening questions, source track 192, and the printed listening script.
listening_questions = [
    {
        'id': 'listening-question-1',
        'prompt': txt('1.', learnerEnglish='Question 1', learnerTamil='வினா 1'),
        'options': [
            option('listening-question-1-option-1', '① 네, 칼로 씨한테 사과했어요.', '① ஆம், கார்லோவிடம் மன்னிப்பு கேட்டேன்.'),
            option('listening-question-1-option-2', '② 네, 칼로 씨와 말다툼을 했어요.', '② ஆம், கார்லோவுடன் வாக்குவாதம் செய்தேன்.'),
            option('listening-question-1-option-3', '③ 아니요, 칼로 씨한테 이야기했어요.', '③ இல்லை, கார்லோவிடம் பேசினேன்.'),
            option('listening-question-1-option-4', '④ 아니요, 칼로 씨와 화해했어요.', '④ இல்லை, கார்லோவுடன் சமாதானமானேன்.'),
        ],
    },
    {
        'id': 'listening-question-2',
        'prompt': txt('2.', learnerEnglish='Question 2', learnerTamil='வினா 2'),
        'options': [
            option('listening-question-2-option-1', '① 스물일곱 살이에요.', '① இருபத்தேழு வயது.'),
            option('listening-question-2-option-2', '② 동티모르에서 왔어요.', '② கிழக்கு திமோரிலிருந்து வந்தார்.'),
            option('listening-question-2-option-3', '③ 아궁 씨는 가족이 많아요.', '③ அகுங்-க்கு பெரிய குடும்பம் உள்ளது.'),
            option('listening-question-2-option-4', '④ 용접을 하고 있는 사람이에요.', '④ வெல்டிங் செய்து கொண்டிருக்கும் நபர்.'),
        ],
    },
    {
        'id': 'listening-question-3',
        'prompt': txt('3. 두 사람은 무엇에 대해 말하고 있습니까?', learnerEnglish='What are the two people talking about?', learnerTamil='இருவரும் எதைப் பற்றிப் பேசுகிறார்கள்?'),
        'options': [
            option('listening-question-3-option-1', '① 직장 예절', '① பணியிட ஒழுக்கம்'),
            option('listening-question-3-option-2', '② 직장 상사', '② பணியிட மேலதிகாரி'),
            option('listening-question-3-option-3', '③ 직장 업무', '③ பணியிட வேலை'),
            option('listening-question-3-option-4', '④ 직장 분위기', '④ பணியிடச் சூழ்நிலை'),
        ],
    },
    {
        'id': 'listening-question-4',
        'prompt': txt('4. 다음을 듣고 이어지는 말로 가장 알맞은 것을 고르십시오.', learnerEnglish='Listen and choose the most appropriate continuation.', learnerTamil='கேட்டு, தொடர்ந்து வரும் மிகவும் பொருத்தமான கூற்றைத் தேர்ந்தெடுக்கவும்.'),
        'options': [
            option('listening-question-4-option-1', '① 닛차난 씨가 오해를 했거든요.', '① நிட்சனன் தவறாகப் புரிந்துகொண்டார்.'),
            option('listening-question-4-option-2', '② 닛차난 씨가 짜증을 냈거든요.', '② நிட்சனன் எரிச்சலடைந்தார்.'),
            option('listening-question-4-option-3', '③ 닛차난 씨가 아주 성실하거든요.', '③ நிட்சனன் மிகவும் நேர்மையாக உழைப்பவர்.'),
            option('listening-question-4-option-4', '④ 닛차난 씨가 항상 부정적이거든요.', '④ நிட்சனன் எப்போதும் எதிர்மறையாக இருக்கிறார்.'),
        ],
    },
    {
        'id': 'listening-question-5',
        'prompt': txt('5. 다음 중 들은 내용과 같은 것은 무엇입니까?', learnerEnglish='Which statement matches what you heard?', learnerTamil='கேட்ட தகவலுடன் பொருந்தும் கூற்று எது?'),
        'options': [
            option('listening-question-5-option-1', '① 남자는 동료와 말다툼을 했습니다.', '① ஆண் சக ஊழியருடன் வாக்குவாதம் செய்தார்.'),
            option('listening-question-5-option-2', '② 여자는 남자의 말을 오해했습니다.', '② பெண் ஆணின் பேச்சைத் தவறாகப் புரிந்துகொண்டார்.'),
            option('listening-question-5-option-3', '③ 남자는 여자에게 미안하다고 말했습니다.', '③ ஆண் பெண்ணிடம் மன்னிப்பு கேட்டார்.'),
            option('listening-question-5-option-4', '④ 여자는 시끄러워서 남자의 말을 못 들었습니다.', '④ சத்தம் காரணமாக பெண்ணால் ஆணின் பேச்சைக் கேட்க முடியவில்லை.'),
        ],
    },
]
listening_script = [
    txt('1. 여: 칼로 씨한테 미안하다고 말했어요?', '1. Woman: Did you tell Carlo that you were sorry?', '1. பெண்: கார்லோவிடம் மன்னிப்பு கேட்டீர்களா?'),
    txt('2. 남: 아궁 씨가 누구예요?', '2. Man: Who is Agung?', '2. ஆண்: அகுங் யார்?'),
    txt('3. 여: 마두 씨 회사 동료들은 서로 친하게 잘 지내요? 남: 네, 서로 위해 주면서 즐겁게 일해요.', '3. Woman: Do Madhu’s company colleagues get along well with one another? Man: Yes, we work happily while caring for each other.', '3. பெண்: மாதுவின் நிறுவனச் சக ஊழியர்கள் ஒருவருக்கொருவர் நெருக்கமாகப் பழகுகிறார்களா? ஆண்: ஆம், ஒருவருக்கொருவர் அக்கறை காட்டிக்கொண்டு மகிழ்ச்சியாக வேலை செய்கிறோம்.'),
    txt('4. 남: 공장장님이 닛차난 씨를 많이 아끼는 것 같아요.', '4. Man: I think the factory manager cherishes Nitsanan.', '4. ஆண்: தொழிற்சாலை மேலாளர் நிட்சனனை மிகவும் மதிப்பதாக நினைக்கிறேன்.'),
    txt('5. 여: 푸깜 씨, 조금 전에 다라 씨하고 왜 싸운 거예요? 남: 다라 씨가 내 말에 대답을 안 해서 저를 무시하는 줄 알았어요. 여: 아마 기계 소리 때문에 못 들었을 거예요. 남: 맞아요. 제가 오해를 했어요. 그래서 다라 씨한테 미안하다고 말했어요.', '5. Woman: Pukam, why were you fighting with Dara a little while ago? Man: Dara did not answer me, so I thought she was ignoring me. Woman: Maybe she could not hear because of the machine noise. Man: That’s right. I misunderstood. So I apologized to Dara.', '5. பெண்: புகாம், சற்று முன்பு தாராவுடன் ஏன் சண்டையிட்டீர்கள்? ஆண்: தாரா என் பேச்சுக்குப் பதில் சொல்லாததால், அவர் என்னைப் புறக்கணிப்பதாக நினைத்தேன். பெண்: இயந்திரச் சத்தத்தால் கேட்காமல் போயிருக்கலாம். ஆண்: சரி. நான் தவறாகப் புரிந்துகொண்டேன். அதனால் தாராவிடம் மன்னிப்பு கேட்டேன்.'),
]
pages.append(page(10, 45,
    txt('듣기', 'LISTENING · EPS-TOPIK', learnerTamil='கேட்டல் · EPS-TOPIK'),
    [
        block('eps-topik-listening', 'listening', txt('듣기', 'LISTENING · EPS-TOPIK', learnerTamil='கேட்டல் · EPS-TOPIK'), 10, 45,
            illustration=illustration('listening/eps-topik-listening.webp', 'Printed EPS-TOPIK listening questions 1–5 and all choices; no answer is selected.'),
            paragraphs=[txt('[1~2] 다음을 듣고 물음에 알맞은 대답을 고르십시오.', learnerEnglish='[Questions 1–2] Listen and choose the appropriate answer to each question.', learnerTamil='[வினாக்கள் 1–2] கேட்டு, ஒவ்வொரு வினாவிற்கும் பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும்.')],
            audio={'track': 192, 'status': 'unavailable', 'note': 'The page references track 192, but no playable source recording was supplied or found in repository media files or the upload folder. The printed script on this page is transcribed separately and is not a substitute for the recording; no generated speech is presented as textbook audio.'},
            activities=[activity('eps-topik-listening-questions', 'select-one',
                txt(learnerEnglish='Review the five printed listening questions and choices.', learnerTamil='அச்சிடப்பட்ட ஐந்து கேட்புப் பயிற்சி வினாக்களையும் தேர்வுகளையும் பாருங்கள்.'),
                questions=listening_questions,
                note='All five printed listening questions and choices remain unanswered. The source track is unavailable; no option is selected.')]),
        block('printed-listening-script', 'listening', txt('듣기지문', learnerEnglish='Printed listening script', learnerTamil='அச்சிடப்பட்ட கேட்புப் பகுதி உரை'), 10, 45,
            illustration=illustration('listening/printed-listening-script.webp', 'Printed listening script for all five listening items on page 45.'),
            paragraphs=listening_script,
            source={'pdfPage': 10, 'printedPage': 45, 'verification': 'verified', 'note': 'The source prints the five-item listening script below the questions. It is transcribed here; no audio recording was supplied.'}),
    ]))

limitations = [
    'Tracks 188, 189, and 192 are printed on supplied pages, but no playable source recordings were supplied or found in repository media files or the upload folder. They are marked unavailable; no generated speech is presented as textbook audio.',
    'The supplied pages contain no answer key. Vocabulary and grammar exercise blanks, EPS-TOPIK answer choices, and all three self-assessment boxes remain unanswered or unmarked.',
    'Printed page 42 is intentionally blank except for a textbook revision notice; no chapter content has been invented for it.',
    'Tamil translations, romanization, grammar explanations, and flashcard example sentences are supplementary learner support, not printed textbook content.',
]
book = {
    'chapter': 33,
    'sourceFile': '33.pdf (user-provided source)',
    'verificationStatus': 'verified',
    'reviewedAt': '2026-12-21',
    'verificationNote': 'All ten supplied PDF pages were rendered as source scans and visually checked. PDF pages 1–10 map in order to printed pages 36–45. Printed p.42 is intentionally blank except for the publisher’s revision notice. The printed listening script on p.45 is present and transcribed; no playable source audio was supplied.',
    'limitations': limitations,
    'pages': pages,
}

CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
(CHAPTER_DIR / 'chapter-33.json').write_text(json.dumps(chapter_content, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(CHAPTER_DIR / 'chapter-33-book.json').write_text(json.dumps(book, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'Wrote chapter-33.json with {len(vocabulary)} vocabulary entries and chapter-33-book.json with {len(pages)} pages / {sum(len(p["blocks"]) for p in pages)} source blocks.')
