/**
 * Chat alanı otomatik kaydırma hook'u.
 * Yeni mesaj geldiğinde veya streaming sırasında alta kaydırır.
 * Sentinel div + MutationObserver ile güvenilir scroll sağlar.
 */
import { useEffect, useRef, useCallback } from "react";

export const useAutoScroll = (deps: unknown[]) => {
  const scrollRef = useRef<HTMLDivElement>(null);
  const bottomRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = useCallback(() => {
    // Önce sentinel'e scrollIntoView dene
    if (bottomRef.current) {
      bottomRef.current.scrollIntoView({ behavior: "smooth" });
      return;
    }
    // Fallback: container'ı scrollTop ile aşağı kaydır
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, []);

  // Deps değiştiğinde scroll
  useEffect(() => {
    // Küçük delay ile DOM render'ın tamamlanmasını bekle
    const timer = setTimeout(scrollToBottom, 50);
    return () => clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);

  // DOM mutation'larını da izle (yeni mesaj elemanları eklendiğinde)
  useEffect(() => {
    const container = scrollRef.current;
    if (!container) return;

    const observer = new MutationObserver(() => {
      setTimeout(scrollToBottom, 50);
    });

    observer.observe(container, { childList: true, subtree: true });
    return () => observer.disconnect();
  }, [scrollToBottom]);

  return { scrollRef, bottomRef };
};
