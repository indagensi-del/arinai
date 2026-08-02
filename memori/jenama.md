# Jenama IND Agensi

## Konsep visual

Estetik resit atau chit bengkel. Rasa macam invois yang baru keluar dari pencetak di kaunter bengkel: kertas kasar, garis perforated di tepi, cop getah yang dicap serong.

## Warna

> **Status: anggaran, belum disahkan.** Nilai hex di bawah dipadankan dari penerangan jenama, bukan dari fail sumber. Kalau IND ada halaman pricing asal (Tapak/Enjin/Pelancaran), muat naik dan Arin akan ganti nilai ini dengan hex sebenar.

| Peranan | Nama | Hex (anggaran) |
|---|---|---|
| Utama | Hijau pain gelap | `#14532D` |
| Aksen | Amber signage | `#D97706` |
| Latar | Putih kertas | `#FAF7F0` |
| Teks badan | Arang | `#1C1917` |
| Garis halus | Kelabu kertas | `#D6D3D1` |

## Tipografi

- **Heading:** font display geometric. Dalam HTML tanpa dependency luar, guna stack sistem: `ui-sans-serif, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` dengan `letter-spacing` ketat dan huruf besar.
- **Butiran resit:** monospace, `ui-monospace, "SF Mono", "Cascadia Mono", Menlo, Consolas, monospace`. Ini yang bagi rasa resit sebenar.

## Peraturan teknikal dokumen client-facing

- Satu fail HTML tunggal. Tiada dependency luar, tiada CDN, tiada library JS luar, tiada font yang dimuat turun dari internet.
- Mesti boleh dicetak elok pada A4 dan mesti kelihatan betul pada telefon, sebab kebanyakan klien buka melalui WhatsApp.
- CTA ialah butang WhatsApp.

## Nada penulisan

Terus terang, macam orang bengkel bercakap dengan tuan bengkel. Bukan bahasa korporat. Bukan bahasa AI.

Elakkan sepenuhnya: em dash, "selain itu", "secara keseluruhan", "penting untuk diingat", "dalam era digital ini", "solusi menyeluruh", "mari kita".

Guna skill `humanize-teks-melayu` untuk semua ayat yang klien akan baca.
