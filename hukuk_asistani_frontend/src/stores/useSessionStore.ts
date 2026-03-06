/**
 * Sohbet oturumları state yönetimi — Zustand store.
 */
import { create } from "zustand";
import type { SessionInfo, ChatMessage } from "@/types/chat.types";
import {
  listSessions,
  getSessionHistory,
  deleteSession,
  clearAllSessions,
} from "@/api/chat.api";

interface SessionState {
  sessions: SessionInfo[];
  activeSessionId: string | null;
  isLoading: boolean;
  error: string | null;

  // Actions
  fetchSessions: () => Promise<void>;
  setActiveSession: (sessionId: string | null) => Promise<ChatMessage[]>;
  removeSession: (sessionId: string) => Promise<void>;
  clearAll: () => Promise<void>;
  clearError: () => void;
}

export const useSessionStore = create<SessionState>((set) => ({
  sessions: [],
  activeSessionId: null,
  isLoading: false,
  error: null,

  fetchSessions: async () => {
    set({ isLoading: true, error: null });
    try {
      const sessions = await listSessions();
      set({ sessions, isLoading: false });
    } catch (e) {
      set({
        error: e instanceof Error ? e.message : "Oturumlar yüklenemedi",
        isLoading: false,
      });
    }
  },

  setActiveSession: async (sessionId) => {
    set({ activeSessionId: sessionId });
    if (!sessionId) return [];

    try {
      const history = await getSessionHistory(sessionId);
      return history.messages;
    } catch {
      return [];
    }
  },

  removeSession: async (sessionId) => {
    try {
      await deleteSession(sessionId);
      set((state) => ({
        sessions: state.sessions.filter((s) => s.session_id !== sessionId),
        activeSessionId:
          state.activeSessionId === sessionId ? null : state.activeSessionId,
      }));
    } catch (e) {
      set({
        error: e instanceof Error ? e.message : "Oturum silinemedi",
      });
    }
  },

  clearAll: async () => {
    try {
      await clearAllSessions();
      set({ sessions: [], activeSessionId: null });
    } catch (e) {
      set({
        error: e instanceof Error ? e.message : "Oturumlar temizlenemedi",
      });
    }
  },

  clearError: () => set({ error: null }),
}));
