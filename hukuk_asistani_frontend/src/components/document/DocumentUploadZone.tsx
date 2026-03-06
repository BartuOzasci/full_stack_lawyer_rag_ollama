import React, { useCallback, useState } from "react";
import { Upload } from "lucide-react";
import { useFileUpload } from "@/hooks/useFileUpload";
import { Spinner } from "@/components/common";

export const DocumentUploadZone: React.FC = () => {
  const {
    isUploading,
    progress,
    error,
    handleFileSelect,
    handleDrop,
    resetError,
  } = useFileUpload();
  const [isDragOver, setIsDragOver] = useState(false);

  const handleDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(true);
  }, []);

  const handleDragLeave = useCallback(() => {
    setIsDragOver(false);
  }, []);

  const onDrop = useCallback(
    async (e: React.DragEvent) => {
      setIsDragOver(false);
      await handleDrop(e);
    },
    [handleDrop],
  );

  return (
    <div>
      <label
        className={`relative flex flex-col items-center justify-center w-full h-24 border-2 border-dashed rounded-lg cursor-pointer transition-colors duration-200
          ${
            isDragOver
              ? "border-navy-600 bg-navy-50 dark:bg-navy-900/50"
              : "border-anthracite-300 dark:border-navy-600 hover:border-navy-500 dark:hover:border-navy-500"
          }
          ${isUploading ? "pointer-events-none opacity-60" : ""}
        `}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={onDrop}
      >
        <input
          type="file"
          className="hidden"
          accept=".pdf,.docx,.udf"
          onChange={(e) => handleFileSelect(e.target.files)}
          disabled={isUploading}
        />

        {isUploading ? (
          <div className="flex flex-col items-center gap-1">
            <Spinner size="sm" />
            <span className="text-xs text-anthracite-500 dark:text-anthracite-400">
              Yükleniyor... %{progress}
            </span>
            <div className="w-32 h-1.5 bg-anthracite-200 dark:bg-navy-700 rounded-full overflow-hidden">
              <div
                className="h-full bg-navy-600 rounded-full transition-all duration-300"
                style={{ width: `${progress}%` }}
              />
            </div>
          </div>
        ) : (
          <div className="flex flex-col items-center gap-1">
            <Upload
              size={20}
              className="text-anthracite-400 dark:text-anthracite-500"
            />
            <span className="text-xs text-anthracite-500 dark:text-anthracite-400">
              PDF, DOCX veya UDF sürükle-bırak
            </span>
          </div>
        )}
      </label>

      {error && (
        <div className="mt-1 text-xs text-red-600 dark:text-red-400 flex items-center justify-between">
          <span>{error}</span>
          <button onClick={resetError} className="underline ml-1">
            Kapat
          </button>
        </div>
      )}
    </div>
  );
};
