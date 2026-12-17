# Prompt Compiler Multi-Backend

## Tujuan

Modul ini menerjemahkan satu storyboard dan continuity ledger yang sama ke format prompt backend yang berbeda. Compiler menjaga agar perubahan backend tidak mengubah cerita, identitas karakter, keadaan scene, atau urutan referensi.

Backend yang didukung sebagai target compiler: Muse Video, Seedance, Kling, Veo/Google Flow, dan prompt generik. Dukungan fitur harus selalu diverifikasi pada saat produksi karena batas durasi, referensi, audio, dan sintaks dapat berubah.

## Aturan

1. Sumber kebenaran adalah storyboard, character bible, art bible, dan ledger; prompt adalah hasil terjemahan.
2. Frasa kunci identitas dan kontinuitas dipakai konsisten. Jangan menulis ulang deskripsi karakter dengan variasi yang mengubah desain.
3. Setiap prompt segment harus berdiri sendiri. Jangan mengasumsikan backend mengingat segment sebelumnya kecuali fitur snapshot/continuation memang dipakai dan dicatat.
4. Urutan referensi dicatat: character sheet, varian pakaian, master plate, properti, keyframe awal, keyframe akhir.
5. Satu segment hanya memuat aksi yang realistis untuk durasinya.
6. Keadaan akhir ditulis eksplisit agar sambungan dapat direncanakan.
7. Negative prompt hanya dipakai bila backend mendukung dan isinya terkait risiko nyata.
8. Nama karakter dalam prompt mengikuti aturan backend. Bila backend lebih baik dengan deskripsi visual daripada nama, gunakan deskripsi identitas dan ID aset di dokumen pendamping.
9. Dialog yang harus persis dipisahkan dari deskripsi aksi.
10. Prompt tidak boleh menjanjikan fitur yang tidak dimiliki backend, misalnya last frame, multi-shot, atau audio bila tidak didukung.

## Struktur prompt inti

Setiap segment disusun dari blok berikut:

1. **Format:** durasi, rasio, gaya visual, dan jenis shot.
2. **Identitas:** frasa kunci karakter dan varian pakaian.
3. **Lokasi:** master plate, waktu, cuaca, cahaya, dan elemen tetap.
4. **Keadaan masuk:** posisi, arah hadap, properti, dan emosi.
5. **Beat bertiming:** aksi per rentang detik dan perubahan kamera.
6. **Kamera:** ukuran shot, sudut, gerakan, fokus, dan stabilitas.
7. **Audio:** dialog, ambience, musik, dan efek suara.
8. **Keadaan keluar:** pose, posisi, properti, dan komposisi akhir.
9. **Larangan:** perubahan wajah, pakaian, latar, teks acak, karakter tambahan, atau morphing yang relevan.
10. **Referensi:** daftar file dan peran masing-masing.

## Penyesuaian backend

### Muse Video

- Gunakan prompt terstruktur enam bagian: format, karakter, setting, beat bertiming, kamera, audio/dialog, dan batasan.
- Pecah video panjang menjadi segment pendek, umumnya sekitar 10 detik atau sesuai batas aktif.
- Bila snapshot continuation tersedia, catat ID snapshot segment sebelumnya.
- Tetap sertakan character sheet/keyframe sebagai jangkar; jangan hanya mengandalkan snapshot karena wajah dapat bergeser.
- Periksa ketersediaan wilayah sebelum menjanjikan generate.

### Seedance

- Gunakan referensi gambar/video/audio sesuai batas aktif backend.
- Tandai peran setiap referensi dengan jelas: karakter, lokasi, properti, frame awal, atau gerakan.
- Untuk multi-shot, tulis urutan shot dan waktu potong secara eksplisit.
- Jaga segment dalam batas durasi aktif; jangan memadatkan terlalu banyak aksi.
- Periksa aturan wajah realistis dan materi yang dilarang platform.

### Kling

