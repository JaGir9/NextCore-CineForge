# Riset Lanskap Platform dan Sosial Media

Modul ini wajib dipakai sebelum konsep dikunci bila target platform diketahui
dan akses pencarian tersedia. Tujuannya menjawab:

- apakah ide, format, hook, atau mekanisme serupa sudah banyak ada;
- pola apa yang sudah jenuh (kejenuhan format) atau terasa templat/generik/berulang;
- ekspresi khas karya siapa yang tidak boleh disalin;
- sudut pandang, masalah, mekanisme, konteks, atau hasil baru apa yang dapat
  membuat video berbeda secara substansial.

Riset ini bukan mencari video untuk ditiru. Hasil pencarian adalah peta
risiko dan peluang diferensiasi, bukan sumber cuplikan atau izin penggunaan.

## Kapan dilakukan

1. **Sebelum konsep dikunci:** untuk ide baru, seri baru, genre baru, atau
   perubahan audiens/platform.
2. **Sebelum produksi mahal:** bila konsep berubah besar setelah riset awal.
3. **Pra-upload:** ulangi pemeriksaan singkat bila produksi lama, tren
   bergerak cepat, judul/thumbnail berubah, atau video akan masuk seri yang
   sudah padat.
4. **Berkala untuk seri:** periksa ulang pola channel sendiri dan lanskap
   eksternal agar episode berikutnya tidak mengulang formula yang sama.

Bila akses internet/pencarian tidak tersedia, status riset adalah
**WARN — belum terverifikasi**. Minta tautan/screenshot referensi dari pemilik
proyek atau nyatakan risiko yang diterima. Jangan mengklaim sudah mengecek
YouTube/sosial media bila pencarian tidak benar-benar dilakukan.

## Platform yang dicek

- Target YouTube: cari di YouTube/YouTube Shorts dan web umum. Tambahkan
  TikTok, Instagram, atau Facebook bila formatnya berasal dari sana atau
  video akan di-cross-post.
- Target TikTok/Reels/Facebook: cari di platform target dan platform asal
  tren yang relevan.
- Gunakan bahasa audiens dan bahasa Inggris bila topiknya global.
- Catat negara, bahasa, tanggal, dan permukaan pencarian karena hasil dapat
  dipersonalisasi dan berubah menurut wilayah/waktu.

## Kueri wajib

Buat beberapa kelompok kueri, bukan hanya judul persis:

1. judul dan hook persis yang direncanakan;
2. topik inti dalam bahasa audiens;
3. topik inti dalam Bahasa Inggris;
4. mekanisme/format, misalnya “telur kejutan belajar warna”, “surprise egg
   learn colors”, atau “CEO reveals identity short drama”;
5. tokoh, benda, lokasi, dan kata thumbnail yang khas;
6. variasi sinonim dan ejaan yang mungkin dipakai kreator lain;
7. kueri platform, misalnya `site:youtube.com/shorts ...` bila mesin pencari
   mendukungnya.

Catat kueri persisnya di laporan. Kueri yang terlalu sempit dapat memberi
kesan palsu bahwa ide belum ada.

## Sampel yang dianalisis

Sebagai titik awal internal, periksa sekitar **10–20 hasil paling relevan**
dari gabungan hasil teratas, terbaru, dan yang paling mirip. Perluas sampel
bila hasilnya sangat padat atau semua memakai pola yang sama. Angka ini
adalah aturan produksi, bukan jaminan statistik.

Untuk setiap hasil yang benar-benar mirip, catat:

- platform, URL, channel/kreator, judul, dan tanggal terlihat;
- format/durasi dan bahasa/audiens;
- hook dan janji thumbnail;
- masalah/pertanyaan utama;
- mekanisme/metode/permainan;
- urutan beat dan hasil akhir;
- tokoh, visual, lokasi, musik/suara, dan dialog khas;
- persamaan dengan ide kita;
- perbedaan substansial yang direncanakan;
- risiko hak, merek, karakter, atau ekspresi khas.

