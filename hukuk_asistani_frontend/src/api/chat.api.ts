/**
 * Chat API işlemleri + SSE stream yönetimi.
 */
import { apiClient } from "./client";
import { API_ENDPOINTS } from "./endpoints";
import type { ApiResponse } from "./types";
import type {
  ChatResponse,
  SessionInfo,
  ConversationHistory,
} from "@/types/chat.types";

/** SSE stream URL'ini oluştur */
export function getChatStreamUrl(): string {
  const baseUrl = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";
  return `${baseUrl}${API_ENDPOINTS.chat.stream}`;
}

/** Normal (non-streaming) sohbet */
export async function sendChatMessage(
  question: string,
  sessionId?: string,
  documentName?: string,
): Promise<ChatResponse> {
  const res = await apiClient.post<ApiResponse<ChatResponse>>(
    API_ENDPOINTS.chat.send,
    { question, session_id: sessionId, document_name: documentName },
  );

  if (!res.data.success || !res.data.data) {
    throw new Error(res.data.error || "Yanıt alınamadı");
  }

  return res.data.data;
}

/** Session listesi */
export async function listSessions(): Promise<SessionInfo[]> {
  const res = await apiClient.get<ApiResponse<SessionInfo[]>>(
    API_ENDPOINTS.chat.sessions,
  );

  if (!res.data.success || !res.data.data) {
    throw new Error(res.data.error || "Oturumlar yüklenemedi");
  }

  return res.data.data;
}

/** Session geçmişi */
export async function getSessionHistory(
  sessionId: string,
): Promise<ConversationHistory> {
  const res = await apiClient.get<ApiResponse<ConversationHistory>>(
    API_ENDPOINTS.chat.history(sessionId),
  );

  if (!res.data.success || !res.data.data) {
    throw new Error(res.data.error || "Geçmiş yüklenemedi");
  }

  return res.data.data;
}

/** Session sil */
export async function deleteSession(sessionId: string): Promise<void> {
  await apiClient.delete(API_ENDPOINTS.chat.deleteSession(sessionId));
}

/** Tüm sohbet geçmişini sil */
export async function clearAllSessions(): Promise<void> {
  await apiClient.delete(API_ENDPOINTS.chat.clearAllSessions);
}
