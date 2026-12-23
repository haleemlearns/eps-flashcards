import { existsSync, readFileSync, readdirSync } from "node:fs";
import path from "node:path";

const repositoryRoot = process.cwd();
const chapterDirectory = path.join(repositoryRoot, "src", "data", "chapters");
const examDirectory = path.join(repositoryRoot, "src", "data", "exams");
const files = readdirSync(chapterDirectory).filter((file) => /^chapter-\d{2}\.json$/.test(file)).sort();
const bookFiles = readdirSync(chapterDirectory).filter((file) => /^chapter-\d{2}-book\.json$/.test(file)).sort();
const allIds = new Set();
const chapterData = new Map();
const tamilScript = /\p{Script=Tamil}/u;
const latinScript = /\p{Script=Latin}/u;
const hangulScript = /\p{Script=Hangul}/u;
const verificationStatuses = new Set(["verified", "needs-review", "unavailable"]);
let totalVocabulary = 0;
let totalBookPages = 0;
let totalExamQuestions = 0;
const errors = [];

function isRecord(value) {
  return Boolean(value && typeof value === "object" && !Array.isArray(value));
}

function validateTamilText(value, context) {
  if (typeof value !== "string" || !tamilScript.test(value)) {
    errors.push(`${context}: learner-facing explanation must contain Tamil-script text.`);
  }
}

function validateMeanings(meanings, context) {
  if (!meanings || typeof meanings !== "object") {
    errors.push(`${context}: meanings must be an object with Tamil and English fields.`);
    return;
  }
  if (typeof meanings.tamilMeaning !== "string" || !tamilScript.test(meanings.tamilMeaning)) {
    errors.push(`${context}: tamilMeaning must contain Tamil-script text.`);
  }
  if (
    typeof meanings.englishMeaning !== "string" ||
    !latinScript.test(meanings.englishMeaning) ||
    tamilScript.test(meanings.englishMeaning)
  ) {
    errors.push(`${context}: englishMeaning must contain English/Latin text and no Tamil-script text.`);
  }
}

function publicAssetExists(assetPath, context) {
  if (typeof assetPath !== "string" || !assetPath.startsWith("/")) {
    errors.push(`${context}: expected a local public asset path beginning with /.`);
    return false;
  }
  const resolved = path.join(repositoryRoot, "public", assetPath.replace(/^\/+/, ""));
  if (!existsSync(resolved)) {
    errors.push(`${context}: missing local image at ${assetPath}.`);
    return false;
  }
  return true;
}

function validateBookText(text, context) {
  if (!isRecord(text)) {
    errors.push(`${context}: expected a source/translation text object.`);
    return;
  }
  const fields = ["korean", "sourceEnglish", "learnerEnglish", "learnerTamil"];
  const populated = fields.filter((field) => typeof text[field] === "string" && text[field].trim());
  if (!populated.length) errors.push(`${context}: at least one source or learner-text field is required.`);
  for (const field of fields) {
    if (text[field] !== undefined && (typeof text[field] !== "string" || !text[field].trim())) {
      errors.push(`${context}: ${field} must be non-empty text when supplied.`);
    }
  }
  if (text.learnerTamil && /\p{Letter}/u.test(text.learnerTamil) && !tamilScript.test(text.learnerTamil)) {
    errors.push(`${context}: learnerTamil text must contain Tamil-script text when it contains letters.`);
  }
  if (text.sourceEnglish && (!latinScript.test(text.sourceEnglish) || tamilScript.test(text.sourceEnglish))) {
    errors.push(`${context}: sourceEnglish must contain English/Latin text and no Tamil-script text.`);
  }
}

function validateNoSourceAnswerKeys(value, context) {
  if (Array.isArray(value)) {
    value.forEach((item, index) => validateNoSourceAnswerKeys(item, `${context}[${index}]`));
    return;
  }
  if (!isRecord(value)) return;
  for (const [key, nested] of Object.entries(value)) {
    if (["correctOptionId", "answerKey", "answers"].includes(key)) {
      errors.push(`${context}.${key}: source-book sidecars must not invent textbook answers.`);
    }
    if (key === "audio" && isRecord(nested)) {
      if (nested.status !== "unavailable" || !nested.note) {
        errors.push(`${context}.audio: unavailable textbook audio needs an explicit note; do not substitute generated speech.`);
      }
      if (["path", "file", "url", "src"].some((audioKey) => nested[audioKey])) {
        errors.push(`${context}.audio: this supplied PDF has no playable source audio.`);
      }
    }
    validateNoSourceAnswerKeys(nested, `${context}.${key}`);
  }
}

