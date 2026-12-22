import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import vm from "node:vm";
import typescript from "typescript";

const sourcePath = fileURLToPath(new URL("../src/lib/flashcard-gestures.ts", import.meta.url));
const source = readFileSync(sourcePath, "utf8");
const compiled = typescript.transpileModule(source, {
  compilerOptions: { module: typescript.ModuleKind.CommonJS, target: typescript.ScriptTarget.ES2022 },
});
const loadedModule = { exports: {} };
vm.runInNewContext(compiled.outputText, { module: loadedModule, exports: loadedModule.exports }, { filename: sourcePath });
const { getFlashcardSwipeDirection } = loadedModule.exports;

assert.equal(getFlashcardSwipeDirection(-90, 12), 1, "a left swipe moves to the next card");
assert.equal(getFlashcardSwipeDirection(90, -8), -1, "a right swipe moves to the previous card");
assert.equal(getFlashcardSwipeDirection(-30, 7, -740), 1, "a quick left flick can be shorter than the distance threshold");
assert.equal(getFlashcardSwipeDirection(25, 3, -800), 1, "fast flick direction follows its velocity");
assert.equal(getFlashcardSwipeDirection(-42, 5), 0, "a short, slow movement is not treated as a swipe");
assert.equal(getFlashcardSwipeDirection(-110, 140), 0, "a mostly vertical gesture should keep scrolling the page");
assert.equal(getFlashcardSwipeDirection(Number.NaN, 0), 0, "invalid gesture coordinates are ignored");

console.log("Flashcard gesture tests passed: left/right swipes, quick flicks, short taps, vertical scrolling, and invalid input.");
