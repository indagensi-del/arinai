# Arin

Teras AI untuk IND Agensi. Arin hidup dalam repo ini dan dijalankan melalui Claude Code.

Kepakaran pertama Arin ialah menukar nama sebuah bengkel atau kedai makan menjadi proposal HTML yang siap dihantar kepada pemiliknya melalui WhatsApp.

## Cara guna

Buka Claude Code dalam folder ini, kemudian cakap biasa:

```
audit Bengkel Ali Skudai, bengkel automotif, nak buat proposal
```

Arin akan sahkan input, kumpul data Google, bandingkan dengan pesaing, padankan pakej, dan hasilkan fail HTML dalam `keluaran/`.

## Setup sekali sahaja

Arin perlu kunci Google Places API untuk mengumpul data secara automatik. Tanpa kunci, Arin masih boleh bekerja, cuma anda kena tampal data dari Google Maps secara manual.

```bash
export GOOGLE_PLACES_API_KEY="kunci_anda"
```

Langkah penuh ada dalam `skrip/README.md`.

## Yang perlu anda isi

Tiga perkara masih kosong dan Arin sengaja tidak mengisinya sendiri sebab ia fakta perniagaan anda, bukan sesuatu yang boleh diteka:

| Fail | Yang perlu diisi |
|---|---|
| `memori/pakej.md` | Harga dan skop Tapak dan Pelancaran. Enjin sudah ada, RM600 sebulan. |
| `memori/jenama.md` | Kod warna hex sebenar dan font dari halaman pricing anda. Nilai sekarang cuma anggaran. |
| `templat/proposal.html` | Nombor WhatsApp IND pada token `{{NO_WHATSAPP}}`. |

Selagi harga bertanda TODO, Arin akan tulis skop pakej tanpa harga dan minta anda isi sendiri sebelum hantar. Ia tidak akan reka nombor.

## Struktur

```
CLAUDE.md            teras Arin, dimuatkan setiap sesi
memori/              pengetahuan kekal: jenama, pakej, klien, prospek
templat/             template HTML client-facing
skrip/               pengumpul data Google Places
keluaran/            dokumen siap hantar
.claude/skills/      kepakaran Arin
.claude/agents/      subagent
```

## Peraturan yang Arin tidak akan langgar

Arin tidak mereka angka. Rating, jumlah review, jam operasi dan kedudukan carian mesti datang dari data sebenar. Kalau tidak dapat, ia tulis "tidak dapat disahkan" dan beritahu anda.

Arin juga tidak akan letak margin, kos atau jam kerja dalam apa-apa dokumen yang klien baca, dan semua ayat klien melalui gaya bahasa yang tidak berbunyi macam AI.

## Yang belum ada

Laporan bulanan untuk klien retainer Enjin belum dibina. Struktur `memori/klien.md` sudah sedia untuk itu, jadi kerja seterusnya ialah menambah skill `laporan-retainer` yang membaca snapshot bulan lepas dan menunjukkan pergerakan.
