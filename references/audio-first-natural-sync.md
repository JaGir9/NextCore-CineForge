# Audio-First Natural Sync dan Voice Bible

## Tujuan

Modul ini adalah rekomendasi default untuk video yang mempunyai narator,
dialog karakter, nyanyian, atau suara yang harus selaras dengan ekspresi dan
gerakan bibir. Prinsipnya:

> **Suara dikunci dan dibuat lebih dulu, video menyesuaikan suara, lalu
> editing memotong klip agar semuanya pas, natural, dan selaras.**

Jangan membuat video dialog lebih dulu lalu memaksa voice-over masuk ke
durasi yang sudah terlanjur jadi. Cara itu membuat dialog terburu-buru,
jeda hilang, ekspresi tidak mengikuti emosi, dan gerakan bibir mudah tidak
sinkron.

Audio-First Natural Sync digabung dengan Mode Kualitas Maksimal Terarah:
durasi segment menyesuaikan adegan, kompleksitas, dan dialog; target
rata-rata proyek 10–12 detik; segment biasa maksimal 15 detik; segment
rumit lebih pendek; batch maksimal enam klip Muse; dan cadangan generate
ulang awal 25%.

## Kapan wajib dipakai

Gunakan mode ini bila salah satu kondisi berikut ada:

- dua karakter atau lebih mempunyai suara berbeda;
- narator dan karakter sama-sama berbicara;
- bibir karakter terlihat saat berbicara;
- emosi suara menentukan ekspresi wajah dan gerakan tubuh;
- dialog menjadi penggerak cerita, humor, konflik, atau cliffhanger;
- seri/episode berikutnya harus memakai suara karakter yang sama;
- video menyanyi, menari, atau lip-sync mengikuti lagu;
- subtitle harus mengikuti awal dan akhir ucapan secara presisi.

Pengecualian: pemandangan, dokumenter observasional, montase tanpa dialog,
atau narasi yang memang dirancang mengikuti gambar yang sudah ada. Untuk
pengecualian itu, catat alasan visual-first dalam brief. Begitu karakter
mulai berbicara di layar, kembali ke audio-first.

## Urutan produksi wajib

```text
Cerita dan naskah
  -> Voice Bible narator dan setiap karakter
  -> voice-over/dialog per karakter dan per baris
  -> ukur timing, jeda, napas, dan emosi
  -> storyboard, segment, shot, dan rencana durasi mengikuti suara
  -> keyframe dan animatic dengan audio final/semi-final
  -> pilot dialog tersulit
  -> generate segment per batch
  -> potong handle dan sambung mengikuti timeline suara
  -> musik, ambience, SFX, dan subtitle
  -> QC natural, lip-sync, sambungan, dan hasil akhir
```

Suara final atau semi-final harus tersedia sebelum storyboard dikunci.
Suara sementara hanya boleh untuk animatic awal; bila suara final berubah
durasi atau emosinya secara berarti, storyboard dan rencana segment wajib
dihitung ulang sebelum generate berbayar.

## 1. Voice Bible

Setiap narator dan karakter mempunyai kartu identitas suara sendiri. Gunakan
[template Voice Bible](../templates/voice-bible.md). Minimal catat:

- ID karakter dan nama tampil;
- peran suara: narator, tokoh utama, pendukung, antagonis, atau figuran;
- nama/ID suara TTS atau rekaman acuan;
- kesan usia dan jenis suara;
- tinggi-rendah suara, warna suara, dan tingkat kehangatan/ketajaman;
- bahasa, aksen, dialek, dan pengucapan nama/istilah;
- tempo bicara dasar dan rentang tempo emosi;
- rentang emosi yang meyakinkan dan emosi yang harus dihindari;
- kebiasaan bicara, kata khas, jeda khas, dan cara tertawa/terkejut;
- contoh kalimat acuan untuk emosi netral, senang, penasaran, sedih,
  terkejut, dan tegas;
