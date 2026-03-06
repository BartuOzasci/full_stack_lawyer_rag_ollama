import React, { useEffect } from "react";
import { Scale, Sun, Moon, Plus, Trash2, FileX } from "lucide-react";
import { DocumentUploadZone } from "@/components/document/DocumentUploadZone";
import { DocumentList } from "@/components/document/DocumentList";
import { SessionList } from "@/components/session/SessionList";
import { useThemeStore } from "@/stores/useThemeStore";
import { useChatStore } from "@/stores/useChatStore";
import { useSessionStore } from "@/stores/useSessionStore";
import { useDocumentStore } from "@/stores/useDocumentStore";
import { Button } from "@/components/common";

export const LeftPanel: React.FC = () => {
  const { mode, toggle } = useThemeStore();
  const clearChat = useChatStore((s) => s.clearChat);
  const currentSessionId = useChatStore((s) => s.currentSessionId);
  const fetchSessions = useSessionStore((s) => s.fetchSessions);
  const setActiveSession = useSessionStore((s) => s.setActiveSession);

  useEffect(() => {
    fetchSessions();
  }, [fetchSessions]);

  const handleNewChat = async () => {
    // Mevcut sohbetin session'ı varsa sidebar'ı güncelle
    if (currentSessionId) {
      await fetchSessions();
    }
    // Session seçimini temizle ve yeni sohbet başlat
    setActiveSession(null);
    clearChat();
  };

  const clearAllDocuments = useDocumentStore((s) => s.clearAll);
  const clearAllSessionsAction = useSessionStore((s) => s.clearAll);

  const handleClearDocuments = async () => {
    if (
      !window.confirm(
        "Tüm yüklü PDF belgeleriniz hafızadan silinecek. Emin misiniz?",
      )
    )
      return;
    await clearAllDocuments();
  };

  const handleClearSessions = async () => {
    if (!window.confirm("Tüm sohbet geçmişiniz silinecek. Emin misiniz?"))
      return;
    await clearAllSessionsAction();
    clearChat();
  };

  return (
    <div className="flex flex-col h-full">
      {/* Header */}
      <div className="flex items-center justify-between px-4 py-3 border-b border-anthracite-200 dark:border-navy-700">
        <div className="flex items-center gap-2">
          <Scale size={22} className="text-navy-600 dark:text-navy-400" />
          <h1 className="text-lg font-bold text-navy-800 dark:text-anthracite-100">
            Hukuk Asistanı
          </h1>
        </div>
        <div className="flex items-center gap-1">
          <button
            onClick={toggle}
            className="p-2 rounded-lg hover:bg-anthracite-100 dark:hover:bg-navy-700 transition-colors"
            title={mode === "dark" ? "Açık mod" : "Koyu mod"}
          >
            {mode === "dark" ? (
              <Sun size={18} className="text-anthracite-400" />
            ) : (
              <Moon size={18} className="text-anthracite-500" />
            )}
          </button>
        </div>
      </div>

      {/* Yeni Sohbet Butonu */}
      <div className="px-4 py-3">
        <Button
          variant="primary"
          size="md"
          onClick={handleNewChat}
          className="w-full"
        >
          <Plus size={18} />
          Yeni Sohbet
        </Button>
      </div>

      {/* Belge Yükleme */}
      <div className="px-4 pb-3">
        <DocumentUploadZone />
      </div>

      {/* Yüklü Belgeler */}
      <div className="px-4 pb-3">
        <DocumentList />
      </div>

      {/* Sohbet Geçmişi */}
      <div className="flex-1 overflow-y-auto px-4 pb-4">
        <SessionList />
      </div>

      {/* Temizleme Butonları */}
      <div className="px-4 py-3 border-t border-anthracite-200 dark:border-navy-700 space-y-2">
        <button
          onClick={handleClearDocuments}
          className="w-full flex items-center gap-2 px-3 py-2 rounded-lg text-xs font-medium text-red-600 dark:text-red-400 hover:bg-red-50 dark:hover:bg-red-900/20 transition-colors"
        >
          <FileX size={14} />
          PDFlerimi Hafızadan Sil
        </button>
        <button
          onClick={handleClearSessions}
          className="w-full flex items-center gap-2 px-3 py-2 rounded-lg text-xs font-medium text-red-600 dark:text-red-400 hover:bg-red-50 dark:hover:bg-red-900/20 transition-colors"
        >
          <Trash2 size={14} />
          Sohbet Geçmişimi Temizle
        </button>
      </div>
    </div>
  );
};
