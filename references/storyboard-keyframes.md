# Storyboard dan Keyframe

## Tujuan

Modul ini menerjemahkan naskah menjadi shot yang dapat digenerate dan disambung. Storyboard menentukan apa yang dilihat penonton, dari mana kamera melihat, bagaimana karakter bergerak, dan keadaan apa yang harus dicapai pada akhir segment. Keyframe mengunci gambar awal, titik penting, dan gambar akhir sebelum biaya video dikeluarkan.

## Aturan

1. Gunakan Mode Kualitas Maksimal Terarah: durasi segment menyesuaikan jenis adegan, kompleksitas, dan dialog; target rata-rata proyek 10–12 detik, segment biasa maksimal 15 detik, cut 2–5 detik.
2. Satu cut hanya mempunyai satu aksi utama dan satu gerakan kamera utama.
3. Setiap cut mempunyai fungsi cerita, komposisi, blocking, eyeline, fokus, cahaya, suara, dan keadaan akhir.
4. Scene yang berlanjut langsung memakai keyframe bersama: frame akhir scene N adalah frame awal scene N+1.
5. Keyframe dibuat dari character sheet dan art bible, bukan dari ingatan bebas.
6. Rasio keyframe sama dengan rasio output.
7. Dialog shot-reverse-shot direncanakan sebagai pasangan eyeline dan posisi layar yang konsisten.
8. Gerakan rumit dipecah menjadi persiapan, aksi, dampak, dan reaksi.
9. Setiap segment dirancang dengan handle 0,5–1 detik bila backend dan durasi memungkinkan.
10. Keyframe yang salah identitas, lokasi, atau properti tidak diteruskan ke generate video.

## Definisi kerja

- **Scene:** satu lokasi, waktu, dan keadaan cerita.
- **Segment:** satu kali generate video, dapat berisi beberapa cut.
- **Cut/shot:** satu sudut kamera dengan durasi sekitar 2–5 detik.
- **Keyframe:** gambar kunci pada awal, titik aksi, perubahan sudut, atau akhir segment.
- **Handle:** durasi ekstra di awal/akhir segment untuk memilih titik potong saat editing.
- **Match-cut:** sambungan yang memakai kesamaan komposisi, gerakan, bentuk, atau file keyframe yang sama.

## Kartu shot

Setiap shot dicatat dengan bidang berikut:

- ID scene, segment, dan shot.
- Durasi dan waktu mulai dalam segment.
- Fungsi cerita.
- Ukuran shot dan sudut kamera.
- Lensa/perasaan jarak kamera.
- Blocking dan posisi karakter.
- Eyeline dan arah layar.
- Aksi awal, aksi utama, dan keadaan akhir.
- Gerakan kamera.
- Cahaya dan fokus.
- Dialog, ambience, musik, dan efek suara.
- Aset/referensi yang wajib dipakai.
- Transisi masuk dan keluar.
- Risiko generate dan rencana cadangan.

## Langkah storyboard

1. Baca kartu scene dan continuity ledger.
2. Tentukan beat visual yang wajib terlihat penonton.
3. Bagi scene menjadi segment berdasarkan matriks Mode Kualitas Maksimal, backend, kompleksitas, dan dialog; jalankan `scripts/plan_duration.py` untuk alokasi total, batch, babak, dan cadangan.
4. Bagi segment menjadi cut 2–5 detik.
5. Tentukan blocking dan arah layar sebelum memilih kamera.
6. Tentukan ukuran shot berdasarkan informasi dan emosi.
7. Tulis aksi dengan kata kerja yang dapat terlihat, bukan niat batin yang abstrak.
8. Tentukan keadaan akhir setiap cut dan segment.
9. Rencanakan transisi: hard cut, match-cut, dissolve, fade, wipe, J-cut, atau L-cut.
10. Tandai shot berisiko dan shot cadangan yang lebih sederhana.

## Langkah keyframe

1. Buat daftar keyframe K1, K2, K3, dan seterusnya.
2. Untuk scene berlanjut, gunakan satu file yang sama sebagai akhir scene N dan awal scene N+1.
3. Sertakan character sheet sebelum keyframe referensi lain bila urutan unggah berpengaruh.
4. Gunakan master plate lokasi dan referensi properti yang relevan.
5. Periksa identitas, pakaian, posisi, properti, cahaya, latar, dan komposisi.
6. Periksa ruang aman subtitle dan elemen penting tidak terpotong.
7. Simpan keyframe dengan ID, versi, dan status persetujuan.
8. Buat animatic dari keyframe untuk menguji timing dan keterbacaan.

## Pola segment

### Dialog

- Segment dapat berisi wide, close-up pembicara, dan reaksi pendengar.
- Eyeline dan posisi kiri-kanan dikunci.
- Dialog penting tidak diletakkan tepat pada frame transisi.
- Bila lip-sync lemah, gunakan reaksi, over-shoulder, atau voice-over.

### Aksi dan pertarungan

- Tunjukkan posisi awal dan jarak.
- Satu serangan atau teknik per cut.
- Dampak dan reaksi dipisah bila gerakan terlalu padat.
- Keadaan akhir menunjukkan perubahan posisi, luka, atau keunggulan.

### Perpindahan lokasi/waktu

- Beri penanda visual atau suara yang jelas.
- Gunakan dissolve/fade hanya bila perubahan waktu atau suasana memang dimaksudkan.
- Jangan memakai crossfade untuk menyembunyikan identitas yang berubah.

## Animatic

Animatic dibuat dari keyframe, dialog sementara, ambience, dan musik sementara. Tujuannya memeriksa:

- cerita dapat dipahami;
- durasi shot cukup;
- dialog tidak bertabrakan;
- transisi terasa benar;
- puncak dan gambar akhir bekerja;
- jumlah segment dan biaya masuk akal.

## Checklist storyboard/keyframe

- [ ] Rata-rata segment 10–12 detik, segment biasa maksimal 15 detik, dan cut 2–5 detik.
- [ ] Rencana durasi presisi, batch, babak, dan cadangan generate ulang tercatat.
- [ ] Setiap cut mempunyai fungsi cerita.
- [ ] Blocking, eyeline, dan arah layar jelas.
- [ ] Keadaan akhir setiap segment eksplisit.
- [ ] Keyframe bersama dipakai untuk scene berlanjut.
- [ ] Character sheet dan master plate menjadi referensi.
- [ ] Rasio dan ruang aman subtitle benar.
- [ ] Handle 0,5–1 detik direncanakan bila memungkinkan.
- [ ] Animatic lulus uji timing.
- [ ] Shot berisiko mempunyai cadangan.

## Output

Keluarannya adalah shot list, kartu shot, daftar segment, keyframe berversi, rencana transisi, animatic, dan daftar risiko. Storyboard yang disetujui menjadi masukan langsung untuk prompt compiler.

## Storyboard mengikuti voice-over

Untuk dialog/lip-sync, storyboard dibuat setelah voice-over final/semi-final
dan ledger timing tersedia. Setiap shot mencatat pembicara, Voice ID, baris
dialog, waktu mulai/selesai, emosi, ekspresi, arah pandangan, gerakan bibir,
reaksi lawan bicara, handle, dan jenis cut. Satu shot utama hanya satu
pembicara. Dialog panjang dipecah menjadi reaksi, insert, over-shoulder,
atau shot lebar. Potongan direncanakan pada jeda, napas, kedipan, gerakan,
atau perubahan ekspresi, bukan di tengah kata.