- pengaturan TTS/rekaman yang sama untuk semua episode;
- sumber suara, izin, lisensi, dan batas penggunaan;
- versi Voice Bible dan tanggal dikunci.

Aturan konsistensi:

1. Karakter yang sama selalu memakai suara dasar yang sama.
2. Yang berubah antaradegan adalah emosi, intensitas, tempo, dan jeda,
   bukan identitas suaranya.
3. Narator tidak boleh terdengar seperti salah satu karakter kecuali memang
   dirancang sebagai narator orang pertama.
4. Dua karakter yang sering berbicara bersama harus mudah dibedakan dari
   warna suara, tempo, atau cara bicara, bukan hanya dari subtitle.
5. Untuk Short anak, utamakan satu narator utama dan satu suara karakter.
   Tambahkan karakter berbicara hanya bila cerita benar-benar membutuhkannya.
6. Simpan contoh audio acuan yang disetujui. Episode berikutnya dibandingkan
   dengan contoh itu sebelum produksi.
7. Bila suara diganti, catat sebagai versi baru dan nilai dampaknya terhadap
   episode lama. Jangan mengganti diam-diam di tengah seri.

Voice cloning hanya untuk suara sendiri atau suara yang pemiliknya memberi
izin jelas. Catat izin, wilayah, jangka waktu, media, dan batas komersial.
Jangan meniru suara orang nyata, selebritas, pengisi suara, atau karakter
berhak cipta tanpa dasar hak yang jelas.

## 2. Menulis dialog agar tidak datar

Intonasi natural dimulai dari naskah, bukan hanya dari pilihan suara.
Tulis dialog seperti manusia berbicara:

- gunakan kalimat tanya untuk nada naik dan rasa penasaran;
- gunakan koma dan titik untuk jeda napas;
- gunakan kalimat pendek untuk terkejut, takut, atau bersemangat;
- gunakan kata reaksi secukupnya, misalnya “hmm”, “wah”, atau
  “pelan-pelan”, bila sesuai karakter;
- hindari kalimat penjelasan panjang yang tidak akan diucapkan manusia;
- beri subteks: karakter dapat terdengar tenang padahal menahan marah;
- jangan membuat semua karakter memakai pola kalimat yang sama;
- baca dialog keras-keras atau dengarkan hasil TTS sebelum storyboard.

Setiap baris diberi label:

```text
ID: D-014
Pembicara: HAMSTER
Emosi: penasaran
Intensitas: 3/5
Teks: “Kira-kira, telur merah ini isinya apa, ya?”
Jeda sebelum: 0,30 detik
Jeda sesudah: 0,45 detik
Bibir terlihat: ya
Shot: S03-CU01
```

Keterangan pengarah seperti `[hangat, mengajak]` atau `[terkejut dan
senang]` tidak dibacakan. Keterangan itu dipakai untuk memilih suara,
menulis ulang kalimat, mengatur tempo, dan menentukan jeda.

Emosi ekstrem seperti menangis sungguhan, tertawa panjang, berteriak marah,
atau berbisik sangat dramatis harus diuji per baris. Bila TTS tidak
meyakinkan, sederhanakan emosi, pecah baris, gunakan reaksi visual, atau
ganti suara. Jangan mengklaim natural hanya dari nama suara atau pengaturan
tempo; hasil dengar dan QC yang menentukan.

## 3. Membuat voice-over per karakter dan per baris

1. Buat dialog setiap karakter sebagai file/stem terpisah.
2. Buat setiap baris penting terpisah agar satu kalimat dapat diganti tanpa
   membuat ulang seluruh scene.
3. Pertahankan sample rate, format, dan level dasar yang sama.
4. Jangan menempelkan musik ke file dialog.
5. Simpan versi terpilih dan versi cadangan dengan ID stabil.
6. Catat teks final persis seperti yang diucapkan.
7. Periksa pengucapan nama, angka, istilah, dan bahasa target.
8. Samakan keras suara berdasarkan persepsi telinga dan meter, bukan hanya
   tinggi gelombang.
