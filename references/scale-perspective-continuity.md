# Kontinuitas Skala dan Perspektif

Modul ini melengkapi kealamian dan anti-ambiguitas. Masalah yang dicegah:
tokoh tiba-tiba menjadi besar/kecil antar-klip, masuk dari samping sudah
berukuran raksasa, atau membesar padahal properti dan latar tidak berubah.

Prinsip utamanya:

> **Ukuran tubuh asli tokoh tetap. Ukuran terlihat di layar berubah karena
> jarak tokoh dari kamera, lensa/zoom, atau framing — dan perubahan itu harus
> mempunyai sebab yang terlihat.**

Tokoh yang jauh terlihat kecil. Saat berjalan mendekat, ia membesar perlahan
dan terus-menerus, kakinya tampak makin turun di frame, dan hubungan ukurannya
dengan benda di bidang jarak yang sama tetap masuk akal. Ia tidak melompat
menjadi besar pada cut berikutnya.

## Dua mode yang diizinkan

### Mode A — Bidang terkunci

Tokoh tetap pada bidang jarak dan ukuran terlihat yang sama dari awal sampai
akhir. Ia boleh bergerak kiri-kanan, berbalik, duduk, atau berinteraksi selama
jaraknya ke kamera tidak berubah berarti.

Mode ini adalah **default paling aman** untuk:

- edukasi anak dan mainan;
- set sederhana dengan beberapa properti penting;
- video pendek hasil generate yang rawan morphing;
- adegan yang memerlukan perbandingan ukuran tokoh-properti yang stabil.

Contoh: hamster tetap seukuran tertentu terhadap telur dan mainan dari
pembuka sampai penutup. Penutup tidak boleh menampilkan hamster jauh lebih
besar sementara mobil, bebek, dan pesawat tetap sama.

### Mode B — Perspektif bergerak

Tokoh berubah ukuran terlihat karena benar-benar mendekat atau menjauh.
Syaratnya:

- jalur gerak terlihat atau sangat jelas dari blocking;
- perubahan ukuran bertahap, bukan lompatan;
- posisi kaki dan garis lantai berubah selaras dengan jarak;
- benda di bidang yang sama memberi acuan skala yang konsisten;
- kamera diam, atau gerakan/zoom kamera dirancang dan memengaruhi seluruh
  frame secara sebanding;
- frame akhir dan awal antar-segment menyambung pada skala yang sama.

Mode ini cocok untuk drama/film ketika kedatangan tokoh memang bagian dari
cerita. Jangan memakainya hanya untuk menambal hasil generate yang ukurannya
berubah sendiri.

## Scale bible wajib

Sebelum storyboard final, catat untuk setiap tokoh dan properti penting:

| Bidang | Contoh isi |
|---|---|
| ID tokoh/properti | CHR-001, PRP-001 |
| Ukuran tubuh asli relatif | hamster kira-kira setinggi telur |
| Bidang jarak | belakang, tengah, depan |
| Ukuran terlihat target | tinggi tokoh sebagai proporsi frame |
| Acuan skala | pintu, kursi, telur, mobil mainan, meja |
| Posisi kaki/garis lantai | titik kontak pada bidang itu |
| Jalur gerak | tetap, kiri-kanan, mendekat, menjauh |
| Kamera | terkunci, pan, dolly, zoom, cut ke angle lain |
| Ukuran masuk/keluar shot | ukuran terlihat pada frame pertama dan terakhir |

Angka proporsi frame adalah alat produksi, bukan hukum universal. Yang wajib
adalah hubungan relatifnya konsisten dan dapat diperiksa pada keyframe.

## Aturan perspektif

- Bergerak kiri-kanan pada jarak yang sama: ukuran terlihat tetap sama.
- Mendekat ke kamera: ukuran terlihat membesar bertahap dan kaki tampak
  bergerak turun di frame.
- Menjauh dari kamera: ukuran terlihat mengecil bertahap dan kaki tampak
  bergerak naik menuju garis horizon.
