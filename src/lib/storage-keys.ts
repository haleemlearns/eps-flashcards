/** Current browser-storage and portable-backup identifiers. */
export const STORAGE_KEYS = {
  theme: "eps-topik-in-tamil-theme",
  progress: "eps-topik-in-tamil-progress-v1",
  progressBackupFormat: "eps-topik-in-tamil-progress",
  speechPreferences: "eps-topik-in-tamil-korean-speech-v1",
  studyLog: "eps-topik-in-tamil-study-log-v1",
  timerSettings: "eps-topik-in-tamil-timer-settings-v1",
  timerState: "eps-topik-in-tamil-timer-state-v1",
  vocabularyView: "eps-topik-in-tamil-vocabulary-view-v1",
  grammarView: "eps-topik-in-tamil-grammar-view-v1",
} as const;

/** Kept solely to migrate existing browser data and accept older backups. */
export const LEGACY_STORAGE_KEYS = {
  theme: "malar-theme",
  progress: "malar-eps-progress-v1",
  progressBackupFormat: "malar-eps-progress",
  speechPreferences: "malar-korean-speech-v1",
} as const;
