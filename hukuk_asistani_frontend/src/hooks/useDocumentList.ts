/**
 * Belge listesi hook'u — ilk yükleme ve periyodik polling.
 */
import { useEffect } from "react";
import { useDocumentStore } from "@/stores/useDocumentStore";
import { POLLING_INTERVAL_MS } from "@/utils/constants";

export const useDocumentList = () => {
  const { documents, isLoading, error, fetchDocuments } = useDocumentStore();

  useEffect(() => {
    fetchDocuments();

    const interval = setInterval(fetchDocuments, POLLING_INTERVAL_MS);
    return () => clearInterval(interval);
  }, [fetchDocuments]);

  return { documents, isLoading, error };
};
