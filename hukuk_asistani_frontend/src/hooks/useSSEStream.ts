/**
 * Server-Sent Events stream'ini yöneten hook.
 * Token'ları toplar, source referanslarını ayırır.
 */
import { useState, useCallback, useRef } from "react";
import type { SourceReference } from "@/types/chat.types";
import { parseSSEStream } from "@/utils/parseSSEStream";

interface UseSSEStreamReturn {
  streamedText: string;
  sources: SourceReference[];
  isStreaming: boolean;
  sessionId: string | null;
  startStream: (url: string, body: object) => Promise<void>;
  cancelStream: () => void;
}

export const useSSEStream = (): UseSSEStreamReturn => {
  const [streamedText, setStreamedText] = useState("");
  const [sources, setSources] = useState<SourceReference[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  const startStream = useCallback(async (url: string, body: object) => {
    abortRef.current = new AbortController();
    setIsStreaming(true);
    setStreamedText("");
    setSources([]);
    setSessionId(null);

    try {
      const response = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
        signal: abortRef.current.signal,
      });

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }

      const reader = response.body!.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value);

        // Session ID event'ini yakala
        const lines = chunk.split("\n");
        for (const line of lines) {
          if (line.startsWith("data: ")) {
            try {
              const event = JSON.parse(line.slice(6));
              if (event.type === "session" && event.session_id) {
                setSessionId(event.session_id);
                continue;
              }
            } catch {
              // parse hatası — devam et
            }
          }
        }

        const { text, sources: chunkSources } = parseSSEStream(chunk);

        if (text) setStreamedText((prev) => prev + text);
        if (chunkSources) setSources(chunkSources);
      }
    } catch (e) {
      if ((e as Error).name !== "AbortError") {
        throw e;
      }
    } finally {
      setIsStreaming(false);
    }
  }, []);

  const cancelStream = useCallback(() => {
    abortRef.current?.abort();
    setIsStreaming(false);
  }, []);

  return {
    streamedText,
    sources,
    isStreaming,
    sessionId,
    startStream,
    cancelStream,
  };
};
