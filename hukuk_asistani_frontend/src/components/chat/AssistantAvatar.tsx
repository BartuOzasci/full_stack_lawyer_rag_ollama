import React from "react";
import { Scale } from "lucide-react";

export const AssistantAvatar: React.FC = () => {
  return (
    <div className="flex-shrink-0 w-8 h-8 rounded-full bg-navy-600 flex items-center justify-center">
      <Scale size={16} className="text-white" />
    </div>
  );
};