9. Beri ruang napas sebelum dan sesudah kalimat penting.
10. Jangan mempercepat dialog secara ekstrem hanya agar muat ke klip.

Audio bawaan hasil generate video tidak dijadikan sumber dialog utama
karena suara tokoh dapat berubah antar-klip, musik dan ambience tercampur,
serta hak penggunaannya belum tentu jelas. Audio bawaan hanya boleh menjadi
referensi ritme atau stem tambahan setelah diaudit.

## 4. Ledger timing dialog

Gunakan [template ledger timing dialog](../templates/dialogue-timing-ledger.md)
dan, bila data tersedia dalam JSON, jalankan
`scripts/plan_voice_timing.py`.

Untuk setiap baris catat:

- ID baris, scene, segment, dan shot;
- pembicara dan ID Voice Bible;
- teks, emosi, dan intensitas;
- waktu mulai dan selesai pada timeline;
- durasi ucapan, jeda sebelum, dan jeda sesudah;
- apakah bibir terlihat;
- ekspresi dan gerakan yang harus terjadi;
- reaksi lawan bicara;
- kebutuhan J-cut, L-cut, voice bridge, atau insert;
- file audio dan versi terpilih;
- status QC pengucapan, intonasi, dan lip-sync.

Timeline suara adalah patokan utama. Storyboard tidak boleh mengubah urutan
atau durasi dialog tanpa memperbarui ledger.

## 5. Storyboard dan segment mengikuti suara

Bagi timeline menjadi scene, segment generate, dan shot/cut:

- **Scene:** satu lokasi/waktu atau satu perubahan dramatik besar.
- **Segment:** satu unit generate video, umumnya mengikuti Mode Kualitas
  Maksimal Terarah.
- **Shot/cut:** satu sudut kamera atau reaksi di dalam segment/timeline.

Aturan shot dialog:

1. Satu shot utama hanya satu pembicara.
2. Karakter yang tidak berbicara bereaksi, mendengarkan, atau melakukan
   aksi kecil yang termotivasi.
3. Dialog panjang dipecah menjadi pembicara, reaksi pendengar, insert
   benda, over-shoulder, atau shot lebar.
4. Close-up dialog dibuat lebih pendek daripada segment normal.
5. Ekspresi berubah pada kata atau jeda yang tepat, bukan sebelum suara
   memberi alasan.
6. Arah pandangan pembicara mengarah ke lawan bicara atau benda yang
   dibicarakan.
7. Gerakan tangan dan tubuh mendukung kata penting, bukan bergerak acak
   sepanjang kalimat.
8. Bila karakter berjalan sambil berbicara, skala dan perspektif tetap
   mengikuti aturan kontinuitas skala.
9. Narator tidak terlihat tidak memerlukan lip-sync, tetapi visual harus
   menunjukkan hal yang sedang dijelaskan pada waktu yang tepat.
10. Suara karakter dari luar layar harus mempunyai alasan ruang yang jelas.

Contoh pembagian:

| Waktu | Suara | Visual |
|---:|---|---|
| 0–3 detik | Narator memperkenalkan tiga telur | Shot lebar hamster dan telur |
| 3–6 detik | Hamster bertanya dengan penasaran | Close-up hamster, mulut bergerak |
| 6–8 detik | Narator mengajak membuka telur merah | Kamera mendekat ke telur merah |
| 8–9 detik | Bunyi ketukan dan pop | Telur terbuka |
| 9–12 detik | Hamster terkejut menemukan mobil | Reaksi hamster dan mobil terlihat |
| 12–14 detik | Narator menegaskan warna merah | Teks warna dan hamster tersenyum |

## 6. Handle, pemotongan, dan penyambungan

Setiap segment dirancang dengan handle sekitar 0,5–1 detik di awal dan
akhir bila backend dan durasi memungkinkan. Handle adalah cadangan untuk
memilih titik potong, bukan bagian yang wajib tampil.

Aturan editing:

- Potong pada jeda bicara, napas, kedipan, gerakan, perubahan ekspresi,
  bunyi efek, atau beat musik.
