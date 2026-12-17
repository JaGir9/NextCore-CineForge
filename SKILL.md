# NextCore CineForge

Gunakan skill ini untuk memproduksi film animasi, komik bergerak, drama
vertikal, video stickman/faceless, edukasi anak/keluarga, drama umum/dewasa,
review, kompilasi bertransformasi, dan video promosi render kode dengan
karakter konsisten, kontinuitas scene kuat, penggabungan rapi, QC yang dapat
diaudit, serta ContentGuard Universal untuk orisinalitas, nilai tambah, hak
sumber, dan keamanan monetisasi.

## Aturan pengendali

- Gunakan Bahasa Indonesia sebagai default untuk arahan, laporan, dan
  persetujuan. Bahasa dialog/narasi mengikuti bahasa target proyek;
  perintah bahasa pengguna dirutekan otomatis oleh Multi-Bahasa Natural
  Otomatis (lihat routing modul).
- Kunci rasio aspek, orientasi, durasi target, gaya visual, dan platform
  tujuan sebelum membuat character sheet atau keyframe.
- Minta persetujuan pada konsep, karakter, storyboard/keyframe, batch
  generate berbayar, dan master akhir. Jangan berhenti pada langkah kecil
  yang tidak mengubah arah, biaya, atau hak penggunaan.
- Jangan mengklaim wajah identik 100%, akses backend tersedia, atau biaya
  pasti tanpa bukti dari alat/backend yang benar-benar dipakai.
- Pisahkan fakta teramati, penilaian visual, metrik otomatis, dan dugaan
  penyebab kegagalan dalam laporan QC.
- Gunakan karakter dan aset orisinal atau yang izinnya jelas. Catat sumber
  musik, suara, font, gambar, dan footage.
- Jangan menaruh password, API key, token sesi, atau data akun privat dalam
  prompt, project JSON, laporan, nama file, atau repository.
- ContentGuard Universal adalah gerbang wajib dari ide sampai pra-upload
  untuk semua audiens dan genre: cegah konten berulang (repetitive content), konten templat/template,
  konten generik/generic, repetitif, duplikat/hampir duplikat,
  reused content, produksi massal, dan konten tanpa nilai tambah/tanpa nilai; audit hak cuplikan/aset,
  keselamatan audiens, kelayakan pengiklan, metadata, pengungkapan AI
  realistis, dan sponsor. Perubahan kosmetik tidak dihitung sebagai nilai
  tambah. Baca [ContentGuard Universal](references/contentguard-universal.md)
  dan [cuplikan, hak, dan nilai tambah](references/clip-source-rights-and-value.md).
- Kealamian visual adalah blocker. Gambar/video tidak boleh ambigu atau
  aneh: benda tidak muncul, hilang, berpindah, berubah ukuran, atau morphing
  tanpa sebab terlihat; tubuh tidak melayang/menembus benda; gerakan dan
  sambungan harus mempunyai sebab-akibat yang jelas. Baca
  [kealamian dan anti-ambiguitas](references/naturalness-anti-ambiguity.md)
  sebelum merancang, membuat, atau memeriksa gambar/keyframe/video.

## Routing modul

- Baca [ContentGuard Universal](references/contentguard-universal.md) untuk
  profil audiens, tes nilai tambah, sidik jari anti-templat, audit channel,
  keselamatan, kelayakan pengiklan, metadata, AI realistis, dan sponsor.
- Baca [cuplikan, hak, dan nilai tambah](references/clip-source-rights-and-value.md)
  bila memakai materi pihak ketiga, musik/cover, dubbing, remix, atau reupload.
- Baca [riset lanskap platform](references/external-landscape-scan.md) sebelum
  konsep dikunci: cari ide/format serupa di platform target dan sosial media
  relevan, analisis kejenuhan serta kemiripan, lalu rancang diferensiasi
  substansial. Bila pencarian tidak tersedia, tandai WARN belum terverifikasi
  dan jangan mengklaim sudah mengecek platform.
