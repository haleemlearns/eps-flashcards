import { existsSync, readFileSync, readdirSync } from "node:fs";
import path from "node:path";

const chapterDirectory = path.join(process.cwd(), "src", "data", "chapters");
const files = readdirSync(chapterDirectory).filter((file) => /^chapter-\d{2}\.json$/.test(file)).sort();
const allIds = new Set();
const tamilScript = /\p{Script=Tamil}/u;
const latinScript = /\p{Script=Latin}/u;
const hangulScript = /\p{Script=Hangul}/u;
let total = 0;
const errors = [];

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
  if (!Array.isArray(chapter.categories)) errors.push(`${file}: categories must be an array.`);
  if (chapter.heroImage) {
    const heroImage = path.join(process.cwd(), "public", chapter.heroImage.replace(/^\/+/, ""));
    if (!existsSync(heroImage)) errors.push(`${file}: missing hero image at ${chapter.heroImage}.`);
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
    total += 1;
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
    if (allIds.has(item.id)) errors.push(`${file}: duplicate vocabulary id ${item.id}.`);
    allIds.add(item.id);
    if (Array.isArray(chapter.categories) && !chapter.categories.includes(item.category)) {
      errors.push(`${context}: category is not listed in chapter.categories.`);
    }
    if (!["easy", "medium", "hard"].includes(item.difficulty)) errors.push(`${context}: unsupported difficulty ${item.difficulty}.`);

    validateMeanings(item, context);
    validateMeanings(item.exampleSentence, `${context} exampleSentence`);

    if (!item.exampleSentence || ["korean", "romanization"].some((field) => !item.exampleSentence[field])) {
      errors.push(`${context}: example sentence is missing Korean or romanization text.`);
    }
    if (typeof item.audio !== "string" && item.audio !== null) {
      errors.push(`${context}: audio must be a local path or null for browser-generated speech.`);
    }

    const localImage = typeof item.image === "string" ? path.join(process.cwd(), "public", item.image.replace(/^\/+/, "")) : "";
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
  }
}

if (errors.length) {
  console.error(errors.map((error) => `✗ ${error}`).join("\n"));
  process.exitCode = 1;
} else {
  console.log(`✓ Validated ${files.length} chapter file(s), ${total} vocabulary items, all Tamil/English fields, and all referenced local images.`);
}
