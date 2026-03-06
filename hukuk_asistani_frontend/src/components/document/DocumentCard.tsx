import React from "react";
import { FileText, Trash2, Layers } from "lucide-react";
import type { DocumentInfo } from "@/types/document.types";
import { DocumentBadge } from "./DocumentBadge";
import { Tooltip } from "@/components/common";

interface DocumentCardProps {
  document: DocumentInfo;
  onDelete: (docId: string) => void;
}

export const DocumentCard: React.FC<DocumentCardProps> = ({
  document,
  onDelete,
}) => {
  return (
    <div className="flex items-center gap-2 p-2 rounded-lg hover:bg-anthracite-50 dark:hover:bg-navy-700/50 group transition-colors">
      <FileText size={16} className="text-anthracite-400 flex-shrink-0" />

      <div className="flex-1 min-w-0">
        <p className="text-sm font-medium text-anthracite-800 dark:text-anthracite-200 truncate">
          {document.file_name}
        </p>
        <div className="flex items-center gap-2 mt-0.5">
          <DocumentBadge fileType={document.file_type} />
          <span className="text-xs text-anthracite-400 flex items-center gap-1">
            <Layers size={10} />
            {document.chunk_count} parça
          </span>
        </div>
      </div>

      <Tooltip content="Belgeyi sil" position="left">
        <button
          onClick={() => onDelete(document.doc_id)}
          className="p-1.5 rounded-lg opacity-0 group-hover:opacity-100 hover:bg-red-100 dark:hover:bg-red-900/30 text-anthracite-400 hover:text-red-600 transition-all"
        >
          <Trash2 size={14} />
        </button>
      </Tooltip>
    </div>
  );
};