- Baca [intake dan mode](references/intake-and-modes.md) untuk memilih mode
  film animasi, komik bergerak, drama vertikal, aksi/kultivasi, stickman,
  promo, atau animatic.
- Baca [pipeline produksi](references/production-pipeline.md) untuk urutan
  kerja, artefak, persetujuan, dan definisi selesai setiap tahap.
- Baca [cerita dan dramaturgi](references/story-dramaturgy.md) untuk logline,
  beat, fungsi shot, dialog, hook, ritme, dan akhir scene.
- Baca [konsistensi karakter](references/character-consistency.md) untuk
  anchor, character sheet, ciri khas, varian pakaian, dan batas face-lock.
- Baca [art dan continuity bible](references/art-continuity-bible.md) untuk
  gaya, lokasi, properti, cahaya, koordinat ruang, dan ledger
  entry-change-exit.
- Baca [storyboard dan keyframe](references/storyboard-keyframes.md) untuk
  segment, cut, blocking, eyeline, keyframe bersama, match-cut, dan handle.
- Baca [Mode Kualitas Maksimal Terarah](references/max-quality-duration-planning.md)
  sebagai default kualitas: durasi segment menyesuaikan jenis adegan,
  kompleksitas, dan dialog secara terarah, bukan random; rata-rata proyek
  10–12 detik, batch dan babak produksi dihitung dengan
  `scripts/plan_duration.py`.
- Baca [prompt compiler](references/prompt-compiler.md) untuk mengubah shot
  card yang sama menjadi prompt Muse Video, Seedance, Kling, Veo, atau
  generator generik.
- Baca [backend dan biaya](references/backends-and-cost.md) sebelum memilih
  layanan, menghitung batch, atau menjanjikan kemampuan generate.
- Baca [generate dan take](references/generation-and-takes.md) untuk pilot,
  penamaan take, retry, snapshot/reference chain, dan keputusan terima.
- Baca [stitching dan editing](references/stitching-editing.md) untuk
  normalisasi mezzanine, transisi, hard cut, crossfade, J/L cut, dan EDL.
- Baca [QC lima gerbang](references/qc-five-gates.md) untuk pemeriksaan
  pra-generate, keyframe, klip, sambungan, hasil akhir, skor, dan blocker.
- Baca [kealamian dan anti-ambiguitas](references/naturalness-anti-ambiguity.md)
  untuk permanensi benda, kontak fisik, sebab-akibat gerakan, set terkunci,
  contact sheet rapat, klasifikasi keanehan, dan tangga perbaikannya.
- Baca [kontinuitas skala dan perspektif](references/scale-perspective-continuity.md)
  untuk aturan skala: ukuran tubuh asli tetap, ukuran terlihat mengikuti
  jarak kamera, mode bidang terkunci, perspektif bergerak, scale bible, dan
  blocker tokoh tiba-tiba membesar/mengecil.
- Baca [Audio-First Natural Sync](references/audio-first-natural-sync.md)
  sebagai default narator/dialog/lip-sync: Voice Bible tiap karakter,
  voice-over dibuat sebelum video, timing dialog menjadi patokan storyboard
  dan segment, handle dipotong mengikuti suara, serta QC intonasi dan bibir.
- Baca [Multi-Bahasa Natural Otomatis](references/multi-language-natural.md)
  bila pengguna menyebut bahasa target atau meminta banyak versi bahasa:
  registry 25 bahasa voice-over Muse, routing otomatis, default dialek,
  lokalisasi natural bukan kata per kata, Voice Bible per bahasa ×
  karakter, mode pemeran solo/narator/ensemble/nyanyian, kamus
  pengucapan, RTL Arab/Ibrani, subtitle CJK, jalur bahasa belum
  didukung tanpa ganti diam-diam, dan QC native-like. Rencanakan versi
  dengan `scripts/plan_language_versions.py`,
  [brief versi bahasa](templates/language-version-brief.md), dan
  [kamus pengucapan](templates/pronunciation-lexicon.md).
