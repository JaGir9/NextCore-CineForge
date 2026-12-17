# NextCore CineForge

**AI Film Production, Continuity, ContentGuard & QC Engine**

Versi **1.6.0**

NextCore CineForge adalah skill produksi film AI berbahasa Indonesia untuk
film animasi, komik bergerak, drama vertikal, video stickman/faceless, dan
video promosi render kode. Skill ini menggabungkan penyutradaraan, penguncian
karakter, storyboard, keyframe bersama, prompt multi-backend, manajemen take,
penggabungan scene, QC lima gerbang, penyelesaian audio/subtitle, dan
penyerahan platform, serta ContentGuard Universal untuk orisinalitas,
nilai tambah, hak sumber, dan keamanan monetisasi dalam satu alur modular.

Fokus utamanya bukan sekadar menghasilkan klip. Fokusnya adalah membuat
seluruh scene terasa berasal dari film yang sama: wajah, rambut, pakaian,
properti, lokasi, cahaya, arah gerak, suara, dan ritme tetap sinkron dari
frame pertama sampai frame terakhir.

## Prinsip utama

1. **Bahasa Indonesia sebagai default.** Dialog, arahan, laporan, dan
   persetujuan memakai Bahasa Indonesia kecuali proyek menentukan lain.
2. **Karakter dikunci sebelum storyboard.** Anchor wajah/tubuh, character
   sheet, ciri khas, dan varian pakaian disetujui sebelum produksi.
3. **Kontinuitas dirancang, bukan ditambal.** Setiap scene memiliki keadaan
   masuk, perubahan, dan keadaan keluar.
4. **Keyframe bersama untuk match-cut.** Frame akhir scene N menjadi frame
   awal scene N+1 bila kedua scene berlanjut langsung.
5. **Mode Kualitas Maksimal Terarah.** Durasi segment menyesuaikan jenis
   adegan, kompleksitas, dan dialog secara terarah, bukan random. Target
   rata-rata proyek 10–12 detik, segment biasa maksimal 15 detik, cut 2–5
   detik, batch dan babak 1–3 menit dihitung presisi, serta cadangan
   generate ulang 25%.
7. **Multi-Bahasa Natural Otomatis.** Pengguna cukup menyebut bahasa
   target; skill merutekan registry 25 bahasa voice-over Muse, default
   dialek, lokalisasi natural, Voice Bible per bahasa × karakter, mode
   pemeran solo sampai ensemble dan nyanyian, kamus pengucapan, subtitle
   RTL/CJK, metadata lokal, QC native-like, dan jalur bahasa belum
   didukung tanpa ganti diam-diam.
8. **Audio-First Natural Sync.** Voice Bible narator dan setiap karakter
   dikunci, voice-over dibuat per karakter/per baris sebelum video, timing
   dialog menjadi patokan storyboard dan segment, lalu klip diberi handle
   dan dipotong mengikuti suara agar intonasi, ekspresi, gerakan bibir,
   musik, dan subtitle selaras natural.
9. **Handle editing.** Klip direncanakan memiliki cadangan 0,5–1 detik di
   awal dan akhir bila backend mendukung.
10. **QC lima gerbang.** Sebelum generate, keyframe, tiap klip,
   sambungan/urutan scene, dan hasil akhir.
11. **Blocker mengalahkan skor.** Wajah berganti, jari tambahan yang jelas,
   properti penting muncul/hilang/berpindah sendiri, tubuh melayang atau
   menembus benda, dialog salah, atau sambungan rusak wajib diperbaiki
   berapa pun skor totalnya. Modul
   [kealamian dan anti-ambiguitas](references/naturalness-anti-ambiguity.md)
   mewajibkan permanensi benda, kontak fisik benar, sebab-akibat gerakan,
   set terkunci untuk scene berisiko, dan contact sheet rapat minimal
   2 frame per detik untuk video pendek/properti penting.
12. **Biaya dikendalikan.** Jumlah generate dan estimasi biaya ditampilkan
   sebelum batch berbayar.
13. **ContentGuard Universal.** Semua audiens dan genre diperiksa terhadap
    konten berulang/repetitive, templat/template, generik/generic, repetitif,
    duplikat/hampir duplikat, reused content, produksi massal, dan konten
    tanpa nilai tambah/tanpa nilai; hak cuplikan/aset, keselamatan audiens, kelayakan
    pengiklan, metadata, pengungkapan AI realistis, dan sponsor diaudit dari
    ide sampai pra-upload. Sebelum konsep dikunci, ide/format serupa dicari
    di platform target dan sosial media relevan untuk menganalisis kejenuhan
    dan merancang diferensiasi substansial. Perubahan kosmetik tidak dihitung sebagai
    transformasi.
