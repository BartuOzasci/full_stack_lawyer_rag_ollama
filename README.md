# ⚖️ Kişisel Hukuk Asistanı (RAG + Ollama)

Bu proje, yüklediğiniz hukuki belge ve PDF'ler üzerinde bağlama dayalı (Context-Aware) doğrulukla sorularınıza cevap verebilen, yerel olarak çalışan, açık kaynaklı bir yapay zeka asistanıdır. LangChain, FastAPI, React ve yerel LLM (Ollama) kullanılarak geliştirilmiştir.

---

## 🌟 Öne Çıkan Özellikler

- **🔒 %100 Yerel ve Gizli:** Belgeleriniz ve sohbetleriniz buluta veya herhangi bir 3. parti API'ye gönderilmez. Tüm yapay zeka çıkarımları Ollama ile yerel cihazınızda gerçekleşir.
- **📄 Akıllı Belge Analizi (RAG):** PDF, DOCX ve UDF formatındaki hukuki belgelerinizi yükleyip üzerine sorular sorabilirsiniz. Belgeler parçalanır, vektörleştirilir (ChromaDB) ve sadece ilgili bağlam kullanılarak cevap üretilir.
- **⚡ Akıcı Sohbet Deneyimi (SSE):** ChatGPT benzeri Server-Sent Events (SSE) kullanılarak yanıtlar kelime kelime ekrana akarak (streaming) verilir.
- **💾 Sohbet ve Hafıza Yönetimi:**
  - Sohbet oturumlarınızı otomatik kaydeder ve sol menüden geçmişe dönmenizi sağlar.
  - "Yeni Sohbet", "Sohbet Geçmişini Temizle" ve "PDF'leri Hafızadan Sil" gibi kullanışlı aksiyonlara sahiptir.
- **🎨 Modern ve Karanlık Tema Gece/Gündüz Modlu Arayüz:** Kullanıcı dostu, duyarlı (responsive) React frontend. Şık Tailwind bileşenleri.

## 🛠️ Teknoloji Yığını

### Backend (API Sunucusu)

- **Framework:** FastAPI (Python 3.11+)
- **LLM Engine:** Ollama (`qwen2.5:7b` veya benzeri açık kaynak modeller)
- **RAG & Zincirleme:** LangChain (Prompt yönetimi ve doküman bölme)
- **Vektör Veritabanı:** ChromaDB (Belgelerin sayısal temsillere dönüştürülüp hafızada tutulması için)
- **Embedding Modeli:** `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (Özellikle Türkçe ve çok dilli bağlamlar için)

### Frontend (Kullanıcı Arayüzü)

- **Kütüphane:** React 18 + TypeScript + Vite
- **Stil Yönetimi:** Tailwind CSS + Lucide Icons
- **Durum Yönetimi (State):** Zustand (Modüler yapı: chat, belge, session ve tema yöneticileri)
- **Veri İletişimi:** Axios + Özel SSE Parser yapıları

---

## 🚀 Çalıştırma Nasıl Yapılır?

Projenin en güzel yanlarından biri, hiçbir karmaşık komut girmeden **sadece tıklayarak** kurulumunu ve başlatılmasını yapabilmenizdir. Tabi bunun için sadece bilgisayarınızda **Python, Node.js ve Ollama** yüklü olmak zorundadır.

### 1️⃣ Yeni Bir Bilgisayarda İlk Kez Çalıştırma (Kurulum)

Eğer projeyi ilk defa indirdiyseniz, proje klasöründeki `HukukAsistani_IlkKurulum.bat` dosyasına çift tıklayın. Bu dosya sırasıyla:

- Gerekli sanal Python ortamını (`.venv`) kuracaktır.
- Backend kütüphanelerini indirecektir.
- Frontend Node modüllerini (`node_modules`) indirecektir.
- (En Önemlisi) Ollama üzerinden varsayılan LLM modelini (`qwen2.5:7b`) indirecektir.

### 2️⃣ Uygulamayı Başlatma

Kurulum bittikten sonra veya normal zamanlarda projeyi sadece kullanmak istediğinizde `HukukAsistani_Baslat.bat` dosyasına tıklayın.

- Siyah terminal pencereleri açılacak ve hem API (8000 portu) hem de Ön Yüz (5173 portu) ayağa kalkacaktır.
- Tarayıcınız otomatik açılır (Yoksa manuel `http://localhost:5173/`'e girebilirsiniz).
- Bu pencereleri (veya HukukAsistani_Durdur.bat dosyasını) kullanarak uygulamayı tamamen kapatabilirsiniz.

---

## 📸 Ekran Görüntüleri ve Arayüz

_(Projeniz büyüdükçe buraya projenin arayüzüne ait png/gif ekleyebilirsiniz!)_

- **Ortadaki Sohbet Alanı:** Önerilen sorulara göz atabilir, belgelerinize dayalı yasal sorular sorabilirsiniz.
- **Sol Panel:** Geçmişteki sohbetlerinizi görür (Sohbet Oturumları) veya yeni PDF yüklemelerini yönetebilirsiniz. Gece / Gündüz modunu aktif edebilirsiniz.

---

## 📄 Klasör Yapısı (Özet)

```bash
/
├── hukuk_asistani_backend/    # FastAPI ve ChromaDB
│   ├── app/                   # MVC Mimarisi (api, core, db, models, services)
│   ├── uploads/               # Yüklediğiniz PDF'ler
│   └── run.py                 # Backend tetikleyicisi
│
├── hukuk_asistani_frontend/   # React & Zustand
│   ├── src/                   # Uygulamanın tüm UI ve State yönetimi
│   └── postcss.config.js / tailwind.config.ts
│
├── HukukAsistani_IlkKurulum.bat   # ✅ Kolay Taşınabilirlik (1 Tek Tık Kurulum)
├── HukukAsistani_Baslat.bat       # ✅ Tüm sunucuları ayağa kaldıran dosya
├── HukukAsistani_Durdur.bat       # ✅ İşiniz bitince kolayca kapatmak için
└── hukuk_asistani.ico             # Proje Arayüz & Kısayol ikonu
```

> **Not:** Hukuki yanıtlar yüzde 100 kesinlik taşımaz. LLM (Yapay Zeka) modelleri halüsinasyon (olmayan bilgiyi uydurma) görebileceği için profesyonel işlemlerde kendi doğrulamanızı veya avukat denetiminizi sağlamanız tavsiye edilir. Asistan, verdiğiniz PDF içindeki bilgileri birleştirmeye çalışır.
