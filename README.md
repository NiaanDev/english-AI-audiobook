# AI Audiobook 🎧

Proyek Python untuk mengubah naskah teks menjadi audiobook berbasis percakapan multi-speaker menggunakan **Google Gemini Text-to-Speech (TTS) API**.

Proyek ini dirancang sebagai generator audiobook yang fleksibel dan dapat disesuaikan dengan berbagai kebutuhan. Program tidak terbatas pada satu percakapan, satu topik, atau satu skenario tertentu.

Pengguna dapat mengubah naskah dialog, karakter, konfigurasi suara, serta topik percakapan untuk menghasilkan audiobook yang sesuai dengan kebutuhan, seperti pembelajaran bahasa Inggris, komunikasi profesional, diskusi teknis, dan berbagai skenario lainnya.

## Fitur

- **Audio Multi-Speaker:** Menghasilkan percakapan menggunakan beberapa suara AI yang berbeda.
- **Naskah Fleksibel:** Dialog dapat diubah atau diganti untuk menghasilkan percakapan dengan topik dan skenario yang berbeda.
- **Karakter yang Dapat Disesuaikan:** Pengguna dapat mengatur nama, peran, suara, dan gaya bicara setiap karakter.
- **Beragam Topik:** Dapat digunakan untuk membuat percakapan tentang pengembangan perangkat lunak, wawancara kerja, komunikasi profesional, percakapan sehari-hari, dan topik lainnya.
- **Pemrosesan Naskah Panjang:** Dirancang untuk menangani naskah panjang melalui proses pembagian menjadi beberapa bagian audio.
- **Penggabungan Audio Otomatis:** Menggabungkan hasil audio menjadi satu file WAV.
- **Media Pembelajaran Bahasa:** Dapat digunakan untuk latihan listening comprehension dan komunikasi profesional.

## Contoh Episode

### Episode 1 — Daily Stand-up Meeting

**Membahas Progres Pekerjaan, Bug, dan Deadline**

| Karakter | Peran | Suara |
|---|---|---|
| Alex | Project Manager | Charon |
| Daniel | Software Developer | Puck |

Episode pertama merupakan contoh percakapan profesional antara seorang Project Manager dan Software Developer yang membahas perkembangan proyek, perbaikan bug, tenggat waktu, dan prioritas pekerjaan.

Naskah dan karakter tersebut hanya digunakan sebagai contoh. Program dapat disesuaikan untuk berbagai jenis percakapan dan kebutuhan pembelajaran lainnya.

## Kustomisasi

Proyek ini dirancang agar fleksibel dan dapat dikembangkan sesuai kebutuhan pengguna.

Bagian yang dapat disesuaikan meliputi:

- Isi dialog dan topik percakapan
- Nama karakter dan peran profesional
- Pemilihan suara AI
- Gaya bicara dan deskripsi karakter
- Nama file dan pengaturan audio

Tujuan utama proyek ini adalah menyediakan sistem pembuatan audiobook yang dapat digunakan kembali untuk berbagai naskah, bukan hanya satu percakapan yang telah ditentukan sebelumnya.

## Teknologi

- Python 3.10+
- Google Gemini TTS API
- Google Gen AI SDK
- Pemrosesan Audio WAV

## Persyaratan

- Python versi 3.10 atau lebih baru
- Google AI Studio API Key
- Koneksi internet

## Instalasi

Clone repository:

```powershell
git clone https://github.com/NiaanDev/english-AI-audiobook.git
cd english-AI-audiobook
```

Buat virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependensi:

```powershell
pip install -r requirements.txt
```

## Konfigurasi API Key

Atur Gemini API Key melalui environment variable.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Jangan menyimpan API Key secara langsung di dalam kode Python atau mengunggahnya ke GitHub.

## Menjalankan Program

Jalankan generator audiobook:

```powershell
python generate_audiobook.py
```

Program akan memproses naskah, menghasilkan audio multi-speaker, dan menggabungkan hasil audio menjadi satu file WAV.

## Output

Hasil audiobook akan disimpan di direktori output proyek.

Contoh:

```text
output/
└── Episode_01_Daily_Standup.wav
```

## Status Proyek 🚧

**Dalam Tahap Pengembangan (Work in Progress)**

Proyek ini masih dalam tahap pengembangan aktif.

Fitur, struktur kode, dan alur pembuatan audio masih dapat mengalami perubahan seiring dengan proses pengembangan.

Rencana pengembangan selanjutnya meliputi:

- Input naskah melalui file TXT atau Markdown
- Konfigurasi karakter dan suara yang lebih mudah
- Alur pembuatan audiobook yang lebih fleksibel
- Peningkatan pemrosesan naskah panjang
- Dukungan format audio tambahan
- Antarmuka yang lebih sederhana agar pengguna dapat membuat audiobook tanpa harus mengedit kode Python

Masukan, ide, dan kontribusi sangat terbuka untuk pengembangan proyek ini.

## Disclaimer

Proyek ini menggunakan Google Gemini API. Ketersediaan model, batas penggunaan API, dan kebijakan biaya mengikuti ketentuan dari Google.

---

Dikembangkan oleh [NiaanDev](https://github.com/NiaanDev)
