# EMD Agency — Landing Page

Landing page single-file untuk servis **AI Automation & Website**. Tema gelap moden dengan aura teknologi AI: rangkaian neural interaktif di latar, aurora gradient, glassmorphism, dan animasi reveal semasa scroll.

## Fail

```
index.html    — keseluruhan halaman (HTML + CSS + JS inline, tiada build step)
```

Buka terus dalam pelayar, atau hos di mana-mana static host (Netlify, Vercel, GitHub Pages, cPanel).

## Kandungan halaman

| Seksyen | Isi |
|---|---|
| Hero | Tajuk beranimasi, CTA, 3 statistik berkira, panel "Automation Engine" langsung |
| Marquee | Industri yang dilayan |
| Masalah | 6 titik kesakitan bisnes + pernyataan penyelesaian |
| Servis | 6 servis, setiap satu dengan 5 deliverable + harga permulaan |
| Proses | 4 langkah dengan tempoh masa setiap fasa |
| Harga | 3 pakej bayar-sekali + 3 pakej retainer (toggle), jadual 8 add-on, 4 jaminan |
| Hasil | Perbandingan sebelum/selepas + 3 testimoni dengan metrik |
| FAQ | 8 soalan accordion |
| Hubungi | Borang lead yang menjana mesej WhatsApp siap taip |
| Footer | Navigasi, sosial, maklumat hubungan |

## Tawaran (ringkasan harga)

**Bayar sekali**
- Ignite — RM3,900
- Momentum — RM8,500 (paling popular)
- Autonomy — dari RM18,000

**Retainer bulanan**
- Care — RM890/bln
- Growth Partner — RM2,400/bln
- Scale — RM5,900/bln

**Add-on** — RM450 sehingga RM2,900 (lapan item, lihat jadual dalam halaman).

## Yang perlu ditukar sebelum go-live

1. **Nombor WhatsApp** — `index.html`, dalam blok `<script>`:
   ```js
   var WA = '60123456789';   // format antarabangsa tanpa + atau 0 di depan
   ```
2. **E-mel dan telefon** — bahagian `<footer>`, kolum "Hubungi".
3. **Pautan sosial** — atribut `href="#"` dalam `.socials` dan footer.
4. **Testimoni** — ganti dengan testimoni sebenar sebelum digunakan secara komersial.
5. **Gambar OG** — tambah `<meta property="og:image" content="...">` untuk pratonton kongsi.

## Teknikal

- Tiada dependency, tiada framework, tiada build. Satu fail.
- Fon: Google Fonts (Sora, Inter, JetBrains Mono).
- Animasi latar guna `<canvas>`; dimatikan automatik apabila `prefers-reduced-motion: reduce`.
- Scroll listener throttle dengan `requestAnimationFrame`; reveal guna `IntersectionObserver`.
- Responsif pada tiga breakpoint: 1000px dan 660px.
