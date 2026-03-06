import React from "react";
import type { FileType } from "@/types/document.types";
import { Badge } from "@/components/common";

interface DocumentBadgeProps {
  fileType: string;
}

export const DocumentBadge: React.FC<DocumentBadgeProps> = ({ fileType }) => {
  const variant = (
    ["pdf", "docx", "udf"].includes(fileType.toLowerCase())
      ? fileType.toLowerCase()
      : "default"
  ) as FileType | "default";

  return (
    <Badge variant={variant as "pdf" | "docx" | "udf"}>
      {fileType.toUpperCase()}
    </Badge>
  );
};
