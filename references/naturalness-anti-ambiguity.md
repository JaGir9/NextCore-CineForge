# Kealamian dan Anti-Ambiguitas Visual

Modul ini wajib dipakai untuk setiap gambar keyframe dan video yang dibuat atau
diperiksa dengan NextCore CineForge. Tujuannya mencegah hasil yang ambigu,
aneh, atau tidak natural: benda muncul/hilang/berpindah sendiri, morphing,
anatomi rusak, gerakan melanggar fisika, dan sambungan yang membuat penonton
bertanya "tadi bendanya di mana?".

Prinsip utamanya: **kealamian adalah blocker, bukan selera**. Hasil yang
cantik tetapi mengandung keanehan yang terlihat penonton biasa tidak boleh
dinyatakan selesai. Perbaiki, generate ulang, atau sederhanakan desainnya.

## Definisi lulus natural

Sebuah gambar/video lulus bila penonton yang tidak tahu proses produksinya
dapat menjawab tanpa ragu:

- siapa/apa subjeknya dan berapa jumlahnya;
- di mana setiap tokoh dan benda penting berada;
- benda apa yang dipegang, dibuka, dimakan, atau dipakai;
- dari mana benda itu datang dan ke mana perginya;
- bagaimana tokoh berpindah tempat;
- bagian tubuh mana yang menyentuh lantai, benda, atau tokoh lain;
- apa yang berubah karena aksi, dan apa yang tetap sama.

Bila satu jawaban harus ditebak karena gambarnya ambigu, statusnya minimal
WARN. Bila keanehannya terlihat pada kecepatan normal, statusnya FAIL.

## Aturan permanensi benda

Benda tidak boleh muncul, hilang, berpindah, berubah ukuran, berubah warna,
atau berubah fungsi tanpa sebab yang terlihat.

- Setiap properti penting dicatat di continuity ledger: ID, posisi awal,
  pemilik/pemegang, keadaan, perubahan yang direncanakan, dan posisi akhir.
- Properti yang akan dipakai harus sudah terlihat sebelum dipakai, atau
  kedatangannya ditunjukkan: dibawa masuk, diambil dari tempatnya, dibuka
  dari wadahnya, atau diberikan tokoh lain.
- Properti yang selesai dipakai tetap berada di tempat terakhirnya, dibawa
  pergi secara terlihat, atau keluar frame karena kamera/tokoh bergerak
  secara masuk akal. Ia tidak lenyap pada cut berikutnya.
- Wadah yang dibuka tetap ada sesudah isinya keluar. Contoh: telur kejutan
  terbuka menjadi dua cangkang yang tetap terlihat; isinya keluar dari telur,
  telur tidak morphing menjadi isi.
- Makanan/minuman berkurang hanya karena dimakan/diminum terlihat. Isi
  mangkuk, gelas, botol, dan piring tidak berubah sendiri antarframe.
- Pintu, jendela, lampu, roda, kendaraan, dan mesin hanya berubah keadaan
  karena aksi atau sebab fisik yang jelas.

### Set terkunci untuk scene berisiko

Bila scene memakai beberapa properti penting dalam satu lokasi, utamakan
**satu lokasi, satu sudut kamera utama, dan framing yang memperlihatkan semua
properti kunci sejak frame pertama sampai terakhir**. Cara ini mencegah benda
terasa muncul hanya karena angle berubah.

- Kurangi properti dekoratif yang tidak berfungsi cerita.
- Kunci posisi relatif properti: kiri/tengah/kanan, depan/belakang, dan
  ukurannya terhadap tokoh.
- Jangan memakai close-up yang mengeluarkan properti penting dari frame lalu
  memunculkannya lagi besar di shot berikutnya tanpa jembatan visual.
- Bila angle harus berubah, tunjukkan hubungan ruangnya lewat establishing
  shot, gerakan kamera kontinu, eyeline, atau match-cut keyframe bersama.

## Aturan tubuh dan kontak fisik

- Jumlah kepala, mata, telinga, lengan, tangan, jari, kaki, ekor, dan sayap
  sesuai desain tokoh pada setiap frame yang terlihat.
- Wajah, pola bulu/rambut, pakaian, dan ukuran tubuh tidak morphing.
- Kaki menapak permukaan dengan berat tubuh yang masuk akal. Tokoh tidak
  melayang, meluncur tanpa langkah, tenggelam ke lantai, atau menembus
  dinding, roda, kursi, meja, dan tokoh lain.
