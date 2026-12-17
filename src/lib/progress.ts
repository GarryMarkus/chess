"use client";

export interface ModuleProgress {
  completed: boolean;
  solvedExercises: Record<string, boolean>;
  earnedPoints: number;
  updatedAt: number;
}

const STORAGE_KEY = "chess-courses:progress:v1";

export function loadAllProgress(): Record<string, ModuleProgress> {
  if (typeof window === "undefined") return {};
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return {};
    return JSON.parse(raw) as Record<string, ModuleProgress>;
  } catch {
    return {};
  }
}

export function moduleStorageKey(courseId: string, moduleId: string): string {
  return `${courseId}::${moduleId}`;
}

export function loadModuleProgress(
  courseId: string,
  moduleId: string
): ModuleProgress {
  const all = loadAllProgress();
  return (
    all[moduleStorageKey(courseId, moduleId)] || {
      completed: false,
      solvedExercises: {},
      earnedPoints: 0,
      updatedAt: 0,
    }
  );
}

export function saveModuleProgress(
  courseId: string,
  moduleId: string,
  next: ModuleProgress
): void {
  if (typeof window === "undefined") return;
  try {
    const all = loadAllProgress();
    all[moduleStorageKey(courseId, moduleId)] = {
      ...next,
      updatedAt: Date.now(),
    };
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(all));
    window.dispatchEvent(new Event("chess-courses:progress"));
  } catch {
    // Ignore quota or private-mode errors
  }
}
