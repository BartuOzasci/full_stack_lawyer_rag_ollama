/** Uygulama sabitleri — magic number'lar burada tanımlanır. */

export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export const MAX_FILE_SIZE_MB = 50;
export const ALLOWED_FILE_TYPES = [".pdf", ".docx", ".udf"];
export const ALLOWED_MIME_TYPES = [
  "application/pdf",
  "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
];

export const POLLING_INTERVAL_MS = 30_000;
export const SSE_RECONNECT_DELAY_MS = 3_000;

export const MAX_MESSAGE_LENGTH = 4_000;
export const SIDEBAR_WIDTH = 320;
