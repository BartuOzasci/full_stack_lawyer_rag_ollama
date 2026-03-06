import React from "react";
import { ChatWindow } from "@/components/chat/ChatWindow";
import { ChatInput } from "@/components/chat/ChatInput";
import { useChatStore } from "@/stores/useChatStore";

export const MainPanel: React.FC = () => {
  const error = useChatStore((s) => s.error);

  return (
    <div className="flex flex-col h-full">
      {/* Hata banner'ı */}
      {error && (
        <div className="bg-red-50 dark:bg-red-900/20 border-b border-red-200 dark:border-red-800 px-4 py-2 text-sm text-red-700 dark:text-red-400">
          {error}
        </div>
      )}

      {/* Mesajlar */}
      <div className="flex-1 overflow-hidden">
        <ChatWindow />
      </div>

      {/* Giriş alanı */}
      <div className="border-t border-anthracite-200 dark:border-navy-700 bg-white dark:bg-navy-800">
        <ChatInput />
      </div>
    </div>
  );
};