- Baca [audio, dialog, dan subtitle](references/audio-dialogue-subtitles.md)
  untuk stem, ambience, peta musik per adegan, volume musik, ducking,
  loudness, dan subtitle.
- Baca [kegagalan dan perbaikan](references/failure-repair.md) untuk kode
  kegagalan, tangga perbaikan, dan kapan shot harus dirancang ulang.
- Baca [aksi dan kultivasi](references/combat-cultivation.md) untuk
  pertarungan, jurus, senjata, dampak, dan kontinuitas cedera.
- Baca [mode render kode](references/code-rendered-modes.md) untuk stickman,
  faceless, motion comic, dan promo produk tanpa model video generatif.
- Baca [penyerahan platform](references/delivery-platforms.md) untuk master,
  rasio, subtitle, loudness, thumbnail, dan varian distribusi.
- Baca [sumber dan lisensi](references/sources-and-licenses.md) bila
  menanyakan asal metode, atribusi, atau batas penggunaan ulang.

## Alur wajib

1. Buat atau baca brief proyek dengan
   [template project brief](templates/project-brief.md). Catat tujuan,
   audiens, genre, durasi, rasio, gaya, bahasa target dan versi bahasa,
   mode pemeran, backend yang tersedia,
   anggaran generate, platform, tujuan monetisasi, dan sumber materi.
   Jalankan intake ContentGuard dan tulis nilai baru yang diterima penonton.
   Bila target platform diketahui dan pencarian tersedia, lakukan riset
   lanskap eksternal dengan [template riset platform](templates/external-landscape-scan.md)
   sebelum konsep dikunci: kueri judul/hook, topik bahasa audiens dan Inggris,
   mekanisme/format, serta variasi sinonim; analisis sekitar 10–20 hasil
   paling relevan dan catat pola jenuh serta diferensiasinya.
2. Inisialisasi proyek dengan
   `python3 ~/workspace/custom-skills/nextcore_cineforge/scripts/init_project.py <folder-proyek> --title "<judul>"`
   bila proyek belum memiliki struktur dan `project.json`.
3. Kunci cerita dan daftar scene. Setiap scene memiliki fungsi dramatik,
   keadaan masuk, perubahan, keadaan keluar, dan transisi berikutnya.
   Catat sidik jari konten di
   [ledger sidik jari](templates/content-fingerprint-ledger.md), bandingkan
   dengan video channel sendiri dan sampel eksternal paling mirip, lalu
   luluskan lima tes nilai tambah. Audit semua
   cuplikan/aset pihak ketiga di
   [ledger sumber dan hak](templates/source-rights-ledger.md) sebelum produksi.
4. Bila ada bahasa target atau banyak versi bahasa, jalankan
   `scripts/plan_language_versions.py`, isi brief versi bahasa dan kamus
   pengucapan setiap versi, dan cek registry dukungan suara saat
   produksi. Bahasa belum didukung diberi tahu dan jalur alternatifnya
   dipilih pengguna, bukan diganti diam-diam.
5. Buat [character bible](templates/character-bible.md),
   [Voice Bible](templates/voice-bible.md) untuk narator dan setiap karakter,
   dan [continuity ledger](templates/continuity-ledger.md), termasuk scale bible:
   ukuran tubuh asli, bidang jarak, acuan skala, posisi kaki, jalur gerak,
   dan mode bidang terkunci/perspektif bergerak. Setujui anchor karakter
   sebelum storyboard final.
6. Untuk narator/dialog/lip-sync, buat voice-over per karakter dan per baris
   lebih dulu, ukur timingnya di
   [ledger timing dialog](templates/dialogue-timing-ledger.md), dan jalankan
   `scripts/plan_voice_timing.py` bila datanya JSON. Buat
   [storyboard](templates/storyboard.md),
   [shot card](templates/shot-card.md), dan
   [rencana durasi](templates/duration-plan.md) mengikuti timeline suara.
   Gunakan Mode Kualitas
   Maksimal Terarah sebagai default: segment menyesuaikan adegan, rata-rata
   proyek 10–12 detik, segment biasa maksimal 15 detik, cut 2–5 detik, satu
   aksi utama dan satu gerakan kamera utama per shot. Jalankan
   `scripts/plan_duration.py` untuk alokasi total, batch, babak 1–3 menit,
   dan cadangan generate ulang 25%.