- Jangan memotong di tengah kata atau suku kata penting.
- Bila klip terlalu panjang, potong handle dan bagian diam yang tidak
  mempunyai fungsi.
- Bila klip terlalu pendek, tambahkan reaksi, insert, shot lebar, atau
  jeda visual yang termotivasi.
- Jangan memperlambat wajah berbicara secara ekstrem karena gerakan bibir
  menjadi tidak natural.
- Perubahan kecepatan kecil hanya untuk shot non-dialog atau gerakan yang
  tetap terlihat wajar setelah QC.
- Gunakan J-cut bila suara scene berikutnya mulai sedikit sebelum gambar
  berganti.
- Gunakan L-cut bila suara sebelumnya berlanjut sebentar setelah gambar
  berganti ke reaksi atau benda.
- Gunakan voice bridge bila narasi menyambung beberapa visual.
- Pertahankan room tone/ambience agar potongan dialog tidak terdengar
  seperti berasal dari ruang berbeda.
- Buang frame duplikat pada sambungan keyframe bersama.

Bila satu segment gagal lip-sync, jangan membuang seluruh video. Perbaiki
segment itu, ganti sudut, gunakan reaksi pendengar, atau pecah dialog
menjadi shot yang lebih pendek.

## 7. Prompt video untuk dialog

Prompt segment dialog harus menyebut:

- siapa yang berbicara dan siapa yang diam;
- teks atau ringkasan ucapan bila backend membutuhkannya;
- emosi dan intensitas;
- kapan mulut mulai dan berhenti bergerak;
- ekspresi sebelum, selama, dan sesudah kalimat;
- arah pandangan dan lawan bicara;
- gerakan tubuh yang sinkron dengan kata penting;
- keadaan awal dan akhir segment;
- larangan karakter lain ikut menggerakkan mulut;
- apakah audio backend dipakai, dimatikan, atau hanya referensi.

Contoh arahan:

```text
Hamster menatap telur merah dengan penasaran. Mulutnya bergerak berbicara
selama tiga detik, lalu berhenti. Ia tersenyum terkejut saat telur terbuka.
Narator tidak terlihat. Tidak ada karakter lain yang berbicara.
```

Bila backend mendukung audio-driven lip-sync, masukkan file dialog final
dan referensi karakter sesuai batas backend. Bila tidak mendukung, prompt
hanya mengarahkan gerakan mulut secara umum; sinkronisasi presisi tetap
harus dibuktikan lewat pilot dan QC. Jangan mengklaim lip-sync per suku
kata sempurna tanpa melihat hasil.

## 8. Musik, SFX, dan subtitle

- Musik dirancang sebelum produksi, disesuaikan per adegan, lalu dipotong
  dan di-ducking saat penggabungan.
- Dialog adalah acuan volume utama.
- Musik turun sesaat sebelum dialog mulai, stabil selama dialog, lalu naik
  perlahan pada jeda.
- SFX ditempatkan tepat pada impact frame atau aksi penyebabnya.
- Subtitle mulai dekat dengan awal ucapan dan berakhir setelah ucapan
  selesai dengan ruang baca yang cukup.
- Bila dialog melintasi cut, subtitle dapat bertahan selama tidak
  membingungkan.
- Nama pembicara pada subtitle hanya bila konteks visual tidak cukup.

Detail volume, ducking, dan loudness mengikuti
[audio, dialog, dan subtitle](audio-dialogue-subtitles.md).

## 9. Pilot dialog tersulit

Sebelum produksi penuh, uji segment yang paling berisiko:

- close-up karakter berbicara paling lama;
- dua karakter bergantian berbicara;
- emosi berubah di tengah kalimat;
- karakter berbicara sambil bergerak;
- tangan memegang properti saat dialog;
- sambungan ke scene berikutnya.

Pilot lulus bila suara mudah dibedakan, intonasi sesuai, mulut mengikuti
awal-akhir kalimat, ekspresi masuk akal, karakter lain tidak ikut
berbicara, dan sambungan tidak terasa dipotong paksa.

