# Backend, Capability, Biaya, dan Gerbang Wilayah

## Tujuan

Modul ini mencegah proyek berhenti di tengah karena backend tidak tersedia, fitur tidak didukung, kuota habis, atau biaya membengkak. Setiap backend dinilai berdasarkan capability nyata pada saat produksi, bukan berdasarkan klaim umum.

## Aturan

1. Periksa ketersediaan wilayah, akun, kuota, dan metode pembayaran sebelum menjanjikan generate.
2. Jangan menganggap semua backend mendukung first frame, last frame, referensi karakter, multi-shot, audio, atau durasi yang sama.
3. Batch berbayar hanya berjalan setelah pratinjau jumlah, isi, referensi, parameter, dan estimasi biaya disetujui.
4. Pisahkan biaya gambar, video, suara, musik, upscale, interpolasi, penyimpanan, dan retry.
5. Sediakan backend cadangan atau jalur praproduksi bila backend utama terblokir.
6. Pilot scene tersulit dilakukan sebelum batch besar.
7. Retry dibatasi maksimal tiga percobaan per shot. Biaya retry masuk anggaran sejak awal.
8. Jangan memakai akun, API key, atau kredensial pengguna di luar jalur resmi yang disetujui.
9. Catat syarat platform tentang wajah realistis, suara, musik, merek, dan konten yang dilarang.
10. Bila capability berubah, compile ulang prompt dan uji pilot baru.

## Matriks capability

Untuk setiap backend, catat:

| Capability | Yang diperiksa |
|---|---|
| Ketersediaan | Wilayah, akun, kuota, antrean, dan batas penggunaan |
| Durasi | Minimum, maksimum, dan pilihan durasi segment |
| Rasio/resolusi | 16:9, 9:16, 1:1, resolusi, dan upscale |
| Referensi | Jumlah gambar/video/audio dan peran referensi |
| Frame control | First frame, last frame, keyframe tengah, snapshot |
| Multi-shot | Dukungan cut dalam satu generate dan kontrol timing |
| Karakter | Character reference, identity library, model khusus |
| Audio | Dialog, lip-sync, ambience, musik, dan bahasa |
| Teks | Kemampuan render teks/logo yang terbaca |
| Ekspor | Format, fps, codec, watermark, dan lisensi hasil |
| Biaya | Harga per generate/detik, retry, upscale, dan penyimpanan |

## Pilihan jalur

### Muse Video

Cocok bila akses tersedia dan alur Muse-native diinginkan. Periksa pembatasan wilayah, batas segment, snapshot continuation, referensi, dan kekuatan face-lock. Bila terblokir, skill tetap dapat menyiapkan praproduksi dan prompt pack.

Profil awal Muse Video 2 untuk perencana durasi adalah segment 4–30 detik,
durasi bawaan sekitar 10 detik, dan maksimal 6 klip per pesan/permintaan
dalam alur Muse. Capability dan kuota aktif tetap wajib diverifikasi ulang.
Mode Kualitas Maksimal tidak memakai 30 detik sebagai default: rata-rata
proyek 10–12 detik, segment biasa maksimal 15 detik, dan durasi di atas
20 detik hanya pengecualian establishing sangat sederhana.

### Seedance

Cocok untuk referensi multimodal dan segment multi-shot bila fitur aktif mendukung. Periksa batas referensi, durasi, aturan wajah, bahasa dialog, dan biaya per segment.

### Kling

Cocok untuk kontrol subjek, gerakan, dan kamera. Periksa dukungan referensi elemen, dialog, durasi, dan konsistensi karakter pada pilot.

### Veo / Google Flow

Cocok untuk prompt sinematik, bahan referensi, dan audio bila tersedia. Periksa akses akun/wilayah, kuota, durasi, frame control, dan biaya.

### Render kode / lokal

Cocok untuk stickman, motion graphics, promo, dan animatic final sederhana. Konsistensi aset tinggi dan biaya generate rendah, tetapi gaya visual dan akting terbatas. Bila memakai model lokal, periksa GPU, VRAM, lisensi model, dan waktu render.

### Layanan identitas khusus

Cocok bila konsistensi karakter adalah prioritas tertinggi dan anggaran tersedia. Periksa biaya pelatihan/penyimpanan identitas, hak pakai, privasi, dan ketergantungan vendor.

## Estimasi biaya

Anggaran dihitung dengan rumus kerja:

`total = aset gambar + keyframe + pilot + segment video + retry + audio + musik + upscale + ekspor/penyimpanan`

Untuk setiap batch, tampilkan:

- jumlah item;
- durasi total;
- backend dan parameter;
- harga satuan yang diketahui;
- jumlah retry yang dianggarkan;
- total perkiraan;
- hal yang belum termasuk;
- titik berhenti bila biaya melewati batas.

Harga yang belum terverifikasi harus ditandai sebagai perkiraan, bukan fakta.

## Gerbang keputusan

1. **Gerbang wilayah/akun:** backend dapat dipakai secara sah oleh pengguna.
2. **Gerbang capability:** fitur yang dibutuhkan storyboard tersedia.
3. **Gerbang pilot:** scene tersulit menghasilkan konsistensi yang dapat diterima.
4. **Gerbang biaya:** batch dan retry masuk anggaran.
5. **Gerbang lisensi:** aset, suara, musik, dan hasil generate boleh dipakai untuk tujuan proyek.

Bila satu gerbang gagal, pilihannya adalah menyederhanakan shot, mengganti backend, memakai animatic/render kode, menunda generate, atau meminta persetujuan biaya tambahan.

## Mode kualitas dan hemat

Mode Kualitas Maksimal Terarah adalah default rekomendasi. Mode hemat hanya
dipilih bila kuota/biaya lebih penting daripada konsistensi maksimum, dengan
trade-off dinyatakan kepada pemilik proyek.

- Buat keyframe dan animatic sebelum video.
- Uji satu segment tersulit.
- Gunakan segment lebih pendek untuk shot berisiko.
- Hindari upscale sebelum take diterima.
- Gunakan voice-over sementara untuk timing.
- Jangan generate variasi yang tidak mempunyai kriteria pemilihan.
- Berhenti setelah tiga retry dan ubah strategi.

## Checklist backend dan biaya

- [ ] Wilayah dan akun terverifikasi.
- [ ] Capability aktif dicatat.
- [ ] Backend cadangan tersedia.
- [ ] Pilot scene tersulit direncanakan.
- [ ] Estimasi biaya dan retry disetujui.
- [ ] Lisensi aset dan hasil diperiksa.
- [ ] Batas berhenti biaya jelas.
- [ ] Prompt pack sesuai backend.
- [ ] Jalur praproduksi tersedia bila generate terblokir.

## Output

Keluarannya adalah keputusan backend, matriks capability, estimasi biaya, batas retry, rencana pilot, backend cadangan, dan catatan lisensi. Tidak ada batch berbayar yang berjalan tanpa persetujuan eksplisit.
