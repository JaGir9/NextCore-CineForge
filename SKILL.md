# NextCore CineForge

Gunakan skill ini untuk memproduksi film animasi, komik bergerak, drama
vertikal, video stickman/faceless, dan video promosi render kode dengan
karakter konsisten, kontinuitas scene kuat, penggabungan rapi, dan QC yang
dapat diaudit.

## Aturan pengendali

- Gunakan Bahasa Indonesia sebagai default untuk arahan, dialog, laporan,
  dan persetujuan, kecuali brief proyek menentukan bahasa lain.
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
- Kealamian visual adalah blocker. Gambar/video tidak boleh ambigu atau
  aneh: benda tidak muncul, hilang, berpindah, berubah ukuran, atau morphing
  tanpa sebab terlihat; tubuh tidak melayang/menembus benda; gerakan dan
  sambungan harus mempunyai sebab-akibat yang jelas. Baca
  [kealamian dan anti-ambiguitas](references/naturalness-anti-ambiguity.md)
  sebelum merancang, membuat, atau memeriksa gambar/keyframe/video.

## Routing modul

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
- Baca [audio, dialog, dan subtitle](references/audio-dialogue-subtitles.md)
  untuk stem, voice-over, ambience, musik, ducking, loudness, dan subtitle.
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
   penonton, durasi, rasio, gaya, bahasa, backend yang tersedia, anggaran
   generate, dan platform tujuan.
2. Inisialisasi proyek dengan
   `python3 ~/workspace/custom-skills/nextcore_cineforge/scripts/init_project.py <folder-proyek> --title "<judul>"`
   bila proyek belum memiliki struktur dan `project.json`.
3. Kunci cerita dan daftar scene. Setiap scene memiliki fungsi dramatik,
   keadaan masuk, perubahan, keadaan keluar, dan transisi berikutnya.
4. Buat [character bible](templates/character-bible.md) dan
   [continuity ledger](templates/continuity-ledger.md). Setujui anchor
   karakter sebelum storyboard final.
5. Buat [storyboard](templates/storyboard.md) dan
   [shot card](templates/shot-card.md). Segment generate umumnya 5–15 detik,
   cut 2–5 detik, satu aksi utama dan satu gerakan kamera utama per shot.
6. Rancang keyframe bersama. Bila scene berlanjut langsung, frame akhir
   scene N dan frame awal scene N+1 berasal dari file yang sama.
7. Jalankan Gerbang A dan B sebelum memakai kredit video. Perbaiki naskah,
   aset, storyboard, dan keyframe yang gagal lebih dulu.
8. Uji scene tersulit sebagai pilot: misalnya close-up dialog, dua karakter,
   tangan memegang properti, gerakan cepat, dan sambungan ke scene berikut.
9. Kompilasi [prompt pack](templates/prompt-pack.md) untuk backend terpilih.
   Tampilkan jumlah generate dan estimasi biaya sebelum batch berbayar.
10. Generate segment, catat setiap take di
    [take log](templates/take-log.md), dan jangan menimpa take lama.
11. QC setiap klip dengan frame awal, 10%, 25%, 50%, 75%, 90%, frame akhir,
    titik aksi, dan boundary sambungan. Untuk video pendek, edukasi anak,
    drama, dan scene berproperti penting, tambahkan contact sheet rapat
    minimal 2 frame per detik dan periksa permanensi setiap benda penting
    antarframe. Gunakan laporan per scene.
12. Normalisasi take terpilih ke mezzanine yang sama: resolusi, CFR,
    timebase, pixel format, color space, timestamp, dan audio 48 kHz.
13. Susun [edit decision list](templates/edit-decision-list.json), pilih
    transisi berdasarkan hubungan scene, lalu rakit assembly awal.
14. QC sambungan dan urutan scene. Periksa identitas, pakaian, properti,
    cahaya, arah gerak, eyeline, ritme, dialog, ambience, dan frame duplikat.
15. Selesaikan audio stems, subtitle, loudness, dan color finishing.
16. Decode dan tonton master penuh. Gunakan
    [delivery checklist](templates/delivery-checklist.md) sebelum menyatakan
    film selesai.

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
  tubuh melayang atau menembus benda, gerakan tanpa sebab-akibat, dialog
  salah, teks/watermark mengganggu, atau sambungan rusak.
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
