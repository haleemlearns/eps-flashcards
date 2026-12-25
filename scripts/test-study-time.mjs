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


// Values built inside the vm sandbox have foreign prototypes; compare structurally.
const eq = (actual, expected) => assert.deepEqual(JSON.parse(JSON.stringify(actual)), JSON.parse(JSON.stringify(expected)));

const { STORAGE_KEYS } = loadTypeScriptModule("storage-keys.ts");
const {
  DEFAULT_TIMER_SETTINGS,
  EMPTY_STUDY_LOG,
  bucketForPathname,
  bucketLabel,
  dayKeysBefore,
  formatClock,
  formatDuration,
  loadStudyLog,
  loadTimerSettings,
  loadTimerSnapshot,
  normalizeStudyLog,
  normalizeTimerSettings,
  normalizeTimerSnapshot,
  phaseAfterCompletion,
  phaseAfterSkip,
  phaseDurationMs,
  recordPomodoro,
  recordStudySeconds,
  saveStudyLog,
  saveTimerSettings,
  saveTimerSnapshot,
} = loadTypeScriptModule("study-time.ts");

// Settings: defaults, clamping, and type rejection.
eq(normalizeTimerSettings(null), DEFAULT_TIMER_SETTINGS);
eq(normalizeTimerSettings("junk"), DEFAULT_TIMER_SETTINGS);
const clamped = normalizeTimerSettings({ studyMinutes: 999, breakMinutes: 0, longBreakMinutes: -5, sessionsBeforeLongBreak: 99, dailyGoalMinutes: 5000, autoStartBreak: "yes" });
assert.equal(clamped.studyMinutes, 240);
assert.equal(clamped.breakMinutes, 1);
assert.equal(clamped.longBreakMinutes, 1);
assert.equal(clamped.sessionsBeforeLongBreak, 12);
assert.equal(clamped.dailyGoalMinutes, 1440);
assert.equal(clamped.autoStartBreak, true);
assert.equal(normalizeTimerSettings({ dailyGoalMinutes: 0 }).dailyGoalMinutes, 0);

// Buckets from routes.
assert.equal(bucketForPathname("/chapters/59"), "chapter-59");
assert.equal(bucketForPathname("/chapters/5"), "chapter-5");
assert.equal(bucketForPathname("/chapters/61"), "general");
assert.equal(bucketForPathname("/practice"), "practice");
assert.equal(bucketForPathname("/exam"), "exam");
assert.equal(bucketForPathname("/revision"), "revision");
assert.equal(bucketForPathname("/vocabulary"), "vocabulary");
assert.equal(bucketForPathname("/"), "general");
assert.equal(bucketForPathname("/progress"), "general");
assert.equal(bucketForPathname(null), "general");
assert.equal(bucketLabel("chapter-5"), "Chapter 05");
assert.equal(bucketLabel("chapter-59"), "Chapter 59");
assert.equal(bucketLabel("practice"), "Practice");
assert.equal(bucketLabel("general"), "General study");

// Day keys.
eq(dayKeysBefore("2026-05-18", 3), ["2026-05-16", "2026-05-17", "2026-05-18"]);
eq(dayKeysBefore("2026-03-02", 3), ["2026-02-28", "2026-03-01", "2026-03-02"]);
eq(dayKeysBefore("bad", 3), []);

// Phase flow.
const settings = { ...DEFAULT_TIMER_SETTINGS, sessionsBeforeLongBreak: 4 };
eq(phaseAfterCompletion(settings, "study", 0), { nextPhase: "break", nextCycleCompleted: 1, completedStudy: true });
eq(phaseAfterCompletion(settings, "study", 3), { nextPhase: "longBreak", nextCycleCompleted: 4, completedStudy: true });
eq(phaseAfterCompletion(settings, "break", 2), { nextPhase: "study", nextCycleCompleted: 2, completedStudy: false });
eq(phaseAfterCompletion(settings, "longBreak", 4), { nextPhase: "study", nextCycleCompleted: 0, completedStudy: false });
eq(phaseAfterSkip(settings, "study", 2), { nextPhase: "break", nextCycleCompleted: 2, completedStudy: false });
eq(phaseAfterSkip(settings, "longBreak", 4), { nextPhase: "study", nextCycleCompleted: 0, completedStudy: false });
assert.equal(phaseDurationMs(settings, "study"), 25 * 60_000);
assert.equal(phaseDurationMs(settings, "break"), 5 * 60_000);
assert.equal(phaseDurationMs(settings, "longBreak"), 15 * 60_000);

