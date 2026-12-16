# Failure Codes dan Repair Ladder

Tujuan modul ini adalah membuat kegagalan dapat didiagnosis, diperbaiki dengan biaya terendah, dan tidak diulang secara acak.

## 1. Format kode

Gunakan kode `CF-<kategori>-<nomor>`:

- `CF-ID`: identitas karakter;
- `CF-ACT`: aksi dan exit state;
- `CF-ANA`: anatomi dan kontak benda;
- `CF-CON`: kontinuitas;
- `CF-CAM`: kamera dan komposisi;
- `CF-LGT`: cahaya, warna, dan gaya;
- `CF-AUD`: audio dan dialog;
- `CF-TEC`: teknis file/render.

Setiap temuan mencatat shot, take, timestamp, frame bukti, tingkat keparahan, penyebab dugaan, perbaikan, dan hasil retest.

## 2. Katalog kegagalan

| Kode | Gejala | Penyebab umum | Perbaikan pertama |
|---|---|---|---|
| CF-ID-01 | Wajah berubah | Referensi lemah, sudut ekstrem, segment terlalu panjang | Perkuat anchor, perpendek segment, kurangi putaran kepala |
| CF-ID-02 | Rambut/ciri khas berubah | Deskripsi tidak dikunci atau tertutup gerakan | Ulangi continuity lock persis, perbaiki keyframe |
| CF-ID-03 | Karakter tertukar | Terlalu banyak karakter mirip dalam satu shot | Pisahkan shot, bedakan siluet/pakaian, beri ID posisi |
| CF-ACT-01 | Aksi tidak terjadi | Prompt terlalu pasif atau durasi kurang | Tulis beat aksi dan exit state lebih eksplisit |
| CF-ACT-02 | Aksi berulang | Loop gerakan tidak dibatasi | Nyatakan aksi terjadi sekali dan pose akhir ditahan |
| CF-ACT-03 | Exit state salah | Frame akhir tidak dikontrol | Gunakan last frame atau potong lebih awal |
| CF-ANA-01 | Jari/tangan cacat | Close-up tangan, genggaman kompleks | Ubah sudut, sembunyikan sebagian, perbaiki keyframe akhir |
| CF-ANA-02 | Properti menembus tubuh | Kontak benda tidak dirancang | Sederhanakan genggaman, pisahkan aksi mengambil/memakai |
| CF-CON-01 | Pakaian berubah | Varian pakaian tidak dikunci | Gunakan wardrobe ID dan sheet varian |
| CF-CON-02 | Properti hilang/berpindah | Ledger tidak mengikuti keadaan | Perbarui entry/exit state, tambah cover shot |
| CF-CON-03 | Posisi/eyeline melompat | Blocking dan sumbu kamera lemah | Gambar ulang storyboard dan boundary keyframe |
| CF-CAM-01 | Kamera bergerak berlebihan | Terlalu banyak instruksi kamera | Satu gerakan kamera utama per shot |
| CF-CAM-02 | Komposisi rusak | Rasio referensi berbeda | Kunci aspect ratio dan perbaiki keyframe |
| CF-LGT-01 | Cahaya/warna melompat | State cahaya tidak dicatat | Samakan light state, color match, atau generate ulang |
| CF-LGT-02 | Latar morphing | Latar terlalu detail/bergerak | Gunakan location plate dan kurangi gerakan kamera |
| CF-AUD-01 | Dialog salah/terpotong | Durasi dan teks tidak cocok | Pecah baris, perpanjang shot, rekam ulang |
| CF-AUD-02 | Lip-sync buruk | Bibir terlalu jelas atau audio berubah | Ganti sudut, gunakan reaction shot/VO |
| CF-AUD-03 | Ambience putus | Audio klip disambung mentah | Tambahkan room tone dan audio bridge |
| CF-TEC-01 | Frame duplikat/freeze | Boundary frame sama atau fps tidak seragam | Trim satu frame, normalisasi CFR |
| CF-TEC-02 | Black frame/silence | Segment rusak atau timestamp salah | Render ulang mezzanine dan periksa EDL |
| CF-TEC-03 | Audio-video drift | Durasi stream berbeda | Samakan durasi frame/sample dan timestamp nol |

## 3. Repair ladder

Perbaiki dari biaya terendah ke tertinggi:

1. **Edit repair**: trim, geser cut, crop aman, ganti urutan, cover shot, J/L-cut.
2. **Audio/color repair**: room tone, ducking, color match, subtitle, loudness.
3. **Take selection**: gunakan take lain yang sudah ada.
4. **Prompt repair**: ubah satu variabel utama, misalnya durasi atau gerakan kamera.
5. **Keyframe repair**: perbaiki first/last frame lalu generate ulang.
6. **Shot redesign**: pecah shot, ubah sudut, kurangi karakter/aksi.
7. **Backend change**: pindah model/backend yang lebih cocok untuk kebutuhan shot.
8. **Scene redesign**: ubah blocking atau cara cerita disampaikan.

Jangan langsung generate ulang bila masalah dapat diselesaikan dengan trim atau audio bridge. Sebaliknya, jangan menutupi blocker identitas dengan crossfade atau color grade.

## 4. Aturan percobaan ulang

- Maksimal tiga percobaan generate untuk desain shot yang sama.
- Ubah satu variabel utama per percobaan.
- Catat prompt, referensi, backend, parameter, dan hasil setiap take.
- Bila dua percobaan gagal dengan gejala sama, penyebabnya kemungkinan desain shot, bukan keberuntungan.
- Setelah tiga kegagalan, wajib naik ke shot redesign atau backend change.
- Take gagal tidak dihapus sebelum proyek selesai bila masih dibutuhkan untuk diagnosis.

Variabel yang dapat diubah satu per satu:

- durasi segment;
- shot size/sudut kamera;
- jumlah karakter;
- kompleksitas aksi;
- first/last frame;
- urutan/kekuatan referensi;
- gerakan kamera;
- backend/model.

## 5. Keputusan blocker

Blocker tidak dapat diterima hanya karena skor total tinggi. Pilihan yang sah:

1. perbaiki sampai blocker hilang;
2. ganti take;
3. desain ulang shot/scene;
4. pemilik proyek menerima cacat secara eksplisit dan tercatat.

Penerimaan cacat harus menyebut timestamp dan dampaknya. Jangan menulis “sudah QC” bila blocker masih ada tetapi tidak dicatat.

## 6. Retest

Setelah perbaikan:

- periksa frame yang sebelumnya gagal;
- periksa boundary sebelum/sesudah shot;
- tonton scene penuh;
- perbarui skor dan status gerbang;
- tutup failure code hanya bila bukti retest tersedia.

Perbaikan satu shot dapat merusak sambungan berikutnya. Retest selalu mencakup shot sebelum dan sesudahnya.
