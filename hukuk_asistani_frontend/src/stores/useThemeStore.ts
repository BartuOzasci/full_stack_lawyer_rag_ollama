/**
 * Dark/Light tema state yönetimi — Zustand store.
 */
import { create } from "zustand";
import { persist } from "zustand/middleware";
import type { ThemeMode } from "@/types/theme.types";

interface ThemeState {
  mode: ThemeMode;
  setMode: (mode: ThemeMode) => void;
  toggle: () => void;
}

export const useThemeStore = create<ThemeState>()(
  persist(
    (set, get) => ({
      mode: "light",

      setMode: (mode) => {
        set({ mode });
        applyTheme(mode);
      },

      toggle: () => {
        const next = get().mode === "dark" ? "light" : "dark";
        set({ mode: next });
        applyTheme(next);
      },
    }),
    { name: "hukuk-asistani-theme" },
  ),
);

/** DOM'a tema class'ını uygula */
function applyTheme(mode: ThemeMode) {
  const root = document.documentElement;
  if (mode === "dark") {
    root.classList.add("dark");
  } else if (mode === "light") {
    root.classList.remove("dark");
  } else {
    // system
    const prefersDark = window.matchMedia(
      "(prefers-color-scheme: dark)",
    ).matches;
    root.classList.toggle("dark", prefersDark);
  }
}
