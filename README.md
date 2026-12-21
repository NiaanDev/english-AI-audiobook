<<<<<<< HEAD
# AI_Audiobook

Proyek Python untuk mengubah naskah meeting software developer berbahasa Inggris menjadi file audiobook multi-speaker berformat WAV menggunakan **Google Gemini TTS API** (`gemini-3.8-flash-tts`) dan SDK `google-genai`.

## Karakter & Suara

- **Alex** (Project Manager — mature, calm, professional): voice `Charon`
- **Daniel** (Software Developer — younger, natural, relaxed): voice `Puck`

## Persyaratan

- Python 3.10+
- Google AI Studio API Key (`GEMINI_API_KEY`)

## Instalasi

1. Clone repository ini dari GitHub lalu masuk ke folder proyek:

   ```powershell
   git clone https://github.com/USERNAME/AI_Audiobook.git
   cd AI_Audiobook
   ```

2. Buat dan aktifkan virtual environment (opsional jika belum ada):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependensi:

   ```powershell
   pip install -r requirements.txt
   ```

## Konfigurasi API Key

Atur `GEMINI_API_KEY` sebagai environment variable (jangan pernah menyimpan API Key di dalam kode):

- **Windows PowerShell:**

  ```powershell
  $env:GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
  ```

- **Linux / macOS:**

  ```bash
  export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
  ```

## Menjalankan Proyek

```powershell
python generate_audiobook.py
```

Skrip akan memecah dialog panjang menjadi beberapa bagian secara aman, menghasilkan audio multi-speaker per bagian, lalu menggabungkannya menjadi satu file WAV di:

```text
output/Episode_01_Daily_Standup.wav
```
=======
# english-AI-audiobook
>>>>>>> 52317eb5f64d0ab719e92158520b3113eff3ccf8