Bila pilot gagal, ubah satu variabel setiap percobaan: pendekkan dialog,
ganti sudut, kurangi gerakan, pecah shot, perketat keyframe, atau ganti
suara. Maksimal tiga percobaan untuk shot yang sama sebelum desain shot
diubah.

## 10. QC natural dan lip-sync

Periksa dengan empat cara:

1. tonton kecepatan normal dengan suara;
2. tonton tanpa suara untuk ekspresi dan gerakan;
3. dengarkan audio saja untuk intonasi dan jeda;
4. periksa lambat atau frame rapat pada close-up bibir.

Blocker:

- suara karakter tertukar atau berubah identitas;
- intonasi datar/robotik pada baris emosi penting;
- pengucapan nama/istilah salah;
- mulut bergerak sebelum atau lama sesudah suara;
- mulut berhenti di tengah kalimat;
- karakter yang diam ikut menggerakkan mulut;
- ekspresi berlawanan dengan emosi suara;
- dialog terpotong di tengah kata;
- volume antar-karakter melompat tidak wajar;
- musik menutupi kata;
- subtitle tidak mengikuti pembicara;
- sambungan scene membuat posisi, skala, atau benda ambigu.

Skor tinggi tidak mengalahkan blocker. Segment yang gagal diperbaiki,
diganti shot reaksi, atau digenerate ulang.

## 11. Batas yang dinyatakan jujur

Audio-First Natural Sync memberi peluang hasil paling natural, tetapi bukan
jaminan lip-sync sempurna. Hasil akhir bergantung pada kualitas suara,
naskah, backend video, dukungan referensi/audio, kompleksitas shot, dan QC.

Kartun/hewan dengan mulut sederhana biasanya lebih mudah terlihat natural.
Manusia realistis close-up lebih sulit karena bibir, gigi, mata, dan
ekspresi kecil mudah terlihat tidak sinkron. Untuk manusia realistis,
gunakan dialog lebih pendek, pilot close-up, reaksi pendengar, dan sudut
alternatif lebih sering.

## Checklist

- [ ] Voice Bible narator dan setiap karakter dikunci.
- [ ] Dialog ditulis seperti ucapan manusia dan diberi emosi/intensitas.
- [ ] Voice-over dibuat per karakter dan per baris sebelum video.
- [ ] Timing, jeda, dan napas diukur dalam ledger.
- [ ] Storyboard dan segment mengikuti timeline suara.
- [ ] Satu shot utama hanya satu pembicara.
- [ ] Handle 0,5–1 detik direncanakan bila memungkinkan.
- [ ] Pilot dialog tersulit lulus sebelum batch penuh.
- [ ] Potongan tidak berada di tengah kata.
- [ ] Musik di-ducking dan subtitle mengikuti ucapan.
- [ ] QC suara, ekspresi, bibir, sambungan, dan skala lulus.
- [ ] Segment gagal diperbaiki tanpa membuang seluruh video.

## 12. Multi-bahasa dan mode pemeran

Audio-First berlaku untuk setiap versi bahasa dan setiap mode pemeran:
solo satu karakter, narator saja, narator + karakter, ensemble banyak
karakter, karakter sama dalam banyak bahasa, karakter anak/hewan, dialog
tumpang tindih hanya bila perlu dan jelas, serta nyanyian mengikuti ritme
dan gerakan bibir. Voice Bible dikunci per bahasa × karakter; identitas
karakter dipertahankan lintas bahasa sedangkan aksen dan idiom natural
di setiap bahasa. Naskah dilokalkan seperti penutur asli, bukan
diterjemahkan kata per kata. Suara datar/robotik pada emosi penting
adalah blocker di bahasa apa pun. Routing bahasa, registry, dialek,
RTL/CJK, dan jalur bahasa belum didukung ada di
[Multi-Bahasa Natural Otomatis](multi-language-natural.md).
