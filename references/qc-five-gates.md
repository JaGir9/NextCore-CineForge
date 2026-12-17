# QC Lima Gerbang

QC NextCore-CineForge dilakukan pada lima gerbang. Klip tidak boleh melompat gerbang hanya karena terlihat bagus sekilas. Setiap gerbang menghasilkan status **PASS**, **WARN**, atau **FAIL**, skor bila relevan, daftar blocker, dan rute perbaikan.

## Prinsip

- Kesalahan termurah adalah kesalahan yang ditemukan sebelum generate.
- Skor tidak dapat mengalahkan blocker.
- QC otomatis adalah alarm, bukan hakim akhir.
- Setiap keputusan harus dapat ditelusuri ke shot, take, frame, dan timestamp.
- Perbaikan generate ulang mengubah satu variabel utama setiap percobaan.
- Maksimal tiga percobaan untuk shot yang sama sebelum desain shot diubah.
- Kealamian adalah blocker. Pemeriksaan detail permanensi benda, kontak
  fisik, sebab-akibat gerakan, dan anti-ambiguitas mengikuti
  `naturalness-anti-ambiguity.md`; skala dan perspektif mengikuti
  `scale-perspective-continuity.md`.
- ContentGuard Universal berjalan menyertai lima gerbang: ide/naskah dan
  sidik jari anti-templat di Gerbang 1, hak aset/cuplikan sebelum produksi,
  nilai tambah selama assembly, dan audit video+channel sebelum upload di
  Gerbang 5. Lihat `contentguard-universal.md` dan
  `clip-source-rights-and-value.md`.

## Gerbang 1 — Pra-generate

Periksa rencana sebelum memakai kredit/waktu generate.

### Checklist

- Fungsi cerita shot jelas dan terhubung ke beat.
- Satu aksi utama dan satu gerakan kamera utama per shot.
- Entry state, action, dan exit state tertulis.
- Exit state shot N cocok dengan entry state shot N+1.
- ID karakter, lokasi, properti, pakaian, dan gaya valid.
- Continuity lock tidak bertentangan dengan perubahan cerita.
- Eyeline, arah layar, posisi kiri-kanan, dan sumbu kamera masuk akal.
- Dialog muat dalam durasi dan tidak terlalu padat.
- Prompt tidak meminta terlalu banyak karakter, aksi, dan perubahan kamera sekaligus.
- Backend mendukung durasi, rasio, referensi, first/last frame, dan audio yang direncanakan.
- Estimasi jumlah generate dan biaya sudah ditampilkan bila backend berbayar.
- Semua properti penting mempunyai posisi awal, perubahan, dan posisi akhir;
  tidak ada benda yang direncanakan muncul/hilang tanpa sebab terlihat.
- Scene berproperti penting memakai set terkunci atau jembatan ruang yang
  jelas bila angle berubah.
- Profil audiens, nilai baru, sidik jari konten, dan perbandingan dengan
  video sebelumnya tercatat; lima tes nilai tambah lulus.
- Semua cuplikan/aset pihak ketiga mempunyai ledger sumber, dasar hak,
  batas izin/lisensi, dan transformasi yang jelas.
- Mode skala dipilih: bidang terkunci atau perspektif bergerak, lengkap
  dengan bidang jarak, acuan skala, posisi kaki, dan jalur gerak.

### Keputusan

- **PASS**: lanjut ke keyframe.
- **WARN**: risiko tercatat dan mitigasi dipilih.
- **FAIL**: storyboard/prompt diperbaiki; jangan generate.

## Gerbang 2 — Keyframe dan aset

Periksa character sheet, location plate, prop sheet, dan keyframe sebelum video dibuat.

### Checklist

- Wajah, rambut, tubuh, dan ciri khas sesuai anchor.
- Pakaian adalah varian yang direncanakan.
- Lokasi dan properti sesuai ledger.
- Komposisi, shot size, arah cahaya, dan warna sesuai storyboard.
- Rasio aspek sama dengan format proyek.
- Frame bersama untuk match-cut benar-benar file yang sama.
- Tangan dan properti yang terlihat tidak cacat.
- Tidak ada teks acak, watermark, karakter tambahan, atau benda mustahil.
- Keyframe awal dan akhir cukup berbeda untuk memberi ruang gerakan, tetapi tidak memaksa morphing besar.
- Ukuran terlihat tokoh sesuai scale bible dan acuan properti di bidang yang sama.

Keyframe yang gagal harus diperbaiki sebagai gambar. Memperbaiki gambar diam hampir selalu lebih murah daripada mengulang video.

## Gerbang 3 — Klip per shot/segment

Setiap take diperiksa dengan empat cara:

1. kecepatan normal untuk cerita dan gerakan;
2. lambat untuk wajah, tangan, properti, dan morphing;
3. tanpa suara untuk visual;
4. audio saja untuk dialog, ambience, dan musik.