for (const file of files) {
  const chapterPath = path.join(chapterDirectory, file);
  let chapter;
  try {
    chapter = JSON.parse(readFileSync(chapterPath, "utf8"));
  } catch (error) {
    errors.push(`${file}: invalid JSON (${error.message})`);
    continue;
  }
  const expectedNumber = Number(file.match(/chapter-(\d{2})/)?.[1]);
  if (chapter.chapter !== expectedNumber) errors.push(`${file}: chapter number does not match its filename.`);
  if (!Array.isArray(chapter.vocabulary)) {
    errors.push(`${file}: vocabulary must be an array.`);
    continue;
  }
  chapterData.set(expectedNumber, chapter);
  if (!Array.isArray(chapter.categories)) errors.push(`${file}: categories must be an array.`);
  if (chapter.heroImage) publicAssetExists(chapter.heroImage, `${file} heroImage`);
  if (chapter.source?.verificationStatus && !verificationStatuses.has(chapter.source.verificationStatus)) {
    errors.push(`${file}: unsupported source verificationStatus ${chapter.source.verificationStatus}.`);
  }
  if (chapter.grammarLessons !== undefined) {
    if (!Array.isArray(chapter.grammarLessons)) {
      errors.push(`${file}: grammarLessons must be an array when supplied.`);
    } else {
      const lessonIds = new Set();
      for (const [lessonIndex, lesson] of chapter.grammarLessons.entries()) {
        if (!isRecord(lesson)) {
          errors.push(`${file} / grammar lesson ${lessonIndex + 1}: expected a lesson object.`);
          continue;
        }
        const context = `${file} / grammar lesson ${lesson.id ?? "(missing id)"}`;
        if (!lesson.id || lessonIds.has(lesson.id)) errors.push(`${context}: lesson IDs must be present and unique within the chapter.`);
        lessonIds.add(lesson.id);
        if (!lesson.koreanPattern || !lesson.tamilTitle || !lesson.beginnerSummaryTamil) {
          errors.push(`${context}: Korean pattern, Tamil title, and Tamil beginner summary are required.`);
        }
        validateTamilText(lesson.tamilTitle, `${context} title`);
        validateTamilText(lesson.beginnerSummaryTamil, `${context} summary`);
        if (!Array.isArray(lesson.sourcePages) || !lesson.sourcePages.length || lesson.sourcePages.some((page) => !Number.isInteger(page) || page < 1)) {
          errors.push(`${context}: at least one positive printed source page is required.`);
        }
        if (!Array.isArray(lesson.rules) || !lesson.rules.length) {
          errors.push(`${context}: at least one grammar rule is required.`);
        } else {
          for (const [index, rule] of lesson.rules.entries()) {
            const ruleContext = `${context} / rule ${index + 1}`;
            if (!isRecord(rule)) {
              errors.push(`${ruleContext}: expected a rule object.`);
              continue;
            }
            if (!rule.titleTamil || !rule.formula || !rule.explanationTamil) errors.push(`${ruleContext}: Tamil rule title, formula, and explanation are required.`);
            validateTamilText(rule.titleTamil, `${ruleContext} title`);
            validateTamilText(rule.explanationTamil, `${ruleContext} explanation`);
          }
        }
        if (!Array.isArray(lesson.examples) || !lesson.examples.length) {
          errors.push(`${context}: at least one grammar example is required.`);
        } else {
          for (const [index, example] of lesson.examples.entries()) {
            const exampleContext = `${context} / example ${index + 1}`;
            if (!isRecord(example)) {
              errors.push(`${exampleContext}: expected an example object.`);
              continue;
            }
            if (!example.korean || !example.romanization || !example.tamilMeaning || !["textbook", "guided-practice"].includes(example.source)) {
              errors.push(`${exampleContext}: Korean, romanization, Tamil meaning, and source type are required.`);
            }
            validateTamilText(example.tamilMeaning, `${exampleContext} meaning`);
            if (typeof example.romanization !== "string" || !latinScript.test(example.romanization) || hangulScript.test(example.romanization)) {
              errors.push(`${exampleContext}: romanization must use Latin script only.`);
            }
            if (example.source === "textbook" && (!Number.isInteger(example.sourcePage) || !Array.isArray(lesson.sourcePages) || !lesson.sourcePages.includes(example.sourcePage))) {
              errors.push(`${exampleContext}: textbook examples must cite one of the lesson's printed source pages.`);
            }
          }
        }
        if (lesson.tipTamil) validateTamilText(lesson.tipTamil, `${context} tip`);
      }
    }
  }
  if (chapter.practicePattern) {
    const pattern = chapter.practicePattern;
    const context = `${file} / practicePattern`;
    if (!pattern.korean || !pattern.romanization) errors.push(`${context}: Korean and romanization are required.`);
    if (typeof pattern.romanization === "string" && (!latinScript.test(pattern.romanization) || hangulScript.test(pattern.romanization))) {
      errors.push(`${context}: romanization must use Latin script only.`);
    }
    validateMeanings(pattern, context);
  }

  for (const item of chapter.vocabulary) {
    totalVocabulary += 1;
    const context = `${file} / ${item.id ?? "(missing id)"}`;
    const required = ["id", "chapter", "korean", "romanization", "tamilMeaning", "englishMeaning", "category", "image", "audio", "exampleSentence", "difficulty"];
    for (const field of required) {
      if (item[field] === undefined || item[field] === null || item[field] === "") {
        // A null audio value is intentional: the app uses browser speech synthesis.
        if (!(field === "audio" && item[field] === null)) errors.push(`${context}: missing ${field}.`);
      }
    }

    if (item.chapter !== expectedNumber) errors.push(`${context}: item chapter does not match ${file}.`);
    if (typeof item.romanization !== "string" || !latinScript.test(item.romanization) || hangulScript.test(item.romanization)) {
      errors.push(`${context}: romanization must use Latin script only.`);
    }
    const exampleRomanization = item.exampleSentence?.romanization;
    if (typeof exampleRomanization !== "string" || !latinScript.test(exampleRomanization) || hangulScript.test(exampleRomanization)) {
      errors.push(`${context}: example sentence romanization must use Latin script only.`);
    }
    if (!item.exampleSentence || !["textbook", "guided-practice"].includes(item.exampleSentence.source)) {
      errors.push(`${context}: exampleSentence.source must identify textbook text or supplementary guided practice.`);
    }
    if (allIds.has(item.id)) errors.push(`${file}: duplicate vocabulary id ${item.id}.`);
    allIds.add(item.id);
    if (Array.isArray(chapter.categories) && !chapter.categories.includes(item.category)) {
      errors.push(`${context}: category is not listed in chapter.categories.`);
    }
    if (!["easy", "medium", "hard"].includes(item.difficulty)) errors.push(`${context}: unsupported difficulty ${item.difficulty}.`);

    validateMeanings(item, context);
    validateMeanings(item.exampleSentence, `${context} exampleSentence`);
    if (item.sourceEnglish !== undefined && (typeof item.sourceEnglish !== "string" || !latinScript.test(item.sourceEnglish) || tamilScript.test(item.sourceEnglish))) {
      errors.push(`${context}: sourceEnglish must be a printed Latin-script English gloss, separate from learnerEnglishMeaning.`);
    }
    if (!item.exampleSentence || ["korean", "romanization"].some((field) => !item.exampleSentence[field])) {
      errors.push(`${context}: example sentence is missing Korean or romanization text.`);
    }
    if (typeof item.audio !== "string" && item.audio !== null) {
      errors.push(`${context}: audio must be a local path or null for browser-generated speech.`);
    }

    const localImage = typeof item.image === "string" ? path.join(repositoryRoot, "public", item.image.replace(/^\/+/, "")) : "";
    if (item.image && !existsSync(localImage)) errors.push(`${context}: missing image at ${item.image}.`);
    if (!Array.isArray(item.tags)) errors.push(`${context}: tags must be an array.`);

    // Chapter 1's two illustrated vocabulary spreads must use the supplied book crops.
    if (
      expectedNumber === 1 &&
      ["Countries", "Occupations"].includes(item.category) &&
      typeof item.image === "string" &&
      !item.image.endsWith(".webp")
    ) {
      errors.push(`${context}: country/occupation artwork must reference its supplied-page WebP crop.`);
    }
    if (expectedNumber === 1 && (!item.sourceEnglish || ![51, 54].includes(item.sourcePage))) {
      errors.push(`${context}: Chapter 1 vocabulary needs its printed English gloss and printed source page.`);
    }
  }

  if (expectedNumber === 9) {
    if (chapter.vocabulary.length !== 37) errors.push(`${file}: Chapter 9 must include all 37 vocabulary items transcribed from pages 131 and 134.`);
    const expectedCategoryCounts = { Food: 12, "Food words": 5, Numbers: 10, Classifiers: 10 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 9 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["비빔밥", "bibimbap", 131], ["김밥", "gimbap", 131], ["우동", "udon", 131], ["라면", "ramen", 131],
      ["김치찌개", "kimchi stew", 131], ["된장찌개", "soybean paste stew", 131], ["불고기", "bulgogi", 131], ["돈가스", "pork cutlet", 131],
      ["자장면", "black-bean-sauce noodles", 131], ["탕수육", "sweet and sour pork", 131], ["피자", "pizza", 131], ["치킨", "chicken", 131],
      ["좋아하다", "to like", 131], ["싫어하다", "to dislike", 131], ["맛있다", "to be delicious", 131], ["맛없다", "to be not delicious", 131], ["좀", "please", 131],
      ["하나", "one", 134], ["둘", "two", 134], ["셋", "three", 134], ["넷", "four", 134], ["다섯", "five", 134],
      ["여섯", "six", 134], ["일곱", "seven", 134], ["여덟", "eight", 134], ["아홉", "nine", 134], ["열", "ten", 134],
      ["개", "unit (thing)", 134], ["명", "unit (person)", 134], ["분", "unit (person/honorific)", 134], ["마리", "unit (animal)", 134], ["권", "unit (volume)", 134],
      ["공기", "bowl", 134], ["그릇", "dish", 134], ["접시", "plate", 134], ["잔", "cup", 134], ["병", "bottle", 134],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 131 and 134.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![131, 134].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 9 vocabulary ${item.id} needs its printed English gloss and source page 131 or 134.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 9 vocabulary ${item.id} must not reference an unsupplied audio recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["주세요", "하고"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 9 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 130 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 9 source review must list printed pages 130–139 in order.`);
    }
  }
  if (expectedNumber === 10) {
    if (chapter.vocabulary.length !== 42) errors.push(`${file}: Chapter 10 must include all 42 vocabulary items printed on pages 141 and 144.`);
    const expectedCategoryCounts = { "Description words": 12, "Fruit & related words": 7, "Money & payment": 9, "Shopping actions": 7, "Related shopping words": 7 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 10 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["크다", "to be big", 141], ["작다", "to be small", 141], ["싱싱하다", "to be fresh", 141], ["상하다", "to be spoiled", 141],
      ["많다", "to be many/much", 141], ["적다", "to be few", 141], ["싸다", "to be cheap", 141], ["비싸다", "to be expensive", 141],
      ["가볍다", "to be light", 141], ["무겁다", "to be heavy", 141], ["길다", "to be long", 141], ["짧다", "to be short", 141],
      ["과일", "fruit", 141], ["수박", "watermelon", 141], ["딸기", "strawberry", 141], ["오렌지", "orange", 141],
      ["상자", "box", 141], ["잘", "well", 141], ["원", "won (Korean currency)", 141],
      ["지폐", "banknote", 144], ["동전", "coin", 144], ["돈", "money", 144], ["백", "hundred", 144], ["천", "thousand", 144],
      ["만", "ten thousand", 144], ["현금", "cash", 144], ["신용카드", "credit card", 144], ["상품권", "gift certificate", 144],
      ["값/가격", "price", 144], ["값을 깎다", "to bargain", 144], ["계산하다", "to pay", 144], ["넣다", "to put in", 144],
      ["포장하다/싸다", "to wrap up", 144], ["바꾸다/교환하다", "to exchange", 144], ["환불하다", "to refund", 144],
      ["바지", "pants", 144], ["들다", "to hold", 144], ["어지럽다", "to be messy", 144], ["함께", "together", 144],
      ["신발", "shoes", 144], ["닫다", "to close", 144], ["종이 가방", "paper bag", 144],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 141 and 144.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![141, 144].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 10 vocabulary ${item.id} needs its printed English gloss and source page 141 or 144.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 10 vocabulary ${item.id} must not reference an unsupplied audio recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-네요", "-아/어 주세요"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 10 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 140 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 10 source review must list printed pages 140–149 in order.`);
    }
  }
  if (expectedNumber === 11) {
    if (chapter.vocabulary.length !== 49) errors.push(`${file}: Chapter 11 must include all 49 vocabulary items transcribed from pages 151 and 154.`);
    const expectedCategoryCounts = { "Waste types": 8, "Waste disposal": 6, "Related words": 4, Laundry: 7, Cleaning: 8, Cooking: 7, "Household words": 9 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 11 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["일반쓰레기", "general waste", 151], ["음식물쓰레기", "food waste", 151], ["재활용품", "recyclable materials", 151], ["헌 옷", "old clothes", 151],
      ["유리", "glass", 151], ["종이", "paper", 151], ["캔", "cans", 151], ["플라스틱", "plastic", 151],
      ["쓰레기봉투에 넣다", "to put in a trash bag", 151], ["음식물 쓰레기통에 버리다", "to throw away in the food waste bin", 151],
      ["따로 버리다", "to throw away separately", 151], ["수거함에 버리다", "to throw in a collection bin", 151],
      ["음식물 쓰레기봉투에 넣다", "to put in a food waste bag", 151], ["쓰레기를 버리다", "to throw away trash", 151],
      ["같이", "together", 151], ["일", "work", 151], ["시작하다", "to start", 151], ["그래서", "so", 151],
      ["빨래", "laundry", 154], ["세탁기를 돌리다", "to run the washing machine", 154], ["빨래를 널다", "to hang the laundry", 154],
      ["빨래를 걷다", "to take down the laundry", 154], ["다리미", "iron", 154], ["옷을 다리다", "to iron clothes", 154],
      ["옷을 개다", "to fold clothes", 154], ["청소", "cleaning", 154], ["먼지를 털다", "to dust off", 154],
      ["정리하다", "to organize", 154], ["빗자루", "broom", 154], ["쓸다", "to sweep", 154],
      ["청소기를 돌리다", "to run the vacuum cleaner", 154], ["걸레", "cleaning cloth", 154], ["닦다", "to wipe", 154],
      ["요리", "cooking", 154], ["밥솥", "rice cooker", 154], ["밥을 하다/짓다", "to cook rice", 154],
      ["음식을 만들다", "to make food", 154], ["설거지를 하다", "to wash the dishes", 154],
      ["전기밥솥", "electric rice cooker", 154], ["프라이팬", "frying pan", 154], ["세탁 세제", "laundry detergent", 154],
      ["주방 세제", "dish-soap", 154], ["바닥", "floor", 154], ["창문", "window", 154], ["갑자기", "suddenly", 154],
      ["왜", "why", 154], ["도와주다", "to help", 154], ["그러면", "then", 154], ["천천히", "slowly", 154],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 151 and 154.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![151, 154].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 11 vocabulary ${item.id} needs its printed English gloss and source page 151 or 154.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 11 vocabulary ${item.id} must not reference an unsupplied audio recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-아야/어야 되다", "-(으)ㄹ게요"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 11 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 150 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 11 source review must list printed pages 150–159 in order.`);
    }
  }
  if (expectedNumber === 12) {
    if (chapter.vocabulary.length !== 39) errors.push(`${file}: Chapter 12 must include all 39 vocabulary entries transcribed from pages 161 and 164.`);
    const expectedCategoryCounts = { "Transport modes": 12, "Transport places": 5, "Travel question words": 6, Movement: 12, "Related movement words": 4 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 12 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["타다", "to ride", 161], ["마을버스", "local bus", 161], ["시내버스", "city bus", 161],
      ["시외/고속버스", "intercity/express bus", 161], ["택시", "taxi", 161], ["기차", "train", 161],
      ["KTX(고속 열차)", "Highspeed train\nKorea Train Express", 161], ["지하철", "subway", 161],
      ["비행기", "airplane", 161], ["배", "ship", 161], ["자전거", "bicycle", 161], ["오토바이", "motorcycle", 161],
      ["버스 정류장", "bus stop", 161], ["버스 터미널", "bus terminal", 161], ["기차역", "train station", 161],
      ["지하철역", "subway station", 161], ["공항", "airport", 161], ["어떻게", "how", 161], ["번", "times", 161],
      ["얼마나", "how much", 161], ["걸리다", "to take (time)", 161], ["트럭", "truck", 161], ["쯤", "about/approximately", 161],
      ["타고 가다", "to go by (mode of transportation)", 164], ["타고 오다", "to come by (mode of transportation)", 164],
      ["걸어가다", "to go on foot", 164], ["걸어오다", "to come on foot", 164], ["내리다", "to get off", 164],
      ["갈아타다/환승하다", "to transfer (bus/train/subway)", 164], ["지나다", "to pass", 164], ["걷다", "to walk", 164],
      ["출근 시간", "work start time", 164], ["퇴근 시간", "work end time", 164], ["출퇴근 시간", "rush hour", 164],
      ["차가 막히다", "to have a traffic jam", 164], ["가깝다", "to be close", 164], ["멀다", "to be far", 164],
      ["늦다", "to be late", 164], ["미안하다", "to be sorry", 164],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 161 and 164.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![161, 164].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 12 vocabulary ${item.id} needs its printed English gloss and source page 161 or 164.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 12 vocabulary ${item.id} must not reference an unsupplied audio recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["(으)로", "-아/어서"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 12 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 160 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 12 source review must list printed pages 160–169 in order.`);
    }
  }
  if (expectedNumber === 13) {
    if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 13 must include all 32 vocabulary entries transcribed from pages 171 and 174.`);
    const expectedCategoryCounts = { Exercise: 3, Meetings: 3, "Religious life": 3, Relaxation: 3, "Related places": 3, "Time and appointments": 4, "Work and free time": 4, "Feelings and moods": 4, "Related words": 5 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 13 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["축구하다", "to play soccer", 171], ["헬스를 하다", "to work out", 171], ["탁구를 치다", "to play table tennis", 171],
      ["고향 사람을 만나다", "to meet hometown people", 171], ["고향 음식을 먹다", "to eat hometown food", 171],
      ["친구 집을 방문하다", "to visit a friend's house", 171], ["교회/절/사원에 가다", "to go to church/temple/mosque", 171],
      ["기도를 하다", "to pray", 171], ["예불을 드리다", "to attend a Buddhist service", 171], ["낮잠을 자다", "to take a nap", 171],
      ["피시방에서 게임을 하다", "to play games at a PC room", 171], ["노래방에서 노래를 부르다", "to sing (a song) at a karaoke room", 171],
      ["운동장", "sports field", 171], ["헬스장", "gym", 171], ["탁구장", "table tennis hall", 171],
      ["시간이 있다", "to have time", 174], ["시간이 없다", "to not have time", 174], ["일이 많다", "to have a lot of work", 174],
      ["일이 적다", "to have little work", 174], ["약속이 있다", "to have an appointment", 174], ["약속이 없다", "to not have an appointment", 174],
      ["바쁘다", "to be busy", 174], ["한가하다", "to not be busy", 174], ["기분이 좋다", "to feel good", 174],
      ["기쁘다", "to be happy", 174], ["슬프다", "to be sad", 174], ["피곤하다", "to be tired", 174],
      ["재미없다", "to be uninteresting", 174], ["즐겁다", "to be enjoyable", 174], ["심심하다", "to be bored", 174],
      ["술", "alcohol", 174], ["돼지고기", "pork", 174],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 171 and 174.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![171, 174].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 13 vocabulary ${item.id} needs its printed English gloss and source page 171 or 174.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 13 vocabulary ${item.id} must not reference an unsupplied textbook recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)ㄹ 거예요", "못"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 13 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 170 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 13 source review must list printed pages 170–179 in order.`);
    }
  }
  if (expectedNumber === 14) {
    if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 14 must include all 32 vocabulary entries transcribed from pages 181 and 184.`);
    const expectedCategoryCounts = { "Location and directions": 11, "Related words": 10, "Movement verbs": 9, "Crossing and road features": 2 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 14 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["의자 위", "on (the chair)", 181], ["의자 아래/밑", "under/beneath (the chair)", 181],
      ["건물 앞", "in front of (the building)", 181], ["건물 뒤", "behind (the building)", 181],
      ["건물 안", "inside (the building)", 181], ["건물 밖", "outside (the building)", 181],
      ["건물 옆", "next to (the building)", 181], ["건물 사이", "between (the buildings)", 181],
      ["왼쪽", "left hand side", 181], ["오른쪽", "right hand side", 181],
      ["건너편/맞은편", "across from/opposite", 181], ["이쪽", "this way", 181],
      ["저쪽", "that way", 181], ["그쪽", "over there", 181], ["어느 쪽", "which way", 181], ["층", "floor", 181],
      ["내려가다", "to go down", 184], ["내려오다", "to come down", 184], ["올라가다", "to go up", 184],
      ["올라오다", "to come up", 184], ["들어가다", "to go in", 184], ["들어오다", "to come in", 184],
      ["나가다", "to go out", 184], ["나오다", "to come out", 184], ["건너가다", "to cross (the street)", 184],
      ["횡단보도", "crosswalk", 184], ["육교", "overpass", 184], ["옥상", "rooftop", 184],
      ["지하", "underground", 184], ["근처", "nearby", 184], ["사거리", "intersection", 184], ["마트", "mart", 184],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 181 and 184.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![181, 184].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 14 vocabulary ${item.id} needs its printed English gloss and source page 181 or 184.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 14 vocabulary ${item.id} must not reference an unsupplied textbook recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)로", "-(으)세요"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 14 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 180 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 14 source review must list printed pages 180–189 in order.`);
    }
  }
  if (expectedNumber === 15) {
    if (chapter.vocabulary.length !== 33) errors.push(`${file}: Chapter 15 must include all 33 vocabulary entries from printed pages 191 and 194.`);
    const expectedCategoryCounts = { Clothing: 7, Footwear: 6, "Headwear & accessories": 4, Colors: 12, "Related words": 4 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 15 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["입다", "to wear (clothes)", 191], ["청바지", "jeans", 191], ["티셔츠", "t-shirt", 191],
      ["잠바(점퍼)", "jacket", 191], ["원피스", "dress", 191], ["치마", "skirt", 191], ["반바지", "shorts", 191],
      ["신다", "to wear (shoes)", 191], ["운동화", "sneakers", 191], ["슬리퍼", "slippers", 191],
      ["구두", "(formal) shoes", 191], ["양말", "socks", 191], ["장화", "rain boots", 191],
      ["쓰다", "to wear (on the head)", 191], ["안경", "glasses", 191], ["선글라스", "sunglasses", 191], ["모자", "cap", 191],
      ["빨간색", "red", 194], ["주황색", "orange", 194], ["노란색", "yellow", 194], ["초록색", "green", 194],
      ["하늘색", "sky blue", 194], ["파란색", "blue", 194], ["보라색", "violet", 194], ["분홍색", "pink", 194],
      ["회색", "gray", 194], ["까만색", "black", 194], ["하얀색", "white", 194], ["갈색", "brown", 194],
      ["쇼핑몰", "shopping mall", 194], ["결혼식", "wedding", 194], ["밝다", "to be bright", 194], ["어둡다", "to be dark", 194],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 191 and 194.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![191, 194].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 15 vocabulary ${item.id} needs its printed English gloss and source page 191 or 194.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 15 vocabulary ${item.id} must not reference an unsupplied textbook recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-고 있다 (state)", "-(으)ㄴ"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 15 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 190 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 15 source review must list printed pages 190–199 in order.`);
    }
  }
  if (expectedNumber === 18) {
    if (chapter.vocabulary.length !== 33) errors.push(`${file}: Chapter 18 must include all 33 vocabulary items from printed pages 221 and 224.`);
    const expectedCategoryCounts = { "Indoor Hobbies": 9, "Outdoor Hobbies": 6, "Sports: 하다": 5, "Sports: 치다": 4, "Sports: 타다": 3, "Related Words": 6 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 18 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["독서하다", "to read(books)", 221], ["외국어를 배우다", "to learn a foreign language", 221],
      ["음악을 듣다", "to listen to music", 221], ["노래하다", "to sing", 221],
      ["영화를 보다", "to watch movies", 221], ["그림을 그리다", "to draw", 221],
      ["기타를 치다", "to play the guitar", 221], ["피아노를 치다", "to play the piano", 221],
      ["춤을 추다", "to dance", 221], ["낚시하다", "to fish", 221], ["여행하다", "to travel", 221],
      ["등산하다", "to hike", 221], ["사진을 찍다", "to take photos", 221],
      ["운동 경기를 보다", "to watch sports", 221], ["콘서트를 보다", "to go to concerts", 221],
      ["힘들다", "to be difficult", 221], ["살다", "to live", 221], ["자주", "often", 221],
      ["인터넷", "internet", 221], ["주로", "mainly", 221],
      ["축구", "soccer", 224], ["농구", "basketball", 224], ["야구", "baseball", 224],
      ["수영", "swimming", 224], ["조깅", "jogging", 224], ["테니스", "tennis", 224],
      ["배드민턴", "badminton", 224], ["볼링", "bowling", 224], ["골프", "golf", 224],
      ["스케이트", "skate", 224], ["스키", "ski", 224], ["자전거", "bicycle", 224],
      ["동호회", "club", 224],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 221 and 224.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![221, 224].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 18 vocabulary ${item.id} needs its printed English gloss and source page 221 or 224.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 18 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-는 것", "-(으)ㄹ까요?"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 18 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 220 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 18 source review must list printed pages 220–229 in order.`);
    }
  }
  if (expectedNumber === 19) {
    if (chapter.vocabulary.length !== 38) errors.push(`${file}: Chapter 19 must include all 38 vocabulary items from printed pages 231 and 234.`);
    const expectedCategoryCounts = { "Taste of Food": 8, "Related Words": 6, "Meat & Fish": 4, Vegetables: 4, Seasonings: 4, "Cooking Methods": 8, "Related Cooking Words": 4 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 19 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["맛이 좋다", "to be tasty", 231], ["맵다", "to be spicy", 231], ["달다", "to be sweet", 231], ["짜다", "to be salty", 231],
      ["싱겁다", "to be bland", 231], ["쓰다", "to be bitter", 231], ["시다", "to be sour", 231], ["고소하다", "to be nutty", 231],
      ["레몬", "lemon", 231], ["한번", "once", 231], ["요리법", "cooking method", 231], ["요리 교실", "cooking class", 231],
      ["다니다", "to attend", 231], ["떡볶이", "tteokbokki", 231],
      ["소고기", "beef", 234], ["돼지고기", "pork", 234], ["닭고기", "chicken", 234], ["생선", "fish", 234],
      ["파", "green onion", 234], ["양파", "onion", 234], ["마늘", "garlic", 234], ["당근", "carrot", 234],
      ["소금", "salt", 234], ["설탕", "sugar", 234], ["후추", "pepper", 234], ["간장", "soy sauce", 234],
      ["깎다", "to peel", 234], ["썰다", "to slice", 234], ["끓이다", "to boil (in broth)", 234], ["삶다", "to boil (in water)", 234],
      ["찌다", "to steam", 234], ["굽다", "to grill", 234], ["볶다", "to stir fry", 234], ["튀기다", "to deep fry", 234],
      ["만두", "dumplings", 234], ["데우다", "to reheat", 234], ["계란", "egg", 234], ["떡", "rice cake", 234],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 231 and 234.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![231, 234].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 19 vocabulary ${item.id} needs its printed English gloss and source page 231 or 234.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 19 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-아/어 보다", "-아/어서(순차)"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 19 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 230 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 19 source review must list printed pages 230–239 in order.`);
    }
  }
  if (expectedNumber === 20) {
    if (chapter.vocabulary.length !== 31) errors.push(`${file}: Chapter 20 must include all 31 vocabulary items from printed pages 241 and 244.`);
    const expectedCategoryCounts = { "Internet Vocabulary": 12, "Internet Related Words": 3, "Smartphone Vocabulary": 12, "Smartphone Related Words": 4 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 20 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["인터넷", "internet", 241], ["웹사이트", "website", 241], ["홈페이지", "homepage", 241], ["블로그", "blog", 241],
      ["이메일", "e-mail", 241], ["검색", "search", 241], ["채팅", "chatting", 241], ["화상 채팅", "video chat", 241],
      ["회원 가입/회원 탈퇴", "sign up/delete one's account", 241], ["아이디/비밀번호", "ID/password", 241],
      ["로그인/로그아웃", "log in/log out", 241], ["인터넷 카페", "internet cafe", 241],
      ["글", "post", 241], ["쓰다", "to write", 241], ["보내다", "to send", 241],
      ["스마트폰", "smartphone", 244], ["애플리케이션(앱)", "phone application (app)", 244],
      ["에스엔에스(SNS)", "social media, social networking service (SNS)", 244], ["모바일 메신저", "mobile messenger", 244],
      ["이모티콘", "emoticon", 244], ["와이파이", "wifi", 244], ["메시지를 보내다", "to send a message", 244],
      ["메시지를 확인하다", "to check a message", 244], ["댓글을 달다", "to post a comment", 244],
      ["올리다/업로드하다", "to upload", 244], ["내려받다/다운로드하다", "to download", 244], ["저장하다", "to save", 244],
      ["맛집", "famous restaurant", 244], ["가르치다", "to teach", 244], ["보이다", "to show", 244], ["이야기하다", "to talk", 244],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 241 and 244.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![241, 244].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 20 vocabulary ${item.id} needs its printed English gloss and source page 241 or 244.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 20 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-고 있다(진행)", "-(으)ㄹ래요"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 20 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 240 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 20 source review must list printed pages 240–249 in order.`);
    }
  }
  if (expectedNumber === 22) {
    if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 22 must include all 32 vocabulary items printed on pages 261 and 264.`);
    const expectedCategoryCounts = { "Symptoms 2": 12, "Related Words": 4, "Medications and Treatments": 16 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 22 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["열이 나다/있다", "to have a fever", 261], ["콧물이 나다", "to have a runny nose", 261],
      ["목이 붓다", "to have a sore throat", 261], ["기침을 하다", "to cough", 261],
      ["어지럽다", "to feel dizzy", 261], ["가렵다", "to feel itchy", 261],
      ["소화가 안 되다", "to have indigestion", 261], ["배탈이 나다", "to have an upset stomach", 261],
      ["설사를 하다", "to have diarrhea", 261], ["토하다", "to vomit", 261],
      ["뼈가 부러지다", "to have a broken bone", 261], ["손이 베이다", "to cut one's hand", 261],
      ["마스크", "mask", 261], ["비상약", "emergency medicine", 261],
      ["졸리다", "to feel drowsy", 261], ["보관하다", "to store", 261],
      ["연고", "ointment", 264], ["붕대", "gauze bandage", 264], ["파스", "pain relief patch", 264],
      ["밴드", "band-aid", 264], ["알약", "pill", 264], ["영양제", "nutritional supplements", 264],
      ["반창고", "adhesive plaster", 264], ["소독약", "disinfectant", 264],
      ["약을 먹다", "to take medicine", 264], ["약을 뿌리다", "to spray medicine", 264],
      ["소독을 하다", "to disinfect", 264], ["연고를 바르다", "to apply ointment", 264],
      ["밴드를 붙이다", "to apply a band-aid", 264], ["파스를 붙이다", "to apply a pain relief patch", 264],
      ["찜질을 하다", "to apply a heat compress", 264], ["붕대를 감다", "to wrap a bandage", 264],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean terms, English glosses, and page sequence from pp. 261 and 264.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![261, 264].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 22 vocabulary ${item.id} needs its printed English gloss and source page 261 or 264.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 22 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)니까", "-(으)ㄴ 후에"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 22 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 260 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 22 source review must list printed pages 260–269 in order.`);
    }
  }
  if (expectedNumber === 23) {
    if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 23 must include all 32 vocabulary terms printed on pages 271 and 274.`);
    const expectedCategoryCounts = { "Postal Mail": 23, "The Post Office": 9 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 23 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["편지 봉투", "letter envelope", 271], ["보내는 사람/발신인", "sender", 271], ["주소", "address", 271],
      ["우편번호", "post code", 271], ["우표", "stamp", 271], ["받는 사람/수취인", "recipient", 271],
      ["우편물", "mail", 271], ["일반 우편", "standard mail", 271], ["등기 우편", "registered mail", 271],
      ["국내 소포", "domestic package", 271], ["국제 우편", "international mail", 271], ["우체통", "mailbox", 271],
      ["택배", "package delivery service", 271], ["등기 소포", "registered package", 271],
      ["익일 특급", "next-day delivery", 271], ["일반 소포", "regular package", 271], ["항공 우편", "air mail", 271],
      ["선박 우편", "surface mail", 271], ["국제 특급 우편(EMS)", "Express Mail Service (EMS)", 271],
      ["하루", "one day", 271], ["이틀", "two days", 271], ["사흘", "three days", 271], ["나흘", "four days", 271],
      ["부치다", "to send", 274], ["배송하다", "to deliver", 274], ["받다", "to receive", 274],
      ["주소를 쓰다", "to write an address", 274], ["포장하다", "to pack", 274], ["요금을 내다", "to pay a fee", 274],
      ["킬로그램 (kg)", "kilogram (kg)", 274], ["저울에 올리다", "to place on a scale", 274], ["무게를 재다", "to weigh", 274],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean terms, English glosses, and page sequence from pp. 271 and 274.`);
    }
    // Some terms are labels inside shared diagrams or related-word strips; require one isolated crop per vocabulary item.
    const chapter23ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-23/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 23 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter23ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 23 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter23ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![271, 274].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 23 vocabulary ${item.id} needs its printed English gloss and source page 271 or 274.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 23 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-는데/(으)ㄴ데(배경)", "-지요?"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 23 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 270 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 23 source review must list printed pages 270–279 in order.`);
    }
  }
  if (expectedNumber === 24) {
    if (chapter.vocabulary.length !== 40) errors.push(`${file}: Chapter 24 must include all 40 vocabulary items printed on pages 281 and 284.`);
    const expectedCategoryCounts = { "Bank Accounts": 22, Banking: 18 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 24 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["은행", "bank", 281], ["통장", "bankbook", 281], ["도장", "seal", 281], ["예금주", "account holder", 281],
      ["계좌 번호", "account number", 281], ["서명", "signature", 281], ["거래 날짜", "transaction date", 281],
      ["찾으신 금액", "amount withdrawn", 281], ["맡기신 금액", "amount deposited", 281], ["남은 금액", "remaining amount", 281],
      ["번호표를 뽑다", "to take a ticket number", 281], ["창구", "counter", 281], ["신청서", "application form", 281],
      ["체크 카드", "debit card", 281], ["작성하다", "to fill out", 281], ["거주지", "residence", 281],
      ["증명", "proof", 281], ["모바일 뱅킹", "mobile banking", 281], ["서류", "document", 281],
      ["신청하다", "to apply", 281], ["준비하다", "to prepare", 281], ["이용하다", "to use", 281],
      ["현금 인출기(ATM)", "Automated Teller Machine", 284], ["입금", "deposit", 284], ["잔액 조회", "balance inquiry", 284],
      ["출금", "money-withdrawal", 284], ["송금", "money transfer", 284], ["계좌 이체", "bank transfer", 284],
      ["통장 정리", "bankbook update", 284], ["버튼을 누르다", "to press the button", 284],
      ["환전하다", "to exchange currency", 284], ["환율이 오르다", "to have a rise in the exchange rate", 284],
      ["환율이 내리다", "to have a fall in the exchange rate", 284], ["거래 내역", "transaction history", 284],
      ["외국인 등록증", "residence card", 284], ["달러", "dollar", 284], ["예금하다", "to deposit", 284],
      ["돈을 찾다", "to take out money", 284], ["돈을 보내다", "to send money", 284], ["돈을 넣다", "to put in money", 284],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean terms, English glosses, and page sequence from pp. 281 and 284.`);
    }
    // Some Chapter 24 terms are printed as labels within shared diagrams or related-word strips; each has its own isolated crop.
    const chapter24ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-24/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 24 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter24ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 24 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter24ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![281, 284].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 24 vocabulary ${item.id} needs its printed English gloss and source page 281 or 284.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 24 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)려고", "-(으)면 되다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 24 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 280 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 24 source review must list printed pages 280–289 in order.`);
    }
  }
  if (expectedNumber === 25) {
    if (chapter.vocabulary.length !== 19) errors.push(`${file}: Chapter 25 must include all 19 vocabulary items printed on pages 291 and 294.`);
    const expectedCategoryCounts = { "Educational Programs": 10, "Program Participation": 9 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 25 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["한국어 교육", "Korean language education", 291], ["컴퓨터 교육", "computer education", 291],
      ["법률 교육", "legal education", 291], ["직업 훈련", "job training", 291],
      ["안전 교육", "safety education", 291], ["문화 체험", "cultural experience", 291],
      ["외국인근로자지원센터", "Foreign Workers Support Center", 291], ["맞다", "to be right/correct", 291],
      ["여러", "several", 291], ["다", "all", 291],
      ["수업을 듣다", "to take a class", 294], ["상담을 받다", "to receive counseling", 294],
      ["통역 서비스를 이용하다", "to use interpretation services", 294], ["행사에 참여하다", "to participate in an event", 294],
      ["무료 진료를 받다", "to receive free medical treatment", 294], ["자원봉사를 하다", "to volunteer", 294],
      ["떨리다", "to be nervous", 294], ["걱정하다", "to be worried", 294],
      ["갖다주다", "to bring (something to someone)", 294],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean terms, English glosses, and page sequence from pp. 291 and 294.`);
    }
    // The related-word strips (v007–v010 and v017–v019) are text-only; their crops use nearby representative source artwork.
    const chapter25ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-25/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 25 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter25ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 25 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter25ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![291, 294].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 25 vocabulary ${item.id} needs its printed English gloss and source page 291 or 294.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 25 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)러", "-기 때문에"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 25 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 290 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 25 source review must list printed pages 290–299 in order.`);
    }
  }
  if (expectedNumber === 26) {
    if (chapter.vocabulary.length !== 42) errors.push(`${file}: Chapter 26 must include all 42 labeled vocabulary and related-word entries from pages 301 and 304.`);
    const expectedCategoryCounts = { "Housing Culture": 18, "Food Culture": 24 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 26 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["한옥", "hanok (traditional Korean house)", 301], ["지붕", "roof", 301], ["마당", "yard", 301],
      ["대문", "main gate", 301], ["담", "perimeter wall", 301], ["마루", "maru (floor space for gathering)", 301],
      ["방문", "room door", 301], ["온돌", "ondol (Korean floor heating)", 301], ["방바닥", "floor", 301],
      ["아파트", "apartment", 301], ["거실", "living room", 301], ["베란다", "veranda", 301],
      ["현관", "entrance", 301], ["현관문", "entrance door", 301], ["답답하다", "to feel stifled", 301],
      ["마음에 들다", "to like (something)", 301], ["난방", "heating", 301], ["둘러보다", "to look around", 301],
      ["한식", "Korean food", 304], ["반찬", "side dish", 304], ["밥", "rice", 304], ["국", "soup", 304],
      ["젓가락", "chopsticks", 304], ["숟가락", "spoon", 304], ["깍두기", "cubed radish kimchi", 304],
      ["김", "seaweed", 304], ["생선구이", "grilled fish", 304], ["생일", "birthday", 304],
      ["정월대보름", "daeboreum (full moon day in January)", 304], ["동지", "winter solstice", 304],
      ["복날", "the hottest days of summer", 304], ["미역국", "seaweed soup", 304], ["오곡밥", "five-grain rice", 304],
      ["팥죽", "red bean porridge", 304], ["삼계탕", "samgyetang", 304], ["예전", "in the past", 304],
      ["포크", "fork", 304], ["특별하다", "to be special", 304], ["날", "day", 304],
      ["생선회", "raw fish", 304], ["죽", "porridge", 304], ["대접하다", "to serve", 304],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 301 and 304.`);
    }
    // The related-word strips (v015–v018 and v036–v042) are text-only in the source; their crops are representative excerpts from nearby artwork.
    const chapter26ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-26/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 26 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter26ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 26 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter26ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![301, 304].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 26 vocabulary ${item.id} needs its printed English gloss and source page 301 or 304.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 26 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-아도/어도 되다", "-는데/(으)ㄴ데"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 26 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 300 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 26 source review must list printed pages 300–309 in order.`);
    }
  }
  if (expectedNumber === 27) {
    if (chapter.vocabulary.length !== 39) errors.push(`${file}: Chapter 27 must include all 39 labeled vocabulary and related-word entries from pages 311 and 314.`);
    const expectedCategoryCounts = { "National Holidays and Commemorative Days": 19, "Special Days": 20 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 27 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["삼일절", "Independence Movement Day", 311], ["광복절", "National Liberation Day", 311],
      ["개천절", "National Foundation Day", 311], ["한글날", "Hangeul Day", 311],
      ["근로자의 날", "Labor Day", 311], ["어린이날", "Children's Day", 311],
      ["어버이날", "Parent's Day", 311], ["스승의 날", "Teacher's Day", 311],
      ["기념하다", "to commemorate", 311], ["국기를 달다", "to raise the national flag", 311],
      ["행사를 하다", "to hold an event", 311], ["꽃을 달아 드리다", "to pin on a flower", 311],
      ["마음을 전하다", "to express one's heart", 311], ["선물을 주다/드리다", "to give a gift", 311],
      ["이날", "this day", 311], ["감사", "gratitude", 311], ["어리다", "to be young", 311],
      ["조카", "niece/nephew", 311], ["독립", "independence", 311],
      ["돌", "first birthday", 314], ["환갑/회갑", "60th birthday", 314], ["칠순", "70th birthday", 314],
      ["결혼식", "wedding ceremony", 314], ["축의금", "congratulatory money", 314], ["장례식", "funeral", 314],
      ["조의금", "condolence money", 314], ["초대하다", "to invite", 314], ["초대를 받다", "to be invited", 314],
      ["참석하다", "to attend", 314], ["축하하다", "to congratulate", 314], ["동료", "colleague", 314],
      ["잔치", "party", 314], ["돌잔치", "first birthday party", 314], ["아기", "baby", 314],
      ["첫 번째", "first", 314], ["장난감", "toy", 314], ["금반지", "gold ring", 314],
      ["아직", "not yet", 314], ["집들이", "housewarming party", 314],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 311 and 314.`);
    }
    const chapter27ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-27/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 27 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter27ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 27 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter27ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![311, 314].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 27 vocabulary ${item.id} needs its printed English gloss and source page 311 or 314.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 27 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-는", "-아/어 봤다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 27 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 310 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 27 source review must list printed pages 310–319 in order.`);
    }
  }
  if (expectedNumber === 28) {
    if (chapter.vocabulary.length !== 30) errors.push(`${file}: Chapter 28 must include all 30 labeled vocabulary and related-word entries from pages 321 and 324.`);
    const expectedCategoryCounts = { "Lunar New Year": 15, Chuseok: 15 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 28 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["설날", "Lunar New Year (January 1st on the lunar calendar)", 321],
      ["한복을 입다", "to wear hanbok (traditional Korean clothing)", 321], ["세배하다", "to do the New Year's bow", 321],
      ["덕담을 하다", "to give well-wishing remarks", 321], ["덕담을 듣다", "to receive well-wishing remarks", 321],
      ["차례를 지내다", "to hold a memorial service for ancestors", 321], ["떡국을 먹다", "to eat tteokguk (sliced rice cake soup)", 321],
      ["세뱃돈을 주다", "to give new year's cash gift", 321], ["세뱃돈을 받다", "to receive new year's cash gift", 321],
      ["절하다", "to bow", 321], ["윷놀이", "Yunnori", 321], ["제기차기", "Jegichagi", 321],
      ["연날리기", "kite flying", 321], ["전통", "tradition", 321], ["연휴", "long holiday", 321],
      ["추석", "Chuseok (August 15th on the lunar calendar)", 324], ["고향에 내려가다", "to visit one's hometown", 324],
      ["부모님을 찾아뵙다", "to visit parents", 324], ["친척집에 가다", "to visit relatives' homes", 324],
      ["성묘하다", "to visit ancestral graves", 324], ["추석 음식을 장만하다", "to prepare Chuseok food", 324],
      ["송편을 만들다", "to make songpyeon", 324], ["차례상을 차리다", "to set up the memorial table", 324],
      ["줄다리기", "tug-of-war", 324], ["강강술래", "Ganggangsullae", 324], ["보름달을 보다", "to look at the full moon", 324],
      ["소원을 빌다", "to make a wish", 324], ["전날", "the day before", 324], ["모이다", "to gather", 324],
      ["뵙다", "to see/visit (honorific)", 324],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 321 and 324.`);
    }
    const chapter28ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-28/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 28 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter28ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 28 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter28ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![321, 324].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 28 vocabulary ${item.id} needs its printed English gloss and source page 321 or 324.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 28 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
      if (hangulScript.test(item.tamilMeaning ?? "") || hangulScript.test(item.exampleSentence?.tamilMeaning ?? "")) {
        errors.push(`${file}: Chapter 28 vocabulary ${item.id} Tamil fields must not contain accidental Hangul text.`);
      }
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-고 나서", "-(으)ㄹ 줄 알다, 모르다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 28 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 320 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 28 source review must list printed pages 320–329 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 28 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 29) {
    if (chapter.vocabulary.length !== 33) errors.push(`${file}: Chapter 29 must include all 33 vocabulary and related-word entries from pages 331 and 334.`);
    const expectedCategoryCounts = { "Public Etiquette": 18, "Disrespectful Actions": 15 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 29 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["떠들다", "to make noise", 331], ["뛰어다니다", "to run around", 331], ["새치기하다", "to cut in line", 331],
      ["침을 뱉다", "to spit", 331], ["담배를 피우다", "to smoke (a cigarette)", 331],
      ["담배꽁초를 버리다", "to toss away cigarette butts", 331], ["무단 횡단을 하다", "to jaywalk", 331],
      ["신호를 위반하다", "to violate traffic signals", 331], ["(주차 금지 구역에) 주차하다", "to park (in a no-parking zone)", 331],
      ["음식물을 반입하다", "to bring food or drinks", 331], ["전시품을 만지다", "to touch exhibits", 331],
      ["도서관", "library", 331], ["박물관", "museum", 331], ["길", "street", 331],
      ["흡연 구역", "smoking area", 331], ["금연 구역", "non-smoking area", 331], ["잠깐", "for a moment", 331],
      ["먼저", "first", 331], ["손을 흔들다", "to wave (one's) hands", 334],
      ["반말을 하다", "to speak using non-honorific language", 334], ["다리를 꼬고 앉다", "to sit cross-legged", 334],
      ["이름을 부르다", "to call by name", 334], ["한 손으로 물건을 주다", "to give things with one hand", 334],
      ["소리를 내다", "to make noise", 334], ["밥그릇을 들고 먹다", "to hold the rice bowl while eating", 334],
      ["코를 풀다", "to blow (one's) nose", 334], ["수저를 같이 들다", "to hold the spoon and chopsticks together", 334],
      ["어른보다 먼저 식사하다", "to start eating before the elders", 334], ["인사하다", "to greet", 334],
      ["또", "also", 334], ["실수", "mistake", 334], ["지키다", "to follow (rules)", 334], ["자리", "place", 334],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 331 and 334.`);
    }
    const chapter29ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-29/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 29 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter29ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 29 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter29ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![331, 334].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 29 vocabulary ${item.id} needs its printed English gloss and source page 331 or 334.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 29 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)ㄹ 수 있다, 없다", "-(으)면 안 되다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 29 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 330 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 29 source review must list printed pages 330–339 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 29 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 30) {
    if (chapter.vocabulary.length !== 29) errors.push(`${file}: Chapter 30 must include all 29 vocabulary and related-word entries from pages 341 and 344.`);
    const expectedCategoryCounts = { "Watching Sports": 13, "Hallyu (the Korean Wave)": 16 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 30 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["경기장", "stadium", 341], ["관람하다", "to watch", 341], ["관중", "spectator", 341],
      ["관중석", "spectator seat", 341], ["프로 팀", "professional team", 341], ["응원단", "cheering squad", 341],
      ["응원가", "cheering chant", 341], ["응원하다", "to cheer", 341], ["유니폼", "uniform", 341],
      ["팬 클럽", "fan club", 341], ["입장권", "entry ticket", 341], ["예매하다", "to reserve (tickets)", 341],
      ["인기", "popularity", 341], ["K-팝", "K-pop", 344], ["K-댄스", "K-dance", 344],
      ["K-드라마", "K-drama", 344], ["K-푸드", "K-food", 344], ["K-뷰티", "K-beauty", 344],
      ["K-웹툰", "K-webtoon", 344], ["K-예능", "K-variety show", 344], ["가수", "singer", 344],
      ["아이돌", "K-pop idol", 344], ["배우", "actor", 344], ["인기를 끌다", "to gain popularity", 344],
      ["영향을 주다", "to influence", 344], ["따라 추다", "to dance along", 344],
      ["따라 부르다", "to sing along", 344], ["가사", "lyrics", 344], ["단체", "group", 344],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 341 and 344.`);
    }
    const chapter30ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-30/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) {
        errors.push(`${file}: Chapter 30 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      }
      if (chapter30ImagePaths.has(item.image)) {
        errors.push(`${file}: Chapter 30 vocabulary ${item.id} reuses another item's image crop.`);
      }
      chapter30ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![341, 344].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 30 vocabulary ${item.id} needs its printed English gloss and source page 341 or 344.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 30 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
      if (hangulScript.test(item.tamilMeaning ?? "") || hangulScript.test(item.exampleSentence?.tamilMeaning ?? "")) {
        errors.push(`${file}: Chapter 30 vocabulary ${item.id} Tamil fields must not contain accidental Hangul text.`);
      }
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-는/(으)ㄴ 것 같다", "-기 쉽다, 어렵다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 30 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 340 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 30 source review must list printed pages 340–349 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 30 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 31) {
    if (chapter.vocabulary.length !== 42) errors.push(`${file}: Chapter 31 must include all 42 vocabulary and related-word entries from pages 17 and 20.`);
    const expectedCategoryCounts = { Attire: 19, "Work Attitude": 23 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 31 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["작업복", "work clothes", 17], ["유니폼", "uniform", 17], ["정장", "formal wear", 17], ["양복", "business suit", 17],
      ["갈아입다", "to change one’s clothes", 17], ["벗다", "to take off", 17], ["단추를 잠그다", "to button up", 17],
      ["단추를 풀다", "to unbutton", 17], ["지퍼를 올리다", "to zip up", 17], ["지퍼를 내리다", "to unzip", 17],
      ["넥타이를 매다", "to tie a tie", 17], ["넥타이를 풀다", "to untie a tie", 17], ["단정하다", "to be neat", 17],
      ["새", "new", 17], ["예전", "old", 17], ["그렇다", "to be like that", 17], ["작업하다", "to work", 17],
      ["안전하다", "to be safe", 17], ["익숙해지다", "to become accustomed to", 17], ["예의가 있다", "to be polite", 20],
      ["예의가 없다", "to be rude", 20], ["반말을 하다", "to speak in non-honorifics", 20],
      ["존댓말을 하다", "to speak in honorifics", 20], ["칭찬하다", "to compliment", 20], ["존중하다", "to respect", 20],
      ["배려하다", "to act considerately", 20], ["성실하다", "to be diligent", 20], ["긍정적이다", "to be positive", 20],
      ["부정적이다", "to be negative", 20], ["함부로 하다", "to act carelessly", 20], ["피해를 주다", "to cause harm", 20],
      ["무시하다", "to ignore", 20], ["불쾌하다", "to be displeased", 20], ["서로", "each other", 20],
      ["의견", "opinion", 20], ["사용하다", "to use", 20], ["공장", "factory", 20], ["공장장", "factory manager", 20],
      ["다행", "fortunate thing", 20], ["참", "really", 20], ["항상", "always", 20], ["앞으로", "in the future", 20]
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 17 and 20.`);
    }
    const chapter31ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-31/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) errors.push(`${file}: Chapter 31 vocabulary ${item.id} must use its own item-level image crop (${expectedImage}).`);
      if (chapter31ImagePaths.has(item.image)) errors.push(`${file}: Chapter 31 vocabulary ${item.id} reuses another item's image crop.`);
      chapter31ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![17, 20].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 31 vocabulary ${item.id} needs its printed English gloss and source page 17 or 20.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 31 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
      if (hangulScript.test(item.tamilMeaning ?? "") || hangulScript.test(item.exampleSentence?.tamilMeaning ?? "")) {
        errors.push(`${file}: Chapter 31 vocabulary ${item.id} Tamil fields must not contain Hangul text.`);
      }
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-아/어 보이다", "-게"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 31 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 16 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 31 source review must list printed pages 16–25 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 31 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 32) {
    if (chapter.vocabulary.length !== 30) errors.push(`${file}: Chapter 32 must include all 30 vocabulary and related-word entries from pages 27 and 30.`);
    const expectedCategoryCounts = { Dormitory: 14, Cafeteria: 16 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 32 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["방", "room", 27], ["복도", "hallway", 27], ["계단", "stairs", 27], ["출입문", "entrance", 27],
      ["세탁실", "laundry room", 27], ["샤워실", "shower room", 27], ["조리실", "kitchen", 27], ["공용", "communal", 27],
      ["관리인", "caretaker", 27], ["규칙을 지키다", "to follow rules and regulations", 27], ["규칙을 어기다", "to break rules and regulations", 27],
      ["다른", "other/different", 27], ["데려오다", "to bring (someone)", 27], ["혼자", "alone", 27],
      ["구내식당", "cafeteria", 30], ["배식대", "serving station", 30], ["식수대", "water station", 30], ["퇴식구", "tray return area", 30],
      ["식단표", "menu board", 30], ["식권", "meal ticket", 30], ["식판", "food tray", 30], ["담다", "to put on (a plate)", 30],
      ["놓다", "to place", 30], ["도시락", "lunchbox", 30], ["미리", "in advance", 30], ["할인되다", "to be discounted", 30],
      ["나오다", "to come out", 30], ["쓰다", "to use", 30], ["끼리", "together (between group members)", 30], ["가지다", "to have", 30]
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 27 and 30.`);
    }
    const chapter32ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-32/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) errors.push(`${file}: Chapter 32 vocabulary ${item.id} must use its own item-level source crop (${expectedImage}).`);
      if (chapter32ImagePaths.has(item.image)) errors.push(`${file}: Chapter 32 vocabulary ${item.id} reuses another item's image crop.`);
      chapter32ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![27, 30].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 32 vocabulary ${item.id} needs its printed English gloss and source page 27 or 30.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 32 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
      if (hangulScript.test(item.tamilMeaning ?? "") || hangulScript.test(item.exampleSentence?.tamilMeaning ?? "")) {
        errors.push(`${file}: Chapter 32 vocabulary ${item.id} Tamil fields must not contain Hangul text.`);
      }
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-잖아요", "-아/어 놓다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 32 must include the source grammar pattern ${pattern}.`);
    }
    const expectedGrammarPages = new Map([["-잖아요", 28], ["-아/어 놓다", 31]]);
    for (const [pattern, printedPage] of expectedGrammarPages) {
      const lessons = (chapter.grammarLessons ?? []).filter((lesson) => lesson.koreanPattern === pattern);
      if (lessons.length !== 1 || JSON.stringify(lessons[0].sourcePages) !== JSON.stringify([printedPage])) {
        errors.push(`${file}: Chapter 32 grammar ${pattern} must be sourced exactly once from printed page ${printedPage}.`);
      }
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 26 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 32 source review must list printed pages 26–35 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 32 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 33) {
    if (chapter.vocabulary.length !== 40) errors.push(`${file}: Chapter 33 must include all 40 vocabulary and related-word entries from pages 37 and 40.`);
    const expectedCategoryCounts = { "Workplace Atmosphere": 19, "Colleague Relationships": 21 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 33 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["동료", "colleague", 37], ["상사", "boss", 37], ["부하", "subordinate", 37],
      ["사이가 좋다", "to have a good relationship", 37], ["사이가 나쁘다", "to have a bad relationship", 37],
      ["가깝다", "to be close", 37], ["친하다", "to be close (friends)", 37], ["격려하다", "to encourage", 37],
      ["서로 위해 주다", "to care for each other", 37], ["분위기가 좋다", "to have a good atmosphere", 37],
      ["분위기가 나쁘다", "to have a bad atmosphere", 37], ["자유롭다", "to be free/lenient", 37],
      ["규율이 엄격하다", "to have strict rules", 37], ["잘하다", "to do well", 37], ["힘내다", "to stay strong", 37],
      ["정도", "degree", 37], ["지내다", "to spend time", 37], ["모두", "everyone", 37], ["윗분", "superior", 37],
      ["믿다", "to trust", 40], ["의지하다", "to rely on", 40], ["아끼다", "to cherish", 40], ["따르다", "to follow", 40],
      ["화를 내다", "to get angry", 40], ["짜증을 내다", "to get irritated", 40], ["말다툼을 하다", "to argue", 40],
      ["소리를 지르다", "to yell", 40], ["오해하다", "to misunderstand", 40], ["사과하다", "to apologize", 40],
      ["화해하다", "to reconcile", 40], ["에게/한테", "to (someone)", 40], ["자꾸", "repeatedly", 40],
      ["부장", "bujang (department head)", 40], ["생각하다", "to think", 40], ["놀리다", "to tease", 40],
      ["잔소리하다", "to nag", 40], ["그래도", "still, even then", 40], ["가끔", "sometimes", 40],
      ["무섭다", "to be scary", 40], ["사고가 나다", "to have an accident", 40],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 37 and 40.`);
    }
    const chapter33ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-33/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) errors.push(`${file}: Chapter 33 vocabulary ${item.id} must use its own source crop (${expectedImage}).`);
      if (chapter33ImagePaths.has(item.image)) errors.push(`${file}: Chapter 33 vocabulary ${item.id} reuses another item's image crop.`);
      chapter33ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![37, 40].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 33 vocabulary ${item.id} needs its printed English gloss and source page 37 or 40.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 33 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
      if (hangulScript.test(item.tamilMeaning ?? "") || hangulScript.test(item.exampleSentence?.tamilMeaning ?? "")) {
        errors.push(`${file}: Chapter 33 vocabulary ${item.id} Tamil fields must not contain Hangul text.`);
      }
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-는/(으)ㄴ 편이다", "-거든요"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 33 must include the source grammar pattern ${pattern}.`);
    }
    const expectedGrammarPages = new Map([["-는/(으)ㄴ 편이다", 38], ["-거든요", 41]]);
    for (const [pattern, printedPage] of expectedGrammarPages) {
      const lessons = (chapter.grammarLessons ?? []).filter((lesson) => lesson.koreanPattern === pattern);
      if (lessons.length !== 1 || JSON.stringify(lessons[0].sourcePages) !== JSON.stringify([printedPage])) {
        errors.push(`${file}: Chapter 33 grammar ${pattern} must be sourced exactly once from printed page ${printedPage}.`);
      }
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 36 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 33 source review must list printed pages 36–45 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 33 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 34) {
    if (chapter.vocabulary.length !== 40) errors.push(`${file}: Chapter 34 must include all 40 vocabulary and related-word entries from pages 47 and 50.`);
    const expectedCategoryCounts = { "Sexual Harassment": 20, "Prevention and Handling of Sexual Harassment": 20 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 34 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["불쾌감", "discomfort", 47], ["수치심", "shame", 47], ["거부감", "a sense of repulsion", 47],
      ["성적 농담", "sexual joke", 47], ["성차별적 언어", "sexist language", 47], ["성희롱", "sexual harassment", 47],
      ["신체 접촉", "physical contact", 47], ["음담패설", "lewd comments", 47], ["음란물", "pornography", 47],
      ["느끼다", "to feel", 47], ["상대방", "the other person", 47], ["심하다", "to be severe", 47],
      ["아까", "earlier", 47], ["표정", "facial expression", 47], ["깜짝", "with a startle", 47],
      ["놀라다", "to be shocked", 47], ["의도", "intention", 47], ["예민하다", "to be sensitive", 47],
      ["문제", "problem", 47], ["조심하다", "to be careful", 47],
      ["성 인지 감수성", "gender sensitivity", 50], ["양성평등", "gender equality", 50], ["성별 차이", "gender difference", 50],
      ["가해자", "perpetrator", 50], ["피해자", "victim", 50], ["증거", "evidence", 50], ["증인", "witness", 50],
      ["의사를 표현하다", "to express one's intention", 50], ["신고하다", "to report", 50], ["요구하다", "to demand", 50],
      ["발생하다", "to occur", 50], ["이해하다", "to understand", 50], ["행동하다", "to act", 50],
      ["상황", "situation", 50], ["알아차리다", "to realize", 50], ["분명하다", "to be clear", 50],
      ["당하다", "to suffer", 50], ["확보하다", "to secure", 50], ["성범죄", "sex crime", 50], ["성추행", "sexual assault", 50],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean labels, English glosses, and page sequence from pp. 47 and 50.`);
    }
    const chapter34ImagePaths = new Set();
    for (const item of chapter.vocabulary) {
      const expectedImage = `/images/chapter-34/vocabulary/items/${item.id}.webp`;
      if (item.image !== expectedImage) errors.push(`${file}: Chapter 34 vocabulary ${item.id} must use its own source crop (${expectedImage}).`);
      if (chapter34ImagePaths.has(item.image)) errors.push(`${file}: Chapter 34 vocabulary ${item.id} reuses another item's image crop.`);
      chapter34ImagePaths.add(item.image);
      if (!item.sourceEnglish || ![47, 50].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 34 vocabulary ${item.id} needs its printed English gloss and source page 47 or 50.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 34 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
      if (hangulScript.test(item.tamilMeaning ?? "") || hangulScript.test(item.exampleSentence?.tamilMeaning ?? "")) {
        errors.push(`${file}: Chapter 34 vocabulary ${item.id} Tamil fields must not contain Hangul text.`);
      }
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-던데요", "-(ㄴ)다고/다고 하다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 34 must include the source grammar pattern ${pattern}.`);
    }
    const expectedGrammarPages = new Map([["-던데요", 48], ["-(ㄴ)다고/다고 하다", 51]]);
    for (const [pattern, printedPage] of expectedGrammarPages) {
      const lessons = (chapter.grammarLessons ?? []).filter((lesson) => lesson.koreanPattern === pattern);
      if (lessons.length !== 1 || JSON.stringify(lessons[0].sourcePages) !== JSON.stringify([printedPage])) {
        errors.push(`${file}: Chapter 34 grammar ${pattern} must be sourced exactly once from printed page ${printedPage}.`);
      }
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 46 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 34 source review must list printed pages 46–55 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 34 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 35) {
    if (chapter.vocabulary.length !== 34) errors.push(`${file}: Chapter 35 must include all 34 vocabulary items from printed pages 57 and 60.`);
    const expectedCategoryCounts = {
      "Workplace Environment Maintenance": 12,
      "Workplace Related Words": 5,
      "Warehouse Management": 10,
      "Warehouse Related Words": 7,
    };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 35 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["더럽다", "to be dirty", 57], ["엉망이다", "to be a mess", 57], ["깨끗하다", "to be clean", 57],
      ["정리하다", "to arrange/organize", 57], ["냄새가 심하다", "to smell bad", 57], ["소음이 심하다", "to be noisy", 57],
      ["쾌적하다", "to be pleasant", 57], ["치우다", "to clear up", 57], ["쓸다", "to sweep", 57],
      ["닦다", "to wipe/mop", 57], ["환기하다", "to ventilate", 57], ["버리다", "to throw away", 57],
      ["작업장", "workplace", 57], ["작업대", "workbench", 57], ["열다", "to open", 57], ["먼저", "first", 57], ["도구", "tool", 57],
      ["물류 창고", "logistics warehouse", 60], ["냉장 창고", "refrigerated warehouse", 60], ["냉동 창고", "freezer warehouse", 60],
      ["컨테이너", "container", 60], ["자재", "materials", 60], ["관리하다", "to manage", 60],
      ["재고를 파악하다", "to check inventory", 60], ["보관하다/저장하다", "to store", 60], ["온도를 유지하다", "to maintain the temperature", 60],
      ["덮개를 덮다", "to cover", 60], ["중요하다", "to be important", 60], ["두다", "to place", 60], ["담당자", "person in charge", 60],
      ["옮기다", "to move", 60], ["특히", "especially", 60], ["적정 온도", "proper temperature", 60], ["곧", "soon", 60],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the printed Korean terms, English glosses, and page sequence from pp. 57 and 60.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![57, 60].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 35 vocabulary ${item.id} needs its printed English gloss and source page 57 or 60.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 35 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)ㅂ시다", "-(으)ㄹ"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 35 must include the source grammar pattern ${pattern}.`);
    }
    const expectedGrammarPages = new Map([["-(으)ㅂ시다", 58], ["-(으)ㄹ", 61]]);
    for (const [pattern, printedPage] of expectedGrammarPages) {
      const lessons = (chapter.grammarLessons ?? []).filter((lesson) => lesson.koreanPattern === pattern);
      if (lessons.length !== 1 || JSON.stringify(lessons[0].sourcePages) !== JSON.stringify([printedPage])) {
        errors.push(`${file}: Chapter 35 grammar ${pattern} must be sourced exactly once from printed page ${printedPage}.`);
      }
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 56 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 35 source review must list printed pages 56–65 in order.`);
    }
    if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 35 source data must remain explicitly source-verified.`);
  }
  if (expectedNumber === 17) {
    if (chapter.vocabulary.length !== 36) errors.push(`${file}: Chapter 17 must include all 36 vocabulary items from printed pages 211 and 214.`);
    const expectedCategoryCounts = { "Travel Actions": 8, Accommodation: 6, "Travel Expressions": 3, "Travel Destinations": 15, "Related Words": 4 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 17 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["여행을 계획하다", "to plan a trip", 211], ["표를 사다", "to buy tickets", 211],
      ["숙소를 예약하다", "to book an accommodation", 211], ["짐을 싸다", "to pack luggage", 211],
      ["출발하다", "to depart", 211], ["도착하다", "to arrive", 211], ["짐을 풀다", "to unpack luggage", 211],
      ["묵다", "to stay", 211], ["숙소", "accommodation", 211], ["호텔", "hotel", 211],
      ["콘도", "membership resort", 211], ["민박", "B&B (bed and breakfast)", 211],
      ["유스 호스텔", "youth hostel", 211], ["펜션", "cottage", 211], ["이번", "this time", 211],
      ["휴가", "vacation", 211], ["그래요?", "really?", 211],
      ["산", "mountain", 214], ["호수", "lake", 214], ["강", "river", 214], ["바다", "sea", 214],
      ["섬", "island", 214], ["온천", "hot spring", 214], ["유적지", "historic site", 214],
      ["민속촌", "folk village", 214], ["놀이공원", "amusement park", 214], ["해수욕장", "beach", 214],
      ["아름답다", "to be beautiful", 214], ["유명하다", "to be famous", 214],
      ["경치가 좋다", "to be scenic", 214], ["구경하다", "to sightsee", 214],
      ["관람하다", "to watch", 214], ["아주", "very", 214], ["등산", "hiking", 214],
      ["다음", "next", 214], ["꼭", "definitely", 214],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 211 and 214.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![211, 214].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 17 vocabulary ${item.id} needs its printed English gloss and source page 211 or 214.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 17 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-(으)ㄹ 때", "-(으)려고 하다"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 17 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 210 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 17 source review must list printed pages 210–219 in order.`);
    }
  }
  if (expectedNumber === 16) {
    if (chapter.vocabulary.length !== 36) errors.push(`${file}: Chapter 16 must include all 36 vocabulary items from printed pages 201 and 204.`);
    const expectedCategoryCounts = { "Types of Housing": 7, "Finding a House": 6, "Related Words": 6, "Residential Environment": 8, "Neighborhood Features": 9 };
    for (const [category, count] of Object.entries(expectedCategoryCounts)) {
      const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
      if (actualCount !== count) errors.push(`${file}: Chapter 16 category ${category} must contain ${count} source items, not ${actualCount}.`);
    }
    const expectedSourceEntries = [
      ["아파트", "apartment", 201], ["빌라", "small apartment", 201], ["주택", "house", 201],
      ["오피스텔", "officetel", 201], ["기숙사", "dormitory", 201], ["원룸", "studio apartment", 201],
      ["고시원", "a small room typically rented by students", 201],
      ["부동산에 가다", "to go to a real estate agency", 201], ["집을 알아보다", "to look for a house", 201],
      ["집을 보다", "to view a house", 201], ["계약하다", "to sign the contract", 201],
      ["계약금을 내다", "to pay the holding deposit", 201], ["이사하다", "to move", 201],
      ["부탁", "favor", 201], ["월세", "monthly rent", 201], ["보증금", "security deposit", 201],
      ["구하다", "to find", 201], ["끝나다", "to expire/end", 201], ["편하다", "to be comfortable", 201],
      ["넓다", "to be spacious", 204], ["깨끗하다", "to be clean", 204], ["조용하다", "to be quiet", 204],
      ["좁다", "to be narrow/small", 204], ["더럽다", "to be dirty", 204], ["시끄럽다", "to be noisy", 204],
      ["집", "house", 204], ["방", "room", 204], ["편리하다", "to be convenient", 204],
      ["교통", "transportation", 204], ["불편하다", "to be inconvenient", 204], ["좋다", "to be good", 204],
      ["전망", "view", 204], ["나쁘다", "to be bad", 204], ["많다", "to be many", 204],
      ["편의 시설", "facilities", 204], ["부족하다", "to be lacking", 204],
    ];
    const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
    if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
      errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 201 and 204.`);
    }
    for (const item of chapter.vocabulary) {
      if (!item.sourceEnglish || ![201, 204].includes(item.sourcePage)) {
        errors.push(`${file}: Chapter 16 vocabulary ${item.id} needs its printed English gloss and source page 201 or 204.`);
      }
      if (item.audio !== null) errors.push(`${file}: Chapter 16 vocabulary ${item.id} must not reference an unsupplied textbook recording.`);
    }
    const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
    for (const pattern of ["-고 싶다", "-지만"]) {
      if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 16 must include the source grammar pattern ${pattern}.`);
    }
    const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 200 + index);
    if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
      errors.push(`${file}: Chapter 16 source review must list printed pages 200–209 in order.`);
    }
  }
}

