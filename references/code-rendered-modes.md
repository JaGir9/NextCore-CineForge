# Mode Render Kode

Mode render kode membuat video dari aset, teks, animasi programatis, dan editing deterministik. Mode ini berguna ketika backend video generatif tidak tersedia, terlalu mahal, atau konsistensi karakter harus sangat stabil.

## 1. Kapan memilih render kode

Pilih mode ini untuk:

- stickman dan kartun sederhana;
- komik bergerak dari panel/keyframe;
- video edukasi dan explainer;
- promo aplikasi/produk;
- motion graphics, tipografi, dan infografik;
- slideshow sinematik dengan parallax;
- konten faceless yang membutuhkan produksi berulang.

Jangan menjanjikan hasil manhwa sinematik penuh dari aset sederhana. Keunggulan mode ini adalah kontrol, pengulangan, dan konsistensi, bukan realisme generatif.

## 2. Mode stickman/karakter vektor

Komponen:

- rig karakter yang dapat dipakai ulang;
- pose dan ekspresi terdaftar;
- latar berlapis;
- properti vektor/raster;
- kamera pan/zoom programatis;
- voice-over, caption, musik, dan SFX.

Karena aset yang sama dipakai ulang, wajah dan pakaian tidak berubah antar-scene. Variasi dibuat melalui pose, ekspresi, kostum terdaftar, dan komposisi.

QC berfokus pada timing, keterbacaan pose, sinkronisasi suara, caption, dan ritme.

## 3. Mode komik bergerak

Panel atau keyframe dianimasikan dengan:

- pan dan zoom lambat;
- parallax foreground/background;
- potongan panel yang muncul bertahap;
- efek kecepatan, cahaya, hujan, atau partikel;
- gerak mulut/ mata terbatas bila aset mendukung;
- transisi panel mengikuti arah baca;
- voice-over dan subtitle.

Jaga wajah dan komposisi panel asli. Gerakan kamera jangan terlalu besar sampai gambar pecah atau wajah keluar frame.

## 4. Mode promo produk/aplikasi

Gunakan screenshot, rekaman layar, logo, dan teks resmi dari pemilik produk.

Alur:

1. masalah pengguna;
2. tampilan produk;
3. fitur utama dalam urutan manfaat;
4. bukti visual;
5. ajakan bertindak.

Setiap frame digambar dari aset nyata sehingga teks UI tetap tajam. Jangan mengarang fitur, harga, rating, atau klaim produk.

## 5. Teknologi

Pilihan implementasi dapat berupa:

- HTML/CSS/JavaScript dan perekaman frame;
- Remotion atau framework video programatis sejenis;
- SVG/Canvas;
- Python dengan Pillow/OpenCV;
- ffmpeg untuk compositing, audio, subtitle, dan encode.

Teknologi dipilih berdasarkan kebutuhan proyek dan lisensi. Skill tidak boleh menganggap satu framework selalu tersedia; periksa runtime sebelum menjanjikan render.

## 6. Determinisme dan versi

- Simpan seed, parameter animasi, versi aset, dan versi script.
- Render ulang dengan input sama harus menghasilkan urutan frame yang sama.
- Nama file aset memakai ID dan versi.
- Jangan mengubah aset sumber tanpa menaikkan versi.
- Simpan proyek, font berlisensi, dan daftar dependensi.
- Render preview pendek sebelum render penuh.

## 7. Pipeline

1. Kunci naskah dan storyboard.
2. Siapkan aset karakter/lokasi/properti.
3. Buat animatic dengan timing suara.
4. Animasikan shot.
5. Tambahkan caption, musik, dan SFX.
6. Render preview.
7. QC lima gerbang.
8. Render master dan turunan platform.

## 8. QC khusus

- Teks tidak terpotong dan terbaca pada ukuran ponsel.
- Animasi tidak patah karena frame rate tidak konsisten.
- Aset tidak pecah saat zoom.
- Caption sinkron dan tidak menutupi subjek.
- Audio tidak clipping dan loudness sesuai target.
- Loop animasi tidak melompat.
- Warna brand dan logo benar.
- File final dapat didecode penuh.

Mode render kode dapat digabung dengan klip generatif, tetapi semua materi tetap dinormalisasi ke mezzanine yang sama sebelum stitching.
