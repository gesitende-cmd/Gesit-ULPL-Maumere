"""Petakan tag pembuka (button/a/iframe) yang menunjuk aset ULPL Ende."""
import io, re, json

P = r"C:\Users\frans\Documents\Projects\GesitULPLMaumere\index.html"
doc = io.open(P, encoding="utf-8", newline="").read()

LEGACY = {
    "1bIcOaogNGC5LBik9Tu7qCmEkKMerGs-GtQ9HViW-kxU": "Sheet RKAP",
    "1yraYxn_iae34BNFQBlfyEamyTyF84QtbQ65Lkq5u7Yk": "Sheet P0-P5",
    "1IEG5ko7XfSY-Ir9KkZK4G2K--ILPvF59": "Sheet Kegiatan Usaha",
    "1pprMG7uLUCsZAXLILopMMm9TDzv0Fhehnx8h1hYyeTM": "Sheet Logsheet",
    "1TBj7WZqjNbmQHI5y9xf2iI_NWvD-i7XO": "Sheet Form MFP",
    "11SSQWZuX9HLARG87Hf5lEiBi7ksDKyAu7Rh2NJx-5hg": "Sheet Form Patroli",
    "1PLkg3ZKPrj3XsUKZvbg4CziuwCAbOc-kEvIaJnc0fIA": "Sheet Laporan BBM",
    "1s4sMnbhNOkBzqcQCLbl0D3826VrkDGmgRjKUpjgdt1w": "Sheet terproteksi",
    "15KxfelZ6cVqLb6S-Ot43FMhyJRGY21iK": "Drive folder SMP",
    "7178d509-6189-451b-a8c1-807b29cdd9ae": "AppSheet Saldo Material",
}

# cari tag pembuka <button ...> / <a ...> / <iframe ...> yang memuat ID legacy
tag_re = re.compile(r"<(button|a|iframe)\b[^>]*>", re.S)

temuan = []
for m in tag_re.finditer(doc):
    tag = m.group(0)
    for sid, nama in LEGACY.items():
        if sid in tag:
            line = doc[:m.start()].count("\n") + 1
            # ambil teks label di dalam tag untuk <a>/<button>
            temuan.append({
                "nama": nama,
                "elemen": m.group(1),
                "baris": line,
                "panjang": len(tag),
                "onclick": "onclick=" in tag,
                "id": (re.search(r'\bid="([^"]+)"', tag) or [None, None])[1],
            })
            break

# tautan bit.ly / github pages pihak ketiga
for pat, label in [(r"bit\.ly/[A-Za-z0-9_-]+", "bit.ly"),
                   (r"gesitende-cmd\.github\.io/(Portal-K3|Hiraysin-Ling|Ago)", "GH Pages"),
                   (r"shorturl\.fm/[A-Za-z0-9_-]+", "shorturl")]:
    for m in re.finditer(pat, doc):
        line = doc[:m.start()].count("\n") + 1
        temuan.append({"nama": f"{label}: {m.group(0)[:38]}", "elemen": "?", "baris": line,
                       "panjang": 0, "onclick": False, "id": None})

print(f"total temuan: {len(temuan)}\n")
for t in sorted(temuan, key=lambda x: x["baris"]):
    print(f"  baris {t['baris']:>5}  <{t['elemen']}>  {t['nama']}")

json.dump(temuan, open("peta_legacy.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
