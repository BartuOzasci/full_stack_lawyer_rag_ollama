import React from "react";
import { Scale, MessageSquare } from "lucide-react";
import { useChatStore } from "@/stores/useChatStore";
import { useAutoScroll } from "@/hooks/useAutoScroll";
import { MessageBubble } from "./MessageBubble";
import { TypingIndicator } from "./TypingIndicator";
import { SuggestedQuestions } from "./SuggestedQuestions";
import type { ChatMessage } from "@/types/chat.types";

const SUGGESTED_QUESTIONS = [
  "İş sözleşmesinin feshi halinde tazminat hakları nelerdir?",
  "Kira sözleşmesinde kiracının hakları nelerdir?",
  "Boşanma davasında mal paylaşımı nasıl yapılır?",
  "Miras hukukunda saklı pay nedir?",
];

export const ChatWindow: React.FC = () => {
  const { messages, isStreaming, streamedText, sources, setInputText } =
    useChatStore();
  const { scrollRef, bottomRef } = useAutoScroll([messages, streamedText]);

  const isEmpty = messages.length === 0 && !isStreaming;

  // Aktif streaming mesajını oluştur
  const streamingMessage: ChatMessage | null =
    isStreaming && streamedText
      ? {
          id: "streaming",
          role: "assistant",
          content: streamedText,
          timestamp: new Date().toISOString(),
          sources: sources.length > 0 ? sources : undefined,
        }
      : null;

  return (
    <div
      ref={scrollRef}
      className="flex-1 overflow-y-auto px-4 py-6 space-y-4 scroll-smooth scrollbar-thin"
    >
      {isEmpty ? (
        /* Boş durum — hoş geldiniz ekranı */
        <div className="flex flex-col items-center justify-center h-full text-center px-4">
          <div className="w-16 h-16 rounded-2xl bg-navy-100 dark:bg-navy-800 flex items-center justify-center mb-6">
            <Scale size={32} className="text-navy-600 dark:text-navy-300" />
          </div>
          <h2 className="text-xl font-semibold text-anthracite-800 dark:text-white mb-2">
            Kişisel Hukuk Asistanınıza Hoşgeldin Bülent Özaşçı
          </h2>
          <p className="text-anthracite-500 dark:text-anthracite-400 text-sm max-w-md mb-8">
            Yüklediğiniz hukuki belgelere dayalı sorular sorabilirsiniz.
            Asistan, belgelerinizdeki bilgileri kullanarak yanıt üretecektir.
          </p>

          <SuggestedQuestions
            questions={SUGGESTED_QUESTIONS}
            onSelect={(q) => setInputText(q)}
          />

          <div className="flex items-center gap-2 mt-8 text-anthracite-400 dark:text-anthracite-500 text-xs">
            <MessageSquare size={14} />
            <span>Başlamak için aşağıdaki alana bir soru yazın</span>
          </div>
        </div>
      ) : (
        /* Mesaj listesi */
        <>
          {messages.map((message) => (
            <MessageBubble key={message.id} message={message} />
          ))}

          {/* Streaming yanıtı */}
          {streamingMessage && <MessageBubble message={streamingMessage} />}

          {/* Yalnızca streaming başlangıcında henüz metin yokken */}
          {isStreaming && !streamedText && <TypingIndicator />}
        </>
      )}

      {/* Otomatik scroll sentinel */}
      <div ref={bottomRef} />
    </div>
  );
};
