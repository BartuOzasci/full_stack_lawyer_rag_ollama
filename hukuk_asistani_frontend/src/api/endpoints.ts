/**
 * Tüm backend endpoint adresleri burada tanımlanır.
 * URL değiştiğinde sadece bu dosya güncellenir.
 */
export const API_ENDPOINTS = {
  health: "/api/v1/health",

  documents: {
    upload: "/api/v1/documents/upload",
    list: "/api/v1/documents",
    delete: (id: string) => `/api/v1/documents/${id}`,
    summary: (id: string) => `/api/v1/documents/${id}/summary`,
    clearAll: "/api/v1/documents/clear-all",
  },

  chat: {
    stream: "/api/v1/chat/stream",
    send: "/api/v1/chat",
    history: (sessionId: string) => `/api/v1/chat/${sessionId}/history`,
    sessions: "/api/v1/chat/sessions",
    deleteSession: (sessionId: string) => `/api/v1/chat/${sessionId}`,
    clearAllSessions: "/api/v1/chat/sessions/clear-all",
  },
} as const;