// Recording seconds and pomodoros.
let log = recordStudySeconds(EMPTY_STUDY_LOG, "2026-05-18", "chapter-59", 1500);
log = recordStudySeconds(log, "2026-05-18", "chapter-59", 300);
log = recordStudySeconds(log, "2026-05-18", "practice", 120);
log = recordPomodoro(log, "2026-05-18");
assert.equal(log.days["2026-05-18"].totalSeconds, 1920);
assert.equal(log.days["2026-05-18"].buckets["chapter-59"], 1800);
assert.equal(log.days["2026-05-18"].buckets.practice, 120);
assert.equal(log.days["2026-05-18"].pomodoros, 1);
assert.equal(recordStudySeconds(log, "2026-05-18", "chapter-59", 0), log);
assert.equal(recordStudySeconds(log, "not-a-day", "chapter-59", 10), log);
assert.equal(recordStudySeconds(log, "2026-05-18", "bogus-bucket", 10), log);

// Corrupted log data is sanitized, not trusted.
const dirty = normalizeStudyLog({
  days: {
    "2026-05-18": { totalSeconds: 100, pomodoros: 2, buckets: { "chapter-59": 80, "chapter-99": 50, evil: 10, practice: -5 } },
    "2026-13-40": { totalSeconds: 999, pomodoros: 1, buckets: {} },
    "2026-05-19": "nope",
    "2026-05-20": { totalSeconds: "x", pomodoros: -3, buckets: null },
  },
});
eq(Object.keys(dirty.days), ["2026-05-18"]);
assert.equal(dirty.days["2026-05-18"].totalSeconds, 100);
assert.equal(dirty.days["2026-05-18"].buckets["chapter-59"], 80);
assert.equal(dirty.days["2026-05-18"].buckets.practice, undefined);

// Snapshot normalization.
const now = 1_700_000_000_000;
const running = normalizeTimerSnapshot(
  { phase: "study", status: "running", endsAt: now + 60_000, remainingMs: 60_000, totalMs: 1_500_000, cycleCompleted: 2 },
  settings,
  now,
);
assert.equal(running.status, "running");
assert.equal(running.remainingMs, 60_000);
assert.equal(running.cycleCompleted, 2);
const expired = normalizeTimerSnapshot({ phase: "break", status: "running", endsAt: now - 5, totalMs: 300_000, cycleCompleted: 1 }, settings, now);
assert.equal(expired.remainingMs, 0);
const noEndsAt = normalizeTimerSnapshot({ phase: "study", status: "running", endsAt: null, cycleCompleted: 0 }, settings, now);
assert.equal(noEndsAt.status, "idle");
assert.equal(noEndsAt.remainingMs, 25 * 60_000);
const paused = normalizeTimerSnapshot({ phase: "study", status: "paused", remainingMs: 999_999_999, totalMs: 1_500_000, cycleCompleted: 0 }, settings, now);
assert.equal(paused.remainingMs, 25 * 60_000);
assert.equal(normalizeTimerSnapshot(null, settings, now), null);
assert.equal(normalizeTimerSnapshot([1, 2], settings, now), null);

// Storage round-trips under the shared storage keys.
const backing = new Map();
const storage = {
  getItem: (key) => backing.get(key) ?? null,
  setItem: (key, value) => backing.set(key, value),
};
saveTimerSettings({ ...settings, studyMinutes: 40, breakMinutes: 10 }, storage);
assert.equal(backing.has(STORAGE_KEYS.timerSettings), true);
assert.equal(loadTimerSettings(storage).studyMinutes, 40);
assert.equal(loadTimerSettings(storage).breakMinutes, 10);
saveStudyLog(log, storage);
assert.equal(backing.has(STORAGE_KEYS.studyLog), true);
assert.equal(loadStudyLog(storage).days["2026-05-18"].buckets["chapter-59"], 1800);
saveTimerSnapshot(
  { phase: "break", status: "paused", endsAt: null, remainingMs: 240_000, totalMs: 300_000, cycleCompleted: 3 },
  storage,
);
const loadedSnapshot = loadTimerSnapshot(settings, storage, now);
assert.equal(loadedSnapshot.phase, "break");
assert.equal(loadedSnapshot.status, "paused");
assert.equal(loadedSnapshot.remainingMs, 240_000);
assert.equal(loadedSnapshot.cycleCompleted, 3);
assert.equal(loadTimerSnapshot(settings, { getItem: () => null, setItem: () => {} }), null);

// Formatting.
assert.equal(formatClock(1_500_000), "25:00");
assert.equal(formatClock(1_499_000), "24:59");
assert.equal(formatClock(0), "00:00");
assert.equal(formatClock(5_100_000), "1:25:00");
assert.equal(formatDuration(0), "0s");
assert.equal(formatDuration(45), "45s");
assert.equal(formatDuration(1500), "25m");
assert.equal(formatDuration(3900), "1h 05m");
assert.equal(formatDuration(7200), "2h");

console.log("Study-time storage tests passed.");
