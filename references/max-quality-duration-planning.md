# Mode Kualitas Maksimal Terarah dan Perencana Durasi

Mode ini adalah rekomendasi default untuk hasil paling bagus, natural,
konsisten, dan terkendali. Durasi **menyesuaikan adegan secara terarah**,
bukan random dan bukan semua segment dipaksakan memakai durasi maksimum
backend.

## Prinsip

1. Kunci durasi total sebelum storyboard final.
2. Sutradara/agen membagi cerita menjadi scene, segment generate, dan cut.
3. Setiap segment mempunyai satu aksi utama, satu gerakan kamera utama,
   keadaan masuk, perubahan, dan keadaan keluar.
4. Durasi dipilih dari jenis adegan, kompleksitas, dialog, emosi, kamera,
   musik, dan transisi.
5. Perencana menghitung total, rata-rata, batch, babak produksi, dan cadangan
   generate ulang secara deterministik.
6. Segment panjang hanya dipakai bila adegannya sederhana dan stabil.
7. Pilot scene tersulit dan QC setiap batch mendahului produksi massal.

## Matriks durasi kualitas

| Jenis adegan | Rentang | Target awal |
|---|---:|---:|
| Reaksi, insert benda, transisi | 4–6 detik | 5 detik |
| Aksi cepat atau pertarungan | 5–8 detik | 6,5 detik |
| Tangan memegang properti | 5–8 detik | 7 detik |
| Dialog close-up atau emosi penting | 6–10 detik | 8 detik |
| Adegan normal satu aksi utama | 8–12 detik | 10 detik |
| Percakapan sederhana satu lokasi | 10–15 detik | 12 detik |
| Suasana, perjalanan, establishing | 12–20 detik | 15–16 detik |
| Establishing sangat sederhana | 15–30 detik | 20 detik, pengecualian |

Target rata-rata proyek adalah **10–12 detik per segment**. Rata-rata ini
bukan berarti semua segment 10–12 detik; segment rumit tetap lebih pendek dan
segment tenang boleh lebih panjang.

Cut di dalam segment umumnya 2–5 detik. Segment adalah satu kali generate;
scene dapat terdiri dari banyak segment, dan segment dapat berisi beberapa
cut bila backend mendukung kontrol multi-shot yang cukup.

## Mengapa bukan semua 30 detik

Segment yang terlalu panjang memberi lebih banyak ruang bagi wajah, pakaian,
tangan, properti, skala, dialog, dan arah gerak untuk berubah. Segment yang
terlalu pendek terus-menerus juga buruk: sambungan terlalu banyak, ritme
terpotong, dan kuota habis untuk handle serta pengulangan konteks.

Titik kualitas terbaik biasanya berada di sekitar 10 detik per beat, dengan
penyesuaian per adegan. Durasi 20–30 detik hanya untuk establishing,
pemandangan, perjalanan, atau suasana yang sangat sederhana, stabil, dan
tidak bergantung pada dialog/gerakan rumit.

## Profil backend

Capability backend harus diverifikasi ulang pada saat produksi karena kuota,
wilayah, dan batas layanan dapat berubah.

Profil awal Muse Video 2 dalam perencana:

- segment 4–30 detik, durasi bawaan sekitar 10 detik;
- maksimal 6 klip per pesan/permintaan dalam alur Muse;
- Mode Kualitas Maksimal tetap membatasi segment biasa sampai 15 detik;
- 15–20 detik hanya untuk adegan tenang/sederhana;
- di atas 20 detik adalah pengecualian establishing sangat sederhana.

Profil generik memakai segment 5–15 detik. Backend lain harus diberi profil
berdasarkan capability aktifnya, bukan diasumsikan sama.

## Dialog

Durasi dialog dihitung dari jumlah kata, tempo bicara, jeda antarucapan, dan
ruang reaksi. Titik awal perencana adalah 135 kata per menit, tetapi dialog
penting tetap harus dibaca keras atau diuji dengan voice-over sementara.

Bila dialog tidak muat dalam batas kualitas segment:

- pecah menjadi shot-reverse-shot;
- pindahkan sebagian informasi ke reaksi, insert, atau voice-over;
- kurangi kata tanpa menghilangkan makna;
- jangan memaksa satu segment panjang hanya agar semua dialog masuk.

## Alokasi ke target total

Perencana menerima JSON berisi target dan daftar segment. Setiap segment
dapat mencatat:

- `id` dan `scene_id`;
- `kind`: reaction, insert, transition, action, combat, hand_prop,
  dialogue_closeup, emotion, normal, conversation, ambience, travel,
  establishing, atau establishing_simple;
- `complexity`: low, normal, atau high;
- `desired_seconds`, `min_seconds`, dan `max_seconds` bila sutradara sudah
  menentukan;
- `dialogue`, `dialogue_words`, `dialogue_turns`, atau `dialogue_seconds`.

Script `scripts/plan_duration.py` kemudian:

1. memberi rekomendasi durasi per segment;
2. menyesuaikan segment fleksibel lebih dulu agar total tepat;
3. mempertahankan segment rumit tetap pendek;
4. memberi peringatan segment di atas 15 dan 20 detik;
5. membagi produksi menjadi batch dan babak 1–3 menit;
6. menghitung permintaan minimum dan cadangan generate ulang.

Contoh:

```bash
python3 scripts/plan_duration.py rencana-durasi.json \
  --json-output rencana-durasi-hasil.json \
  --markdown-output rencana-durasi-hasil.md
```

Estimasi awal tanpa storyboard:

```bash
python3 scripts/plan_duration.py --target-minutes 30 --mode quality
```

Estimasi tanpa storyboard bukan rencana final. Jumlah segment sebenarnya baru
diketahui setelah naskah, dialog, dan scene dibagi.

## Contoh video 30 menit

Dengan rata-rata kualitas 10–12 detik, video 30 menit memerlukan sekitar
**150–180 segment**, belum termasuk generate ulang. Cadangan awal Mode
Kualitas Maksimal adalah 25% segment/durasi untuk take gagal dan revisi.

Produksi dibagi menjadi babak sekitar 1–3 menit. Setiap batch berisi maksimal
6 klip untuk profil Muse, lalu QC sebelum batch berikutnya. Jangan
menggenerate seluruh 30 menit sebelum pilot scene tersulit dan babak pertama
lulus QC.

## Gerbang kualitas

Rencana durasi belum layak produksi bila:

- total storyboard tidak sesuai target;
- dialog tidak muat atau harus dibaca terlalu cepat;
- rata-rata segment jauh di luar 10–12 detik tanpa alasan;
- banyak segment di atas 15 detik berisi aksi/dialog rumit;
- lebih dari 80% segment sama panjang sehingga ritme terasa datar;
- tidak ada cadangan generate ulang;
- batch berikutnya direncanakan sebelum QC batch sebelumnya;
- capability dan kuota backend aktif belum diperiksa.

Gunakan [template rencana durasi](../templates/duration-plan.md) dan
[contoh input JSON](../examples/sample-duration-plan.json).
