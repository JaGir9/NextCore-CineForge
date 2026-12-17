# Intake dan Mode Produksi

## Tujuan

Modul ini mengubah permintaan awal pengguna menjadi brief produksi yang cukup jelas untuk dikerjakan tanpa mengulang pertanyaan yang sama. Intake harus menangkap tujuan, format, batas biaya, backend, tingkat persetujuan, dan risiko konsistensi sejak awal. Hasilnya menjadi kontrak kerja untuk seluruh pipeline NextCore-CineForge.

Bahasa kerja default adalah Bahasa Indonesia. Dialog, narasi, subtitle, dan laporan QC memakai Bahasa Indonesia kecuali pengguna meminta bahasa lain. Prompt teknis boleh diterjemahkan ke bahasa yang paling dipahami backend, tetapi makna kreatif dan nama aset harus tetap dapat ditelusuri ke brief Bahasa Indonesia.

## Aturan

1. Jangan langsung generate sebelum format, durasi target, rasio, backend, dan batas biaya diketahui atau diberi default yang dinyatakan secara eksplisit.
2. Kunci rasio sejak intake. Rasio menentukan komposisi character sheet, keyframe, storyboard, subtitle, dan ruang gerak kamera.
3. Pisahkan fakta dari asumsi. Setiap asumsi penting ditulis dalam brief dan dapat diubah sebelum gerbang persetujuan pertama.
4. Persetujuan hanya diminta pada titik penting: konsep/brief, karakter dan gaya visual, storyboard/keyframe, batch generate yang berbiaya, serta hasil akhir. Langkah kecil yang masih dapat dibatalkan tidak perlu berhenti menunggu persetujuan.
5. Jangan menjanjikan wajah identik seratus persen. Sampaikan bahwa konsistensi diperkuat melalui anchor, keyframe, ledger, dan QC, tetapi hasil akhir tetap bergantung pada backend.
6. Bila backend belum tersedia karena wilayah, akun, kuota, atau biaya, tawarkan jalur persiapan: naskah, aset, storyboard, keyframe, animatic, prompt siap pakai, atau mode render kode.
7. Mode Kualitas Maksimal Terarah adalah default kualitas; mode hemat dipilih hanya bila kuota/biaya menjadi batas utama. Uji scene tersulit lebih dulu sebelum memproduksi seluruh film.
8. Semua keputusan yang memengaruhi kontinuitas harus masuk ke dokumen proyek, bukan hanya percakapan.

## Mode kualitas dan durasi

### Mode Kualitas Maksimal Terarah

Default rekomendasi untuk hasil paling bagus. Durasi segment menyesuaikan
jenis adegan, kompleksitas, dan dialog secara terarah, bukan random. Target
rata-rata proyek 10–12 detik per segment; segment biasa maksimal 15 detik;
20–30 detik hanya pengecualian establishing sangat sederhana. Perencana
durasi menghitung total, batch, babak 1–3 menit, dan cadangan generate ulang
25%. Detailnya ada di
[Mode Kualitas Maksimal Terarah](max-quality-duration-planning.md).

Mode seimbang dan hemat kuota hanya dipilih bila pemilik proyek menerima
trade-off kualitas/konsistensi demi jumlah segment yang lebih sedikit.

## Mode produksi

### 1. Film animasi / manhwa

Untuk film pendek, episode, atau adegan sinematik dengan karakter bergaya. Fokus pada character anchor, art bible, keyframe bersama, segment pendek, dan QC sambungan.

### 2. Drama vertikal / komik bergerak

Untuk episode 9:16, dialog cepat, hook awal, shot-reverse-shot, subtitle besar, dan ritme potong yang rapat. Setiap episode harus mempunyai konflik, titik balik, dan akhir yang mendorong kelanjutan.

### 3. Animatic dan praproduksi

Untuk kondisi backend video belum tersedia atau biaya belum disetujui. Keluarannya berupa naskah, aset, storyboard, keyframe, timing, voice-over sementara, musik sementara, dan prompt final yang siap dieksekusi.

### 4. Render kode / faceless

Untuk stickman, motion comic sederhana, infografik bergerak, dan konten yang mengutamakan kepastian render. Karakter memakai aset berlapis yang dapat dipakai ulang sehingga konsistensi lebih stabil, tetapi gaya visual lebih sederhana.

### 5. Promo produk / aplikasi

Untuk video promosi dari screenshot, teks, logo, dan aset produk. Fokus pada keterbacaan, ketajaman, ritme beat, call to action, dan ekspor beberapa rasio.

### 6. Prompt pack saja

Untuk pengguna yang akan generate sendiri di layanan eksternal. Keluarannya berupa prompt per segment, daftar referensi, urutan unggah, pengaturan backend, dan checklist QC hasil generate.

