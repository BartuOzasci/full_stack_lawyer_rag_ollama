import React from "react";
import { FileText } from "lucide-react";
import type { SourceReference } from "@/types/chat.types";

interface SourceCitationsProps {
  sources: SourceReference[];
}

export const SourceCitations: React.FC<SourceCitationsProps> = ({
  sources,
}) => {
  if (!sources || sources.length === 0) return null;

  return (
    <div className="mt-3 pt-3 border-t border-anthracite-200 dark:border-navy-600">
      <h4 className="text-xs font-semibold text-anthracite-500 dark:text-anthracite-400 uppercase tracking-wider mb-2">
        Kaynak Referansları
      </h4>
      <div className="flex flex-wrap gap-2">
        {sources.map((source, idx) => (
          <div
            key={idx}
            className="inline-flex items-center gap-1.5 px-2.5 py-1.5 bg-amber-50 dark:bg-amber-900/20 border border-amber-200 dark:border-amber-800 rounded-lg text-xs"
          >
            <FileText size={12} className="text-legal-citation" />
            <span className="font-medium text-legal-citation dark:text-amber-400">
              {source.file_name}
            </span>
            {source.page > 0 && (
              <span className="text-anthracite-400 dark:text-anthracite-500">
                s.{source.page}
              </span>
            )}
            {source.relevance_score > 0 && (
              <span className="text-anthracite-400 dark:text-anthracite-500">
                ({Math.round(source.relevance_score * 100)}%)
              </span>
            )}
          </div>
        ))}
      </div>
    </div>
  );
};
