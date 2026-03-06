/**
 * Aktif sohbet mesajları state yönetimi — Zustand store.
 */
import { create } from "zustand";
import type { ChatMessage, SourceReference } from "@/types/chat.types";

interface ChatState {
  messages: ChatMessage[];
  currentSessionId: string | null;
  isStreaming: boolean;
  streamedText: string;
  sources: SourceReference[];
  error: string | null;
  inputText: string;

  // Actions
  addMessage: (message: ChatMessage) => void;
  setMessages: (messages: ChatMessage[]) => void;
  setSessionId: (sessionId: string | null) => void;
  setStreaming: (isStreaming: boolean) => void;
  appendStreamedText: (text: string) => void;
  setStreamedText: (text: string) => void;
  setSources: (sources: SourceReference[]) => void;
  setError: (error: string | null) => void;
  setInputText: (text: string) => void;
  clearChat: () => void;
}

export const useChatStore = create<ChatState>((set) => ({
  messages: [],
  currentSessionId: null,
  isStreaming: false,
  streamedText: "",
  sources: [],
  error: null,
  inputText: "",

  addMessage: (message) =>
    set((state) => ({ messages: [...state.messages, message] })),

  setMessages: (messages) => set({ messages }),

  setSessionId: (sessionId) => set({ currentSessionId: sessionId }),

  setStreaming: (isStreaming) => set({ isStreaming }),

  appendStreamedText: (text) =>
    set((state) => ({ streamedText: state.streamedText + text })),

  setStreamedText: (text) => set({ streamedText: text }),

  setSources: (sources) => set({ sources }),

  setError: (error) => set({ error }),

  setInputText: (text) => set({ inputText: text }),

  clearChat: () =>
    set({
      messages: [],
      currentSessionId: null,
      streamedText: "",
      sources: [],
      error: null,
      inputText: "",
    }),
}));
