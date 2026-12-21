import { existsSync, readFileSync, readdirSync } from "node:fs";
import path from "node:path";

const repositoryRoot = process.cwd();
const chapterDirectory = path.join(repositoryRoot, "src", "data", "chapters");
const examDirectory = path.join(repositoryRoot, "src", "data", "exams");
const files = readdirSync(chapterDirectory).filter((file) => /^chapter-\d{2}\.json$/.test(file)).sort();
const allIds = new Set();
const chapterData = new Map();
const tamilScript = /\p{Script=Tamil}/u;
const latinScript = /\p{Script=Latin}/u;
const hangulScript = /\p{Script=Hangul}/u;
const verificationStatuses = new Set(["verified", "needs-review", "unavailable"]);
let totalVocabulary = 0;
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

function validateExamText(text, context) {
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
  if (expectedNumber === 7 && chapter.vocabulary.length !== 29) errors.push(`${file}: Chapter 7 must include all 29 vocabulary entries printed on pages 111 and 114.`);
  if (expectedNumber === 8 && chapter.vocabulary.length !== 55) errors.push(`${file}: Chapter 8 must include all 55 vocabulary entries printed on pages 121 and 124.`);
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

    // Chapter 1's two illustrated vocabulary spreads use crops from the supplied textbook pages.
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
    if (expectedNumber === 6 && (!item.sourceEnglish || ![101, 104].includes(item.sourcePage))) {
      errors.push(`${context}: Chapter 6 vocabulary needs its printed English gloss and printed source page 101 or 104.`);
    }
    if (expectedNumber === 7 && (!item.sourceEnglish || ![111, 114].includes(item.sourcePage))) {
      errors.push(`${context}: Chapter 7 vocabulary needs its printed English gloss and printed source page 111 or 114.`);
    }
    if (expectedNumber === 8 && (!item.sourceEnglish || ![121, 124].includes(item.sourcePage))) {
      errors.push(`${context}: Chapter 8 vocabulary needs its printed English gloss and printed source page 121 or 124.`);
    }
  }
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
      validateExamText(question.prompt, `${context} prompt`);
      validateExamText(question.explanation, `${context} explanation`);
      if (!Array.isArray(question.options) || question.options.length < 2) {
        errors.push(`${context}: at least two choices are required.`);
        continue;
      }
      const optionIds = new Set();
      for (const option of question.options) {
        if (!option.id || optionIds.has(option.id)) errors.push(`${context}: choice IDs must be present and unique per question.`);
        optionIds.add(option.id);
        validateExamText(option.text, `${context} choice ${option.id}`);
      }
      if (!optionIds.has(question.correctOptionId)) errors.push(`${context}: correctOptionId must refer to one listed choice.`);
    }
  }
}

if (errors.length) {
  console.error(errors.map((error) => `✗ ${error}`).join("\n"));
  process.exitCode = 1;
} else {
  console.log(`✓ Validated ${files.length} chapter file(s), ${totalVocabulary} vocabulary items, and ${totalExamQuestions} supplementary questions.`);
  console.log("✓ Checked Tamil/English meanings, source glosses, grammar citations, and local vocabulary images.");
}