for (const file of bookFiles) {
  const bookPath = path.join(chapterDirectory, file);
  let book;
  try {
    book = JSON.parse(readFileSync(bookPath, "utf8"));
  } catch (error) {
    errors.push(`${file}: invalid JSON (${error.message})`);
    continue;
  }
  const expectedNumber = Number(file.match(/chapter-(\d{2})-book/)?.[1]);
  const chapter = chapterData.get(expectedNumber);
  if (!chapter) errors.push(`${file}: a matching chapter vocabulary file is required.`);
  if (book.chapter !== expectedNumber) errors.push(`${file}: chapter number does not match its filename.`);
  if (!book.sourceFile || !book.verificationNote || !Array.isArray(book.pages) || !book.pages.length) {
    errors.push(`${file}: sourceFile, verificationNote, and page records are required.`);
    continue;
  }
  if (!verificationStatuses.has(book.verificationStatus)) errors.push(`${file}: unsupported book verificationStatus.`);

  let priorPrintedPage = 0;
  let priorPdfPage = 0;
  const blockIds = new Set();
  const referencedVocabulary = new Map();
  for (const page of book.pages) {
    totalBookPages += 1;
    const pageContext = `${file} / PDF page ${page.pdfPage ?? "?"}`;
    if (!Number.isInteger(page.pdfPage) || page.pdfPage <= priorPdfPage) errors.push(`${pageContext}: PDF page numbers must be positive and in source order.`);
    if (!Number.isInteger(page.printedPage) || page.printedPage <= priorPrintedPage) errors.push(`${pageContext}: printed page numbers must be positive and in source order.`);
    priorPdfPage = page.pdfPage;
    priorPrintedPage = page.printedPage;
    if (!verificationStatuses.has(page.verification)) errors.push(`${pageContext}: unsupported verification status.`);
    validateBookText(page.title, `${pageContext} title`);
    publicAssetExists(page.image, `${pageContext} image`);
    if (!Array.isArray(page.blocks) || !page.blocks.length) {
      errors.push(`${pageContext}: at least one source block is required.`);
      continue;
    }

    for (const block of page.blocks) {
      const blockContext = `${pageContext} / ${block.id ?? "(missing block id)"}`;
      if (!block.id || blockIds.has(block.id)) errors.push(`${blockContext}: block IDs must be present and unique within the chapter.`);
      blockIds.add(block.id);
      if (!verificationStatuses.has(block.source?.verification)) errors.push(`${blockContext}: source verification status is required.`);
      if (block.source?.pdfPage !== page.pdfPage || block.source?.printedPage !== page.printedPage) {
        errors.push(`${blockContext}: source page references must match the containing page.`);
      }
      validateBookText(block.title, `${blockContext} title`);
      if (block.illustration) {
        publicAssetExists(block.illustration.src, `${blockContext} illustration`);
        if (!block.illustration.alt || !Number.isInteger(block.illustration.width) || !Number.isInteger(block.illustration.height)) {
          errors.push(`${blockContext}: source illustrations need alt text and integer dimensions.`);
        }
        if (block.illustration.caption) validateBookText(block.illustration.caption, `${blockContext} illustration caption`);
      }
      for (const line of [...(block.paragraphs ?? []), ...(block.examples ?? [])]) validateBookText(line, `${blockContext} text`);
      for (const turn of block.dialogue ?? []) {
        if (!turn.speaker || !Array.isArray(turn.lines) || !turn.lines.length) errors.push(`${blockContext}: dialogue turns need a speaker and source lines.`);
        for (const line of turn.lines ?? []) validateBookText(line, `${blockContext} dialogue`);
      }
      for (const id of block.vocabularyIds ?? []) {
        if (!chapter?.vocabulary.some((item) => item.id === id)) errors.push(`${blockContext}: unknown vocabulary id ${id}.`);
        referencedVocabulary.set(id, (referencedVocabulary.get(id) ?? 0) + 1);
        const item = chapter?.vocabulary.find((entry) => entry.id === id);
        if (item && item.sourcePage !== page.printedPage) errors.push(`${blockContext}: ${id} points to printed page ${item.sourcePage}, not page ${page.printedPage}.`);
      }
      for (const activity of block.activities ?? []) {
        const activityContext = `${blockContext} / ${activity.id ?? "(missing activity id)"}`;
        if (!activity.id || !["open-response", "select-one", "matching", "speaking", "writing"].includes(activity.kind)) {
          errors.push(`${activityContext}: activity ID and a supported kind are required.`);
        }
        if (!["not-provided", "unavailable"].includes(activity.answerKeyStatus)) {
          errors.push(`${activityContext}: textbook answer-key status must say not-provided or unavailable.`);
        }
        validateBookText(activity.instructions, `${activityContext} instructions`);
        if (activity.illustration) {
          publicAssetExists(activity.illustration.src, `${activityContext} illustration`);
          if (!activity.illustration.alt || !Number.isInteger(activity.illustration.width) || !Number.isInteger(activity.illustration.height)) {
            errors.push(`${activityContext}: source illustrations need alt text and integer dimensions.`);
          }
          if (activity.illustration.caption) validateBookText(activity.illustration.caption, `${activityContext} illustration caption`);
        }
        for (const prompt of activity.promptItems ?? []) validateBookText(prompt, `${activityContext} prompt`);
        for (const question of activity.questions ?? []) {
          validateBookText(question.prompt, `${activityContext} question`);
          for (const stimulus of question.stimulus ?? []) validateBookText(stimulus, `${activityContext} stimulus`);
          for (const option of question.options ?? []) validateBookText(option.text, `${activityContext} option ${option.id}`);
        }
      }
    }
  }

  if (expectedNumber === 1) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 50 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 1 Book section must preserve printed pages 50–59 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 1 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 1 page must remain explicitly source-verified.`);
    }
    if (chapter) {
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
      }
    }
  }
  if (expectedNumber === 4) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 80 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 4 Book section must preserve printed pages 80–89 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 4 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 4 page must remain explicitly source-verified.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 29) errors.push(`${file}: Chapter 4 must include all 29 vocabulary entries transcribed from pages 81 and 84.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![81, 84].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 4 vocabulary ${item.id} needs its printed English gloss and printed source page 81 or 84.`);
        }
      }
    }
  }
  if (expectedNumber === 5) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 90 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 5 Book section must preserve printed pages 90–99 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 5 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 5 page must remain explicitly source-verified.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 55) errors.push(`${file}: Chapter 5 must include all 55 vocabulary entries transcribed from pages 91 and 94.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![91, 94].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 5 vocabulary ${item.id} needs its printed English gloss and printed source page 91 or 94.`);
        }
      }
    }
  }
  if (expectedNumber === 6) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 100 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 6 Book section must preserve printed pages 100–109 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 6 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 6 page must remain explicitly source-verified.`);
    }
    if (chapter) {
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![101, 104].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 6 vocabulary ${item.id} needs its printed English gloss and source page 101 or 104.`);
        }
      }
    }
  }
  if (expectedNumber === 7) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 110 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 7 Book section must preserve printed pages 110–119 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 7 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 7 page must remain explicitly source-verified.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 29) errors.push(`${file}: Chapter 7 must include all 29 vocabulary entries printed on pages 111 and 114.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![111, 114].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 7 vocabulary ${item.id} needs its printed English gloss and source page 111 or 114.`);
        }
      }
    }
  }
  if (expectedNumber === 8) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 120 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 8 Book section must preserve printed pages 120–129 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 8 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 8 page must remain explicitly source-verified.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 55) errors.push(`${file}: Chapter 8 must include all 55 vocabulary entries printed on pages 121 and 124.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![121, 124].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 8 vocabulary ${item.id} needs its printed English gloss and source page 121 or 124.`);
        }
      }
    }
  }
  if (expectedNumber === 9) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 130 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 9 Book section must preserve printed pages 130–139 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 9 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 9 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-09/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 9 source scans must use the verified page-130–139 WebP sequence.`);
    }
    const chapter9BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["grammar", "conversation", "pronunciation", "culture", "reading", "listening", "useful-expression"]) {
      if (!chapter9BlockKinds.has(kind)) errors.push(`${file}: Chapter 9 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([68, 69, 70, 71, 72])) {
      errors.push(`${file}: Chapter 9 must record unavailable source tracks 68–72 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 37) errors.push(`${file}: Chapter 9 Book section must reference all 37 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![131, 134].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 9 vocabulary ${item.id} needs its printed English gloss and source page 131 or 134.`);
        }
      }
    }
  }
  if (expectedNumber === 10) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 140 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 10 Book section must preserve printed pages 140–149 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 10 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 10 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-10/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 10 source scans must use the verified page-140–149 WebP sequence.`);
    }
    const chapter10BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["vocabulary", "related-words", "grammar", "conversation", "pronunciation", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter10BlockKinds.has(kind)) errors.push(`${file}: Chapter 10 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([73, 74, 75, 76, 77])) {
      errors.push(`${file}: Chapter 10 must record unavailable source tracks 73–77 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 42) errors.push(`${file}: Chapter 10 Book section must reference all 42 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![141, 144].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 10 vocabulary ${item.id} needs its printed English gloss and source page 141 or 144.`);
        }
      }
    }
  }
  if (expectedNumber === 11) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 150 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 11 Book section must preserve printed pages 150–159 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 11 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 11 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-11/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 11 source scans must use the verified page-150–159 WebP sequence.`);
    }
    const chapter11BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["vocabulary", "related-words", "grammar", "conversation", "pronunciation", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter11BlockKinds.has(kind)) errors.push(`${file}: Chapter 11 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([78, 79, 80, 81, 82])) {
      errors.push(`${file}: Chapter 11 must record unavailable source tracks 78–82 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 49) errors.push(`${file}: Chapter 11 Book section must reference all 49 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![151, 154].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 11 vocabulary ${item.id} needs its printed English gloss and source page 151 or 154.`);
        }
      }
    }
  }
  if (expectedNumber === 12) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 160 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 12 Book section must preserve printed pages 160–169 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 12 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 12 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-12/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 12 source scans must use the verified page-160–169 WebP sequence.`);
    }
    const chapter12BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter12BlockKinds.has(kind)) errors.push(`${file}: Chapter 12 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([83, 84, 85, 86, 87])) {
      errors.push(`${file}: Chapter 12 must record unavailable source tracks 83–87 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 39) errors.push(`${file}: Chapter 12 Book section must reference all 39 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![161, 164].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 12 vocabulary ${item.id} needs its printed English gloss and source page 161 or 164.`);
        }
      }
    }
  }
  if (expectedNumber === 13) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 170 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 13 Book section must preserve printed pages 170–179 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 13 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 13 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-13/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 13 source scans must use the verified page-170–179 WebP sequence.`);
    }
    const chapter13BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter13BlockKinds.has(kind)) errors.push(`${file}: Chapter 13 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([88, 89, 90, 91, 92])) {
      errors.push(`${file}: Chapter 13 must record unavailable source tracks 88–92 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 13 Book section must reference all 32 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![171, 174].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 13 vocabulary ${item.id} needs its printed English gloss and source page 171 or 174.`);
        }
      }
    }
  }
  if (expectedNumber === 14) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 180 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 14 Book section must preserve printed pages 180–189 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 14 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 14 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-14/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 14 source scans must use the verified page-180–189 WebP sequence.`);
    }
    const chapter14BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter14BlockKinds.has(kind)) errors.push(`${file}: Chapter 14 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([93, 94, 95, 96, 97])) {
      errors.push(`${file}: Chapter 14 must record unavailable source tracks 93–97 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 14 Book section must reference all 32 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![181, 184].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 14 vocabulary ${item.id} needs its printed English gloss and source page 181 or 184.`);
        }
      }
    }
  }
  if (expectedNumber === 15) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 190 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 15 Book section must preserve printed pages 190–199 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 15 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 15 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-15/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 15 source scans must use the verified page-190–199 WebP sequence.`);
    }
    const chapter15BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter15BlockKinds.has(kind)) errors.push(`${file}: Chapter 15 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([98, 99, 100, 101, 102])) {
      errors.push(`${file}: Chapter 15 must record unavailable source tracks 98–102 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 33) errors.push(`${file}: Chapter 15 Book section must reference all 33 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![191, 194].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 15 vocabulary ${item.id} needs its printed English gloss and source page 191 or 194.`);
        }
      }
    }
  }
  if (expectedNumber === 18) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 220 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 18 Book section must preserve printed pages 220–229 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 18 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 18 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-18/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 18 source scans must use the verified page-220–229 WebP sequence.`);
    }
    const chapter18BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter18BlockKinds.has(kind)) errors.push(`${file}: Chapter 18 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([113, 114, 115, 116, 117])) {
      errors.push(`${file}: Chapter 18 must record unavailable source tracks 113–117 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 33) errors.push(`${file}: Chapter 18 Book section must reference all 33 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![221, 224].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 18 vocabulary ${item.id} needs its printed English gloss and source page 221 or 224.`);
        }
      }
    }
  }
  if (expectedNumber === 19) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 230 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 19 Book section must preserve printed pages 230–239 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 19 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 19 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-19/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 19 source scans must use the verified page-230–239 WebP sequence.`);
    }
    const chapter19BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter19BlockKinds.has(kind)) errors.push(`${file}: Chapter 19 is missing its required ${kind} source material.`);
    }
    const page238Activities = book.pages.find((page) => page.printedPage === 238)?.blocks.flatMap((block) => block.activities ?? []) ?? [];
    const readingGrammarActivity = page238Activities.find((activity) => activity.id === "reading-grammar-question");
    if (readingGrammarActivity?.instructions?.korean !== "밑줄 친 부분이 맞는 것을 고르십시오.") {
      errors.push(`${file}: Chapter 19 reading question 4 must preserve the printed underlined-form instruction.`);
    }
    if (readingGrammarActivity?.illustration?.src !== "/images/chapter-19/reading/underlined-sentences.webp") {
      errors.push(`${file}: Chapter 19 reading question 4 must include its source crop preserving the printed underlines.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([118, 119, 120, 121, 122])) {
      errors.push(`${file}: Chapter 19 must record unavailable source tracks 118–122 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 38) errors.push(`${file}: Chapter 19 Book section must reference all 38 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![231, 234].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 19 vocabulary ${item.id} needs its printed English gloss and source page 231 or 234.`);
        }
      }
    }
  }
  if (expectedNumber === 20) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 240 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 20 Book section must preserve printed pages 240–249 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 20 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 20 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-20/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 20 source scans must use the verified page-240–249 WebP sequence.`);
    }
    const chapter20BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter20BlockKinds.has(kind)) errors.push(`${file}: Chapter 20 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([123, 124, 125, 126, 127])) {
      errors.push(`${file}: Chapter 20 must record unavailable source tracks 123–127 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 31) errors.push(`${file}: Chapter 20 Book section must reference all 31 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![241, 244].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 20 vocabulary ${item.id} needs its printed English gloss and source page 241 or 244.`);
        }
      }
    }
  }
  if (expectedNumber === 21) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 250 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 21 Book section must preserve printed pages 250–259 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 21 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 21 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-21/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 21 source scans must use the verified page-250–259 WebP sequence.`);
    }
    const chapter21BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter21BlockKinds.has(kind)) errors.push(`${file}: Chapter 21 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([128, 129, 130, 131, 132])) {
      errors.push(`${file}: Chapter 21 must record unavailable source tracks 128–132 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 46) errors.push(`${file}: Chapter 21 Book section must reference all 46 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![251, 254].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 21 vocabulary ${item.id} needs its printed English gloss and source page 251 or 254.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-(으)면", "-지 마세요"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 21 must include the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 250 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 21 source review must list printed pages 250–259 in order.`);
      }
    }
  }
  if (expectedNumber === 22) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 260 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 22 Book section must preserve printed pages 260–269 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 22 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 22 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-22/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 22 source scans must use the verified page-260–269 WebP sequence.`);
    }
    const chapter22BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter22BlockKinds.has(kind)) errors.push(`${file}: Chapter 22 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([133, 134, 135, 136, 137])) {
      errors.push(`${file}: Chapter 22 must record unavailable source tracks 133–137 exactly once each.`);
    }
    const page269 = book.pages.find((page) => page.printedPage === 269);
    const listeningScript = page269?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) < 5) {
      errors.push(`${file}: Chapter 22 must preserve the five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 22 Book section must reference all 32 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![261, 264].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 22 vocabulary ${item.id} needs its printed English gloss and source page 261 or 264.`);
        }
      }
    }
  }
  if (expectedNumber === 23) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 270 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 23 Book section must preserve printed pages 270–279 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 23 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 23 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-23/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 23 source scans must use the verified page-270–279 WebP sequence.`);
    }
    const chapter23BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter23BlockKinds.has(kind)) errors.push(`${file}: Chapter 23 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([138, 139, 140, 141, 142])) {
      errors.push(`${file}: Chapter 23 must record unavailable source tracks 138–142 exactly once each.`);
    }
    const page279 = book.pages.find((page) => page.printedPage === 279);
    const listeningScript = page279?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) < 5) {
      errors.push(`${file}: Chapter 23 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 32) errors.push(`${file}: Chapter 23 Book section must reference all 32 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![271, 274].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 23 vocabulary ${item.id} needs its printed English gloss and source page 271 or 274.`);
        }
      }
    }
  }
  if (expectedNumber === 24) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 280 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 24 Book section must preserve printed pages 280–289 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 24 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 24 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-24/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 24 source scans must use the verified page-280–289 WebP sequence.`);
    }
    const chapter24BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter24BlockKinds.has(kind)) errors.push(`${file}: Chapter 24 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([143, 144, 145, 146, 147])) {
      errors.push(`${file}: Chapter 24 must record unavailable source tracks 143–147 exactly once each.`);
    }
    const page289 = book.pages.find((page) => page.printedPage === 289);
    const listeningScript = page289?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) < 5) {
      errors.push(`${file}: Chapter 24 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 40) errors.push(`${file}: Chapter 24 Book section must reference all 40 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![281, 284].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 24 vocabulary ${item.id} needs its printed English gloss and source page 281 or 284.`);
        }
      }
    }
  }
  if (expectedNumber === 25) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 290 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 25 Book section must preserve printed pages 290–299 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 25 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 25 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-25/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 25 source scans must use the verified page-290–299 WebP sequence.`);
    }
    const chapter25BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter25BlockKinds.has(kind)) errors.push(`${file}: Chapter 25 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([148, 149, 150, 151, 152])) {
      errors.push(`${file}: Chapter 25 must record unavailable source tracks 148–152 exactly once each.`);
    }
    const page299 = book.pages.find((page) => page.printedPage === 299);
    const listeningScript = page299?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) < 5) {
      errors.push(`${file}: Chapter 25 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 19) errors.push(`${file}: Chapter 25 Book section must reference all 19 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![291, 294].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 25 vocabulary ${item.id} needs its printed English gloss and source page 291 or 294.`);
        }
      }
    }
  }
  if (expectedNumber === 26) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 300 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 26 Book section must preserve printed pages 300–309 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 26 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 26 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-26/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 26 source scans must use the verified page-300–309 WebP sequence.`);
    }
    const chapter26BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter26BlockKinds.has(kind)) errors.push(`${file}: Chapter 26 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([153, 154, 155, 156, 157])) {
      errors.push(`${file}: Chapter 26 must record unavailable source tracks 153–157 exactly once each.`);
    }
    const page307 = book.pages.find((page) => page.printedPage === 307);
    const selfAssessment = page307?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 26 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page309 = book.pages.find((page) => page.printedPage === 309);
    const listeningScript = page309?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 26 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 42) errors.push(`${file}: Chapter 26 Book section must reference all 42 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![301, 304].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 26 vocabulary ${item.id} needs its printed English gloss and source page 301 or 304.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-아도/어도 되다", "-는데/(으)ㄴ데"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 26 Book section needs the source grammar pattern ${pattern}.`);
      }
    }
  }
  if (expectedNumber === 27) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 310 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 27 Book section must preserve printed pages 310–319 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 27 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 27 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-27/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 27 source scans must use the verified page-310–319 WebP sequence.`);
    }
    const chapter27BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter27BlockKinds.has(kind)) errors.push(`${file}: Chapter 27 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([158, 159, 160, 161, 162])) {
      errors.push(`${file}: Chapter 27 must record unavailable source tracks 158–162 exactly once each.`);
    }
    const page317 = book.pages.find((page) => page.printedPage === 317);
    const selfAssessment = page317?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 27 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page319 = book.pages.find((page) => page.printedPage === 319);
    const listeningScript = page319?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 27 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 39) errors.push(`${file}: Chapter 27 Book section must reference all 39 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![311, 314].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 27 vocabulary ${item.id} needs its printed English gloss and source page 311 or 314.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-는", "-아/어 봤다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 27 Book section needs the source grammar pattern ${pattern}.`);
      }
    }
  }
  if (expectedNumber === 28) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 320 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 28 Book section must preserve printed pages 320–329 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 28 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 28 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-28/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 28 source scans must use the verified page-320–329 WebP sequence.`);
    }
    const chapter28BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter28BlockKinds.has(kind)) errors.push(`${file}: Chapter 28 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([163, 164, 165, 166, 167])) {
      errors.push(`${file}: Chapter 28 must record unavailable source tracks 163–167 exactly once each.`);
    }
    const page327 = book.pages.find((page) => page.printedPage === 327);
    const selfAssessment = page327?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 28 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page328 = book.pages.find((page) => page.printedPage === 328);
    const readingActivity = page328?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 28 must preserve all five unanswered reading questions.`);
    }
    const page329 = book.pages.find((page) => page.printedPage === 329);
    const listeningBlock = page329?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 28 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page329?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 28 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 30) errors.push(`${file}: Chapter 28 Book section must reference all 30 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![321, 324].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 28 vocabulary ${item.id} needs its printed English gloss and source page 321 or 324.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-고 나서", "-(으)ㄹ 줄 알다, 모르다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 28 Book section needs the source grammar pattern ${pattern}.`);
      }
    }
  }
  if (expectedNumber === 29) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 330 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 29 Book section must preserve printed pages 330–339 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 29 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 29 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-29/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 29 source scans must use the verified page-330–339 WebP sequence.`);
    }
    const chapter29BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter29BlockKinds.has(kind)) errors.push(`${file}: Chapter 29 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([168, 169, 170, 171, 172])) {
      errors.push(`${file}: Chapter 29 must record unavailable source tracks 168–172 exactly once each.`);
    }
    const chapter29Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter29Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 29 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page337 = book.pages.find((page) => page.printedPage === 337);
    const selfAssessment = page337?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 29 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page338 = book.pages.find((page) => page.printedPage === 338);
    const readingActivity = page338?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 29 must preserve all five unanswered reading questions.`);
    }
    const page339 = book.pages.find((page) => page.printedPage === 339);
    const listeningBlock = page339?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 29 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page339?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 29 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 33) errors.push(`${file}: Chapter 29 Book section must reference all 33 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![331, 334].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 29 vocabulary ${item.id} needs its printed English gloss and source page 331 or 334.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-(으)ㄹ 수 있다, 없다", "-(으)면 안 되다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 29 Book section needs the source grammar pattern ${pattern}.`);
      }
    }
  }
  if (expectedNumber === 30) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 340 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 30 Book section must preserve printed pages 340–349 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 30 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 30 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-30/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 30 source scans must use the verified page-340–349 WebP sequence.`);
    }
    const chapter30BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter30BlockKinds.has(kind)) errors.push(`${file}: Chapter 30 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([173, 174, 175, 176, 177])) {
      errors.push(`${file}: Chapter 30 must record unavailable source tracks 173–177 exactly once each.`);
    }
    const chapter30Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter30Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 30 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page347 = book.pages.find((page) => page.printedPage === 347);
    const selfAssessment = page347?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 30 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page348 = book.pages.find((page) => page.printedPage === 348);
    const readingActivity = page348?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 30 must preserve all five unanswered reading questions.`);
    }
    const page349 = book.pages.find((page) => page.printedPage === 349);
    const listeningBlock = page349?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 30 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page349?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 30 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 29) errors.push(`${file}: Chapter 30 Book section must reference all 29 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![341, 344].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 30 vocabulary ${item.id} needs its printed English gloss and source page 341 or 344.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-는/(으)ㄴ 것 같다", "-기 쉽다, 어렵다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 30 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 340 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 30 source review must list printed pages 340–349 in order.`);
      }
    }
  }
  if (expectedNumber === 31) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 16 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 31 Book section must preserve printed pages 16–25 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 31 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 31 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-31/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 31 source scans must use the verified page-16–25 WebP sequence.`);
    }
    const chapter31BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter31BlockKinds.has(kind)) errors.push(`${file}: Chapter 31 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([178, 179, 180, 181, 182])) {
      errors.push(`${file}: Chapter 31 must record unavailable source tracks 178–182 exactly once each.`);
    }
    const chapter31Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter31Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 31 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page23 = book.pages.find((page) => page.printedPage === 23);
    const selfAssessment = page23?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 31 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page24 = book.pages.find((page) => page.printedPage === 24);
    const readingActivity = page24?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 31 must preserve all five unanswered reading questions.`);
    }
    const page25 = book.pages.find((page) => page.printedPage === 25);
    const listeningBlock = page25?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 31 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page25?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 31 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 42) errors.push(`${file}: Chapter 31 Book section must reference all 42 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![17, 20].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 31 vocabulary ${item.id} needs its printed English gloss and source page 17 or 20.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-아/어 보이다", "-게"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 31 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 16 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 31 source review must list printed pages 16–25 in order.`);
      }
    }
  }
  if (expectedNumber === 32) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 26 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 32 Book section must preserve printed pages 26–35 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 32 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 32 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "32.pdf (user-provided source)") errors.push(`${file}: Chapter 32 must identify the supplied 32.pdf source file.`);
    if (book.pages.some((page) => page.image !== `/images/chapter-32/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 32 source scans must use the verified page-26–35 WebP sequence.`);
    }
    const chapter32BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter32BlockKinds.has(kind)) errors.push(`${file}: Chapter 32 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([183, 184, 185, 186, 187])) {
      errors.push(`${file}: Chapter 32 must record unavailable source tracks 183–187 exactly once each.`);
    }
    const chapter32Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter32Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 32 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page33 = book.pages.find((page) => page.printedPage === 33);
    const selfAssessment = page33?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 32 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page34 = book.pages.find((page) => page.printedPage === 34);
    const readingActivity = page34?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 32 must preserve all five unanswered reading questions.`);
    }
    const readingQuestion3 = readingActivity?.questions?.find((question) => question.id === "reading-question-3");
    if (!/underlin/i.test(readingQuestion3?.note ?? "")) {
      errors.push(`${file}: Chapter 32 reading question 3 must note that printed underlining remains visible in the source illustration.`);
    }
    const page35 = book.pages.find((page) => page.printedPage === 35);
    const listeningBlock = page35?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 32 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page35?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 32 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 30) errors.push(`${file}: Chapter 32 Book section must reference all 30 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![27, 30].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 32 vocabulary ${item.id} needs its printed English gloss and source page 27 or 30.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-잖아요", "-아/어 놓다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 32 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 26 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 32 source review must list printed pages 26–35 in order.`);
      }
    }
  }
  if (expectedNumber === 33) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 36 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 33 Book section must preserve printed pages 36–45 in order, including the blank p.42 notice.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 33 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 33 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "33.pdf (user-provided source)") errors.push(`${file}: Chapter 33 must identify the supplied 33.pdf source file.`);
    if (book.pages.some((page) => page.image !== `/images/chapter-33/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 33 source scans must use the verified page-36–45 WebP sequence.`);
    }
    const chapter33BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening"]) {
      if (!chapter33BlockKinds.has(kind)) errors.push(`${file}: Chapter 33 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([188, 189, 192])) {
      errors.push(`${file}: Chapter 33 must record unavailable source tracks 188, 189, and 192 exactly once each.`);
    }
    const chapter33Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter33Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 33 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page42 = book.pages.find((page) => page.printedPage === 42);
    const blankNotice = page42?.blocks.find((block) => block.id === "blank-page-notice");
    if (page42?.blocks.length !== 1 || blankNotice?.kind !== "chapter-intro" || !/blank|intentionally blank/i.test(page42?.verificationNote ?? "") || !/26\.\s*6\./.test(blankNotice?.paragraphs?.[0]?.korean ?? "")) {
      errors.push(`${file}: Chapter 33 p.42 must contain only its verified blank-page revision notice dated '26. 6.`);
    }
    const page43 = book.pages.find((page) => page.printedPage === 43);
    const selfAssessment = page43?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 33 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page44 = book.pages.find((page) => page.printedPage === 44);
    const readingActivity = page44?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 33 must preserve all five unanswered reading questions.`);
    }
    const readingQuestion1 = readingActivity?.questions?.find((question) => question.id === "reading-question-1");
    if (!/underlin/i.test(readingQuestion1?.note ?? "")) {
      errors.push(`${file}: Chapter 33 reading question 1 must note that printed underlining remains visible in the source illustration.`);
    }
    const page45 = book.pages.find((page) => page.printedPage === 45);
    const listeningBlock = page45?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 33 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page45?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 33 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 40) errors.push(`${file}: Chapter 33 Book section must reference all 40 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![37, 40].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 33 vocabulary ${item.id} needs its printed English gloss and source page 37 or 40.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-는/(으)ㄴ 편이다", "-거든요"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 33 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 36 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 33 source review must list printed pages 36–45 in order.`);
      }
    }
  }
  if (expectedNumber === 34) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 46 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 34 Book section must preserve printed pages 46–55 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 34 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 34 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "34.pdf (user-provided source)") errors.push(`${file}: Chapter 34 must identify the supplied 34.pdf source file.`);
    if (book.pages.some((page) => page.image !== `/images/chapter-34/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 34 source scans must use the verified page-46–55 WebP sequence.`);
    }
    const chapter34BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter34BlockKinds.has(kind)) errors.push(`${file}: Chapter 34 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([193, 194, 195, 196, 197])) {
      errors.push(`${file}: Chapter 34 must record unavailable source tracks 193–197 exactly once each.`);
    }
    const chapter34Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter34Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 34 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page53 = book.pages.find((page) => page.printedPage === 53);
    const selfAssessment = page53?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 34 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page54 = book.pages.find((page) => page.printedPage === 54);
    const readingActivity = page54?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 34 must preserve all five unanswered reading questions.`);
    }
    const readingQuestion1 = readingActivity?.questions?.find((question) => question.id === "reading-question-1");
    if (!/underlin/i.test(readingQuestion1?.note ?? "")) {
      errors.push(`${file}: Chapter 34 reading question 1 must note that printed underlining remains visible in the source illustration.`);
    }
    const page55 = book.pages.find((page) => page.printedPage === 55);
    const listeningBlock = page55?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 34 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page55?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 34 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 40) errors.push(`${file}: Chapter 34 Book section must reference all 40 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![47, 50].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 34 vocabulary ${item.id} needs its printed English gloss and source page 47 or 50.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-던데요", "-(ㄴ)다고/다고 하다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 34 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 46 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 34 source review must list printed pages 46–55 in order.`);
      }
    }
  }
  if (expectedNumber === 35) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 56 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 35 Book section must preserve printed pages 56–65 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 35 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 35 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "35.pdf (user-provided source)") errors.push(`${file}: Chapter 35 must identify the supplied 35.pdf source file.`);
    if (book.pages.some((page) => page.image !== `/images/chapter-35/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 35 source scans must use the verified page-56–65 WebP sequence.`);
    }
    const chapter35BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter35BlockKinds.has(kind)) errors.push(`${file}: Chapter 35 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([198, 199, 200, 201, 202])) {
      errors.push(`${file}: Chapter 35 must record unavailable source tracks 198–202 exactly once each.`);
    }
    const audioBlocks = book.pages.flatMap((page) => page.blocks.filter((block) => block.audio));
    if (audioBlocks.some((block) => block.audio.status !== "unavailable" || !/no playable recording/i.test(block.audio.note ?? ""))) {
      errors.push(`${file}: Chapter 35 audio tracks must be marked unavailable without substituting generated speech.`);
    }
    const chapter35Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter35Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 35 activities must remain unanswered because the source supplies no answer key.`);
    }
    const page63 = book.pages.find((page) => page.printedPage === 63);
    const selfAssessment = page63?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 35 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page64 = book.pages.find((page) => page.printedPage === 64);
    const readingActivity = page64?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 35 must preserve all five unanswered reading questions.`);
    }
    const page65 = book.pages.find((page) => page.printedPage === 65);
    const listeningBlock = page65?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 35 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page65?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 35 must preserve all five printed listening-script items after the listening questions.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 34) errors.push(`${file}: Chapter 35 Book section must reference all 34 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![57, 60].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 35 vocabulary ${item.id} needs its printed English gloss and source page 57 or 60.`);
        }
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-(으)ㅂ시다", "-(으)ㄹ"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 35 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 56 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 35 source review must list printed pages 56–65 in order.`);
      }
    }
  }
  if (expectedNumber === 36) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 66 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 36 Book section must preserve printed pages 66–75 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 36 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 36 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "36.pdf (user-provided source)") errors.push(`${file}: Chapter 36 must identify the supplied 36.pdf source file.`);
    if (book.pages.some((page) => page.image !== `/images/chapter-36/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 36 source scans must use the verified page-66–75 WebP sequence.`);
    }
    const chapter36BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter36BlockKinds.has(kind)) errors.push(`${file}: Chapter 36 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([203, 204, 205, 206, 207])) {
      errors.push(`${file}: Chapter 36 must record unavailable source tracks 203–207 exactly once each.`);
    }
    const audioBlocks = book.pages.flatMap((page) => page.blocks.filter((block) => block.audio));
    if (audioBlocks.some((block) => block.audio.status !== "unavailable" || !/no playable recording/i.test(block.audio.note ?? ""))) {
      errors.push(`${file}: Chapter 36 audio tracks must be marked unavailable without substituting generated speech.`);
    }
    const chapter36Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter36Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 36 activities must remain unanswered because the source supplies no answer key.`);
    }
    const expectedBlankExercises = new Map([
      ["packaging-loading-picture-sentences", 4],
      ["past-noun-modifier-option-sentences", 4],
      ["past-noun-modifier-sentence-combining-prompts", 4],
      ["shipment-management-picture-conversations", 4],
      ["speaker-intention-conversation-prompts", 4],
      ["speaker-intention-checklist-sentences", 4],
    ]);
    for (const activity of chapter36Activities) {
      if (!expectedBlankExercises.has(activity.id)) continue;
      const expectedQuestions = expectedBlankExercises.get(activity.id);
      if (activity.questions?.length !== expectedQuestions || activity.questions.some((question) => !/_{2,}/.test(question.prompt?.korean ?? ""))) {
        errors.push(`${file}: Chapter 36 exercise ${activity.id} must preserve all ${expectedQuestions} blank response lines.`);
      }
    }
    const page73 = book.pages.find((page) => page.printedPage === 73);
    const selfAssessment = page73?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 36 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page74 = book.pages.find((page) => page.printedPage === 74);
    const readingActivity = page74?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 36 must preserve all five unanswered reading questions.`);
    }
    const page75 = book.pages.find((page) => page.printedPage === 75);
    const listeningBlock = page75?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 36 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page75?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 36 must preserve all five printed listening-script items separately from the unavailable recording.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 44) errors.push(`${file}: Chapter 36 Book section must reference all 44 vocabulary items.`);
      const expectedCategoryCounts = {
        "Packaging and Loading Work": 12,
        "Packaging and Loading Related Words": 11,
        "Shipment Management": 12,
        "Shipment Management Related Words": 9,
      };
      for (const [category, count] of Object.entries(expectedCategoryCounts)) {
        const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
        if (actualCount !== count) errors.push(`${file}: Chapter 36 category ${category} must contain ${count} source items, not ${actualCount}.`);
      }
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![67, 70].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 36 vocabulary ${item.id} needs its printed English gloss and source page 67 or 70.`);
        }
        if (item.audio !== null) errors.push(`${file}: Chapter 36 vocabulary ${item.id} must not reference an unsupplied textbook recording.`);
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-(으)ㄴ", "-겠-"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 36 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 66 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 36 source review must list printed pages 66–75 in order.`);
      }
    }
  }
  if (expectedNumber === 37) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 76 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 37 Book section must preserve printed pages 76–85 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 37 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 37 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "37.pdf (user-provided source)") errors.push(`${file}: Chapter 37 must identify the supplied 37.pdf source file.`);
    if (book.pages.some((page) => page.image !== `/images/chapter-37/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 37 source scans must use the verified page-76–85 WebP sequence.`);
    }
    const chapter37BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter37BlockKinds.has(kind)) errors.push(`${file}: Chapter 37 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([208, 209, 210, 211, 212])) {
      errors.push(`${file}: Chapter 37 must record unavailable source tracks 208–212 exactly once each.`);
    }
    const audioBlocks = book.pages.flatMap((page) => page.blocks.filter((block) => block.audio));
    if (audioBlocks.some((block) => block.audio.status !== "unavailable" || !/no playable recording/i.test(block.audio.note ?? ""))) {
      errors.push(`${file}: Chapter 37 audio tracks must be marked unavailable only after checking for playable recordings.`);
    }
    const chapter37Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter37Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 37 activities must remain unanswered because the source supplies no answer key.`);
    }
    const expectedBlankExercises = new Map([
      ["operating-machines-picture-conversations", 4],
      ["even-if-word-bank-sentences", 4],
      ["reported-suggestion-sentence-changes", 4],
      ["reported-suggestion-conversation-blanks", 4],
    ]);
    for (const activity of chapter37Activities) {
      if (!expectedBlankExercises.has(activity.id)) continue;
      const expectedQuestions = expectedBlankExercises.get(activity.id);
      if (activity.questions?.length !== expectedQuestions || activity.questions.some((question) => !/_{2,}/.test(question.prompt?.korean ?? ""))) {
        errors.push(`${file}: Chapter 37 exercise ${activity.id} must preserve all ${expectedQuestions} unanswered blank lines.`);
      }
    }
    const page83 = book.pages.find((page) => page.printedPage === 83);
    const selfAssessment = page83?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 37 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page84 = book.pages.find((page) => page.printedPage === 84);
    const readingActivity = page84?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 37 must preserve all five unanswered reading questions.`);
    }
    const page85 = book.pages.find((page) => page.printedPage === 85);
    const listeningBlock = page85?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 37 must preserve all five unanswered listening questions.`);
    }
    if (!/picture/i.test(listeningActivity?.note ?? "")) {
      errors.push(`${file}: Chapter 37 must note that listening question 1 uses printed picture choices preserved in the source image.`);
    }
    const listeningScript = page85?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 37 must preserve all five printed listening-script items separately from the unavailable recording.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 45) errors.push(`${file}: Chapter 37 Book section must reference all 45 vocabulary items.`);
      const expectedCategoryCounts = {
        "Operating Machines": 17,
        "Operating Machines Related Words": 8,
        "Tools and their Uses": 15,
        "Tools and their Uses Related Words": 5,
      };
      for (const [category, count] of Object.entries(expectedCategoryCounts)) {
        const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
        if (actualCount !== count) errors.push(`${file}: Chapter 37 category ${category} must contain ${count} source items, not ${actualCount}.`);
      }
      const expectedSourceEntries = [
        ["작동하다", "to operate", 77], ["멈추다", "to stop", 77], ["전원을 켜다", "to turn on the power", 77], ["전원을 끄다", "to turn off the power", 77],
        ["스위치를 올리다", "to turn on the switch", 77], ["스위치를 내리다", "to turn off the switch", 77], ["레버를 당기다", "to pull the lever", 77], ["레버를 밀다", "to push the lever", 77],
        ["부품을 장착하다/끼우다", "to install/insert a part", 77], ["부품을 해체하다/빼다", "to disassemble/remove a part", 77], ["(버튼을) 누르다", "to press (a button)", 77], ["(핸들을) 돌리다", "to turn (a handle)", 77],
        ["좌", "left", 77], ["우", "right", 77], ["상", "up", 77], ["하", "down", 77], ["회전", "rotation", 77],
        ["밀리다", "to be delayed", 77], ["우선", "first of all", 77], ["이물질", "foreign substance", 77], ["끼다", "to get stuck", 77], ["제대로", "properly", 77], ["점검하다", "to inspect", 77], ["아무리", "no matter how", 77], ["환풍기", "ventilator", 77],
        ["공작물을 갈다", "to grind a workpiece", 80], ["도려내다", "to carve", 80], ["철판을 구부리다", "to bend a metal plate", 80], ["철판을 찍어 내다", "to stamp a metal plate", 80],
        ["밀링 머신", "milling machine", 80], ["선반 기계", "lathe machine", 80], ["프레스 기계", "press machine", 80], ["깎다", "to trim", 80], ["압축하다", "to compress", 80], ["자르다", "to cut", 80],
        ["구멍을 내다/뚫다", "to drill holes", 80], ["드릴링머신", "drilling machine", 80], ["전동커터기", "electric cutter", 80], ["에어컴프레서", "air compressor", 80], ["먼지를 떨다", "to dust off", 80],
        ["칩", "chip", 80], ["도면", "blueprint", 80], ["정확하다", "to be accurate", 80], ["양", "quantity", 80], ["낫다", "to be better", 80],
      ];
      const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
      if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
        errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 77 and 80.`);
      }
      const chapter37ImagePaths = new Set();
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![77, 80].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 37 vocabulary ${item.id} needs its printed English gloss and source page 77 or 80.`);
        }
        if (item.audio !== null) errors.push(`${file}: Chapter 37 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
        const expectedImage = `/images/chapter-37/vocabulary/items/${item.id}.webp`;
        if (item.image !== expectedImage) errors.push(`${file}: Chapter 37 vocabulary ${item.id} must use its own source crop (${expectedImage}).`);
        if (chapter37ImagePaths.has(item.image)) errors.push(`${file}: Chapter 37 vocabulary ${item.id} reuses another item's image crop.`);
        chapter37ImagePaths.add(item.image);
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-아도/어도", "-자고 하다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 37 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 76 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 37 source review must list printed pages 76–85 in order.`);
      }
    }
  }
  if (expectedNumber === 38) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 86 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 38 Book section must preserve printed pages 86–95 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) {
      errors.push(`${file}: Chapter 38 PDF pages must map in order to the supplied ten-page file.`);
    }
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 38 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "38.pdf (user-provided source)") {
      errors.push(`${file}: Chapter 38 must identify the supplied 38.pdf source file.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-38/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 38 source scans must use the verified page-86–95 WebP sequence.`);
    }
    const chapter38BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter38BlockKinds.has(kind)) errors.push(`${file}: Chapter 38 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([213, 214, 215, 216, 217])) {
      errors.push(`${file}: Chapter 38 must record unavailable source tracks 213–217 exactly once each.`);
    }
    const audioBlocks = book.pages.flatMap((page) => page.blocks.filter((block) => block.audio));
    if (audioBlocks.some((block) => block.audio.status !== "unavailable" || !/no playable recording/i.test(block.audio.note ?? ""))) {
      errors.push(`${file}: Chapter 38 audio tracks must be marked unavailable only after checking for playable recordings.`);
    }
    const chapter38Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter38Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 38 activities must remain unanswered because the source supplies no answer key.`);
    }
    const expectedBlankExercises = new Map([
      ["assembly-tools-picture-dialogues", 4],
      ["while-connecting-word-bank-sentences", 4],
      ["while-connecting-matching-sentences", 3],
      ["assembly-disassembly-picture-sentences", 4],
      ["in-progress-word-bank-sentences", 4],
      ["in-progress-conversation-blanks", 4],
    ]);
    for (const activity of chapter38Activities) {
      if (!expectedBlankExercises.has(activity.id)) continue;
      const expectedQuestions = expectedBlankExercises.get(activity.id);
      if (activity.questions?.length !== expectedQuestions || activity.questions.some((question) => !/_{2,}/.test(question.prompt?.korean ?? ""))) {
        errors.push(`${file}: Chapter 38 exercise ${activity.id} must preserve all ${expectedQuestions} unanswered blanks.`);
      }
    }
    const page93 = book.pages.find((page) => page.printedPage === 93);
    const selfAssessment = page93?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 38 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page94 = book.pages.find((page) => page.printedPage === 94);
    const readingActivity = page94?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 38 must preserve all five unanswered reading questions.`);
    }
    const page95 = book.pages.find((page) => page.printedPage === 95);
    const listeningBlock = page95?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 38 must preserve all five unanswered listening questions.`);
    }
    if (!/picture/i.test(listeningActivity?.note ?? "")) {
      errors.push(`${file}: Chapter 38 must note that listening question 1 uses printed picture choices preserved in the source illustration.`);
    }
    const listeningScript = page95?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 38 must preserve all five printed listening-script items separately from the unavailable recording.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 46) errors.push(`${file}: Chapter 38 Book section must reference all 46 vocabulary items.`);
      const expectedCategoryCounts = {
        "Assembly Tools and Parts": 14,
        "Assembly Tools and Parts Related Words": 11,
        "Assembly and Disassembly Process": 11,
        "Assembly and Disassembly Process Related Words": 10,
      };
      for (const [category, count] of Object.entries(expectedCategoryCounts)) {
        const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
        if (actualCount !== count) errors.push(`${file}: Chapter 38 category ${category} must contain ${count} source items, not ${actualCount}.`);
      }
      const expectedSourceEntries = [
        ["플라이어", "pliers", 87], ["롱 노즈 플라이어", "long-nosed pliers", 87], ["펜치", "pincers", 87], ["니퍼", "nippers", 87],
        ["스패너", "wrench", 87], ["몽키 스패너", "adjustable wrench", 87], ["토크 렌치", "torque wrench", 87], ["육각 렌치", "hex key", 87],
        ["파이프 렌치", "pipe wrench", 87], ["볼트", "bolt", 87], ["너트", "nut", 87], ["나사못", "screw", 87], ["조이다", "to tighten", 87], ["풀다", "to loosen", 87],
        ["상태", "condition", 87], ["확인하다", "to confirm", 87], ["조립하다", "to assemble", 87], ["단단하다", "to be solid", 87], ["파손되다", "to be damaged", 87],
        ["느슨하다", "to be loose", 87], ["고정하다", "to make something fixed", 87], ["조절하다", "to control", 87], ["철사", "wire", 87], ["힘", "strength", 87], ["분해하다", "to disassemble", 87],
        ["일자 드라이버", "flat-head screwdriver", 90], ["십자드라이버", "phillips screwdriver", 90], ["베어링", "bearings", 90], ["기어", "gear", 90], ["코일 스프링", "coil spring", 90],
        ["풀러", "puller", 90], ["수준기", "level instrument", 90], ["육각형", "hexagon", 90], ["사각형", "quadrilateral", 90], ["원형", "circle", 90], ["마모되다", "to be worn down", 90],
        ["교체하다", "to substitute", 90], ["생기다", "to be formed", 90], ["없어지다", "to disappear", 90], ["경사", "slope", 90], ["해결", "solution", 90], ["자석", "magnet", 90],
        ["가져오다", "to bring", 90], ["평평하다", "to be flat", 90], ["축", "shaft", 90], ["돌아가다", "to rotate", 90],
      ];
      const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
      if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
        errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 87 and 90.`);
      }
      const chapter38ImagePaths = new Set();
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![87, 90].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 38 vocabulary ${item.id} needs its printed English gloss and source page 87 or 90.`);
        }
        if (item.audio !== null) errors.push(`${file}: Chapter 38 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
        const expectedImage = `/images/chapter-38/vocabulary/items/${item.id}.webp`;
        if (item.image !== expectedImage) errors.push(`${file}: Chapter 38 vocabulary ${item.id} must use its own source crop (${expectedImage}).`);
        if (chapter38ImagePaths.has(item.image)) errors.push(`${file}: Chapter 38 vocabulary ${item.id} reuses another item's image crop.`);
        chapter38ImagePaths.add(item.image);
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-(으)면서", "-는 중이다"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 38 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 86 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 38 source review must list printed pages 86–95 in order.`);
      }
    }
  }
  if (expectedNumber === 39) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 96 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 39 Book section must preserve printed pages 96–105 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) {
      errors.push(`${file}: Chapter 39 PDF pages must map in order to the supplied ten-page file.`);
    }
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 39 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "39.pdf (user-provided source)") {
      errors.push(`${file}: Chapter 39 must identify the supplied 39.pdf source file.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-39/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 39 source scans must use the verified page-96–105 WebP sequence.`);
    }
    const chapter39BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter39BlockKinds.has(kind)) errors.push(`${file}: Chapter 39 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([218, 219, 220, 221, 222])) {
      errors.push(`${file}: Chapter 39 must record unavailable source tracks 218–222 exactly once each.`);
    }
    const audioBlocks = book.pages.flatMap((page) => page.blocks.filter((block) => block.audio));
    if (audioBlocks.some((block) => block.audio.status !== "unavailable" || !/no playable recording/i.test(block.audio.note ?? "") || !/no generated speech/i.test(block.audio.note ?? ""))) {
      errors.push(`${file}: Chapter 39 audio tracks must be marked unavailable without substituting generated speech.`);
    }
    const chapter39Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    if (chapter39Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 39 activities must remain unanswered because the source supplies no answer key.`);
    }
    const expectedBlankExercises = new Map([
      ["workplace-tools-matching", 4],
      ["reported-command-picture-dialogues", 4],
      ["reported-command-picture-sentences", 3],
      ["cutting-welding-picture-sentences", 3],
      ["before-action-picture-sentences", 3],
      ["before-action-matching-practice", 3],
    ]);
    for (const activity of chapter39Activities) {
      if (!expectedBlankExercises.has(activity.id)) continue;
      const expectedQuestions = expectedBlankExercises.get(activity.id);
      if (activity.questions?.length !== expectedQuestions || activity.questions.some((question) => !/_{2,}/.test(question.prompt?.korean ?? ""))) {
        errors.push(`${file}: Chapter 39 exercise ${activity.id} must preserve all ${expectedQuestions} unanswered blanks.`);
      }
    }
    const cuttingWeldingExercise = chapter39Activities.find((activity) => activity.id === "cutting-welding-picture-sentences");
    const cuttingWeldingBlankCount = (cuttingWeldingExercise?.questions ?? []).reduce((count, question) => count + ((question.prompt?.korean ?? "").match(/_{2,}/g)?.length ?? 0), 0);
    if (cuttingWeldingBlankCount !== 5) {
      errors.push(`${file}: Chapter 39 page 100 cutting/welding exercise must preserve all five unanswered word-bank blanks.`);
    }
    const page103 = book.pages.find((page) => page.printedPage === 103);
    const selfAssessment = page103?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 39 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page104 = book.pages.find((page) => page.printedPage === 104);
    const readingActivity = page104?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 39 must preserve all five unanswered reading questions.`);
    }
    const page105 = book.pages.find((page) => page.printedPage === 105);
    const listeningBlock = page105?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 39 must preserve all five unanswered listening questions.`);
    }
    if (!/picture/i.test(listeningActivity?.note ?? "")) {
      errors.push(`${file}: Chapter 39 must note that listening question 1 uses printed picture choices preserved in the source illustration.`);
    }
    const listeningScript = page105?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 39 must preserve all five printed listening-script items separately from the unavailable recording.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 39) errors.push(`${file}: Chapter 39 Book section must reference all 39 vocabulary items.`);
      const expectedCategoryCounts = {
        "Workplace Tools": 8,
        "Tool Usage": 8,
        "Cutting": 8,
        "Welding": 7,
        "Cutting and Welding Related Words": 8,
      };
      for (const [category, count] of Object.entries(expectedCategoryCounts)) {
        const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
        if (actualCount !== count) errors.push(`${file}: Chapter 39 category ${category} must contain ${count} source items, not ${actualCount}.`);
      }
      const expectedSourceEntries = [
        ["망치", "hammer", 97], ["전기 드릴", "electric drill", 97], ["쇠톱", "hacksaw", 97], ["줄", "file", 97],
        ["정", "chisel", 97], ["리머", "reamer", 97], ["금 긋기 바늘", "scriber", 97], ["바이스", "vise", 97],
        ["못을 박다", "to hammer a nail", 97], ["구멍을 뚫다", "to drill a hole", 97], ["파이프를 자르다", "to cut a pipe", 97], ["금속을 깎다", "to shave metal", 97],
        ["돌을 쪼다", "to chisel stone", 97], ["구멍을 다듬다", "to smooth a hole", 97], ["금을 긋다", "to draw a line", 97], ["물체를 고정하다", "to fix/fasten an object", 97],
        ["절단하다", "to cut", 100], ["판금 가위", "sheet metal shears", 100], ["절단기", "cutter", 100], ["전기 절단기", "chop saw", 100],
        ["굵다", "to be thick (in diameter)", 100], ["가늘다", "to be thin (in diameter)", 100], ["두껍다", "to be thick", 100], ["얇다", "to be thin", 100],
        ["용접하다", "to weld", 100], ["토치", "torch", 100], ["용접봉", "welding rod", 100], ["가스 용접기", "gas welder", 100],
        ["전기 용접기", "electric welder", 100], ["불꽃을 조절하다", "to adjust the flame", 100], ["불꽃이 튀다", "to have sparks fly", 100],
        ["두께", "thickness", 100], ["속도가 빠르다/느리다", "to have fast/slow speed", 100], ["소화기", "fire extinguisher", 100], ["불꽃이 세다/약하다", "to have a strong/weak flame", 100],
        ["준비하다", "to prepare", 100], ["조절기", "regulator", 100], ["밀리미터", "millimeter (mm)", 100], ["가스가 새다", "to leak gas", 100],
      ];
      const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
      if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
        errors.push(`${file}: vocabulary must match the complete printed term, English-gloss, and page sequence from pp. 97 and 100.`);
      }
      const chapter39ImagePaths = new Set();
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![97, 100].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 39 vocabulary ${item.id} needs its printed English gloss and source page 97 or 100.`);
        }
        if (item.audio !== null) errors.push(`${file}: Chapter 39 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
        const expectedImage = `/images/chapter-39/vocabulary/items/${item.id}.webp`;
        if (item.image !== expectedImage) errors.push(`${file}: Chapter 39 vocabulary ${item.id} must use its own source crop (${expectedImage}).`);
        if (chapter39ImagePaths.has(item.image)) errors.push(`${file}: Chapter 39 vocabulary ${item.id} reuses another item's image crop.`);
        chapter39ImagePaths.add(item.image);
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-(으)라고 하다", "-기 전에"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 39 Book section needs the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 96 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 39 source review must list printed pages 96–105 in order.`);
      }
    }
  }
  if (expectedNumber === 60) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 306 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 60 Book section must preserve printed pages 306–315 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) {
      errors.push(`${file}: Chapter 60 PDF pages must map in order to the supplied ten-page file.`);
    }
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 60 page must remain explicitly source-verified.`);
    }
    if (book.sourceFile !== "60.pdf (user-provided source)") {
      errors.push(`${file}: Chapter 60 must identify the supplied 60.pdf source file.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-60/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 60 source scans must use the verified page-306–315 WebP sequence.`);
    }
    const chapter60BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter60BlockKinds.has(kind)) errors.push(`${file}: Chapter 60 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([323, 324, 325, 326, 327])) {
      errors.push(`${file}: Chapter 60 must record unavailable source tracks 323–327 exactly once each.`);
    }
    const audioBlocks = book.pages.flatMap((page) => page.blocks.filter((block) => block.audio));
    if (audioBlocks.some((block) => block.audio.status !== "unavailable" || !/no playable recording/i.test(block.audio.note ?? "") || !/no generated speech/i.test(block.audio.note ?? ""))) {
      errors.push(`${file}: Chapter 60 audio tracks must be marked unavailable without substituting generated speech.`);
    }
    const chapter60Activities = book.pages.flatMap((page) => page.blocks.flatMap((block) => block.activities ?? []));
    const expectedChapter60ActivityIds = [
      "insurance-benefits-word-bank",
      "cause-neun-baramye-picture-sentences",
      "cause-neun-baramye-conversations",
      "industrial-accident-comprehension",
      "industrial-accident-speaking-cues",
      "foreign-worker-insurance-word-bank",
      "purpose-or-condition-sentences",
      "purpose-or-condition-speaking-cues",
      "return-cost-insurance-comprehension",
      "return-cost-insurance-speaking-cues",
      "eps-topik-reading-questions",
      "eps-topik-listening-questions",
    ];
    for (const activityId of expectedChapter60ActivityIds) {
      const count = chapter60Activities.filter((activity) => activity.id === activityId).length;
      if (count !== 1) errors.push(`${file}: Chapter 60 must preserve source activity ${activityId} exactly once (found ${count}).`);
    }
    if (chapter60Activities.some((activity) => activity.answerKeyStatus !== "not-provided")) {
      errors.push(`${file}: Chapter 60 textbook activities must remain unanswered because the source supplies no answer key.`);
    }
    const expectedBlankExercises = new Map([
      ["insurance-benefits-word-bank", 1],
      ["cause-neun-baramye-picture-sentences", 4],
      ["cause-neun-baramye-conversations", 3],
      ["purpose-or-condition-sentences", 4],
      ["purpose-or-condition-speaking-cues", 3],
      ["foreign-worker-insurance-word-bank", 3],
    ]);
    for (const activity of chapter60Activities) {
      if (!expectedBlankExercises.has(activity.id)) continue;
      const expectedQuestions = expectedBlankExercises.get(activity.id);
      if (activity.questions?.length !== expectedQuestions || activity.questions.some((question) => !/_{2,}/.test(question.prompt?.korean ?? ""))) {
        errors.push(`${file}: Chapter 60 exercise ${activity.id} must preserve its ${expectedQuestions} unanswered prompts.`);
      }
    }
    const page313 = book.pages.find((page) => page.printedPage === 313);
    const selfAssessment = page313?.blocks.find((block) => block.kind === "self-assessment");
    if ((selfAssessment?.paragraphs?.length ?? 0) !== 3 || !/unmarked/i.test(selfAssessment?.source?.note ?? "")) {
      errors.push(`${file}: Chapter 60 must preserve all three self-assessment statements and note that their boxes are unmarked.`);
    }
    const page314 = book.pages.find((page) => page.printedPage === 314);
    const readingActivity = page314?.blocks.find((block) => block.id === "eps-topik-reading")?.activities?.find((activity) => activity.id === "eps-topik-reading-questions");
    if (readingActivity?.questions?.length !== 5 || readingActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 60 must preserve all five unanswered reading questions.`);
    }
    const page315 = book.pages.find((page) => page.printedPage === 315);
    const listeningBlock = page315?.blocks.find((block) => block.id === "eps-topik-listening");
    const listeningActivity = listeningBlock?.activities?.find((activity) => activity.id === "eps-topik-listening-questions");
    if (listeningActivity?.questions?.length !== 5 || listeningActivity.answerKeyStatus !== "not-provided") {
      errors.push(`${file}: Chapter 60 must preserve all five unanswered listening questions.`);
    }
    const listeningScript = page315?.blocks.find((block) => block.id === "printed-listening-script");
    if (listeningScript?.kind !== "listening" || (listeningScript.paragraphs?.length ?? 0) !== 5) {
      errors.push(`${file}: Chapter 60 must preserve all five printed listening-script items separately from the unavailable recording.`);
    }
    if (chapter) {
      if (chapter.source?.file !== book.sourceFile) errors.push(`${file}: Chapter 60 learner data and source-book sidecar must identify the same supplied PDF.`);
      if (chapter.source?.verificationStatus !== "verified") errors.push(`${file}: Chapter 60 learner data must remain explicitly source-verified.`);
      if (chapter.source?.pages !== "Printed pages 306–315") errors.push(`${file}: Chapter 60 learner data must identify printed pages 306–315.`);
      if (chapter.vocabulary.length !== 38) errors.push(`${file}: Chapter 60 must include all 38 vocabulary entries from pages 307 and 310.`);
      const expectedCategoryCounts = {
        "Insurance and Insurance Benefits": 7,
        "Four Major Social Insurances": 4,
        "Insurance-Related Words": 8,
        "Illness, Injury, and Employment-Related Events": 8,
        "Insurance Exclusive to Foreign Workers": 4,
        "Foreign Worker Insurance-Related Words": 7,
      };
      for (const [category, count] of Object.entries(expectedCategoryCounts)) {
        const actualCount = chapter.vocabulary.filter((item) => item.category === category).length;
        if (actualCount !== count) errors.push(`${file}: Chapter 60 category ${category} must contain ${count} source items, not ${actualCount}.`);
      }
      const expectedSourceEntries = [
        ["보험에 가입하다", "to sign up for insurance", 307], ["보험료를 내다/납입하다", "to pay insurance premiums", 307],
        ["보험금을 청구하다", "to claim insurance benefits", 307], ["지급 심사를 받다", "to go through review", 307],
        ["보험금을 받다/타다", "to receive/collect insurance benefits", 307], ["휴업 급여", "temporary layoff benefits", 307],
        ["장애 보상금", "disability compensation", 307], ["국민연금", "National Pension", 307], ["건강보험", "Health Insurance", 307],
        ["고용보험", "Employment Insurance", 307], ["산재보험", "Industrial Accident Compensation Insurance", 307],
        ["입증", "proof", 307], ["의료비", "medical expenses", 307], ["누구나", "anyone", 307], ["혜택", "benefit", 307],
        ["병원비", "medical bills", 307], ["사업주", "employer", 307], ["체하다", "to feel indigestion", 307], ["입원하다", "to be hospitalized", 307],
        ["질병", "illness", 310], ["상해", "injury", 310], ["장애", "disability", 310], ["사망", "death", 310], ["재해", "disaster", 310],
        ["체불 임금", "unpaid wages", 310], ["퇴직금", "severance pay", 310], ["벌금", "fine", 310],
        ["출국만기보험", "Departure Guarantee Insurance", 310], ["귀국비용보험", "Return Cost Insurance", 310],
        ["임금체불보증보험", "Pay Guarantee Insurance", 310], ["상해보험", "Personal Injury Insurance", 310],
        ["일시금", "lump sum", 310], ["진단서", "medical certificate", 310], ["보험 약정", "insurance contract", 310],
        ["부담없다", "to be burden-free", 310], ["체결하다", "to conclude", 310], ["사고 입증 서류", "accident proof document", 310],
        ["출국예정사실 확인서", "certificate of expected departure", 310],
      ];
      const actualSourceEntries = chapter.vocabulary.map((item) => [item.korean, item.sourceEnglish, item.sourcePage]);
      if (JSON.stringify(actualSourceEntries) !== JSON.stringify(expectedSourceEntries)) {
        errors.push(`${file}: vocabulary must match the printed terms, English glosses, and page sequence from pp. 307 and 310.`);
      }
      const chapter60ImagePaths = new Set();
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![307, 310].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 60 vocabulary ${item.id} needs its printed English gloss and source page 307 or 310.`);
        }
        if (item.audio !== null) errors.push(`${file}: Chapter 60 vocabulary ${item.id} must not reference unsupplied textbook audio.`);
        const expectedImage = `/images/chapter-60/vocabulary/items/${item.id}.webp`;
        if (item.image !== expectedImage) errors.push(`${file}: Chapter 60 vocabulary ${item.id} must use its own source crop (${expectedImage}).`);
        if (chapter60ImagePaths.has(item.image)) errors.push(`${file}: Chapter 60 vocabulary ${item.id} reuses another item's image crop.`);
        chapter60ImagePaths.add(item.image);
      }
      const grammarPatterns = new Set(Array.isArray(chapter.grammarLessons) ? chapter.grammarLessons.map((lesson) => lesson.koreanPattern) : []);
      for (const pattern of ["-는 바람에", "-(으)려면"]) {
        if (!grammarPatterns.has(pattern)) errors.push(`${file}: Chapter 60 must include the source grammar pattern ${pattern}.`);
      }
      const expectedReviewedPages = Array.from({ length: 10 }, (_, index) => 306 + index);
      if (JSON.stringify(chapter.source?.reviewedPages) !== JSON.stringify(expectedReviewedPages)) {
        errors.push(`${file}: Chapter 60 source review must list printed pages 306–315 in order.`);
      }
    }
  }
  if (expectedNumber === 17) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 210 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 17 Book section must preserve printed pages 210–219 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 17 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 17 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-17/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 17 source scans must use the verified page-210–219 WebP sequence.`);
    }
    const chapter17BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter17BlockKinds.has(kind)) errors.push(`${file}: Chapter 17 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([108, 109, 110, 111, 112])) {
      errors.push(`${file}: Chapter 17 must record unavailable source tracks 108–112 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 36) errors.push(`${file}: Chapter 17 Book section must reference all 36 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![211, 214].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 17 vocabulary ${item.id} needs its printed English gloss and source page 211 or 214.`);
        }
      }
    }
  }
  if (expectedNumber === 16) {
    const expectedPrintedPages = Array.from({ length: 10 }, (_, index) => 200 + index);
    const actualPrintedPages = book.pages.map((page) => page.printedPage);
    if (JSON.stringify(actualPrintedPages) !== JSON.stringify(expectedPrintedPages)) {
      errors.push(`${file}: Chapter 16 Book section must preserve printed pages 200–209 in order.`);
    }
    if (book.pages.some((page, index) => page.pdfPage !== index + 1)) errors.push(`${file}: Chapter 16 PDF pages must map in order to the supplied ten-page file.`);
    if (book.verificationStatus !== "verified" || book.pages.some((page) => page.verification !== "verified")) {
      errors.push(`${file}: every supplied Chapter 16 page must remain explicitly source-verified.`);
    }
    if (book.pages.some((page) => page.image !== `/images/chapter-16/source-pages/page-${page.printedPage}.webp`)) {
      errors.push(`${file}: Chapter 16 source scans must use the verified page-200–209 WebP sequence.`);
    }
    const chapter16BlockKinds = new Set(book.pages.flatMap((page) => page.blocks.map((block) => block.kind)));
    for (const kind of ["chapter-intro", "learning-objectives", "vocabulary", "related-words", "grammar", "conversation", "pronunciation", "activity", "culture", "self-assessment", "reading", "listening", "useful-expression"]) {
      if (!chapter16BlockKinds.has(kind)) errors.push(`${file}: Chapter 16 is missing its required ${kind} source material.`);
    }
    const audioTracks = book.pages.flatMap((page) => page.blocks.map((block) => block.audio?.track).filter(Number.isInteger)).sort((a, b) => a - b);
    if (JSON.stringify(audioTracks) !== JSON.stringify([103, 104, 105, 106, 107])) {
      errors.push(`${file}: Chapter 16 must record unavailable source tracks 103–107 exactly once each.`);
    }
    if (chapter) {
      if (chapter.vocabulary.length !== 36) errors.push(`${file}: Chapter 16 Book section must reference all 36 vocabulary items.`);
      for (const item of chapter.vocabulary) {
        if (referencedVocabulary.get(item.id) !== 1) errors.push(`${file}: source sequence must reference ${item.id} exactly once.`);
        if (!item.sourceEnglish || ![201, 204].includes(item.sourcePage)) {
          errors.push(`${file}: Chapter 16 vocabulary ${item.id} needs its printed English gloss and source page 201 or 204.`);
        }
      }
    }
  }
  validateNoSourceAnswerKeys(book, file);
}

if (existsSync(examDirectory)) {
  const examFiles = readdirSync(examDirectory).filter((file) => /^chapter-\d{2}\.json$/.test(file)).sort();
  const examQuestionIds = new Set();
  for (const file of examFiles) {
    let pack;
    try {
      pack = JSON.parse(readFileSync(path.join(examDirectory, file), "utf8"));
    } catch (error) {
      errors.push(`${file} exam: invalid JSON (${error.message})`);
      continue;
    }
    const expectedNumber = Number(file.match(/chapter-(\d{2})/)?.[1]);
    if (pack.chapter !== expectedNumber || !chapterData.has(expectedNumber)) errors.push(`${file} exam: chapter number must match an available chapter.`);
    if (pack.source !== "supplementary" || !pack.note || !/supplementary/i.test(pack.note)) {
      errors.push(`${file} exam: clearly label the pack and its questions as supplementary practice.`);
    }
    if (!Array.isArray(pack.questions) || !pack.questions.length) {
      errors.push(`${file} exam: at least one question is required.`);
      continue;
    }
    for (const question of pack.questions) {
      totalExamQuestions += 1;
      const context = `${file} exam / ${question.id ?? "(missing question id)"}`;
      if (!question.id || examQuestionIds.has(question.id)) errors.push(`${context}: question IDs must be present and globally unique.`);
      examQuestionIds.add(question.id);
      validateBookText(question.prompt, `${context} prompt`);
      validateBookText(question.explanation, `${context} explanation`);
      if (!Array.isArray(question.options) || question.options.length < 2) {
        errors.push(`${context}: at least two choices are required.`);
        continue;
      }
      const optionIds = new Set();
      for (const option of question.options) {
        if (!option.id || optionIds.has(option.id)) errors.push(`${context}: choice IDs must be present and unique per question.`);
        optionIds.add(option.id);
        validateBookText(option.text, `${context} choice ${option.id}`);
      }
      if (!optionIds.has(question.correctOptionId)) errors.push(`${context}: correctOptionId must refer to one listed choice.`);
    }
  }
}

if (errors.length) {
  console.error(errors.map((error) => `✗ ${error}`).join("\n"));
  process.exitCode = 1;
} else {
  console.log(`✓ Validated ${files.length} chapter file(s), ${totalVocabulary} vocabulary items, ${bookFiles.length} source-book sidecar(s) / ${totalBookPages} pages, and ${totalExamQuestions} supplementary questions.`);
  console.log("✓ Checked English/Tamil fields, source gloss references, local images, source page mapping, and no-invented-answer/audio constraints.");
}
