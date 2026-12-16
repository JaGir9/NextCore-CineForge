# Contoh Laporan QC — Lentera Terakhir

## Ringkasan

- ID proyek: PRJ-001
- Versi yang dinilai: pilot v1
- Status keseluruhan: WARN
- Skor keseluruhan: 89
- Blocker terbuka: 0
- Keputusan: terima pilot, lanjut produksi setelah QC master final

## Lima gerbang

| Gerbang | Status | Skor | Blocker | Catatan |
|---|---|---:|---|---|
| 1. Pra-generate | PASS | 94 | — | Entry/exit state dan dialog valid |
| 2. Keyframe/aset | PASS | 92 | — | Anchor dan keyframe bersama konsisten |
| 3. Klip per shot | PASS | 89 | — | Satu take ditolak dan diganti |
| 4. Sequence/sambungan | PASS | 90 | — | Boundary frames bersih |
| 5. Master final | PENDING | — | — | Menunggu render master dan loudnorm final |

## Skor per scene

| Scene | Identitas/pakaian /25 | Aksi/exit /20 | Gerakan/anatomi /15 | Sambungan /20 | Cahaya/latar /10 | Audio/dialog /10 | Total /100 | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| SC-001 | 23 | 18 | 13 | 19 | 9 | 8 | 90 | PASS |
| SC-002 | 22 | 18 | 12 | 18 | 9 | 9 | 88 | PASS |

## Contact sheet dan boundary frames

| Scene/shot | Contact sheet | Frame sebelum cut | Frame sesudah cut | Hasil |
|---|---|---|---|---|
| SC-001/SH-001 → SH-002 | qc/SC-001-contact-sheet.jpg | KF-002 / frame akhir SH-001 | frame awal SH-002 | Pose dan lentera menyambung |
| SC-001/SH-002 → SC-002/SH-003 | qc/boundary-SC001-SC002.jpg | frame akhir SH-002 | frame awal SH-003 | Posisi pintu dan tangan kanan konsisten |
| SC-002/SH-003 → SH-004 | qc/SC-002-contact-sheet.jpg | frame akhir SH-003 | frame awal SH-004 | Cahaya naik bertahap, tidak melompat |

## Temuan

| Kode | Scene/shot/take | Timestamp | Tingkat | Bukti frame | Masalah | Rute perbaikan | Status |
|---|---|---|---|---|---|---|---|
| CF-ANA-01 | SC-002/SH-003-T01 | 00:12.4 | Blocker | qc/SH-003-T01-12.4.jpg | Jari tambahan terlihat pada gagang lentera | Perbaiki keyframe akhir, generate ulang satu variabel | Tertutup oleh SH-003-T02 |
| CF-LGT-01 | SC-002/SH-004-T01 | 00:16.0 | Warn | qc/SH-004-T01-16.0.jpg | Cahaya amber naik sedikit terlalu cepat | Color match dan kurangi intensitas awal | Tertutup |

## QC otomatis

- Decode penuh: lulus pada rough cut
- Black frame: tidak ditemukan
- Freeze: tidak ditemukan di luar pose akhir yang disengaja
- Silence: tidak ada silence panjang tak disengaja
- Clipping: tidak ditemukan
- Loudness/true peak: menunggu master final
- Durasi audio-video: sama pada rough cut
- Frame duplikat: satu frame boundary dibuang saat editing
- Metadata master: menunggu render final

## Retest

| Kode | Perbaikan | Shot sebelum/sesudah diperiksa | Hasil | Keputusan |
|---|---|---|---|---|
| CF-ANA-01 | SH-003-T02 dengan keyframe genggaman diperbaiki | Ya | Jari normal, lentera tetap di tangan kanan | Terima take |
| CF-LGT-01 | Color match SH-004 | Ya | Transisi cahaya halus | Terima |

## Penerimaan cacat

Tidak ada cacat blocker yang diterima. QC master final masih pending sehingga pilot belum dinyatakan sebagai rilis final.
