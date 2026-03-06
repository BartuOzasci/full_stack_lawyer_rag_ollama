import React, { useRef, useCallback, useEffect } from "react";
import { SendHorizonal, Square } from "lucide-react";
import { useChatStore } from "@/stores/useChatStore";
import { useSessionStore } from "@/stores/useSessionStore";
import { getChatStreamUrl } from "@/api/chat.api";
import { parseSSEStream } from "@/utils/parseSSEStream";
import type { ChatMessage, SourceReference } from "@/types/chat.types";

export const ChatInput: React.FC = () => {
  const input = useChatStore((s) => s.inputText);
  const setInput = useChatStore((s) => s.setInputText);
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const abortRef = useRef<AbortController | null>(null);

  const {
    isStreaming,
    addMessage,
    setStreaming,
    setStreamedText,
    appendStreamedText,
    setSources,
    setSessionId,
  } = useChatStore();

  const { activeSessionId, fetchSessions } = useSessionStore();

  // Textarea otomatik yükseklik ayarı
  const adjustHeight = useCallback(() => {
    const textarea = textareaRef.current;
    if (!textarea) return;
    textarea.style.height = "auto";
    textarea.style.height = `${Math.min(textarea.scrollHeight, 160)}px`;
  }, []);

  useEffect(() => {
    adjustHeight();
  }, [input, adjustHeight]);

  const handleSend = useCallback(async () => {
    const trimmed = input.trim();
    if (!trimmed || isStreaming) return;

    // Kullanıcı mesajını ekle
    const userMessage: ChatMessage = {
      id: `user-${Date.now()}`,
      role: "user",
      content: trimmed,
      timestamp: new Date().toISOString(),
    };
    addMessage(userMessage);
    setInput("");

    // Streaming başlat
    setStreaming(true);
    setStreamedText("");
    setSources([]);

    const collectedSources: SourceReference[] = [];
    let fullText = "";

    abortRef.current = new AbortController();

    try {
      const url = getChatStreamUrl();
      const response = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question: trimmed,
          session_id: activeSessionId || undefined,
        }),
        signal: abortRef.current.signal,
      });

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const reader = response.body!.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value);

        // Session id event'i
        const lines = chunk.split("\n");
        for (const line of lines) {
          if (line.startsWith("data: ")) {
            try {
              const evt = JSON.parse(line.slice(6));
              if (evt.type === "session" && evt.session_id) {
                setSessionId(evt.session_id);
              }
            } catch {
              // parse hatası — devam
            }
          }
        }

        const { text, sources: chunkSources } = parseSSEStream(chunk);
        if (text) {
          fullText += text;
          appendStreamedText(text);
        }
        if (chunkSources) {
          collectedSources.push(...chunkSources);
          setSources([...collectedSources]);
        }
      }

      // Stream tamamlandı — asistan mesajını ekle
      const assistantMessage: ChatMessage = {
        id: `assistant-${Date.now()}`,
        role: "assistant",
        content: fullText,
        timestamp: new Date().toISOString(),
        sources: collectedSources.length > 0 ? collectedSources : undefined,
      };
      addMessage(assistantMessage);
    } catch (e) {
      if ((e as Error).name !== "AbortError") {
        const errorMessage: ChatMessage = {
          id: `error-${Date.now()}`,
          role: "assistant",
          content:
            "Üzgünüm, yanıt oluşturulurken bir hata oluştu. Lütfen tekrar deneyin.",
          timestamp: new Date().toISOString(),
        };
        addMessage(errorMessage);
      }
    } finally {
      setStreaming(false);
      setStreamedText("");
      setSources([]);
      // Sidebar session listesini güncelle
      fetchSessions();
    }
  }, [
    input,
    isStreaming,
    activeSessionId,
    addMessage,
    setStreaming,
    setStreamedText,
    appendStreamedText,
    setSources,
    setSessionId,
    fetchSessions,
  ]);

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleCancel = useCallback(() => {
    abortRef.current?.abort();
    setStreaming(false);
  }, [setStreaming]);

  return (
    <div className="border-t border-anthracite-200 dark:border-navy-700 bg-white dark:bg-navy-900 p-4">
      <div className="flex items-end gap-3 max-w-4xl mx-auto">
        <div className="flex-1 relative">
          <textarea
            ref={textareaRef}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Hukuki sorunuzu yazın..."
            rows={1}
            disabled={isStreaming}
            className="w-full resize-none rounded-xl border border-anthracite-300 dark:border-navy-600 bg-anthracite-50 dark:bg-navy-800 text-anthracite-800 dark:text-white placeholder-anthracite-400 dark:placeholder-anthracite-500 px-4 py-3 pr-12 text-sm focus:outline-none focus:ring-2 focus:ring-navy-500 focus:border-transparent transition-all disabled:opacity-50"
          />
        </div>

        {isStreaming ? (
          <button
            onClick={handleCancel}
            className="flex-shrink-0 w-10 h-10 rounded-xl bg-red-500 hover:bg-red-600 text-white flex items-center justify-center transition-colors"
            title="Yanıtı durdur"
          >
            <Square size={16} />
          </button>
        ) : (
          <button
            onClick={handleSend}
            disabled={!input.trim()}
            className="flex-shrink-0 w-10 h-10 rounded-xl bg-navy-600 hover:bg-navy-700 disabled:bg-anthracite-300 dark:disabled:bg-navy-700 text-white flex items-center justify-center transition-colors disabled:cursor-not-allowed"
            title="Mesajı gönder (Enter)"
          >
            <SendHorizonal size={16} />
          </button>
        )}
      </div>

      <p className="text-center text-[10px] text-anthracite-400 dark:text-anthracite-500 mt-2">
        Shift + Enter ile yeni satır • Enter ile gönder
      </p>
    </div>
  );
};