7. Rancang keyframe bersama. Bila scene berlanjut langsung, frame akhir
   scene N dan frame awal scene N+1 berasal dari file yang sama.
8. Jalankan Gerbang A dan B sebelum memakai kredit video. Perbaiki naskah,
   aset, storyboard, dan keyframe yang gagal lebih dulu.
9. Uji scene/dialog tersulit sebagai pilot: misalnya close-up dialog, dua
   karakter bergantian berbicara, emosi berubah, tangan memegang properti,
   gerakan cepat, dan sambungan ke scene berikut.
10. Kompilasi [prompt pack](templates/prompt-pack.md) untuk backend terpilih.
   Tampilkan jumlah generate dan estimasi biaya sebelum batch berbayar.
11. Generate segment per batch rencana durasi, QC batch itu sebelum lanjut,
    catat setiap take di [take log](templates/take-log.md), dan jangan
    menimpa take lama.
12. QC setiap klip dengan frame awal, 10%, 25%, 50%, 75%, 90%, frame akhir,
    titik aksi, dan boundary sambungan. Untuk video pendek, edukasi anak,
    drama, dan scene berproperti penting, tambahkan contact sheet rapat
    minimal 2 frame per detik dan periksa permanensi setiap benda penting
    antarframe. Gunakan laporan per scene.
13. Normalisasi take terpilih ke mezzanine yang sama: resolusi, CFR,
    timebase, pixel format, color space, timestamp, dan audio 48 kHz.
14. Susun [edit decision list](templates/edit-decision-list.json), potong
    handle mengikuti timeline suara pada jeda/gerakan/ekspresi (bukan tengah
    kata), pilih transisi berdasarkan hubungan scene, lalu rakit assembly awal.
15. QC sambungan dan urutan scene. Periksa identitas, pakaian, properti,
    cahaya, arah gerak, eyeline, ritme, dialog, ambience, dan frame duplikat.
16. Selesaikan audio stems berdasarkan
    [peta musik per adegan](templates/music-cue-sheet.md): musik dirancang
    sebelum produksi, disesuaikan per adegan, lalu dipotong, di-ducking, dan
    disamakan volumenya saat penggabungan. Selesaikan subtitle, loudness,
    dan color finishing.
17. Decode dan tonton master penuh. Ulangi cek lanskap singkat bila tren
    bergerak cepat, produksi lama, atau judul/thumbnail berubah. Jalankan audit pra-upload
    [ContentGuard](templates/contentguard-audit.md) pada video dan channel,
    termasuk audiens, hak, metadata, pengungkapan AI realistis, dan sponsor.
    Gunakan [delivery checklist](templates/delivery-checklist.md) sebelum
    menyatakan film siap upload/selesai.

## Konsistensi karakter dan scene

- Gunakan satu anchor utama per karakter. Tampilan lain mengacu ke anchor,
  bukan dibuat bebas dari deskripsi teks yang berubah-ubah.
- Ulangi identity lock dan continuity lock yang sama persis pada prompt yang
  relevan. Jangan memparafrase ciri khas setiap scene.
- Pakaian boleh berubah hanya sebagai varian yang dicatat. Wajah, rambut,
  bentuk tubuh, dan ciri khas tetap menjadi jangkar.
- Catat posisi kiri-kanan, arah hadap, eyeline, tangan yang memegang
  properti, keadaan pintu/lampu/senjata, cedera, dan perubahan pakaian.
- Re-anchor karakter pada setiap segment dengan sheet/keyframe yang disetujui.
  Snapshot chain boleh membantu, tetapi tidak menggantikan referensi karakter
  dan QC boundary.
