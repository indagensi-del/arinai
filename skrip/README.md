# Sumber data audit

Tool `places_search` yang wujud di claude.ai **tidak wujud dalam Claude Code**. Repo ini guna tiga sumber data sebagai ganti, mengikut keutamaan.

## Sumber 1: Google Places API (paling baik)

Data rasmi Google, sama sumber dengan yang Maps guna. Ini yang sepatutnya jadi cara biasa.

**Setup sekali sahaja:**

1. Buka https://console.cloud.google.com/ dan cipta projek.
2. Aktifkan **Places API (New)**.
3. Cipta kunci API di bahagian Credentials.
4. Hadkan kunci kepada Places API sahaja supaya ia tidak boleh disalahguna.

**Guna:**

```bash
export GOOGLE_PLACES_API_KEY="kunci_anda"

# Audit satu bisnes
python3 skrip/places.py "Bengkel Ali Skudai"

# Cari pesaing dalam kategori yang sama
python3 skrip/places.py "bengkel kereta Skudai" --max 5 --json keluaran/pesaing.json
```

**Kos:** Google bagi kredit percuma bulanan untuk Places API. Untuk kadar penggunaan IND, iaitu beberapa audit sebulan, ini hampir pasti percuma. Semak kadar terkini di halaman pricing Google Maps Platform sebab harga berubah.

## Sumber 2: Tampalan manual dari IND

Bila tiada kunci API, IND buka Google Maps sendiri, kemudian salin dan tampal maklumat ini kepada Arin:

- Nama penuh seperti tertulis di Google
- Rating dan jumlah review
- Kategori GBP yang tertera
- Jam operasi, terutama Sabtu dan Ahad
- Ada atau tiada pautan website
- Anggaran bilangan foto
- Nama 3 hingga 5 bisnes yang muncul di atas untuk carian kategori di kawasan itu

Ini lebih perlahan tetapi datanya sah. Untuk dokumen yang klien akan baca, data sah yang lambat sentiasa mengalahkan data pantas yang diragui.

## Sumber 3: WebSearch dan WebFetch (usaha terakhir)

Kedua-duanya ada had yang serius untuk kerja ini:

- `WebSearch` berorientasikan Amerika Syarikat, jadi hasil untuk carian tempatan Johor selalunya lemah atau tersasar.
- `WebFetch` tidak dapat membaca Google Maps sebab halaman itu dibina oleh JavaScript. Yang dipulangkan cuma rangka kosong.

Kadang kala berguna untuk mengesahkan sama ada bisnes ada website atau halaman Facebook. Jangan sekali-kali ambil rating atau jumlah review dari sini.

## Peraturan yang tidak boleh dilanggar

Kalau ketiga-tiga sumber gagal untuk sesuatu medan, tulis **"tidak dapat disahkan"** dalam audit. Jangan anggar. Jangan bundarkan. Jangan ambil angka dari bisnes lain yang serupa.

Kalau carian langsung tidak jumpa bisnes itu, itu bukan ralat yang perlu diabaikan. Itu finding paling besar yang boleh ditemui, iaitu bisnes tersebut tiada kehadiran asas di Google Maps.
