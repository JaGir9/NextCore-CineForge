# Contoh NextCore-CineForge

Folder ini berisi contoh kecil untuk memahami hubungan antara data proyek, storyboard, dan laporan QC. Contoh ini adalah materi fiksi orisinal untuk demonstrasi alur kerja.

## Isi

- `pilot-project.json` — data proyek pilot yang mengikuti `schemas/project.schema.json`.
- `sample-storyboard.md` — storyboard dua scene dan empat shot.
- `sample-qc-report.md` — laporan QC lima gerbang dengan skor, blocker, boundary frames, dan retest.

## Cara memakai

1. Salin struktur proyek pilot ke folder proyek baru.
2. Ganti ID, judul, aset, scene, dan shot sesuai cerita.
3. Kunci character bible dan continuity ledger sebelum membuat prompt.
4. Uji scene tersulit sebagai pilot.
5. Nilai setiap take dengan QC lima gerbang.
6. Hanya take terpilih yang masuk mezzanine dan EDL.

Contoh ini tidak membuktikan kualitas backend tertentu. Hasil nyata tetap bergantung pada model gambar/video, referensi, biaya, dan akses layanan yang dipilih.
