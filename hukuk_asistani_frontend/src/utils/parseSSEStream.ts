/**
 * SSE yanıtından token ve source verilerini ayırır.
 */
import type { SSEEvent, SourceReference } from "@/types/chat.types";

export interface ParsedSSEChunk {
  text: string;
  sources: SourceReference[] | null;
}

/**
 * Ham SSE data satırını parse eder.
 * Her satır "data: {...json...}" formatındadır.
 */
export function parseSSEStream(rawChunk: string): ParsedSSEChunk {
  let text = "";
  let sources: SourceReference[] | null = null;

  const lines = rawChunk.split("\n");

  for (const line of lines) {
    if (!line.startsWith("data: ")) continue;

    const jsonStr = line.slice(6).trim();
    if (!jsonStr) continue;

    try {
      const event: SSEEvent = JSON.parse(jsonStr);

      switch (event.type) {
        case "token":
          text += event.content || "";
          break;
        case "sources":
          if (event.content) {
            try {
              sources = JSON.parse(event.content);
            } catch {
              // Source parse hatası — yoksay
            }
          }
          break;
        case "error":
          throw new Error(event.content || "Bilinmeyen hata");
        case "done":
          break;
      }
    } catch (e) {
      // JSON parse hatası — devam et
      if (e instanceof Error && e.message !== "Bilinmeyen hata") {
        continue;
      }
      throw e;
    }
  }

  return { text, sources };
}