- Kurangi jumlah karakter, aksi, dan gerakan kamera bila identitas mulai
  bergeser. Pecah shot sebelum mengulang prompt yang sama berkali-kali.

## Penggabungan scene

- Scene berlanjut langsung memakai hard cut dan match-cut keyframe bersama.
- Pergantian sudut memakai hard cut pada gerakan, kedipan, atau eyeline.
- Perpindahan waktu/lokasi dapat memakai dissolve, fade, atau wipe yang
  dirancang.
- Montase dan aksi memakai hard cut mengikuti beat atau dampak gerakan.
- Dialog dapat memakai J-cut/L-cut dan room tone untuk menjembatani suara.
- Crossfade tidak dipakai menyembunyikan wajah yang berubah karena dapat
  menciptakan ghosting.
- Sediakan handle editing 0,5–1 detik bila backend mendukung, lalu buang
  frame duplikat pada titik sambungan.
- Concat tanpa re-encode hanya bila codec dan parameter stream identik.
  Bila berbeda, normalisasi dan encode terkontrol.

## QC, skor, dan blocker

- Gunakan [template laporan QC](templates/qc-report.md) untuk setiap scene.
- Skor 85–100 lulus, 70–84 diperbaiki lewat edit bila memungkinkan, dan di
  bawah 70 digenerate ulang.
- Blocker mengalahkan skor: wajah berganti, karakter tambahan, jari tambahan
  yang jelas, properti penting muncul/hilang/berpindah/berubah tanpa sebab,
  tokoh tiba-tiba membesar/mengecil tanpa jalur perspektif yang terlihat,
  tubuh melayang atau menembus benda, gerakan tanpa sebab-akibat, dialog
  salah/terpotong, suara karakter tertukar, intonasi datar pada emosi penting,
  bibir tidak mengikuti kalimat, karakter diam ikut menggerakkan mulut,
  teks/watermark mengganggu, sambungan rusak, cuplikan utama tanpa
  dasar hak, kompilasi tanpa nilai tambah, video hampir identik dengan
  sebelumnya, atau metadata/sponsor/AI realistis yang menyesatkan.
- Tonton klip pada kecepatan normal, lambat untuk wajah/tangan, tanpa suara
  untuk visual, dan audio saja untuk dialog/musik.
- Metrik otomatis seperti black/freeze/silence/loudness adalah peringatan,
  bukan pengganti penilaian visual.
- Maksimal tiga percobaan untuk shot yang sama. Ubah satu variabel setiap
  percobaan. Bila tetap gagal, pecah shot, sederhanakan aksi, ubah sudut,
  kurangi karakter, atau perketat first/last frame.

## Script lokal

- `scripts/init_project.py` membuat struktur proyek dan `project.json`.
- `scripts/validate_project.py` memeriksa ID, referensi, urutan, dan
  kontinuitas keadaan.
- `scripts/probe_media.py` merangkum stream media.
- `scripts/extract_qc_frames.py` membuat frame QC dan contact sheet.
- `scripts/qc_media.py` memeriksa decode, black, freeze, silence, loudness,
  true peak, dan selisih durasi audio-video.
- `scripts/normalize_clip.py` membuat mezzanine seragam.
- `scripts/assemble_timeline.py` merakit EDL hard cut dan crossfade.
- `scripts/score_qc.py` menghitung skor berbobot dan blocker override.
- `scripts/plan_language_versions.py` memvalidasi bahasa target terhadap
  registry 25 bahasa, memberi default dialek, arah tulisan, aturan
  subtitle, folder versi, Voice ID per bahasa × karakter, serta WARN dan
  jalur alternatif untuk bahasa belum didukung.
- `scripts/plan_voice_timing.py` menghitung timeline dialog, jeda, handle,
  segment, konsistensi Voice ID, dan risiko lip-sync.
- `scripts/audit_content_similarity.py` membandingkan sidik jari judul,
  hook, masalah, mekanisme, beat, dialog/naskah, visual, audio, dan hasil;
  menandai variasi kosmetik serta file duplikat persis melalui hash.