14. **Skala perspektif terkunci.** Ukuran tubuh asli tokoh tetap; ukuran
    terlihat hanya berubah bertahap karena jarak kamera atau framing.
    Edukasi anak/mainan memakai mode bidang terkunci sebagai default.
15. **Musik per adegan.** Musik dirancang sebelum produksi, disesuaikan per
    adegan, lalu dipotong, di-ducking, dan disamakan volumenya saat
    penggabungan agar narasi/dialog tetap jelas.
16. **Backend tidak mengikat proyek.** Storyboard yang sama dapat
    dikompilasi untuk Muse Video, Seedance, Kling, Veo, generator generik,
    animatic, atau render kode.

## Alur produksi

```text
Brief + intake ContentGuard
  -> riset lanskap platform target/sosial media dan analisis kejenuhan
  -> konsep, nilai tambah, sidik jari anti-templat, audit sumber/hak
  -> naskah
  -> character bible + art/continuity bible + Voice Bible
  -> voice-over per karakter/per baris + ledger timing dialog
  -> storyboard mengikuti suara + rencana durasi presisi + keyframe bersama
  -> pilot dialog/scene tersulit
  -> prompt pack per backend
  -> generate segment dan manajemen take
  -> QC tiap klip
  -> normalisasi mezzanine
  -> stitching scene + peta musik/audio stems + subtitle
  -> QC sambungan, skala, dan film penuh
  -> audit ContentGuard pra-upload video + channel
  -> master platform
```

Persetujuan pengguna diminta pada titik yang menentukan hasil atau biaya:
konsep, karakter, storyboard/keyframe, batch generate berbayar, dan master
akhir. Langkah kecil yang tidak mengubah arah tidak perlu berhenti berulang
kali.

## Mode produksi

- **Film animasi / manhwa:** karakter bergaya, keyframe, match-cut, dialog,
  voice-over, dan editing sinematik.
- **Komik bergerak / drama vertikal:** panel atau shot vertikal, ritme cepat,
  subtitle besar, hook awal, dan episode pendek.
- **Aksi dan kultivasi:** blocking pertarungan, koordinat ruang, jurus,
  dampak, senjata, dan kontinuitas cedera/pakaian.
- **Stickman / faceless:** aset berlapis dan render kode untuk konsistensi
  tinggi tanpa kredit model video.
- **Edukasi anak/keluarga:** variasi konsep, keselamatan audiens, skala
  bidang terkunci, musik lembut, dan penetapan made for kids.
- **Review/kompilasi bertransformasi:** ledger sumber/hak, izin/lisensi,
  dan kontribusi asli yang dominan.
- **Promo produk / aplikasi:** motion graphics, screenshot, teks tajam,
  beat sync, dan ekspor yang dapat diedit.
- **Animatic / previsualisasi:** storyboard bergerak, suara sementara, dan
  timing final sebelum generate video mahal.

## Struktur skill

