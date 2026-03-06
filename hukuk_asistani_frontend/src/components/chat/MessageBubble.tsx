import React, { memo } from "react";
import { User } from "lucide-react";
import type { ChatMessage } from "@/types/chat.types";
import { AssistantAvatar } from "./AssistantAvatar";
import { SourceCitations } from "./SourceCitations";
import { formatRelativeTime } from "@/utils/formatters";

interface MessageBubbleProps {
  message: ChatMessage;
}

export const MessageBubble: React.FC<MessageBubbleProps> = memo(
  ({ message }) => {
    const isUser = message.role === "user";

    return (
      <div
        className={`flex gap-3 animate-slide-up ${
          isUser ? "flex-row-reverse" : ""
        }`}
      >
        {/* Avatar */}
        {isUser ? (
          <div className="flex-shrink-0 w-8 h-8 rounded-full bg-anthracite-200 dark:bg-navy-600 flex items-center justify-center">
            <User
              size={16}
              className="text-anthracite-600 dark:text-anthracite-300"
            />
          </div>
        ) : (
          <AssistantAvatar />
        )}

        {/* Mesaj İçeriği */}
        <div className={`max-w-[75%] ${isUser ? "text-right" : ""}`}>
          <div
            className={`inline-block px-4 py-3 rounded-2xl text-sm leading-relaxed ${
              isUser
                ? "bg-navy-600 text-white rounded-tr-md"
                : "bg-white dark:bg-navy-800 border border-anthracite-200 dark:border-navy-700 text-anthracite-800 dark:text-anthracite-100 rounded-tl-md"
            }`}
          >
            <div className="whitespace-pre-wrap">{message.content}</div>

            {/* Kaynak referansları (sadece asistan mesajlarında) */}
            {!isUser && message.sources && message.sources.length > 0 && (
              <SourceCitations sources={message.sources} />
            )}
          </div>

          {/* Zaman damgası */}
          <p className="text-[10px] text-anthracite-400 dark:text-anthracite-500 mt-1 px-1">
            {formatRelativeTime(message.timestamp)}
          </p>
        </div>
      </div>
    );
  },
);

MessageBubble.displayName = "MessageBubble";
