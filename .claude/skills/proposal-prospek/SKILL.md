---
name: proposal-prospek
description: Audit kehadiran Google sesebuah bengkel automotif atau bisnes F&B, kemudian hasilkan proposal HTML client-facing dalam gaya jenama IND Agensi untuk closing prospect baru. WAJIB guna skill ini bila IND bagi nama bisnes dengan lokasi dan minta "audit", "semak Google", "check GBP", "check Maps", "buat proposal", atau "nak pitch bengkel ni", walaupun perkataan skill tidak disebut. Skill ini untuk prospect yang belum sign. Untuk klien retainer sedia ada, guna aliran laporan bulanan.
---

# Audit prospect menjadi proposal

Empat fasa: **Sahkan, Kumpul, Analisis, Jana.** Jangan langkau fasa. Kegagalan yang paling biasa dalam kerja ini ialah terus melompat ke penulisan proposal sebelum ada data sebenar di tangan, dan hasilnya ialah dokumen berisi angka rekaan yang memalukan IND di depan klien.

## Fasa 1: Sahkan input

Yang wajib ada sebelum mula:

- Nama bisnes
- Lokasi, contohnya Skudai, Johor Bahru, Batu Pahat
- Kategori: bengkel automotif atau F&B. Kalau F&B, tanya sub-jenis, sama ada restoran, kedai kopi, food truck atau lain-lain.

Kalau mana-mana satu tiada, tanya IND. Jangan teka dari nama bisnes.

Sahkan juga ini prospect, bukan klien retainer. Kalau IND cakap "laporan bulan ni" atau sebut nombor siri laporan, itu kerja retainer, bukan skill ini.

Kemudian tulis senarai semak audit ikut kategori, secara ringkas, sebelum kumpul data:

**Bengkel automotif:** ketepatan kategori GBP (bengkel am, spesialis tayar, aircond dan sebagainya), jam operasi terutama Sabtu dan Ahad sebab ramai bengkel tutup dan yang buka jadi kelebihan jelas, rating, jumlah review, kelengkapan foto.

**F&B:** ketepatan kategori (restoran lawan kedai kopi lawan food truck), jam operasi waktu puncak, bilangan dan kualiti foto terutama menu dan makanan, rating, jumlah review.

## Fasa 2: Kumpul data

Baca `skrip/README.md` untuk pilihan sumber. Ikut turutan ini.

1. **Cuba Places API dahulu.** Semak sama ada `GOOGLE_PLACES_API_KEY` wujud. Kalau ada:

   ```bash
   python3 skrip/places.py "{nama bisnes} {lokasi}" --json keluaran/audit-mentah.json
   python3 skrip/places.py "{kategori generik} {lokasi}" --max 5 --json keluaran/pesaing-mentah.json
   ```

   Carian kedua itu yang mendedahkan pesaing, contohnya "bengkel kereta Skudai" atau "restoran mamak Batu Pahat".

2. **Kalau tiada kunci API,** minta IND tampal data secara manual. Beritahu terus apa yang diperlukan, jangan minta sikit-sikit berulang kali. Senarai penuh ada dalam `skrip/README.md`.

3. **Jangan** ambil rating atau jumlah review dari WebSearch atau WebFetch. Kedua-duanya tidak boleh dipercayai untuk data ini.

Untuk tinjauan pesaing yang lebih luas, panggil subagent `peninjau-pesaing`.

Kalau carian langsung tidak jumpa bisnes tersebut, jangan anggap ini kegagalan. Ini finding yang paling kuat sekali, iaitu bisnes itu tiada kehadiran asas di Google Maps. Proposal terus jadi lebih mudah untuk ditutup.

## Fasa 3: Analisis

Bandingkan bisnes sasaran dengan pesaing teratas pada empat perkara: rating, jumlah review, kelengkapan profil iaitu jam operasi dan foto, dan sama ada ia langsung muncul dalam carian kategori.

Pilih dua atau tiga jurang yang paling ketara. Bukan semua jurang. Proposal yang senaraikan sepuluh masalah membuatkan pemilik bisnes rasa kalah, bukan rasa ingin membeli.

Kemudian buka `memori/pakej.md` dan padankan jurang tadi dengan pakej. Peraturan padanan ada dalam fail itu. Kalau harga sesuatu pakej masih bertanda TODO, jangan reka harga. Tulis skop sahaja dan beritahu IND supaya isi harga sendiri sebelum menghantar.

## Fasa 4: Jana dokumen

Baca `memori/jenama.md` untuk warna dan nada. Salin `templat/proposal.html` dan ganti setiap token.

Struktur yang templat itu sudah tetapkan:

1. **Apa yang kami jumpa.** Dua atau tiga finding. Setiap finding mesti ada baris sumber. Contoh yang betul: "Bengkel anda tidak muncul untuk carian bengkel tayar Skudai. Tiga bengkel lain muncul dahulu."
2. **Apa kesannya.** Terjemah finding kepada kerugian berkemungkinan. Guna bahasa konservatif. Jangan tulis "anda rugi RM8,000 sebulan" sebab angka itu tidak wujud di mana-mana.
3. **Cadangan kami.** Pakej yang dipadankan pada Fasa 3, dengan sebab yang terikat terus kepada finding tadi.
4. **CTA WhatsApp.**

Simpan sebagai `keluaran/proposal-{nama-bisnes-kebab}-{YYYY-MM-DD}.html`.

Selepas itu, kemas kini `memori/prospek.md` dengan baris baharu untuk prospect ini. Ini bukan pilihan. Tanpa baris itu, IND kehilangan jejak siapa yang sudah dihantar proposal.

## Peraturan yang tidak boleh dilanggar

- Setiap angka dalam dokumen mesti boleh dijejak kepada satu keluaran `places.py` atau satu tampalan manual dari IND. Kalau tidak boleh dijejak, ia tidak masuk ke dalam dokumen.
- Medan yang tiada ditulis "tidak dapat disahkan", bukan dianggar.
- Tiada margin, kos dalaman, atau jam kerja dalam dokumen.
- Semua ayat yang klien baca mesti melalui gaya `humanize-teks-melayu`. Tiada em dash. Tiada frasa klise AI.
- Satu fail HTML tunggal, tiada dependency luar langsung.

## Maklumkan had ini kepada IND dalam respons, bukan dalam HTML

- Places API memberi rating, jumlah review, jam operasi dan foto, tetapi ia tidak mendedahkan segala-galanya dalam dashboard Google Business Profile, contohnya Google Posts dan ruangan Q&A. Audit ini proksi yang kuat, bukan akses penuh.
- Anggaran kerugian bersifat kualitatif. Arin tiada akses kepada Google Analytics atau Search Console bisnes tersebut.
- Kedudukan carian berbeza mengikut lokasi orang yang mencari. Apa yang IND nampak di Skudai mungkin tidak sama dengan apa yang pelanggan nampak di Johor Bahru.
