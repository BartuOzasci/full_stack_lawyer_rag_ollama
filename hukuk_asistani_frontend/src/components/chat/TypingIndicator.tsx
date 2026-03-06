import React from "react";

export const TypingIndicator: React.FC = () => {
  return (
    <div className="flex items-center gap-1 px-3 py-2">
      <span className="w-2 h-2 bg-navy-600 dark:bg-navy-400 rounded-full animate-typing [animation-delay:0ms]" />
      <span className="w-2 h-2 bg-navy-600 dark:bg-navy-400 rounded-full animate-typing [animation-delay:200ms]" />
      <span className="w-2 h-2 bg-navy-600 dark:bg-navy-400 rounded-full animate-typing [animation-delay:400ms]" />
      <span className="ml-2 text-xs text-anthracite-400 dark:text-anthracite-500">
        Yanıt hazırlanıyor...
      </span>
    </div>
  );
};
