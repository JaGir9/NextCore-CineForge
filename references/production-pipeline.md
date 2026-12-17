# Pipeline Produksi

## Tujuan

Modul ini menjadi pengendali alur NextCore-CineForge. Pipeline bersifat modular: setiap tahap mempunyai masukan, keluaran, gerbang QC, dan kondisi berhenti yang jelas. Tujuannya mencegah generate mahal sebelum cerita, karakter, dan keyframe benar, serta memastikan proyek dapat dilanjutkan tanpa kehilangan konteks.

## Aturan

1. Satu pengendali alur, banyak modul. Jangan menjalankan aturan dari beberapa sumber yang saling bertabrakan.
2. Setiap tahap menghasilkan artefak yang dapat diperiksa: brief, naskah, bible, storyboard, keyframe, prompt, take, timeline, laporan QC, dan file final.
3. Gerbang persetujuan hanya pada konsep, karakter/gaya, storyboard/keyframe, batch berbiaya, dan hasil akhir.
4. Mode Kualitas Maksimal Terarah adalah default kualitas. Animatic atau pilot scene tersulit wajib sebelum produksi penuh.
5. Durasi segment menyesuaikan jenis adegan, kompleksitas, dan dialog secara terarah, bukan random. Target rata-rata proyek 10–12 detik, segment biasa maksimal 15 detik, cut 2–5 detik. Segment rumit lebih pendek; 20–30 detik hanya pengecualian establishing sangat sederhana.
6. Setiap segment dirancang dengan handle 0,5–1 detik bila memungkinkan agar editor mempunyai ruang memilih titik potong.
7. Perubahan naskah setelah keyframe disetujui harus memicu penilaian dampak. Jangan diam-diam mengubah keadaan karakter, lokasi, atau properti.
8. Semua file memakai nama bermakna dan ID stabil. Jangan mengandalkan nama acak dari backend.
9. Take yang ditolak tidak dihapus sebelum penyebab kegagalan dicatat.
10. Encode final dilakukan sekali dari master perantara berkualitas tinggi.

## Tahap produksi

### Tahap 0 — Intake

Masukan: ide, tujuan, format, aset, backend, biaya.  
Keluaran: brief produksi dan pilihan mode.  
Gerbang: persetujuan konsep.

### Tahap 1 — Cerita dan naskah

Masukan: brief.  
Keluaran: logline, struktur, daftar scene, dialog, durasi perkiraan, dan fungsi setiap scene.  
Gerbang: cerita dapat dipahami tanpa penjelasan tambahan.

### Tahap 2 — Character dan art bible

Masukan: naskah dan referensi gaya.  
Keluaran: character anchor, character sheet, varian pakaian, lokasi, properti, palet, cahaya, dan continuity ledger awal.  
Gerbang: persetujuan karakter dan gaya visual.

### Tahap 3 — Storyboard dan keyframe

Masukan: naskah dan bible.  
Keluaran: shot list, rencana durasi presisi, blocking, kamera, keyframe awal/akhir, transisi, batch, babak produksi, cadangan generate ulang, dan rencana audio.  
Gerbang: persetujuan storyboard/keyframe sebelum generate video.

### Tahap 4 — Animatic / pilot

Masukan: keyframe, dialog sementara, musik sementara.  
Keluaran: animatic bertiming dan/atau pilot scene tersulit.  
Gerbang: ritme, keterbacaan cerita, dan konsistensi pilot dinilai.

### Tahap 5 — Prompt compiler

Masukan: storyboard, ledger, aset, backend terpilih.  
Keluaran: prompt per segment, daftar referensi berurutan, parameter, negative prompt bila didukung, dan estimasi biaya.  
Gerbang: persetujuan batch berbiaya.

### Tahap 6 — Generate dan take management

Masukan: prompt pack.  
Keluaran: take video/gambar/audio dengan metadata, skor QC, status diterima/ditolak, dan catatan perbaikan.  
Gerbang: setiap klip lulus QC per klip atau masuk antrean perbaikan.

### Tahap 7 — Editing dan stitching

Masukan: take diterima, stem audio, subtitle.  
Keluaran: timeline, master perantara, sambungan scene, mix audio, dan ekspor pratinjau.  
Gerbang: QC sambungan dan urutan scene.

### Tahap 8 — QC akhir dan penyerahan

Masukan: master dan laporan QC.  
Keluaran: file final, subtitle, thumbnail bila diminta, laporan QC, dan arsip proyek.  
Gerbang: persetujuan hasil akhir.

## Lima gerbang QC

1. **Pra-generate:** fungsi shot, satu aksi utama, satu gerakan kamera utama, keadaan masuk/keluar, aset, dan dialog diperiksa.
2. **Keyframe:** identitas, komposisi, cahaya, properti, dan keyframe bersama diperiksa.
3. **Per klip:** wajah, pakaian, tangan, latar, aksi, audio, dan frame akhir diperiksa.
4. **Sambungan/urutan:** kontinuitas antarcut dan antarscene, ritme, eyeline, arah layar, ambience, dan musik diperiksa.
5. **Hasil akhir:** decode, metadata, loudness, subtitle, sinkronisasi, dan tontonan penuh diperiksa.

## Langkah menjalankan proyek

1. Buat struktur folder proyek dan dokumen status.
2. Selesaikan intake dan kunci brief.
3. Tulis naskah serta daftar scene.
4. Bangun character/art bible dan continuity ledger.
5. Buat storyboard, rencana durasi dengan `scripts/plan_duration.py`, dan keyframe.
6. Buat animatic untuk menguji timing.
7. Pilih scene tersulit sebagai pilot.
8. Compile prompt sesuai backend dan hitung biaya.
9. Generate pilot, QC, lalu putuskan lanjut, perbaiki, atau ganti strategi.
10. Generate batch berikutnya hanya setelah pilot lulus atau risiko diterima secara eksplisit.
11. Kelola take, edit, stitching, mix audio, dan subtitle.
12. Jalankan QC akhir dan arsipkan keputusan penting.

## Penanganan perubahan

- Perubahan dialog kecil sebelum keyframe: perbarui naskah dan timing.
- Perubahan pakaian/properti: buat varian aset dan perbarui ledger.
- Perubahan lokasi/cahaya: nilai ulang keyframe dan scene yang memakai lokasi sama.
- Perubahan akhir cerita: nilai ulang scene yang menanam petunjuk dan keadaan keluar.
- Perubahan backend: compile ulang prompt dan uji pilot baru karena perilaku referensi dapat berbeda.

## Checklist pipeline

- [ ] Brief terkunci.
- [ ] Naskah dan fungsi scene jelas.
- [ ] Character/art bible disetujui.
- [ ] Storyboard, rencana durasi, dan keyframe disetujui.
- [ ] Animatic atau pilot selesai.
- [ ] Biaya batch disetujui.
- [ ] Semua take mempunyai status QC.
- [ ] Sambungan scene diperiksa.
- [ ] Audio dan subtitle sinkron.
- [ ] File final dan laporan QC diserahkan.

## Output

Keluarannya adalah proyek yang dapat dilanjutkan: brief, naskah, bible, ledger, storyboard, keyframe, prompt pack, take terkelola, timeline, master, file final, dan laporan QC. Status proyek harus selalu menunjukkan tahap saat ini, keputusan terakhir, risiko terbuka, dan langkah berikutnya.
