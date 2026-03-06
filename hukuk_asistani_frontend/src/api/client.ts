/**
 * Tüm API çağrıları bu instance üzerinden yapılır.
 * Request/Response interceptor'lar burada tanımlanır.
 */
import axios, { AxiosError } from "axios";

export const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
  timeout: 30_000,
  headers: { "Content-Type": "application/json" },
});

// Hata interceptor
apiClient.interceptors.response.use(
  (res) => res,
  (error: AxiosError<{ error: string }>) => {
    const message =
      error.response?.data?.error || "Beklenmeyen bir hata oluştu";
    return Promise.reject(new Error(message));
  },
);