- Tekankan subjek, gerakan subjek, gerakan kamera, dan elemen latar secara terpisah.
- Gunakan referensi karakter/elemen bila tersedia.
- Untuk dialog, pisahkan teks ucapan, pembicara, dan emosi.
- Hindari instruksi kamera yang bertentangan dalam satu cut.

### Veo / Google Flow

- Gunakan deskripsi sinematik yang runtut: subjek, konteks, aksi, gaya, kamera, komposisi, cahaya, dan audio.
- Gunakan frame awal dan bahan referensi sesuai fitur aktif.
- Untuk rangkaian scene, ulangi blok identitas dan kontinuitas pada setiap prompt.
- Catat apakah audio dihasilkan backend atau ditambahkan saat editing.

### Generik

- Keluarkan prompt yang dapat ditempel ke layanan lain.
- Sertakan daftar referensi, urutan unggah, parameter yang disarankan, dan checklist QC.
- Tandai bagian yang harus disesuaikan bila backend tujuan tidak mendukung fitur tertentu.

## Langkah compile

1. Ambil kartu segment dari storyboard.
2. Ambil identitas karakter, varian pakaian, lokasi, properti, dan ledger.
3. Tentukan capability backend yang benar-benar tersedia.
4. Susun blok prompt inti.
5. Terjemahkan ke sintaks backend tanpa mengubah keadaan cerita.
6. Lampirkan daftar referensi berurutan dan peran setiap file.
7. Hitung durasi, jumlah segment, dan estimasi biaya.
8. Jalankan pemeriksaan prompt: satu aksi utama, keadaan akhir, dialog muat, referensi lengkap, dan tidak ada instruksi bertentangan.
9. Simpan prompt dengan ID segment dan versi.
10. Setelah hasil generate diterima, catat prompt mana yang berhasil dan penyimpangan yang terjadi.

## Pemeriksaan prompt

- Apakah karakter dapat dikenali dari frasa kunci dan referensi?
- Apakah lokasi dan cahaya sama dengan ledger?
- Apakah aksi dapat selesai dalam durasi?
- Apakah kamera hanya melakukan satu gerakan utama per cut?
- Apakah dialog cukup pendek?
- Apakah keadaan akhir sama dengan awal segment berikutnya?
- Apakah ada teks/logo yang seharusnya dirender terpisah?
- Apakah backend mendukung semua fitur yang diminta?
- Apakah biaya dan jumlah retry masih dalam batas?

## Checklist compiler

- [ ] Storyboard dan ledger menjadi sumber.
- [ ] Frasa kunci identitas konsisten.
- [ ] Referensi berurutan dan berperan jelas.
- [ ] Beat bertiming realistis.
- [ ] Keadaan masuk dan keluar eksplisit.
- [ ] Sintaks backend sesuai capability aktif.
- [ ] Dialog dan audio dipisahkan dengan jelas.
- [ ] Estimasi biaya tersedia.
- [ ] Prompt berversi dan dapat ditelusuri ke segment.

## Output

Keluarannya adalah prompt pack per segment: prompt final, parameter, daftar referensi, urutan unggah, estimasi biaya, risiko, dan checklist QC. Prompt pack harus cukup lengkap untuk dieksekusi ulang atau dipindahkan ke backend cadangan tanpa menebak keputusan kreatif.

## Prompt dialog Audio-First Natural Sync

Prompt segment dialog menyebut siapa yang berbicara, siapa yang diam, emosi,
kapan mulut mulai/berhenti bergerak, ekspresi awal-selama-akhir, arah
pandangan, gerakan tubuh pada kata penting, keadaan awal/akhir, dan apakah
audio backend dipakai atau hanya referensi. Bila backend mendukung
audio-driven lip-sync, masukkan dialog final dan referensi karakter. Bila
tidak, jangan mengklaim lip-sync per suku kata sempurna; buktikan lewat
pilot dan QC, lalu gunakan reaksi/insert/sudut alternatif bila perlu.
