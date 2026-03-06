/**
 * Dosya yükleme hook'u — sürükle-bırak ve progress takibi.
 */
import { useState, useCallback } from "react";
import { useDocumentStore } from "@/stores/useDocumentStore";
import { MAX_FILE_SIZE_MB, ALLOWED_FILE_TYPES } from "@/utils/constants";

interface UseFileUploadReturn {
  isUploading: boolean;
  progress: number;
  error: string | null;
  handleFileSelect: (files: FileList | null) => Promise<void>;
  handleDrop: (e: React.DragEvent) => Promise<void>;
  resetError: () => void;
}

export const useFileUpload = (): UseFileUploadReturn => {
  const [error, setError] = useState<string | null>(null);
  const { isUploading, uploadProgress: progress, upload } = useDocumentStore();

  const validateFile = (file: File): string | null => {
    const ext = "." + file.name.split(".").pop()?.toLowerCase();
    if (!ALLOWED_FILE_TYPES.includes(ext)) {
      return `Desteklenmeyen dosya tipi: ${ext}. İzin verilenler: ${ALLOWED_FILE_TYPES.join(", ")}`;
    }
    if (file.size > MAX_FILE_SIZE_MB * 1024 * 1024) {
      return `Dosya boyutu ${MAX_FILE_SIZE_MB} MB sınırını aşıyor.`;
    }
    return null;
  };

  const handleFileSelect = useCallback(
    async (files: FileList | null) => {
      if (!files || files.length === 0) return;
      setError(null);

      const file = files[0];
      const validationError = validateFile(file);
      if (validationError) {
        setError(validationError);
        return;
      }

      try {
        await upload(file);
      } catch (e) {
        setError(e instanceof Error ? e.message : "Yükleme başarısız");
      }
    },
    [upload],
  );

  const handleDrop = useCallback(
    async (e: React.DragEvent) => {
      e.preventDefault();
      e.stopPropagation();
      await handleFileSelect(e.dataTransfer.files);
    },
    [handleFileSelect],
  );

  const resetError = useCallback(() => setError(null), []);

  return {
    isUploading,
    progress,
    error,
    handleFileSelect,
    handleDrop,
    resetError,
  };
};
