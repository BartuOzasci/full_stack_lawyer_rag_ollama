import React from "react";
import { MessageSquare, Trash2 } from "lucide-react";
import type { SessionInfo } from "@/types/chat.types";
import { formatRelativeTime } from "@/utils/formatters";

interface SessionItemProps {
  session: SessionInfo;
  isActive: boolean;
  onSelect: (sessionId: string) => void;
  onDelete: (sessionId: string) => void;
}

export const SessionItem: React.FC<SessionItemProps> = ({
  session,
  isActive,
  onSelect,
  onDelete,
}) => {
  const handleDelete = (e: React.MouseEvent) => {
    e.stopPropagation();
    onDelete(session.session_id);
  };

  return (
    <button
      onClick={() => onSelect(session.session_id)}
      className={`group w-full text-left px-3 py-2.5 rounded-lg transition-colors ${
        isActive
          ? "bg-navy-100 dark:bg-navy-700 text-navy-800 dark:text-white"
          : "hover:bg-anthracite-100 dark:hover:bg-navy-800 text-anthracite-700 dark:text-anthracite-300"
      }`}
    >
      <div className="flex items-start gap-2.5">
        <MessageSquare
          size={14}
          className="mt-0.5 flex-shrink-0 text-anthracite-400 dark:text-anthracite-500"
        />
        <div className="flex-1 min-w-0">
          <p className="text-sm font-medium truncate">
            {session.title || "Yeni Konuşma"}
          </p>
          <p className="text-[10px] text-anthracite-400 dark:text-anthracite-500 mt-0.5">
            {formatRelativeTime(session.updated_at)} • {session.message_count}{" "}
            mesaj
          </p>
        </div>

        <button
          onClick={handleDelete}
          className="opacity-0 group-hover:opacity-100 p-1 rounded hover:bg-red-100 dark:hover:bg-red-900/30 text-anthracite-400 hover:text-red-500 transition-all"
          title="Oturumu sil"
        >
          <Trash2 size={12} />
        </button>
      </div>
    </button>
  );
};