- Tangan yang memegang benda benar-benar menyentuh dan menopangnya. Benda
  tidak melayang di dekat tangan, menembus jari, atau berpindah tangan tanpa
  gerakan serah-terima.
- Gerakan sendi, leher, mulut, dan mata berada dalam rentang natural untuk
  gaya visual proyek. Animasi boleh dilebihkan, tetapi tidak ambigu.
- Bayangan, pantulan, dan arah cahaya mengikuti posisi tokoh/benda.

## Aturan gerakan dan sebab-akibat

Setiap perubahan harus mempunyai sebab yang terlihat:

- Tokoh berpindah tempat dengan berjalan, berlari, melompat, naik kendaraan,
  atau transisi waktu/lokasi yang dirancang. Tidak ada teleportasi diam-diam.
- Roda berputar searah dan secepat langkah/kendaraan yang menggerakkannya.
  Tokoh di roda hamster berada di lengkung bawah, kakinya melangkah menapak
  permukaan dalam, tubuh mengikuti lengkung, lalu melambat bersama roda
  sebelum keluar.
- Benda jatuh karena gravitasi, terdorong, terlepas, atau dijatuhkan; arah
  dan kecepatannya masuk akal.
- Air, api, asap, kain, rambut, dan serbuk/bedding bergerak mengikuti aksi
  yang menyebabkannya, bukan berubah bentuk sendiri.
- Kamera tidak menembus dinding/benda dan tidak mengubah ukuran ruangan
  secara mustahil. Zoom/pan tidak membuat properti bergeser relatif satu
  sama lain.
- Aksi yang sama tidak terulang, terbalik, atau selesai dua kali karena
  sambungan klip.

## Skala dan perspektif

Ukuran tubuh asli tokoh tetap; ukuran terlihat hanya berubah karena jarak
ke kamera, zoom/framing, atau cut yang disengaja. Mode bidang terkunci
adalah default untuk edukasi anak, mainan, dan set berproperti penting.
Mode perspektif bergerak mewajibkan jalur mendekat/menjauh yang terlihat,
perubahan bertahap, posisi kaki selaras, dan acuan skala konsisten. Detail
wajib ada di [kontinuitas skala dan perspektif](scale-perspective-continuity.md).

## Aturan ruang dan sambungan

- Posisi kiri-kanan, arah hadap, eyeline, dan arah gerak konsisten dengan
  sumbu kamera. Tokoh yang berjalan ke kanan tidak tiba-tiba berjalan ke
  kiri tanpa berbalik terlihat atau cut yang jelas.
- Ukuran tokoh terhadap pintu, kursi, kendaraan, dan properti tetap masuk
  akal antarshot.
- Latar tidak berubah menjadi ruangan lain tanpa perpindahan yang jelas.
  Jendela, pintu, logo, tanaman, dan ornamen tidak berpindah sendiri.
- Frame akhir segment N dan frame awal segment N+1 memakai keyframe bersama
  bila aksinya berlanjut langsung.
- Crossfade tidak dipakai menyembunyikan perubahan wajah/benda karena dapat
  menciptakan bayangan ganda yang ambigu.

## Pencegahan sejak desain

Sebelum generate, lakukan audit risiko keanehan:

1. Daftarkan semua tokoh dan properti penting yang harus terlihat.
2. Tulis posisi awal, perubahan, dan posisi akhir masing-masing.
3. Sederhanakan aksi: satu aksi utama, satu gerakan kamera utama, dan
   sesedikit mungkin tokoh/properti yang berinteraksi bersamaan.
4. Hindari tangan memegang benda kecil, banyak tokoh bersentuhan, cermin,
   benda transparan, roda berputar cepat, dan close-up dialog panjang bila
   backend lemah di area itu; bila wajib, jadikan pilot scene tersulit.
5. Tulis restrictions yang spesifik, bukan sekadar "natural". Contoh:
   "mangkuk tetap di kanan bawah pada semua frame; roda solid tidak berubah
   bentuk; kaki menapak; tidak ada benda muncul atau hilang".
6. Kunci first frame dan last frame bila backend mendukung.

## QC kealamian wajib

Selain sampling standar QC lima gerbang, lakukan pemeriksaan berikut:

- **Contact sheet rapat minimal 2 frame per detik** untuk video pendek,
  drama, edukasi anak, dan scene dengan properti penting. Untuk gerakan
  cepat atau kontak fisik rumit, naikkan menjadi 4 frame per detik pada
  bagian berisiko.
- Periksa frame sebelum, saat, dan sesudah setiap aksi penting: mengambil,
  membuka, memakan, masuk/keluar kendaraan atau roda, duduk/berdiri, dan
  berpindah tempat.
- Periksa boundary setiap sambungan: frame terakhir, frame pertama, dan
  sekitar 0,5 detik di kedua sisi cut.
- Tonton kecepatan normal untuk kesan penonton, lambat untuk tangan/kaki/
  properti, tanpa suara untuk visual, dan audio saja untuk dialog.
- Bandingkan properti satu per satu antarframe: ada/tidak ada, posisi,
  ukuran, warna, isi, dan pemegangnya.
- Catat temuan dengan timestamp dan frame bukti. Jangan hanya menulis
  "terlihat aneh" tanpa menunjukkan detik dan bendanya.

## Klasifikasi temuan

### Blocker — wajib diperbaiki

- benda penting muncul, hilang, berpindah, atau berubah ukuran sendiri;
- tokoh tiba-tiba membesar/mengecil atau masuk dari samping raksasa padahal
  properti/latar dan bidang jaraknya tidak berubah;
- wajah/tubuh morphing atau anatomi cacat terlihat;
- kaki/tangan melayang, menembus benda, atau tidak menopang aksi;
- tokoh teleportasi atau arah gerak berubah mustahil;
- roda/kendaraan/mesin bergerak tidak selaras dengan penggeraknya;
- wadah berubah menjadi isinya atau isi muncul tanpa wadah dibuka;
- latar/ruangan berubah sendiri;
- teks acak, watermark, atau benda mustahil mengganggu;
- sambungan membuat penonton kehilangan posisi tokoh/benda.

### Warning — perbaiki bila memungkinkan

- gerakan sedikit kaku tetapi sebab-akibat tetap jelas;
- properti kecil di latar berubah detail tanpa memengaruhi cerita;
- putaran roda terbaca halus tetapi langkah dan kontaknya benar;
- ekspresi kurang hidup tetapi identitas dan aksi jelas.

Warning yang terlihat jelas oleh pemilik proyek pada tontonan normal naik
menjadi blocker untuk proyek itu. Kriteria pemilik proyek tentang natural,
rapi, sinkron, dan tanpa keanehan mengalahkan skor teknis.

## Tangga perbaikan

Perbaiki dengan urutan termurah dan paling aman:

1. **Trim/edit** bagian aneh bila cerita dan sambungan tetap utuh.
2. **Ganti take** yang sudah ada dan lulus QC.
3. **Generate ulang segment** dengan satu variabel diubah: prompt lebih
   spesifik, referensi lebih kuat, atau first/last frame dikunci.
4. **Sederhanakan aksi**: kurangi tokoh, properti, kecepatan, atau kontak
   fisik yang rumit.
5. **Ubah desain scene**: satu lokasi terkunci, framing lebih lebar, angle
   tetap, properti dekoratif dihilangkan, atau aksi dipecah dua shot.
6. **Buat ulang total** bila keanehan menyebar ke banyak adegan; jangan
   menambal hasil yang fondasi kontinuitasnya rusak.

Setiap perbaikan wajib di-retest pada timestamp temuan, frame sebelum dan
sesudahnya, serta boundary sambungan terdekat. Hasil revisi disimpan sebagai
versi baru dan tidak menimpa versi lama tanpa catatan.

## Laporan ke pemilik proyek

Saat menyerahkan hasil, nyatakan dengan jujur:

- pemeriksaan apa yang benar-benar dilakukan;
- keanehan yang ditemukan dan sudah diperbaiki;
- trade-off desain, misalnya framing lebih lebar membuat tokoh lebih kecil;
- bagian yang belum dapat dibuktikan, misalnya intonasi audio bila playback
  tidak dapat didengar penilai;
- cacat tersisa yang hanya boleh diterima bila pemilik proyek menyetujuinya
  secara eksplisit.

Jangan menyatakan "tidak ada keanehan sama sekali" hanya karena generate
berhasil atau contact sheet terlihat bagus sekilas. Klaim harus sebatas bukti
frame, timestamp, dan tontonan yang benar-benar diperiksa.
