/** Belge ile ilgili tip tanımları — backend kontratı ile senkron. */

export interface DocumentInfo {
  doc_id: string;
  file_name: string;
  file_type: string;
  chunk_count: number;
  total_pages: number;
  file_size_bytes: number;
  created_at: string;
  summary?: string;
}

export interface DocumentUploadResponse {
  doc_id: string;
  file_name: string;
  chunk_count: number;
  total_pages: number;
  file_size_bytes: number;
  created_at: string;
}

export interface DocumentDeleteResponse {
  doc_id: string;
  file_name: string;
  deleted: boolean;
}

export type FileType = "pdf" | "docx" | "udf";
