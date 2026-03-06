import React, { useEffect } from "react";
import { History } from "lucide-react";
import { useSessionStore } from "@/stores/useSessionStore";
import { useChatStore } from "@/stores/useChatStore";
import { SessionItem } from "./SessionItem";
import { Spinner } from "@/components/common";

export const SessionList: React.FC = () => {
  const {
    sessions,
    activeSessionId,
    isLoading,
    fetchSessions,
    setActiveSession,
    removeSession,
  } = useSessionStore();
  const { setMessages, clearChat } = useChatStore();

  useEffect(() => {
    fetchSessions();
  }, [fetchSessions]);

  const handleSelect = async (sessionId: string) => {
    const messages = await setActiveSession(sessionId);
    if (messages && messages.length > 0) {
      setMessages(messages);
    }
  };

  const handleDelete = async (sessionId: string) => {
    await removeSession(sessionId);
    if (activeSessionId === sessionId) {
      clearChat();
    }
  };

  if (isLoading && sessions.length === 0) {
    return (
      <div className="flex items-center justify-center py-6">
        <Spinner size="sm" />
      </div>
    );
  }

  if (sessions.length === 0) {
    return (
      <div className="px-3 py-4 text-center">
        <History
          size={20}
          className="mx-auto mb-2 text-anthracite-300 dark:text-anthracite-600"
        />
        <p className="text-xs text-anthracite-400 dark:text-anthracite-500">
          Henüz konuşma geçmişi yok
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-1 px-2">
      {sessions.map((session) => (
        <SessionItem
          key={session.session_id}
          session={session}
          isActive={activeSessionId === session.session_id}
          onSelect={handleSelect}
          onDelete={handleDelete}
        />
      ))}
    </div>
  );
};
