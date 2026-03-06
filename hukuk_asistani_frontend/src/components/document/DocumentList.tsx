import React from "react";
import { FolderOpen } from "lucide-react";
import { useDocumentList } from "@/hooks/useDocumentList";
import { useDocumentStore } from "@/stores/useDocumentStore";
import { DocumentCard } from "./DocumentCard";
import { Spinner } from "@/components/common";

export const DocumentList: React.FC = () => {
  const { documents, isLoading } = useDocumentList();
  const remove = useDocumentStore((s) => s.remove);

  return (
    <div>
      <h3 className="text-xs font-semibold text-anthracite-500 dark:text-anthracite-400 uppercase tracking-wider mb-2">
        Yüklü Belgeler
      </h3>

      {isLoading && documents.length === 0 ? (
        <div className="flex justify-center py-4">
          <Spinner size="sm" />
        </div>
      ) : documents.length === 0 ? (
        <div className="flex flex-col items-center py-4 text-anthracite-400 dark:text-anthracite-500">
          <FolderOpen size={24} className="mb-1" />
          <span className="text-xs">Henüz belge yüklenmedi</span>
        </div>
      ) : (
        <div className="space-y-1 max-h-40 overflow-y-auto">
          {documents.map((doc) => (
            <DocumentCard key={doc.doc_id} document={doc} onDelete={remove} />
          ))}
        </div>
      )}
    </div>
  );
};