Gunakan [template riset lanskap platform](../templates/external-landscape-scan.md).
Hanya gunakan metadata dan pratinjau publik untuk analisis. Jangan mengunduh,
menyalin, atau memakai ulang materi hanya karena ditemukan dalam riset.

## Klasifikasi hasil

### Hijau — ruang diferensiasi jelas

Topik umum sudah ada, tetapi masalah, mekanisme, sudut pandang, konteks,
keputusan, beat, atau hasil ide kita berbeda nyata. Lanjut dengan sidik jari
dan lima tes nilai tambah.

### Kuning — format jenuh atau mirip

Banyak video memakai hook, mekanisme, urutan, visual, atau thumbnail serupa.
Konsep harus diubah substansial sebelum produksi. Mengganti warna, nama,
tokoh, musik, atau judul tidak cukup.

### Merah — hampir duplikat atau menyalin ekspresi khas

Ide meniru dialog, adegan, lelucon, desain tokoh, urutan beat, thumbnail,
atau hasil khas karya tertentu. Status FAIL sampai konsep didesain ulang
atau dasar hak/izin dan transformasinya benar-benar jelas.

### Abu-abu — belum dapat diverifikasi

Pencarian tidak tersedia, hasil tidak dapat diakses, atau sampel terlalu
kecil. Status WARN dan ketidakpastian dinyatakan kepada pemilik proyek.

## Perbandingan sidik jari eksternal

Masukkan ide kita, video channel sendiri, dan hasil eksternal paling mirip ke
ledger sidik jari. Bila datanya terstruktur, jalankan
`scripts/audit_content_similarity.py` untuk alarm kemiripan judul, hook,
masalah, mekanisme, beat, dialog/naskah, visual, audio, dan hasil.

Skor script bukan keputusan akhir. Penilaian manusia tetap memeriksa apakah
perbedaannya mengubah pengalaman penonton atau hanya kosmetik.

Cari minimal tiga perubahan substansial dari sumbu berikut bila formatnya
sudah umum: masalah, mekanisme/metode, sudut pandang, keputusan tokoh,
struktur beat, konteks penerapan, hasil akhir, atau nilai yang diajarkan.

## Contoh target YouTube

Ide: “Hamster menebak warna telur kejutan.”

Pencarian awal dapat mencakup:

- `belajar warna telur kejutan hamster`;
- `telur kejutan warna anak`;
- `surprise egg learn colors`;
- `hamster learn colors shorts`;
- `site:youtube.com/shorts telur kejutan warna`.

Bila banyak hasil memakai tiga telur, tebakan, mainan sewarna, dialog, dan
penutup yang sama, ide itu masuk kuning/merah walaupun tokohnya diganti.
Diferensiasi yang lebih kuat misalnya hamster memilah balok untuk memperbaiki
jembatan, mencampur warna untuk menyelesaikan masalah, atau mencari warna di
taman untuk membantu tokoh lain.

## Batas kesimpulan

- Tidak ditemukan dalam pencarian **tidak membuktikan** ide belum pernah ada
  di YouTube atau sosial media.
- Hasil pencarian dipengaruhi bahasa, negara, akun, waktu, personalisasi,
  penghapusan, privasi, dan indeks yang tidak lengkap.
- Kesimpulan yang benar berbentuk: “Dalam sampel pencarian pada tanggal X
  dengan kueri Y, ditemukan pola Z; diferensiasi kita adalah ...”.
- Popularitas format tidak otomatis membuatnya aman dari kebijakan templat,
  reused content, atau hak cipta.
- Riset lanskap mengurangi risiko generik/berulang, tetapi tidak menjamin
  monetisasi, viral, atau bebas klaim.

## Keputusan wajib dicatat

Laporan riset harus menghasilkan satu keputusan:

- **PASS:** lanjut dengan diferensiasi yang tercatat;
- **WARN:** ubah konsep/judul/thumbnail atau terima risiko secara eksplisit;
- **FAIL:** desain ulang karena terlalu mirip/jenuh/menyalin ekspresi khas;
- **WARN belum terverifikasi:** pencarian tidak dapat dilakukan dan batasnya
  dinyatakan.
