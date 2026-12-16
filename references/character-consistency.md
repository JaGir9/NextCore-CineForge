# Konsistensi Karakter

## Tujuan

Modul ini menjaga identitas karakter tetap dikenali antarshot, antarscene, dan antarepisode. Fokusnya bukan menjanjikan wajah identik mutlak, melainkan membangun sistem anchor, referensi, varian, dan QC yang membuat penyimpangan cepat terlihat dan dapat diperbaiki.

## Aturan

1. Setiap karakter utama mempunyai satu anchor resmi. Semua tampilan lain merujuk ke anchor tersebut.
2. Character sheet dibuat sebelum keyframe produksi.
3. Wajah, bentuk rambut, proporsi tubuh, warna khas, dan penanda unik adalah identitas inti. Pakaian boleh berubah sesuai adegan, tetapi setiap pakaian penting mempunyai varian sheet sendiri.
4. Jangan mengubah desain karakter di tengah proyek tanpa membuat versi baru dan menilai scene yang sudah selesai.
5. Deskripsi identitas ditulis sekali sebagai frasa kunci yang stabil, lalu dipakai konsisten. Jangan menulis ulang dengan sinonim yang mengubah makna.
6. Referensi karakter ditempatkan sebelum keyframe dalam urutan unggah bila backend peka terhadap urutan.
7. Semua referensi memakai rasio dan gaya yang selaras dengan output.
8. Close-up, tampak samping, karakter berbalik, dan dua karakter mirip adalah risiko tinggi; uji lebih dulu.
9. Penanda yang dapat diperiksa harus terlihat pada ukuran shot yang direncanakan. Detail kecil yang tidak terbaca tidak boleh menjadi satu-satunya jangkar identitas.
10. Bila wajah berubah menjadi orang lain, klip adalah blocker dan tidak lulus hanya karena skor total tinggi.

## Isi character bible

Untuk setiap karakter, catat:

- ID karakter dan nama.
- Usia tampak, tinggi relatif, bentuk tubuh, dan postur.
- Bentuk wajah, mata, alis, hidung, mulut, dan rahang.
- Rambut: warna, panjang, belahan, volume, dan ciri khas.
- Warna kulit dan ciri permukaan yang relevan dengan gaya.
- Penanda unik: bekas luka, tahi lalat, anting, tato, aksesori, atau pola khas.
- Palet warna identitas.
- Ekspresi dasar: netral, senang, marah, takut, sedih, terkejut, dan tekad.
- Gerakan khas dan bahasa tubuh.
- Suara: rentang, tempo, aksen, dan emosi.
- Hal yang dilarang berubah.

## Character sheet

Sheet minimum untuk karakter utama:

1. Anchor full-body tampak depan.
2. Headshot atau close-up wajah.
3. Tampak 3/4.
4. Profil 90 derajat.
5. Tampak belakang.
6. Detail aksesori/properti khas.
7. Ekspresi utama.
8. Varian pakaian untuk adegan penting.

Anchor dibuat dan disetujui lebih dulu. Tampilan lain hanya merujuk anchor agar tidak menciptakan beberapa versi wajah. Setiap gambar diberi label versi dan status: draft, disetujui, kedaluwarsa, atau diganti.

## Varian pakaian dan keadaan

Buat varian terpisah untuk:

- pakaian harian;
- pakaian formal/seragam;
- pakaian pertarungan;
- pakaian rusak, basah, kotor, atau terluka;
- perubahan rambut yang disengaja;
- aksesori yang dipakai/dilepas;
- bentuk transformasi atau penyamaran.

Setiap varian tetap memakai wajah dan rambut anchor. Ledger mencatat kapan varian mulai dan berhenti dipakai.

## Langkah menjaga konsistensi

1. Tulis identitas inti dan frasa kunci karakter.
2. Buat anchor full-body dan minta persetujuan.
3. Turunkan headshot, profil, belakang, ekspresi, dan detail dari anchor.
4. Buat varian pakaian yang dibutuhkan naskah.
5. Uji tiga keyframe: close-up, tampak samping, dan adegan bergerak.
6. Periksa keyframe terhadap sheet sebelum generate video.
7. Pada setiap segment, sertakan referensi karakter yang relevan dan keyframe awal/akhir.
8. Setelah generate, bandingkan frame awal, tengah, akhir, dan titik aksi dengan sheet.
9. Catat penyimpangan dengan timestamp dan kode kegagalan.
10. Perbaiki satu variabel per retry: referensi, frasa kunci, sudut kamera, durasi, jumlah karakter, atau keyframe.

## Strategi bila backend lemah

- Kurangi close-up panjang.
- Gunakan shot medium dan reaksi karakter lain.
- Pecah gerakan rumit menjadi cut lebih pendek.
- Hindari karakter berputar penuh dalam satu segment.
- Pisahkan dua karakter yang sangat mirip ke shot berbeda.
- Gunakan first/last frame yang kuat.
- Perkuat siluet, rambut, warna, dan aksesori khas.
- Gunakan backend dengan referensi karakter atau model identitas khusus bila kebutuhan wajah sangat tinggi.

## Checklist karakter

- [ ] Anchor resmi disetujui.
- [ ] Sheet lengkap dan berversi.
- [ ] Frasa kunci identitas stabil.
- [ ] Varian pakaian tersedia.
- [ ] Penanda unik terlihat pada ukuran shot.
- [ ] Tiga keyframe uji lulus.
- [ ] Urutan referensi benar.
- [ ] Rasio referensi selaras.
- [ ] Frame hasil generate dibandingkan dengan sheet.
- [ ] Blocker identitas tidak diloloskan oleh skor total.

## Output

Keluarannya adalah character bible, anchor, character sheet, varian pakaian/keadaan, frasa kunci, daftar larangan perubahan, dan hasil uji konsistensi. Aset karakter yang disetujui menjadi sumber kebenaran untuk storyboard, prompt compiler, dan QC.