### Sampling frame

Ambil frame pada:

- awal;
- 10%, 25%, 50%, 75%, dan 90% durasi;
- akhir;
- titik aksi terpenting;
- awal/akhir dialog;
- sekitar 0,5–1 detik sebelum dan sesudah cut internal.

Susun menjadi **contact sheet** per scene dengan label shot, take, dan timestamp. Contact sheet memudahkan perbandingan identitas dan warna, tetapi tidak menggantikan menonton gerakan.

Untuk video pendek, drama, edukasi anak, dan scene dengan properti penting,
sampling standar tidak cukup: buat **contact sheet rapat minimal 2 frame per
detik**. Naikkan menjadi 4 frame per detik pada gerakan cepat atau kontak
fisik rumit. Periksa juga frame sebelum, saat, dan sesudah mengambil,
membuka, memakan, masuk/keluar roda atau kendaraan, duduk/berdiri, dan
berpindah tempat.

### Aspek penilaian

- identitas wajah, rambut, tubuh, dan ciri khas;
- pakaian dan perubahan keadaannya;
- jumlah karakter dan properti;
- anatomi tangan/jari dan kontak dengan benda;
- latar, arsitektur, dan benda pendukung;
- cahaya, warna, dan gaya visual;
- aksi terjadi sekali, terbaca, dan selesai pada exit state;
- kamera bergerak sesuai rencana dan tidak menimbulkan distorsi;
- dialog, lip-sync, ambience, dan SFX masuk akal;
- tidak ada teks acak, watermark, morphing, atau benda hilang/muncul;
- setiap benda penting tetap ada di posisi/ukuran/warna yang masuk akal,
  atau perubahannya disebabkan aksi yang terlihat;
- kaki/tangan menapak dan menopang aksi tanpa melayang atau menembus benda;
- wadah tetap ada setelah isinya keluar dan tidak morphing menjadi isinya;
- roda, kendaraan, dan mesin bergerak selaras dengan penggeraknya;
- ukuran terlihat tokoh hanya berubah karena jalur mendekat/menjauh,
  zoom/framing sebanding, atau cut close-up yang disengaja;
- musik mengikuti peta cue, tidak menutupi narasi/dialog, dan volumenya
  berubah bertahap antar-adegan.

## Gerbang 4 — Sequence dan sambungan

Gerbang ini hanya dapat dilakukan pada rough cut yang sudah digabung.

### Boundary frames

Untuk setiap sambungan, periksa:

- frame terakhir sebelum cut;
- frame pertama sesudah cut;
- frame sekitar 0,5 detik sebelum cut;
- frame sekitar 0,5 detik sesudah cut;
- waveform dan subtitle di sekitar cut.

### Checklist

- Identitas, pakaian, properti, dan cahaya tidak melompat.
- Posisi, eyeline, dan arah gerak konsisten.
- Gerakan tidak mengulang, hilang, atau berubah fase secara mustahil.
- Transisi sesuai hubungan scene.
- Tidak ada frame duplikat, black frame, freeze, atau silence tak disengaja.
- Dialog tidak terpotong dan ambience tidak berhenti mendadak.
- Ritme scene dan keseluruhan film tidak datar.
- Musik dipotong pada beat/frasa atau dijembatani dengan benar; ducking
  dan volume antar-klip tidak melompat.
- Frame terakhir dan pertama sambungan mempunyai skala tokoh, posisi kaki,
  framing, dan ukuran properti yang menyambung.
- Subtitle tidak berubah terlalu cepat atau menutupi wajah penting.

## Gerbang 5 — Master final

Periksa file yang benar-benar akan diserahkan, bukan hanya timeline.

### Teknis

- File dapat didecode penuh tanpa error.
- Resolusi, rasio, fps, durasi, codec, pixel format, dan color metadata sesuai target.
- Audio stream ada, sample rate dan channel benar.
- Loudness dan true peak sesuai platform.
- Tidak ada clipping, silence panjang tak disengaja, black frame, atau freeze tak disengaja.
- Subtitle sinkron, terbaca, dan tidak keluar area aman.
- Nama file, metadata, checksum, dan versi master benar.

### Kreatif

- Film ditonton penuh tanpa berhenti.
- Cerita, emosi, ritme, dan ending terbaca.
- Tidak ada scene yang lulus teknis tetapi merusak kontinuitas.
- Semua blocker sudah tertutup atau diterima secara eksplisit oleh pemilik proyek.
- Audit ContentGuard pra-upload PASS/WARN yang diterima secara eksplisit:
  orisinalitas, variasi, nilai tambah, hak, keamanan audiens, kelayakan
  pengiklan, metadata, pengungkapan AI realistis, dan sponsor.
