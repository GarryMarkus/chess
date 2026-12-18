"use client";
const STORAGE_KEY = "chess-courses:progress:v1";
export function loadAllProgress() {
    if (typeof window === "undefined")
        return {};
    try {
        const raw = window.localStorage.getItem(STORAGE_KEY);
        if (!raw)
            return {};
        return JSON.parse(raw);
    }
    catch {
        return {};
    }
}
export function moduleStorageKey(courseId, moduleId) {
    return `${courseId}::${moduleId}`;
}
export function loadModuleProgress(courseId, moduleId) {
    const all = loadAllProgress();
    return (all[moduleStorageKey(courseId, moduleId)] || {
        completed: false,
        solvedExercises: {},
        earnedPoints: 0,
        updatedAt: 0,
    });
}
export function saveModuleProgress(courseId, moduleId, next) {
    if (typeof window === "undefined")
        return;
    try {
        const all = loadAllProgress();
        all[moduleStorageKey(courseId, moduleId)] = {
            ...next,
            updatedAt: Date.now(),
        };
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(all));
        window.dispatchEvent(new Event("chess-courses:progress"));
    }
    catch {
        // Ignore quota or private-mode errors
    }
}
