/** Sohbet ile ilgili tip tanımları — backend kontratı ile senkron. */

export interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  timestamp: string;
  sources?: SourceReference[];
}

export interface SourceReference {
  file_name: string;
  page: number;
  relevance_score: number;
  snippet?: string;
}

export interface ChatRequest {
  question: string;
  session_id?: string;
  document_name?: string;
  chat_history?: string;
}

export interface ChatResponse {
  answer: string;
  sources: SourceReference[];
  session_id: string;
  processing_time_ms: number;
}

export interface SessionInfo {
  session_id: string;
  title: string;
  message_count: number;
  document_name?: string;
  created_at: string;
  updated_at: string;
}

export interface ConversationHistory {
  session_id: string;
  messages: ChatMessage[];
  total_messages: number;
}

/** SSE event tipleri */
export type SSEEventType = "session" | "token" | "sources" | "done" | "error";

export interface SSEEvent {
  type: SSEEventType;
  content?: string;
  session_id?: string;
}
