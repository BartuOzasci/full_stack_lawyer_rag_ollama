import React, { useEffect } from "react";
import { ErrorBoundary } from "@/components/common";
import { useThemeStore } from "@/stores/useThemeStore";
import ChatPage from "@/pages/ChatPage";

const App: React.FC = () => {
  const mode = useThemeStore((s) => s.mode);
  const setMode = useThemeStore((s) => s.setMode);

  // Sayfa yüklendiğinde kayıtlı temayı uygula
  useEffect(() => {
    setMode(mode);
  }, []);

  return (
    <ErrorBoundary>
      <ChatPage />
    </ErrorBoundary>
  );
};

export default App;
