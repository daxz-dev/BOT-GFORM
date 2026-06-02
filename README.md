# 🤖 Google Form Automation Bot from Excel

Bot otomatisasi berbasis Python dan Selenium untuk mengisi Google Form secara massal menggunakan data yang bersumber dari file Excel (`.xlsx`). Bot ini dilengkapi dengan fitur deteksi profil Google Chrome asli agar Anda tidak perlu login berulang kali (persistent session), serta fitur interaksi konfirmasi (`YES/NO`) sebelum proses pengisian dimulai.

---

## ✨ Fitur Utama

*   **Bulk Input:** Membaca ratusan hingga ribuan data dari Excel dan menginputnya ke Google Form secara otomatis.
*   **Chrome Profile Integration:** Menggunakan profil Google Chrome Anda yang sudah ada sehingga status login akun Google tetap terjaga.
*   **Anti-Bot Detection Bypass:** Dilengkapi argumen khusus untuk meminimalkan risiko pemblokiran otomatis oleh Google Form.
*   **Safety Confirm Gate:** Menahan proses *running* setelah Chrome terbuka agar pengguna bisa mengecek kesiapan sistem sebelum mengetik `YES` atau `NO` di terminal.
*   **Smart Date & Dropdown Handler:** Menggunakan JavaScript Injection untuk stabilitas pengisian kolom tanggal dan *handling* elemen dropdown kustom khas Google Form.

---

## 🛠️ Prasyarat (Prerequisites)

Sebelum menjalankan bot, pastikan perangkat Anda sudah terpasang:
1. **Python 3.8 atau versi di atasnya**
2. **Google Chrome Browser**

---

## 🚀 Cara Instalasi

1. **Clone atau download** repositori/script ini ke komputer Anda.
2. Buka terminal atau Command Prompt (CMD), lalu masuk ke direktori proyek:
```bash
   cd nama-folder-proyek
