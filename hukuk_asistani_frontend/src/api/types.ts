/** API yanıt tipleri — backend ApiResponse[T] ile senkron. */

export interface ApiResponse<T> {
  success: boolean;
  data: T | null;
  error: string | null;
  timestamp: string;
}