```text
NextCore-CineForge/
|-- SKILL.md
|-- skill.yaml
|-- README.md
|-- NOTICE.md
|-- SECURITY.md
|-- CHANGELOG.md
|-- references/     # modul produksi, kontinuitas, backend, stitching, QC
|-- templates/      # brief, bible, ledger, storyboard, EDL, laporan QC
|-- examples/       # proyek pilot dan contoh laporan
|-- schemas/        # skema project.json
|-- scripts/        # validator, probe, QC, normalisasi, assembly, scoring
`-- tests/          # tes struktur dan script dengan media sintetis
```

## Script lokal

Semua script memakai Python standard library dan `ffmpeg`/`ffprobe` lokal.
Script tidak mengakses jaringan atau kredensial.

```bash
python3 scripts/init_project.py ./proyek-film --title "Judul Film"
python3 scripts/validate_project.py ./proyek-film/project.json
python3 scripts/probe_media.py ./klip/scene-01.mp4
python3 scripts/extract_qc_frames.py ./klip/scene-01.mp4 --output-dir ./qc/scene-01
python3 scripts/qc_media.py ./klip/scene-01.mp4 --json-output ./qc/scene-01.json --markdown-output ./qc/scene-01.md
python3 scripts/normalize_clip.py ./klip/scene-01.mp4 ./mezzanine/scene-01.mp4 --width 1920 --height 1080 --fps 24
python3 scripts/assemble_timeline.py ./edit/timeline.json ./master/film.mp4
python3 scripts/score_qc.py ./qc/scene-01-score.json
python3 scripts/audit_content_similarity.py ./contentguard/fingerprints.json --markdown-output ./contentguard/similarity.md
python3 scripts/plan_duration.py ./rencana-durasi.json --markdown-output ./rencana-durasi-hasil.md
python3 scripts/plan_duration.py --target-minutes 30 --mode quality
python3 scripts/plan_voice_timing.py ./examples/sample-voice-timing.json --markdown-output ./voice-timing.md
python3 scripts/plan_language_versions.py ./examples/sample-multi-language-plan.json --format markdown
```

Gunakan `--help` pada setiap script untuk opsi lengkap.

## QC lima gerbang

| Gerbang | Waktu | Keputusan utama |
|---|---|---|
| A. Pra-generate | Naskah, aset, storyboard | Apakah shot layak memakai kredit? |
| B. Keyframe | Sebelum video | Apakah karakter dan sambungan sudah benar? |
| C. Klip | Setelah tiap generate | Apakah take diterima, diperbaiki, atau diulang? |
| D. Sambungan | Setelah assembly awal | Apakah scene terasa menyambung? |
| E. Final | Master selesai | Apakah file siap diterbitkan? |

Skor scene memakai bobot identitas/pakaian, aksi/keadaan akhir,
gerakan/anatomi, kontinuitas sambungan, cahaya/warna/latar, dan
audio/dialog. Skor 85–100 lulus, 70–84 diperbaiki bila ada jalan edit, dan
di bawah 70 digenerate ulang. Blocker selalu mengalahkan skor.

## Batas yang dinyatakan jujur

Skill ini meningkatkan peluang konsistensi dan menemukan kegagalan lebih
awal, tetapi tidak dapat menjamin wajah identik 100% pada model generatif.
ContentGuard mengurangi risiko templat, reused content, hak, dan monetisasi,
tetapi bukan nasihat hukum dan tidak menjamin platform menerima monetisasi
atau pemegang hak tidak mengajukan klaim.
Skill juga tidak membuka pembatasan wilayah, kuota, atau kebijakan backend.
Bila generate video tidak tersedia, proyek tetap dapat dilanjutkan sebagai
animatic, komik bergerak, render kode, atau prompt pack untuk backend lain.

## Tes

```bash
python3 tests/test_skill_structure.py
python3 -m unittest discover -s tests -v
```

Tes script membuat media sintetis lokal untuk memeriksa probe, ekstraksi
frame, QC teknis, normalisasi, hard cut, dan crossfade.

## Lisensi dan atribusi

Kode dan dokumentasi orisinal NextCore CineForge dirilis dengan lisensi MIT.
Riset desain dan atribusi proyek yang menginspirasi sintesis ini dicatat di
[NOTICE.md](NOTICE.md) dan
[references/sources-and-licenses.md](references/sources-and-licenses.md).

## Audio-First Natural Sync

Untuk narator, dialog karakter, nyanyian, dan lip-sync, urutan defaultnya
adalah Voice Bible -> voice-over per karakter/per baris -> timing dialog ->
storyboard dan segment mengikuti suara -> generate -> potong handle ->
musik/SFX/subtitle -> QC natural dan lip-sync. Video tidak dibuat dulu lalu
dipaksa menerima voice-over. Detailnya ada di
[Audio-First Natural Sync](references/audio-first-natural-sync.md), dengan
[template Voice Bible](templates/voice-bible.md) dan
[ledger timing dialog](templates/dialogue-timing-ledger.md).

## Multi-Bahasa Natural Otomatis

Satu proyek dapat dibuat dalam satu atau banyak bahasa target hanya dari
perintah bahasa, misalnya “buat versi Jepang” atau “multi-bahasa:
Indonesia, Korea, Mandarin”. Registry awalnya 25 bahasa voice-over Muse
per 17 Desember 2026 dan wajib dicek ulang saat produksi. Setiap versi
dilokalkan seperti naskah penutur asli, memakai Voice Bible per bahasa ×
karakter, kamus pengucapan, pilot baris tersulit, timing dan subtitle per
versi (termasuk RTL Arab/Ibrani dan pemotongan frasa CJK), metadata lokal,
QC native-like, dan ContentGuard versi dubbing. Mode pemeran mencakup
solo satu karakter, narator saja, narator + karakter, ensemble, karakter
sama dalam banyak bahasa, karakter anak/hewan, dialog tumpang tindih
hanya bila perlu, dan nyanyian. Bahasa belum didukung seperti Rusia
diberi status WARN dan jalur alternatif, tidak diganti diam-diam.
Detailnya ada di
[Multi-Bahasa Natural Otomatis](references/multi-language-natural.md),
dengan [brief versi bahasa](templates/language-version-brief.md),
[kamus pengucapan](templates/pronunciation-lexicon.md), dan
`scripts/plan_language_versions.py`.