- Simulasi reviewer dilakukan pada video dan lima video terakhir channel.

## Skor per scene

Gunakan bobot berikut kecuali proyek menetapkan rubrik lain:

| Aspek | Bobot |
|---|---:|
| Identitas dan pakaian | 25 |
| Aksi dan exit state | 20 |
| Gerakan dan anatomi | 15 |
| Kontinuitas sambungan | 20 |
| Cahaya, warna, dan latar | 10 |
| Audio dan dialog | 10 |
| **Total** | **100** |

Keputusan:

- **85–100**: PASS bila tidak ada blocker.
- **70–84**: WARN; perbaiki lewat trim, crop, color match, audio, cover shot, atau ganti take.
- **Di bawah 70**: FAIL; generate ulang atau desain ulang shot.
- **Blocker**: FAIL berapa pun skornya.

## Blocker

Contoh blocker:

- wajah berubah menjadi karakter/orang lain;
- ciri khas utama hilang atau berpindah karakter;
- jari/tangan cacat terlihat jelas;
- properti penting muncul, hilang, berpindah, berubah ukuran/warna/fungsi,
  atau berpindah tangan tanpa aksi yang terlihat;
- tubuh melayang, meluncur tanpa langkah, tenggelam, atau menembus benda;
- gerakan roda/kendaraan/mesin tidak selaras dengan penggeraknya;
- wadah morphing menjadi isinya atau isi muncul tanpa wadah dibuka;
- karakter tambahan muncul atau karakter wajib hilang;
- pakaian berubah tanpa alasan cerita;
- dialog salah, terpotong, atau tidak dapat dipahami;
- exit state tidak tercapai sehingga sambungan rusak;
- teks acak/watermark mengganggu;
- black frame, freeze, audio clipping, atau file rusak;
- sambungan scene menimbulkan lompatan identitas/ruang yang tidak disengaja;
- tokoh tiba-tiba membesar/mengecil atau masuk dari samping dengan skala
  yang tidak sesuai bidang jaraknya;
- cuplikan utama tanpa dasar hak, kompilasi tanpa nilai tambah, atau video
  hampir identik dengan video sebelumnya;
- audiens anak terpapar tema dewasa/berbahaya/iklan terselubung;
- clickbait, manipulasi engagement, peniruan identitas, atau pengungkapan
  AI realistis/sponsor yang wajib tetapi disembunyikan.

Blocker dicatat dengan kode failure, timestamp, frame bukti, dan rute perbaikan.

## QC otomatis

Script pendukung dapat memeriksa:

- metadata ffprobe;
- error decode;
- blackdetect dan freezedetect;
- silencedetect dan clipping;
- loudness/true peak;
- selisih durasi audio-video;
- frame duplikat di boundary;
- lonjakan luminance/warna;
- contact sheet dan boundary frames;
- kelengkapan ID aset, shot, take, dan file.

Metrik kemiripan piksel seperti SSIM/PSNR hanya berguna untuk membandingkan frame yang memang seharusnya sama atau menilai encode. Metrik itu tidak membuktikan identitas karakter benar.

## Laporan QC

Setiap scene memiliki laporan berisi:

- shot dan take yang dinilai;
- skor per aspek dan total;
- status lima gerbang;
- blocker dan warning;
- timestamp serta frame bukti;
- keputusan akhir;
- perbaikan yang dilakukan;
- hasil retest.

Gunakan template `templates/qc-report.md` dan contoh `examples/sample-qc-report.md`.

## QC Audio-First Natural Sync

Periksa Voice Bible dan Voice ID setiap karakter, intonasi per baris,
pengucapan, jeda napas, awal/akhir gerakan bibir, ekspresi terhadap emosi,
karakter diam yang ikut menggerakkan mulut, potongan di tengah kata, volume
antar-karakter, ducking musik, subtitle, dan sambungan scene. Suara tertukar,
intonasi datar pada emosi penting, bibir tidak mengikuti kalimat, atau dialog
terpotong adalah blocker walaupun skor total tinggi.

## QC Multi-Bahasa Natural

Setiap versi bahasa lulus QC native-like sendiri: tata bahasa dan idiom
penutur asli, kesopanan, pengucapan sesuai kamus pengucapan, intonasi dan
emosi natural, identitas suara per bahasa × karakter, gerakan bibir,
subtitle RTL/CJK yang terbaca dan sinkron, serta metadata lokal. Suara
datar/robotik pada emosi penting, suara tertukar, pengucapan nama penting
salah, subtitle kanan-ke-kiri terbalik, dan metadata menyesatkan adalah
blocker versi itu. Kegagalan satu bahasa tidak membatalkan versi lain
yang sudah lulus. Detailnya ada di
[Multi-Bahasa Natural Otomatis](multi-language-natural.md).
