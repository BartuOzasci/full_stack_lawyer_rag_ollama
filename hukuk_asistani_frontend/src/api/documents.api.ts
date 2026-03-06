/**
 * Belge CRUD API işlemleri.
 */
import { apiClient } from "./client";
import { API_ENDPOINTS } from "./endpoints";
import type { ApiResponse } from "./types";
import type {
  DocumentInfo,
  DocumentUploadResponse,
  DocumentDeleteResponse,
} from "@/types/document.types";

/** Belge yükle */
export async function uploadDocument(
  file: File,
  onProgress?: (percent: number) => void,
): Promise<DocumentUploadResponse> {
  const formData = new FormData();
  formData.append("file", file);

  const res = await apiClient.post<ApiResponse<DocumentUploadResponse>>(
    API_ENDPOINTS.documents.upload,
    formData,
    {
      headers: { "Content-Type": "multipart/form-data" },
      timeout: 120_000,
      onUploadProgress: (e) => {
        if (e.total && onProgress) {
          onProgress(Math.round((e.loaded * 100) / e.total));
        }
      },
    },
  );

  if (!res.data.success || !res.data.data) {
    throw new Error(res.data.error || "Belge yüklenemedi");
  }

  return res.data.data;
}

/** Yüklü belgeleri listele */
export async function listDocuments(): Promise<DocumentInfo[]> {
  const res = await apiClient.get<ApiResponse<DocumentInfo[]>>(
    API_ENDPOINTS.documents.list,
  );

  if (!res.data.success || !res.data.data) {
    throw new Error(res.data.error || "Belgeler yüklenemedi");
  }

  return res.data.data;
}

/** Belge sil */
export async function deleteDocument(
  docId: string,
): Promise<DocumentDeleteResponse> {
  const res = await apiClient.delete<ApiResponse<DocumentDeleteResponse>>(
    API_ENDPOINTS.documents.delete(docId),
  );

  if (!res.data.success || !res.data.data) {
    throw new Error(res.data.error || "Belge silinemedi");
  }

  return res.data.data;
}

/** Tüm belgeleri sil */
export async function clearAllDocuments(): Promise<void> {
  await apiClient.delete(API_ENDPOINTS.documents.clearAll);
}
