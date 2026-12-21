import { existsSync, readFileSync, readdirSync } from "node:fs";
import path from "node:path";

const chapterDirectory = path.join(process.cwd(), "src", "data", "chapters");
const files = readdirSync(chapterDirectory).filter((file) => /^chapter-\d{2}\.json$/.test(file)).sort();
const allIds = new Set();
let total = 0;
const errors = [];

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
  for (const item of chapter.vocabulary) {
    total += 1;
    const required = ["id", "korean", "romanization", "tamilMeaning", "englishMeaning", "category", "image", "exampleSentence", "difficulty"];
    for (const field of required) {
      if (item[field] === undefined || item[field] === null || item[field] === "") errors.push(`${file} / ${item.id ?? "(missing id)"}: missing ${field}.`);
    }
    if (allIds.has(item.id)) errors.push(`${file}: duplicate vocabulary id ${item.id}.`);
    allIds.add(item.id);
    const localImage = typeof item.image === "string" ? path.join(process.cwd(), "public", item.image.replace(/^\//, "")) : "";
    if (item.image && !existsSync(localImage)) errors.push(`${file} / ${item.id}: missing image at ${item.image}.`);
    if (item.exampleSentence && ["korean", "romanization", "tamilMeaning", "englishMeaning"].some((field) => !item.exampleSentence[field])) {
      errors.push(`${file} / ${item.id}: example sentence is missing a translated field.`);
    }
    if (!Array.isArray(item.tags)) errors.push(`${file} / ${item.id}: tags must be an array.`);
  }
}

if (errors.length) {
  console.error(errors.map((error) => `✗ ${error}`).join("\n"));
  process.exitCode = 1;
} else {
  console.log(`✓ Validated ${files.length} chapter file(s), ${total} vocabulary items, and all referenced local images.`);
}
