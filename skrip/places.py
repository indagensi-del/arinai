#!/usr/bin/env python3
"""Pengumpul data Google Places untuk audit IND Agensi.

Guna Places API (New). Pustaka standard sahaja, tiada pip install.

    export GOOGLE_PLACES_API_KEY="..."
    python3 skrip/places.py "Bengkel Ali Skudai"
    python3 skrip/places.py "bengkel kereta Skudai" --max 5 --json keluaran/pesaing.json

Skrip ini hanya melaporkan apa yang Google pulangkan. Medan yang tiada
dilaporkan sebagai "tidak dapat disahkan", tidak pernah diisi dengan tekaan.
"""

import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://places.googleapis.com/v1/places:searchText"

FIELDS = ",".join(
    "places." + f
    for f in (
        "displayName",
        "formattedAddress",
        "rating",
        "userRatingCount",
        "regularOpeningHours",
        "websiteUri",
        "nationalPhoneNumber",
        "primaryTypeDisplayName",
        "googleMapsUri",
        "businessStatus",
        "photos",
    )
)

TIDAK_PASTI = "tidak dapat disahkan"


def konteks_ssl():
    """Hormati bundle CA persekitaran kalau ada, jangan matikan pengesahan."""
    bundle = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if bundle and os.path.exists(bundle):
        return ssl.create_default_context(cafile=bundle)
    return ssl.create_default_context()


def cari(query, kunci, maksimum, bahasa="ms", wilayah="MY"):
    muatan = json.dumps(
        {
            "textQuery": query,
            "languageCode": bahasa,
            "regionCode": wilayah,
            "maxResultCount": maksimum,
        }
    ).encode("utf-8")

    permintaan = urllib.request.Request(
        ENDPOINT,
        data=muatan,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-Goog-Api-Key": kunci,
            "X-Goog-FieldMask": FIELDS,
        },
    )

    try:
        with urllib.request.urlopen(permintaan, context=konteks_ssl(), timeout=30) as r:
            return json.loads(r.read().decode("utf-8")).get("places", [])
    except urllib.error.HTTPError as e:
        badan = e.read().decode("utf-8", "replace")
        sys.exit(f"Google tolak permintaan (HTTP {e.code}): {badan}")
    except urllib.error.URLError as e:
        sys.exit(f"Gagal sambung ke Google Places: {e.reason}")


def jam_operasi(tempat):
    jam = tempat.get("regularOpeningHours")
    if not jam or not jam.get("weekdayDescriptions"):
        return None
    return jam["weekdayDescriptions"]


def ringkas(tempat):
    """Turunkan respons Google kepada medan yang audit IND perlukan."""
    return {
        "nama": (tempat.get("displayName") or {}).get("text"),
        "alamat": tempat.get("formattedAddress"),
        "kategori_gbp": (tempat.get("primaryTypeDisplayName") or {}).get("text"),
        "rating": tempat.get("rating"),
        "jumlah_review": tempat.get("userRatingCount"),
        "jam_operasi": jam_operasi(tempat),
        "website": tempat.get("websiteUri"),
        "telefon": tempat.get("nationalPhoneNumber"),
        "bilangan_foto": len(tempat.get("photos") or []) or None,
        "status_bisnes": tempat.get("businessStatus"),
        "pautan_maps": tempat.get("googleMapsUri"),
    }


def nilai(v):
    if v is None:
        return TIDAK_PASTI
    if isinstance(v, list):
        return "; ".join(v)
    return str(v)


def papar(hasil):
    if not hasil:
        print("Tiada hasil dari Google untuk carian ini.")
        print("Ini sendiri satu finding: bisnes berkemungkinan tiada dalam Google Maps.")
        return

    for i, tempat in enumerate(hasil, 1):
        print(f"\n[{i}] {nilai(tempat['nama'])}")
        print(f"    Kategori GBP : {nilai(tempat['kategori_gbp'])}")
        print(f"    Rating       : {nilai(tempat['rating'])}")
        print(f"    Review       : {nilai(tempat['jumlah_review'])}")
        print(f"    Alamat       : {nilai(tempat['alamat'])}")
        print(f"    Telefon      : {nilai(tempat['telefon'])}")
        print(f"    Website      : {nilai(tempat['website'])}")
        print(f"    Foto         : {nilai(tempat['bilangan_foto'])}")
        print(f"    Status       : {nilai(tempat['status_bisnes'])}")
        jam = tempat["jam_operasi"]
        if jam:
            print("    Jam operasi  :")
            for baris in jam:
                print(f"        {baris}")
        else:
            print(f"    Jam operasi  : {TIDAK_PASTI}")
        print(f"    Maps         : {nilai(tempat['pautan_maps'])}")


def main():
    p = argparse.ArgumentParser(description="Carian Google Places untuk audit IND.")
    p.add_argument("query", help="Nama bisnes + lokasi, atau kategori + lokasi.")
    p.add_argument("--max", type=int, default=5, help="Bilangan hasil (lalai 5).")
    p.add_argument("--json", metavar="FAIL", help="Simpan hasil mentah sebagai JSON.")
    args = p.parse_args()

    kunci = os.environ.get("GOOGLE_PLACES_API_KEY")
    if not kunci:
        sys.exit(
            "GOOGLE_PLACES_API_KEY tidak ditetapkan.\n"
            "Dapatkan kunci di https://console.cloud.google.com/ "
            "(aktifkan Places API New), kemudian:\n"
            '    export GOOGLE_PLACES_API_KEY="kunci_anda"'
        )

    hasil = [ringkas(t) for t in cari(args.query, kunci, args.max)]
    papar(hasil)

    if args.json:
        os.makedirs(os.path.dirname(args.json) or ".", exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(
                {"query": args.query, "hasil": hasil}, f, ensure_ascii=False, indent=2
            )
        print(f"\nJSON disimpan: {args.json}")


if __name__ == "__main__":
    main()