## Langkah intake

1. Catat ide mentah pengguna apa adanya.
2. Tentukan tujuan utama: hiburan, episode bersambung, promosi, edukasi, portofolio, atau monetisasi.
3. Tentukan format: durasi, rasio, orientasi, resolusi target, platform tujuan, dan kebutuhan subtitle.
4. Tentukan gaya visual: manhwa, anime, semi-realistis, kartun, stickman, motion graphics, atau referensi yang disediakan pengguna.
5. Inventarisasi aset yang sudah ada: karakter, lokasi, properti, logo, musik, suara, naskah, dan batas hak pakai.
6. Tentukan backend utama dan cadangan. Periksa ketersediaan wilayah, akun, kuota, biaya, batas durasi, dukungan first/last frame, referensi karakter, audio, dan rasio.
7. Tetapkan batas biaya dan jumlah percobaan. Pisahkan biaya gambar, video, suara, musik, upscale, dan penyimpanan.
8. Nilai risiko: jumlah karakter, close-up dialog, gerakan cepat, pertarungan, tangan memegang properti, teks dalam gambar, dan perubahan lokasi.
9. Pilih mode produksi dan mode hemat atau produksi penuh.
10. Susun brief satu halaman dan minta persetujuan pada gerbang konsep.

## Default yang aman

- Bahasa: Bahasa Indonesia.
- Rasio: mengikuti platform; bila belum jelas, tawarkan 16:9 untuk film dan 9:16 untuk drama vertikal.
- Segment generate: Mode Kualitas Maksimal Terarah, rata-rata proyek 10–12 detik dan segment biasa maksimal 15 detik, disesuaikan adegan/backend.
- Cut di dalam segment: 2–5 detik.
- Handle editing: 0,5–1 detik di awal dan akhir bila backend mendukung.
- Retry: maksimal tiga percobaan per shot, satu variabel diubah setiap percobaan.
- Persetujuan biaya: wajib sebelum batch berbayar.
- QC: lima gerbang, bukan hanya pemeriksaan hasil akhir.

## Checklist intake

- [ ] Tujuan dan penonton jelas.
- [ ] Durasi, rasio, platform, dan bahasa terkunci.
- [ ] Gaya visual dan referensi tercatat.
- [ ] Aset yang tersedia dan hak pakainya tercatat.
- [ ] Backend utama/cadangan dan batas wilayah diketahui.
- [ ] Batas biaya dan jumlah retry disepakati.
- [ ] Risiko konsistensi dinilai.
- [ ] Mode produksi dan mode kualitas/durasi dipilih.
- [ ] Scene pilot tersulit diidentifikasi.
- [ ] Titik persetujuan disepakati.

## Output

Keluarannya adalah `brief.md` atau bagian brief dalam dokumen proyek yang memuat tujuan, format, gaya, aset, backend, biaya, risiko, mode, asumsi, dan keputusan yang sudah disetujui. Brief menjadi acuan; perubahan besar setelah keyframe dibuat harus dicatat sebagai revisi dan dampaknya terhadap aset serta scene terkait harus dinilai ulang.

## Audio-First Natural Sync

Bila proyek mempunyai narator, dialog karakter, nyanyian, atau bibir yang
terlihat saat berbicara, intake wajib mencatat daftar pembicara, bahasa,
aksen, kebutuhan suara berbeda, backend TTS/rekaman, izin suara, dan risiko
lip-sync. Mode defaultnya adalah Audio-First Natural Sync: Voice Bible
dikunci, voice-over dibuat per karakter/per baris sebelum video, timing
dialog menjadi patokan storyboard dan segment, lalu handle dipotong
mengikuti suara. Visual-first hanya untuk pemandangan, dokumenter, atau
montase tanpa karakter berbicara; alasan pengecualian dicatat dalam brief.
Detailnya ada di [Audio-First Natural Sync](audio-first-natural-sync.md).

## Multi-Bahasa Natural Otomatis

Bila pengguna menyebut bahasa target atau meminta banyak versi bahasa,
intake mencatat bahasa, audiens/negara, dialek bila disebut, mode
pemeran (solo satu karakter, narator saja, narator + karakter, ensemble,
karakter anak/hewan, nyanyian), dan daftar pembicara. Jalankan
`scripts/plan_language_versions.py` dan cek registry 25 bahasa voice-over
Muse saat produksi. Bahasa belum didukung, misalnya Rusia, diberi tahu
dan jalur alternatifnya dipilih pengguna; jangan mengganti bahasa
diam-diam. Setiap versi memakai brief versi bahasa, Voice Bible per
bahasa × karakter, dan kamus pengucapan sendiri. Detailnya ada di
[Multi-Bahasa Natural Otomatis](multi-language-natural.md).