- Zoom/dolly kamera: tokoh, properti, dan latar dalam frame membesar atau
  mengecil secara sebanding sesuai bidangnya; bukan hanya tokoh yang berubah.
- Cut ke close-up boleh membuat tokoh lebih besar, tetapi harus terbaca
  sebagai perubahan shot yang disengaja. Properti penting tidak boleh hilang
  lalu kembali dengan skala yang bertentangan tanpa jembatan ruang.
- Tokoh yang masuk dari samping pada bidang yang sama harus masuk dengan
  ukuran bidang itu. Ia tidak boleh tiba-tiba raksasa kecuali ia memang
  berada jauh lebih dekat ke kamera dan posisi kakinya membuktikan hal itu.
- Bayangan, fokus, dan oklusi mengikuti bidang jarak. Tokoh depan dapat
  menutupi properti belakang; tokoh belakang tidak menutupi benda depan secara
  mustahil.

## Perancangan shot

Shot card wajib menyebut:

- mode skala: bidang terkunci atau perspektif bergerak;
- bidang jarak awal dan akhir;
- acuan skala yang selalu terlihat;
- jalur gerak dan titik kontak kaki;
- gerakan kamera;
- ukuran terlihat awal/akhir;
- larangan spesifik, misalnya “hamster tetap setinggi telur; kamera dan
  framing terkunci; tidak membesar di penutup”.

Prompt yang hanya berkata “natural size” tidak cukup. Tulis hubungan konkret:
“tokoh tetap pada bidang tengah, tingginya sama dengan telur di sampingnya,
bergerak hanya kiri-kanan, kamera tidak zoom, properti tidak berubah ukuran.”

## QC skala

Periksa pada contact sheet rapat dan boundary sambungan:

1. Bandingkan tinggi tokoh dengan minimal satu acuan skala di bidang yang sama.
2. Bandingkan frame terakhir klip sebelumnya dengan frame pertama klip
   berikutnya: ukuran, posisi kaki, framing, dan ukuran properti.
3. Periksa apakah perubahan ukuran terjadi bertahap mengikuti jalur gerak.
4. Periksa apakah properti/latar ikut berubah bila penyebabnya zoom kamera.
5. Periksa masuk/keluar frame: ukuran saat pertama terlihat harus sesuai
   bidang jaraknya.
6. Tonton kecepatan normal. Bila penonton biasa bertanya “kok tiba-tiba
   besar?”, statusnya FAIL walaupun ada penjelasan teknis sesudahnya.

Sebagai alarm internal, perubahan tinggi terlihat yang besar antar-cut tanpa
cut close-up yang jelas, jalur mendekat, atau perubahan framing sebanding
harus ditandai blocker dan diperiksa manual. Jangan memakai satu persentase
kaku untuk semua gaya; keputusan akhir adalah kejelasan sebab visualnya.

## Blocker skala

- tokoh membesar/mengecil tiba-tiba antar-frame atau antar-klip;
- tokoh masuk dari samping jauh lebih besar padahal properti/latar tetap;
- hanya tokoh yang membesar sementara kamera dan semua benda lain diam;
- kaki tidak bergerak turun/naik selaras dengan perubahan jarak;
- tokoh dan properti di bidang yang sama bertukar hubungan ukuran;
- close-up dipakai menyembunyikan lompatan skala lalu kembali ke wide shot
  yang bertentangan;
- framing makin dekat antar-klip tanpa rencana sehingga set terasa menyusut.

## Perbaikan

Urutan perbaikan:

1. pilih take dengan skala benar;
2. trim sebelum lompatan bila cerita tetap utuh;
3. generate ulang segment dengan mode bidang terkunci dan acuan skala jelas;
4. kunci first/last frame pada ukuran dan posisi kaki yang sama;
5. sederhanakan gerak menjadi kiri-kanan pada satu bidang;
6. buat ulang rangkaian bila framing dan skala sudah bergeser di banyak klip.

Jangan menambal lompatan skala dengan crossfade, zoom digital mendadak, atau
penjelasan “ia mendekat” bila jalur mendekat dan perubahan properti/kaki
tidak terlihat.
