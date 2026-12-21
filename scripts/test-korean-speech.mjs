import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import vm from "node:vm";
import typescript from "typescript";

const storageKeysPath = fileURLToPath(new URL("../src/lib/storage-keys.ts", import.meta.url));
const storageKeysSource = await readFile(storageKeysPath, "utf8");
const storageKeysCompiled = typescript.transpileModule(storageKeysSource, {
  compilerOptions: { module: typescript.ModuleKind.CommonJS, target: typescript.ScriptTarget.ES2022 },
});
const storageKeysModule = { exports: {} };
vm.runInNewContext(storageKeysCompiled.outputText, { module: storageKeysModule, exports: storageKeysModule.exports }, { filename: storageKeysPath });

const sourcePath = fileURLToPath(new URL("../src/lib/korean-speech.ts", import.meta.url));
const source = await readFile(sourcePath, "utf8");
const compiled = typescript.transpileModule(source, {
  compilerOptions: { module: typescript.ModuleKind.CommonJS, target: typescript.ScriptTarget.ES2022 },
});
const loadedModule = { exports: {} };
const localRequire = (specifier) => {
  if (specifier === "./storage-keys") return storageKeysModule.exports;
  throw new Error(`Unexpected test dependency: ${specifier}`);
};
vm.runInNewContext(compiled.outputText, { module: loadedModule, exports: loadedModule.exports, require: localRequire }, { filename: sourcePath });
const { KOREAN_SPEECH_PREFERENCES_KEY, KoreanSpeechController, chooseKoreanVoice, getKoreanVoices, splitKoreanSpeech } = loadedModule.exports;
assert.equal(KOREAN_SPEECH_PREFERENCES_KEY, "eps-topik-in-tamil-korean-speech-v1");

assert.deepEqual(Array.from(splitKoreanSpeech("안녕하세요. 반갑습니다!\n감사합니다.")), ["안녕하세요.", "반갑습니다!", "감사합니다."]);
const longText = Array.from({ length: 80 }, (_, index) => `한국어 ${index + 1} 문장입니다.`).join(" ");
const longChunks = Array.from(splitKoreanSpeech(longText, 80));
assert.ok(longChunks.length > 1, "overlong text should be divided into smaller speech chunks");
assert.ok(longChunks.every((chunk) => chunk.length <= 80), "long speech chunks should stay below the requested limit");

const voices = [
  { name: "English default", lang: "en-US", default: true, voiceURI: "en" },
  { name: "Korean voice", lang: "ko-KR", default: false, voiceURI: "ko-basic" },
  { name: "Korean Natural", lang: "ko-KR", default: false, voiceURI: "ko-natural" },
];
assert.deepEqual(Array.from(getKoreanVoices(voices), (voice) => voice.voiceURI), ["ko-basic", "ko-natural"]);
assert.equal(chooseKoreanVoice(voices)?.voiceURI, "ko-natural");
assert.equal(chooseKoreanVoice(voices, "ko-basic")?.voiceURI, "ko-basic");

class FakeUtterance {
  constructor(text) {
    this.text = text;
    this.lang = "";
    this.rate = 1;
    this.pitch = 1;
    this.voice = null;
    this.onstart = null;
    this.onend = null;
    this.onerror = null;
  }
}

class FakeSynthesis {
  constructor() {
    this.utterances = [];
    this.cancelCount = 0;
    this.pauseCount = 0;
    this.resumeCount = 0;
  }
  speak(utterance) { this.utterances.push(utterance); }
  cancel() { this.cancelCount += 1; }
  pause() { this.pauseCount += 1; }
  resume() { this.resumeCount += 1; }
}

const synthesis = new FakeSynthesis();
const selectedVoice = voices[1];
const controller = new KoreanSpeechController(synthesis, (text) => new FakeUtterance(text));
controller.playQueue([
  { id: "greeting", text: "안녕하세요. 반갑습니다!", label: "Greeting" },
  { id: "thanks", text: "감사합니다.", label: "Thanks" },
], { sessionId: "source-order", defaultSpeed: 0.75, autoPlayNext: true, voice: selectedVoice });

assert.equal(synthesis.utterances[0].text, "안녕하세요.");
assert.equal(synthesis.utterances[0].lang, "ko-KR");
assert.equal(synthesis.utterances[0].rate, 0.75);
assert.equal(synthesis.utterances[0].voice, selectedVoice);
assert.equal(controller.snapshot.activeId, "greeting");
assert.equal(controller.snapshot.activeText, "안녕하세요.");
assert.equal(controller.snapshot.queueIndex, 1);
assert.equal(controller.snapshot.queueLength, 3, "queue positions represent individual spoken sentences");
assert.equal(controller.snapshot.sessionId, "source-order");

synthesis.utterances[0].onstart();
assert.equal(controller.snapshot.status, "speaking");
controller.pause();
assert.equal(controller.snapshot.status, "paused");
assert.equal(synthesis.pauseCount, 1);
controller.resume();
assert.equal(controller.snapshot.status, "speaking");
assert.equal(synthesis.resumeCount, 1);

synthesis.utterances[0].onend();
assert.equal(synthesis.utterances[1].text, "반갑습니다!");
assert.equal(controller.snapshot.queueIndex, 2);
controller.next();
assert.equal(synthesis.utterances.at(-1).text, "감사합니다.");
assert.equal(controller.snapshot.activeId, "thanks");
controller.previous();
assert.equal(synthesis.utterances.at(-1).text, "반갑습니다!");
assert.equal(controller.snapshot.queueIndex, 2);
controller.replay();
assert.equal(synthesis.utterances.at(-1).text, "반갑습니다!");
const staleUtterance = synthesis.utterances.at(-1);
controller.stop();
assert.equal(controller.snapshot.status, "idle");
const stoppedQueuePosition = controller.snapshot.queueIndex;
staleUtterance.onend();
assert.equal(controller.snapshot.queueIndex, stoppedQueuePosition, "late browser callbacks must not restart stopped speech");
assert.ok(synthesis.cancelCount >= 5, "replacing, navigating, replaying, and stopping cancel old speech first");
controller.dispose();

const manualQueueSynthesis = new FakeSynthesis();
const manualQueue = new KoreanSpeechController(manualQueueSynthesis, (text) => new FakeUtterance(text));
manualQueue.playQueue([{ id: "manual", text: "하나. 둘." }], { autoPlayNext: false });
manualQueueSynthesis.utterances[0].onend();
assert.equal(manualQueue.snapshot.status, "idle", "auto-play preference should pause at the end of a sentence");
assert.equal(manualQueue.snapshot.queueIndex, 1);
manualQueue.next();
assert.equal(manualQueue.snapshot.activeText, "둘.", "Next advances one sentence when auto-play is disabled");
manualQueue.dispose();

const paragraphSynthesis = new FakeSynthesis();
const paragraphController = new KoreanSpeechController(paragraphSynthesis, (text) => new FakeUtterance(text));
paragraphController.speak({ id: "paragraph", text: "첫 번째 문장입니다. 두 번째 문장입니다." }, { autoPlayNext: true });
paragraphSynthesis.utterances[0].onend();
assert.equal(paragraphSynthesis.utterances.at(-1).text, "두 번째 문장입니다.", "long-text playback continues sentence by sentence when enabled");
paragraphController.dispose();

console.log("Korean speech tests passed: sentence splitting, Korean voice selection, queue ordering, pause/resume, navigation, replay, stop, and manual continuation.");
