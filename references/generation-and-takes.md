# Generate dan Manajemen Take

## Tujuan

Modul ini mengatur pelaksanaan generate agar setiap hasil dapat ditelusuri, dibandingkan, diterima, ditolak, atau diperbaiki dengan alasan yang jelas. Take management mencegah file acak menumpuk dan mencegah retry mahal tanpa pembelajaran.

## Aturan

1. Generate hanya dari prompt pack yang berversi dan batch yang disetujui.
2. Pilot scene tersulit dilakukan sebelum batch besar.
3. Setiap take mempunyai ID, segment, backend, prompt versi, referensi, parameter, waktu, biaya, dan status.
4. Take dinilai dengan QC per klip sebelum masuk timeline.
5. Blocker mengalahkan skor total. Wajah berganti, dialog salah, properti penting hilang, atau sambungan rusak wajib diperbaiki/digenerate ulang.
6. Retry maksimal tiga percobaan per shot.
7. Setiap retry mengubah tepat satu variabel utama agar penyebab perbaikan dapat diketahui.
8. Bila tiga percobaan gagal, ubah strategi: pecah shot, sederhanakan aksi, ubah sudut, kurangi karakter, perkuat keyframe, atau ganti backend.
9. Take ditolak tetap disimpan sampai laporan QC selesai, lalu dapat diarsipkan atau dihapus sesuai kebijakan proyek.
10. Ledger diperbarui dari take yang diterima, terutama keadaan akhir segment.

## Penamaan dan metadata

Format nama yang disarankan:

`EP01_SC03_SEG02_TAKE01.mp4`

Metadata minimum:

- ID proyek, episode, scene, segment, dan take.
- Backend dan model/fitur yang dipakai.
- Versi prompt dan daftar referensi.
- Durasi, rasio, resolusi, fps, dan audio.
- Snapshot/continuation ID bila ada.
- Biaya atau kredit yang terpakai.
- Skor QC, blocker, dan status.
- Catatan penyimpangan dan tindakan berikutnya.

## Langkah generate

1. Periksa gerbang wilayah, capability, biaya, dan lisensi.
2. Siapkan referensi dalam urutan yang dicatat prompt pack.
3. Generate pilot scene tersulit.
4. Ekstrak frame awal, titik aksi, tengah, akhir, dan sekitar sambungan.
5. Nilai pilot terhadap character sheet, keyframe, ledger, dan dialog.
6. Putuskan lanjut, retry satu variabel, sederhanakan shot, atau ganti backend.
7. Generate batch berikutnya dalam kelompok kecil yang dapat diperiksa.
8. Beri status setiap take: diterima, diterima dengan perbaikan editing, retry, atau ditolak.
9. Perbarui ledger dan anggaran setelah setiap batch.
10. Serahkan hanya take diterima ke tahap editing.

## QC per take

Periksa:

- identitas wajah, rambut, tubuh, dan penanda unik;
- pakaian dan varian keadaan;
- jumlah karakter dan properti;
- tangan, jari, dan benda yang dipegang;
- latar, cahaya, warna, dan morphing;
- aksi selesai dan keadaan akhir sesuai rencana;
- kamera tidak bergerak bertentangan dengan prompt;
- dialog, lip-sync, ambience, dan musik;
- teks acak, watermark, atau elemen tambahan;
- frame akhir dapat menyambung ke segment berikutnya.

Penilaian memakai skor dan blocker. Skor membantu memilih take terbaik; blocker menentukan apakah take boleh dipakai.

## Strategi retry

Variabel yang dapat diubah satu per satu:

1. Referensi karakter atau urutan referensi.
2. Frasa kunci identitas.
3. Keyframe awal/akhir.
4. Sudut atau ukuran shot.
5. Durasi segment.
6. Jumlah karakter dalam frame.
7. Kompleksitas aksi.
8. Gerakan kamera.
9. Dialog atau cara penyampaian audio.
10. Backend.

Catat hipotesis sebelum retry, misalnya: “Wajah bergeser karena close-up terlalu lama; retry dengan shot medium dan durasi lebih pendek.” Walaupun contoh ini mengubah dua hal, dalam praktik pilih satu perubahan utama yang paling mungkin menjadi penyebab.

## Pemilihan take

Prioritas pemilihan:

1. Tidak ada blocker.
2. Identitas dan kontinuitas paling stabil.
3. Aksi dan emosi paling jelas.
4. Keadaan akhir paling mudah disambung.
5. Audio paling bersih.
6. Biaya perbaikan editing paling rendah.

Take yang sedikit kurang indah tetapi kontinuitasnya benar lebih baik daripada take indah yang merusak scene berikutnya.

## Penanganan kegagalan umum

- **Wajah bergeser:** perkuat anchor/keyframe, kurangi close-up, pendekkan segment.
- **Pakaian berubah:** gunakan varian sheet dan frasa pakaian yang spesifik.
- **Tangan rusak:** ubah sudut, jauhkan tangan dari kamera, pisahkan aksi memegang benda.
- **Latar morphing:** gunakan master plate, kurangi gerakan kamera, sederhanakan latar.
- **Aksi tidak selesai:** pecah beat atau tambah durasi.
- **Dialog salah:** pisahkan audio, gunakan voice-over, atau generate ulang hanya bila lip-sync penting.
- **Sambungan patah:** periksa keyframe bersama, handle, arah layar, dan keadaan akhir.
- **Karakter tertukar:** pisahkan karakter ke shot berbeda atau perkuat perbedaan siluet/warna.

## Checklist take

- [ ] Batch dan biaya disetujui.
- [ ] Pilot scene tersulit selesai.
- [ ] Setiap take mempunyai metadata.
- [ ] Frame QC diekstrak dan diperiksa.
- [ ] Skor dan blocker dicatat.
- [ ] Retry maksimal tiga dan satu variabel.
- [ ] Ledger diperbarui dari take diterima.
- [ ] Anggaran tersisa diketahui.
- [ ] Hanya take diterima masuk editing.

## Output

Keluarannya adalah kumpulan take terkelola, laporan QC per take, keputusan retry, ledger terbaru, dan daftar take diterima untuk editing. Setiap keputusan dapat ditelusuri ke prompt, referensi, backend, dan biaya yang dipakai.
