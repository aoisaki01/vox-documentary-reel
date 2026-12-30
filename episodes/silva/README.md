# Kasus Silva · Selisih sepuluh hari

[Putar film 48 detik](Silva_10_Hari.mp4) · [Subtitle Indonesia](Silva_10_Hari.srt) · [After Effects 2024](Silva_10_Hari.aep)

Kapan unggahan itu beredar? Kapan sidang pertamanya? Film membandingkan 12 dan 22 Desember 2026 untuk menguji klaim vonis dalam perkara kematian Silva. Paparan dibatasi sampai pembacaan dakwaan. Tidak ada kesimpulan mengenai kesalahan terdakwa atau hasil akhir persidangan.

## Caption untuk unggahan

Kabar vonis kasus Silva muncul sepuluh hari sebelum sidang pertama. Bagaimana urutannya? Simpan dua tanggal ini. Kalau kabar serupa masuk ke grupmu, cek tanggal dan sumbernya sebelum ikut menyebarkan.

Ikuti ixtaworks untuk cerita berikutnya.

## Catatan redaksi

- [detikJatim, 27 November 2026](https://www.detik.com/jatim/berita/d-8772887/detik-detik-silva-siswi-sman-7-malang-tewas-usai-diduga-dikeroyok) melaporkan usia Silva, penjemputan sekitar pukul 19.30 dan dugaan pengeroyokan pada 25 November berdasarkan keterangan penyidik.
- [detikJatim, laporan sidang ketiga](https://www.detik.com/jatim/hukum-dan-kriminal/d-8816220/sidang-ketiga-pembunuhan-silva-masih-tertutup-ibunda-harap-terbuka) mencatat kapan keluarga mendapat kabar soal rumah sakit.
- [Pemeriksaan fakta MAFINDO](https://turnbackhoax.id/articles/37833-salah-pelaku-pembunuhan-silva-divonis-mati-pada-desember-2026) mencatat unggahan Facebook 12 Desember 2026. Tampilan ponsel merupakan rekonstruksi dengan ringkasan klaim palsu. [Klinik Hoaks Kota Mojokerto](https://klinikhoaks.mojokertokota.go.id/post/tersangka-pembunuhan-silva-divonis-mati-pada-desember-2026-6b2621de5a1a4) juga membantah kabar tersebut.
- [ANTARA Jawa Timur, 22 Desember 2026](https://jatim.antaranews.com/berita/1133315/empat-anak-didakwa-pembunuhan-berencana-perkara-silva) melaporkan empat anak menghadapi dakwaan termasuk pembunuhan berencana di PN Surabaya.
- Seluruh lokasi adalah ilustrasi generatif. Wajah, akun dan identitas anak yang berhadapan dengan hukum tidak ditampilkan. Musik instrumental orisinal dibuat dengan Sound. Sulih suara sintetis berbahasa Indonesia memakai Ardi Neural. Cek ketentuan penggunaan suara dan font untuk distribusi komersial.

## Penyuntingan

Buka komposisi Main. Sepuluh bagian gambar ada di Film. Subtitle ID bisa diaktifkan lewat ikon mata. Audio memakai assets/Recut.wav. Untuk mengganti musik tersedia assets/voice.wav dan assets/score.wav. Efek gerak dan judul utama dirender dalam footage. AE memakai MP4 final dengan audio bawaannya dimatikan agar repo ringan. Untuk master lokal, ganti sumber visual dengan assets/Film.mp4 setelah render ulang.

## Render ulang dari folder ini

Gunakan Python 3.12, FFmpeg dengan NVENC, OpenGL dan dependensi di root repo. Buat folder qa sebelum QA. Sumber gambar dan suara tersedia di assets. Tidak perlu menghasilkan ulang suara untuk render.

~~~powershell
New-Item -Force -Type Directory qa
python ../../scripts/diorama3d/render_pipeline.py render 0 1440 Film
python ../../scripts/diorama3d/render_pipeline.py release --audio assets/Recut.wav --out Silva_10_Hari.mp4 --bitrate-k 2810
python ../../scripts/diorama3d/render_pipeline.py check --mp4 Silva_10_Hari.mp4
~~~

Jika naskah berubah, sesuaikan durasi di src/mix.py, subtitle di src/pack.py dan adegan di src/shots.py. src/voice.py memerlukan edge-tts dan koneksi layanan. src/mix.py memerlukan soundfile, numpy dan scipy. Jalankan src/pack.py untuk menyiapkan ulang subtitle dan Build_Silva.jsx. Skrip JSX membangun ulang proyek di sesi AE kosong. Salin proyek lebih dulu untuk menjaga perubahan manual.
