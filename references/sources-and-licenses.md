# Sumber, Lisensi, dan Atribusi

NextCore-CineForge adalah **sintesis orisinal berbahasa Indonesia**. Modul-modulnya ditulis ulang berdasarkan kebutuhan produksi, pengalaman umum pembuatan film, dokumentasi teknis, dan gagasan konseptual dari proyek open-source yang diteliti. Skill ini tidak mengklaim menyalin teks, prompt, gambar, atau script sumber.

Dokumen ini adalah catatan atribusi dan kehati-hatian, bukan nasihat hukum. Lisensi setiap sumber harus diverifikasi lagi pada versi yang benar-benar digunakan.

## 1. Prinsip penggunaan sumber

- Ambil konsep dan pola kerja, lalu tulis ulang secara orisinal.
- Jangan menyalin dokumentasi, rulebook, prompt, contoh, atau script secara massal.
- Audit script pihak ketiga sebelum dijalankan.
- Catat nama proyek, URL, lisensi, tanggal pemeriksaan, dan bagian konsep yang memengaruhi desain.
- Ikuti kewajiban notice/atribusi lisensi yang berlaku.
- Merek, logo, karakter, musik, dan aset visual memiliki hak terpisah dari lisensi kode/dokumentasi.
- Ketentuan backend video, musik, font, dan platform tetap berlaku selain lisensi skill.

## 2. Proyek yang diteliti

| Proyek | Lisensi yang teramati saat riset | Pengaruh konseptual umum |
|---|---|---|
| `sonlovinbot-team/Muse-animated-short-film` | MIT | Pipeline animasi, character sheet, keyframe bersama, match-cut, assembly |
| `masonmosen/muse-video-prompt-skill` | MIT | Prompt terstruktur, segment pendek, ekstraksi frame, kejujuran face-lock |
| `LuoJiangYong/muse-video-skill` | MIT | Kru virtual, storyboard, arahan visual, compiler multi-model |
| `zenstory-ai/drama-skills` | MIT | Pipeline drama/komik bergerak, continuity lock, preview produksi, edit/review |
| `eternityspring/shuohao-skills` | Apache-2.0 | Anchor karakter, art bible, storyboard, quality gate terprogram |
| `lixiaoxiao9888-create/manju-laoli-skill` | MIT | Asset ledger, kontinuitas ruang, QC, adegan bela diri/kultivasi |
| `smixs/visual-skills` | CC-BY-4.0 | Dramaturgi, character anchor, prompt Seedance/Kling/Veo |
| `LearnPrompt/awesome-seedance` | Kode MIT; kurasi konten CC BY 4.0 menurut repo | Pustaka kasus, retest, dan pola prompt berbasis bukti |
| `jnMetaCode/ai-shortfilm-prompts` | MIT | Template genre, eval, kasus kegagalan dan perbaikan |
| `wuwangzhang1216/DirectorSKILL` | MIT | Continuity bible, failure modes, skor QC, repair loop |
| `dexhunter/seedance2-skill` | MIT | Struktur prompt Seedance berdasarkan dokumentasi/kasus resmi |
| `songguoxs/seedance-prompt-skill` | README menyebut MIT; metadata lisensi perlu diverifikasi | Prompt Seedance dan referensi multimodal |
| `doorlessai/stickman-video-director` | MIT | Mode stickman dan render kode deterministik |
| `Vincentwei1021/video-shotcraft` | Apache-2.0 | Video promo programatis dan shot recipes |
| `scenario-labs/skills` | MIT | Identity library, storyboard, komik, dan backend terhubung |
| `shiwano/konte` | MIT | Pengelolaan take, animatic, dependensi aset, review produksi |
| `tianlaiyinge/cinematic-video-master` | MIT | Catatan validasi dan batas penguncian wajah/kamera |
| `UnderleveledBuilder/awesome-short-drama-skills` | CC0-1.0 | Peta ekosistem dan penemuan kandidat |

Daftar ini tidak berarti semua proyek tersebut menjadi dependensi runtime. Sebagian hanya diteliti untuk perbandingan dan tidak dipakai dalam implementasi.

## 3. MIT dan Apache-2.0

Bila kode atau teks berlisensi MIT/Apache-2.0 benar-benar disalin atau diadaptasi:

- sertakan teks lisensi dan notice hak cipta yang diwajibkan;
- untuk Apache-2.0, pertahankan notice dan tandai perubahan penting sesuai lisensi;
- jangan memakai nama/merek penulis untuk mengesankan dukungan resmi;
- catat file asal dan perubahan yang dilakukan.

Sintesis konseptual yang ditulis ulang tetap diberi atribusi sebagai praktik transparansi.

## 4. CC-BY

Materi CC-BY yang diadaptasi harus:

- menyebut kreator/sumber;
- menautkan lisensi;
- menunjukkan bahwa perubahan telah dilakukan;
- tidak mengesankan pemberi lisensi mendukung proyek turunan.

Karena itu, pola dari sumber CC-BY dalam skill ini ditulis sebagai metode orisinal dan sumbernya dicatat di dokumen ini. Bila teks/gambar CC-BY dipakai langsung dalam proyek film, atribusi harus masuk ke kredit film/deskripsi sesuai konteks distribusi.

## 5. Aset dan backend

Lisensi skill tidak otomatis memberi hak atas:

- karakter atau karya berhak cipta;
- musik, suara, font, foto, dan footage;
- output backend dengan syarat komersial tertentu;
- wajah/suara orang nyata;
- merek dan logo;
- data pelatihan atau model pihak ketiga.

Setiap proyek film wajib memiliki daftar aset dan lisensi sendiri.

## 6. Audit script

Sebelum script eksternal dijalankan, periksa:

- akses jaringan;
- pembacaan kredensial/token;
- penulisan/penghapusan file;
- eksekusi subprocess;
- unduhan dependensi;
- pengiriman data proyek ke layanan lain;
- lisensi dependensi.

Script pendukung NextCore-CineForge sebaiknya lokal, deterministik, dan tidak membaca kredensial. Panggilan API berbayar dilakukan melalui jalur yang disetujui pemilik proyek setelah preview biaya.

## 7. Catatan perubahan

Bila sumber baru memengaruhi modul, tambahkan baris ke tabel proyek dan jelaskan pengaruh konseptualnya. Bila lisensi sumber berubah, catatan lama tidak boleh dipakai untuk mengklaim hak atas versi baru.
