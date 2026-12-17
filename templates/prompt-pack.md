# Prompt Pack — {{judul}}

Prompt pack adalah terjemahan storyboard ke backend tertentu. Storyboard dan continuity ledger tetap menjadi sumber kebenaran; prompt tidak boleh mengubah cerita diam-diam.

## Informasi backend

- Backend gambar:
- Backend video:
- Model/versi:
- Rasio aspek:
- Durasi segment:
- Dukungan first frame:
- Dukungan last frame:
- Dukungan referensi karakter:
- Dukungan audio/dialog:
- Batas biaya:
- Tanggal parameter diverifikasi:

## Continuity block global

Salin persis ke setiap prompt yang relevan:

```text
Gaya visual:
Pengunci karakter:
Pengunci lokasi:
Pengunci cahaya/warna:
Larangan perubahan:
```

## Segment {{segment_id}}

- Scene:
- Shot:
- Durasi:
- Tujuan:
- Entry state:
- Exit state:
- Transisi masuk:
- Transisi keluar:

### Referensi berurutan

1. Character sheet:
2. Location plate:
3. Prop sheet:
4. First frame:
5. Last frame:

### Prompt gambar/keyframe

```text

```

### Prompt video

```text
Durasi dan rasio:
Karakter dan continuity lock:
Lokasi dan cahaya:
Beat aksi bertimestamp:
Kamera:
Dialog/audio:
Exit state:
Restrictions:
```

### Negative/restrictions

```text
Jangan ubah wajah, rambut, pakaian, jumlah karakter, properti, arah cahaya, atau latar.
Jangan tambahkan teks, watermark, karakter, anggota tubuh, atau benda yang tidak direncanakan.
Setiap benda penting tetap terlihat di posisi dan ukuran yang direncanakan;
tidak ada benda muncul, hilang, berpindah, berubah warna/isi, atau morphing
tanpa sebab yang terlihat. Kaki/tangan menapak dan menyentuh benda dengan
benar; tidak melayang, meluncur, tenggelam, atau menembus benda. Wadah tetap
ada setelah dibuka dan tidak berubah menjadi isinya. Ukuran tubuh asli tokoh
tetap; ukuran terlihat hanya berubah bertahap bila tokoh terlihat mendekat/
menjauh atau kamera zoom secara sebanding. Pada mode bidang terkunci tokoh
tetap pada bidang jarak, posisi kaki, dan ukuran terlihat yang sama terhadap
acuan skala; tidak tiba-tiba membesar di akhir atau saat masuk dari samping.
```

### Preview sebelum generate

- Jumlah gambar:
- Jumlah segment video:
- Perkiraan biaya:
- Referensi yang dikirim:
- Data yang dikirim ke backend:
- Persetujuan pemilik proyek: belum / disetujui

### Hasil

| Take | File | Backend | Skor QC | Blocker | Keputusan |
|---|---|---|---:|---|---|
| T01 |  |  |  |  |  |

## Pemeriksaan prompt

- [ ] Continuity block sama persis
- [ ] Satu aksi utama per shot
- [ ] Satu gerakan kamera utama
- [ ] Entry/exit state eksplisit
- [ ] Dialog sesuai durasi
- [ ] Referensi dan rasio benar
- [ ] Restrictions sesuai risiko nyata
- [ ] Mode skala, bidang jarak, acuan skala, dan jalur gerak eksplisit
- [ ] Biaya dan persetujuan tercatat

## Arahan dialog dan lip-sync

- Pembicara:
- Voice ID:
- Teks/ringkasan ucapan:
- Emosi/intensitas:
- Mulut mulai/berhenti:
- Ekspresi dan gerakan tubuh:
- Karakter yang harus diam:
- Audio backend: dipakai / referensi / dimatikan
- File dialog final untuk audio-driven lip-sync:
