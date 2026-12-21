import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";
import typescript from "typescript";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../src/lib");
const cache = new Map();

function loadTypeScriptModule(path) {
  const absolutePath = resolve(root, path);
  if (cache.has(absolutePath)) return cache.get(absolutePath).exports;
  const source = readFileSync(absolutePath, "utf8");
  const compiled = typescript.transpileModule(source, {
    compilerOptions: { module: typescript.ModuleKind.CommonJS, target: typescript.ScriptTarget.ES2022 },
  });
  const loadedModule = { exports: {} };
  cache.set(absolutePath, loadedModule);
  const localRequire = (specifier) => {
    if (!specifier.startsWith(".")) throw new Error(`Unexpected test dependency: ${specifier}`);
    const dependency = resolve(dirname(absolutePath), `${specifier}.ts`);
    return loadTypeScriptModule(dependency);
  };
  vm.runInNewContext(compiled.outputText, { module: loadedModule, exports: loadedModule.exports, require: localRequire }, { filename: absolutePath });
  return loadedModule.exports;
}

const { LEGACY_STORAGE_KEYS, STORAGE_KEYS } = loadTypeScriptModule("storage-keys.ts");
const {
  PROGRESS_BACKUP_FORMAT,
  PROGRESS_STORAGE_KEY,
  createProgressBackup,
  loadProgressFromStorage,
  localDayKey,
  readProgressBackup,
} = loadTypeScriptModule("progress-storage.ts");

assert.equal(PROGRESS_STORAGE_KEY, STORAGE_KEYS.progress);
assert.equal(PROGRESS_BACKUP_FORMAT, STORAGE_KEYS.progressBackupFormat);

const now = new Date(2026, 4, 18, 10, 30, 0);
const reviewedAt = new Date(now.getTime() - 60_000).toISOString();
const dueAt = new Date(now.getTime() + 86_400_000).toISOString();
const savedProgress = {
  learnedIds: ["ch01-v001", "ch01-v002"],
  difficultIds: ["ch01-v002"],
  favoriteIds: ["ch01-v003"],
  seenIds: ["ch01-v001", "ch01-v003"],
  todayLearnedIds: ["ch01-v001"],
  dailyGoal: 15,
  reviewSchedule: {
    "ch01-v001": { intervalDays: 1, repetitions: 2, easeFactor: 2.5, lapses: 0, dueAt, lastReviewedAt: reviewedAt },
  },
  examAttempts: [{ id: "attempt-1", chapter: 1, score: 4, total: 5, completedAt: reviewedAt, source: "supplementary" }],
  day: localDayKey(now),
};

const legacyOnlyStorage = new Map([[LEGACY_STORAGE_KEYS.progress, JSON.stringify(savedProgress)]]);
const migrated = loadProgressFromStorage({ getItem: (key) => legacyOnlyStorage.get(key) ?? null }, now);
assert.deepEqual(Array.from(migrated.learnedIds), ["ch01-v001", "ch01-v002"]);
assert.deepEqual(Array.from(migrated.difficultIds), ["ch01-v002"]);
assert.deepEqual(Array.from(migrated.favoriteIds), ["ch01-v003"]);
assert.deepEqual(Array.from(migrated.seenIds), ["ch01-v001", "ch01-v003"]);
assert.deepEqual(Array.from(migrated.todayLearnedIds), ["ch01-v001"]);
assert.equal(migrated.dailyGoal, 15);
assert.equal(migrated.reviewSchedule["ch01-v001"].repetitions, 2);
assert.equal(migrated.examAttempts[0].id, "attempt-1");

const currentPreferred = loadProgressFromStorage({
  getItem: (key) => key === PROGRESS_STORAGE_KEY
    ? JSON.stringify({ ...savedProgress, learnedIds: ["new-key-data"] })
    : JSON.stringify(savedProgress),
}, now);
assert.deepEqual(Array.from(currentPreferred.learnedIds), ["new-key-data"], "the current key takes precedence when both keys exist");

const corruptCurrentFallsBack = loadProgressFromStorage({
  getItem: (key) => key === PROGRESS_STORAGE_KEY ? "{" : JSON.stringify(savedProgress),
}, now);
assert.deepEqual(Array.from(corruptCurrentFallsBack.learnedIds), ["ch01-v001", "ch01-v002"], "corrupt current data should not block legacy recovery");

const oldBackup = {
  format: LEGACY_STORAGE_KEYS.progressBackupFormat,
  version: 1,
  exportedAt: now.toISOString(),
  storageKey: LEGACY_STORAGE_KEYS.progress,
  progress: savedProgress,
};
const importedOldBackup = readProgressBackup(oldBackup, now);
assert.deepEqual(Array.from(importedOldBackup.learnedIds), ["ch01-v001", "ch01-v002"]);
assert.equal(importedOldBackup.dailyGoal, 15);

const newBackup = createProgressBackup(migrated, now);
assert.equal(newBackup.format, PROGRESS_BACKUP_FORMAT);
assert.equal(newBackup.storageKey, PROGRESS_STORAGE_KEY);
assert.deepEqual(Array.from(readProgressBackup(newBackup, now).learnedIds), ["ch01-v001", "ch01-v002"]);
assert.throws(() => readProgressBackup({ ...oldBackup, storageKey: "unrecognized-progress-key" }, now), /EPS TOPIK in Tamil/);

console.log("Progress-storage tests passed: legacy migration, current-key precedence, recovery from corrupt current data, and old/new backup compatibility.");