Script hanya memakai Python standard library dan ffmpeg/ffprobe lokal. Script
tidak mengakses jaringan atau kredensial. Generate eksternal tetap memerlukan
alat, connector, browser, atau akun yang diizinkan secara terpisah.

## Contoh dan skema

- Lihat [contoh proyek pilot](examples/README.md) dan
  [pilot-project.json](examples/pilot-project.json).
- Gunakan [skema project.json](schemas/project.schema.json) sebagai kontrak
  data proyek.
- Contoh storyboard dan laporan QC menunjukkan tingkat detail yang diharapkan
  sebelum produksi penuh.
- Lihat [contoh audit ContentGuard](examples/sample-contentguard-audit.md)
  untuk edukasi anak, drama templat, kompilasi cuplikan, dan review.

## Batas hasil

- Nyatakan backend, jumlah take, skor, blocker, dan bagian yang belum diuji.
- Bedakan animatic, prompt pack, klip hasil generate, assembly awal, dan
  master final.
- Bila backend video tidak tersedia, tawarkan animatic, komik bergerak,
  render kode, atau prompt pack backend lain. Jangan menyatakan film selesai
  hanya karena storyboard atau prompt selesai.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk memeriksa repo skill atau backend, lisensi, dan commit sebelum metode eksternal dipakai atau skill diterbitkan.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Bandingkan dua backend pada shot card pilot yang sama sebelum berkomitmen ke satu layanan. Nilai identitas karakter, sambungan, dan biaya per take yang lolos QC, bukan harga per generate.

- Kunci timing lewat animatic bersuara sebelum generate berbayar. Durasi shot, jeda dialog, dan titik sambungan yang sudah pasti membuat batch generate tidak membuang kredit untuk masalah ritme.

## Audio-First Natural Sync

Untuk narator, dialog karakter, nyanyian, dan lip-sync, suara adalah
patokan produksi. Kunci Voice Bible narator dan setiap karakter, buat
voice-over per karakter/per baris dengan emosi dan intonasi natural, ukur
timing serta jeda, lalu rancang storyboard, segment, shot, ekspresi, dan
gerakan bibir mengikuti suara. Beri handle 0,5–1 detik bila memungkinkan,
potong pada jeda/gerakan/ekspresi, gunakan J-cut/L-cut/voice bridge dan
reaksi pendengar bila perlu, lalu QC suara, bibir, ekspresi, musik, dan
subtitle. Jangan membuat video dialog dulu lalu memaksa voice-over masuk.
Pengecualian visual-first hanya untuk pemandangan/dokumenter/montase tanpa
karakter berbicara dan harus dicatat dalam brief.

## Multi-Bahasa Natural Otomatis

Pengguna cukup menyebut bahasa target, misalnya “buat versi Jepang” atau
“multi-bahasa: Indonesia, Korea, Mandarin”. Agen merutekan perintah itu
otomatis: cek registry 25 bahasa voice-over Muse saat produksi,
lokalisasi naskah seperti penutur asli (bukan kata per kata), kunci Voice
Bible per bahasa × karakter dan kamus pengucapan, pilot baris tersulit,
voice-over per karakter/per baris sebelum video, timing dan subtitle
dihitung per versi, metadata dilokalkan, lalu QC native-like dan
ContentGuard versi bahasa. Mode pemeran mencakup solo satu karakter,
narator saja, narator + karakter, ensemble banyak karakter, karakter
sama dalam banyak bahasa, karakter anak/hewan, dialog tumpang tindih
hanya bila perlu dan jelas, serta nyanyian mengikuti ritme dan bibir.
Suara datar/robotik pada emosi penting adalah blocker. Bahasa yang belum
didukung, misalnya Rusia, tidak diganti diam-diam: beri tahu pengguna dan
tawarkan subtitle bahasa target, rekaman manusia, TTS eksternal, atau
menunggu dukungan. Detailnya ada di
[Multi-Bahasa Natural Otomatis](references/multi-language-natural.md).
