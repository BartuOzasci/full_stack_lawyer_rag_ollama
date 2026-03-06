/** Tarih, dosya boyutu vb. formatlama yardımcıları. */

/**
 * Dosya boyutunu okunabilir formata çevirir.
 * @example formatFileSize(1536) → "1.5 KB"
 */
export function formatFileSize(bytes: number): string {
  if (bytes === 0) return "0 B";
  const units = ["B", "KB", "MB", "GB"];
  const i = Math.floor(Math.log(bytes) / Math.log(1024));
  return `${(bytes / Math.pow(1024, i)).toFixed(1)} ${units[i]}`;
}

/**
 * Tarihi okunabilir formata çevirir.
 * @example formatDate("2024-01-15T10:30:00") → "15 Oca 2024 10:30"
 */
export function formatDate(dateStr: string): string {
  const date = new Date(dateStr);
  return date.toLocaleDateString("tr-TR", {
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

/**
 * Relative zaman formatı.
 * @example formatRelativeTime("2024-01-15T10:30:00") → "5 dakika önce"
 */
export function formatRelativeTime(dateStr: string): string {
  const now = Date.now();
  const date = new Date(dateStr).getTime();
  const diff = now - date;

  const minutes = Math.floor(diff / 60_000);
  const hours = Math.floor(diff / 3_600_000);
  const days = Math.floor(diff / 86_400_000);

  if (minutes < 1) return "Az önce";
  if (minutes < 60) return `${minutes} dk önce`;
  if (hours < 24) return `${hours} saat önce`;
  if (days < 7) return `${days} gün önce`;
  return formatDate(dateStr);
}

/**
 * Dosya uzantısından tip belirleme.
 */
export function getFileTypeLabel(ext: string): string {
  const map: Record<string, string> = {
    pdf: "PDF",
    docx: "DOCX",
    udf: "UDF",
  };
  return map[ext.toLowerCase()] || ext.toUpperCase();
}
