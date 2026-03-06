/**
 * Yüklü belgeler state yönetimi — Zustand store.
 */
import { create } from "zustand";
import type { DocumentInfo } from "@/types/document.types";
import {
  listDocuments,
  uploadDocument,
  deleteDocument,
  clearAllDocuments,
} from "@/api/documents.api";

interface DocumentState {
  documents: DocumentInfo[];
  isLoading: boolean; // fetchDocuments için
  isUploading: boolean; // upload için (ayrı state)
  uploadProgress: number;
  error: string | null;

  // Actions
  fetchDocuments: () => Promise<void>;
  upload: (file: File) => Promise<void>;
  remove: (docId: string) => Promise<void>;
  clearAll: () => Promise<void>;
  clearError: () => void;
}

export const useDocumentStore = create<DocumentState>((set) => ({
  documents: [],
  isLoading: false,
  isUploading: false,
  uploadProgress: 0,
  error: null,

  fetchDocuments: async () => {
    set({ isLoading: true, error: null });
    try {
      const docs = await listDocuments();
      set({ documents: docs, isLoading: false });
    } catch (e) {
      set({
        error: e instanceof Error ? e.message : "Belgeler yüklenemedi",
        isLoading: false,
      });
    }
  },

  upload: async (file: File) => {
    set({ isUploading: true, uploadProgress: 0, error: null });
    try {
      await uploadDocument(file, (percent) => {
        set({ uploadProgress: percent });
      });
      // Listeyi yenile
      const docs = await listDocuments();
      set({ documents: docs, isUploading: false, uploadProgress: 100 });
    } catch (e) {
      const msg = e instanceof Error ? e.message : "Belge yüklenemedi";
      set({
        error: msg,
        isUploading: false,
        uploadProgress: 0,
      });
      throw new Error(msg); // Hatayı useFileUpload'a ilet
    }
  },

  remove: async (docId: string) => {
    set({ error: null });
    try {
      await deleteDocument(docId);
      set((state) => ({
        documents: state.documents.filter((d) => d.doc_id !== docId),
      }));
    } catch (e) {
      set({
        error: e instanceof Error ? e.message : "Belge silinemedi",
      });
    }
  },

  clearAll: async () => {
    set({ error: null });
    try {
      await clearAllDocuments();
      set({ documents: [] });
    } catch (e) {
      set({
        error: e instanceof Error ? e.message : "Belgeler temizlenemedi",
      });
    }
  },

  clearError: () => set({ error: null }),
}));
