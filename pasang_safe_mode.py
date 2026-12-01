"""Mode Aman ULPL Maumere.

Menyembunyikan setiap kontrol yang menunjuk aset ULPL Ende, tanpa menghapus apa pun.
Semua bersifat reversibel: set window.GESIT_SAFE_MODE = false untuk memunculkan lagi.
"""
import io, re, sys

P = r"C:\Users\frans\Documents\Projects\GesitULPLMaumere\index.html"
MARK = "<!-- MAUMERE-SAFE-MODE -->"

LEGACY_IDS = [
    "1bIcOaogNGC5LBik9Tu7qCmEkKMerGs-GtQ9HViW-kxU",
    "1yraYxn_iae34BNFQBlfyEamyTyF84QtbQ65Lkq5u7Yk",
    "1IEG5ko7XfSY-Ir9KkZK4G2K--ILPvF59",
    "1pprMG7uLUCsZAXLILopMMm9TDzv0Fhehnx8h1hYyeTM",
    "1TBj7WZqjNbmQHI5y9xf2iI_NWvD-i7XO",
    "11SSQWZuX9HLARG87Hf5lEiBi7ksDKyAu7Rh2NJx-5hg",
    "1PLkg3ZKPrj3XsUKZvbg4CziuwCAbOc-kEvIaJnc0fIA",
    "1s4sMnbhNOkBzqcQCLbl0D3826VrkDGmgRjKUpjgdt1w",
    "15KxfelZ6cVqLb6S-Ot43FMhyJRGY21iK",
    "7178d509-6189-451b-a8c1-807b29cdd9ae",
    "gesitende-cmd.github.io/Portal-K3",
    "gesitende-cmd.github.io/Hiraysin-Ling",
    "gesitende-cmd.github.io/Ago",
    "bit.ly/",
    "shorturl.fm/",
]

BLOCK = MARK + """
<script>
/* ============================================================================
   MODE AMAN ULPL MAUMERE
   Dashboard ini adalah salinan GESIT ULPL Ende. Sebagian besar datanya masih
   milik ULPL Ende (sheet RKAP, P0-P5, Logsheet, AppSheet, Portal-K3, bit.ly).
   Selama mode aman aktif, setiap kontrol yang menunjuk aset tersebut
   disembunyikan agar tidak ada data Ende yang dikira data Maumere.

   Mematikan mode aman: buka konsol lalu jalankan
       localStorage.setItem('gesit_safe_mode','0'); location.reload();
   Menyalakan lagi:
       localStorage.setItem('gesit_safe_mode','1'); location.reload();
   ========================================================================== */
(function () {
    var LEGACY = %s;

    var LEGACY_IDS = %s;

    function safeModeOn() {
        try {
            return localStorage.getItem('gesit_safe_mode') !== '0';
        } catch (e) {
            return true;
        }
    }

    function isLegacy(el) {
        var s = '';
        for (var i = 0; i < LEGACY_IDS.length; i++) {
            if ((el.outerHTML || '').indexOf(LEGACY_IDS[i]) !== -1) return true;
        }
        return false;
    }

    function sembunyikan() {
        if (!safeModeOn()) return 0;
        var n = 0;
        var kandidat = document.querySelectorAll('button, a, iframe');

        for (var i = 0; i < kandidat.length; i++) {
            var el = kandidat[i];
            if (el.dataset && el.dataset.safeMode === '1') continue;

            var legacy = false;
            var html = el.outerHTML || '';

            // 1. menunjuk ID aset legacy
            for (var j = 0; j < LEGACY_IDS.length; j++) {
                if (html.indexOf(LEGACY_IDS[j]) !== -1) { legacy = true; break; }
            }

            // 2. onClick memanggil fungsi yang membuka aset legacy
            if (!legacy) {
                var fn = (el.getAttribute && el.getAttribute('onclick')) || '';
                for (var k = 0; k < LEGACY.length; k++) {
                    if (fn.indexOf(LEGACY[k]) !== -1) { legacy = true; break; }
                }
            }

            if (legacy) {
                el.style.display = 'none';
                el.setAttribute('data-safe-mode', '1');
                n++;
            }
        }
        return n;
    }

    function spanduk() {
        if (!safeModeOn()) return;
        if (document.getElementById('safeModeBanner')) return;

        var b = document.createElement('div');
        b.id = 'safeModeBanner';
        b.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:9999;' +
            'background:linear-gradient(90deg,#7c2d12,#b45309);color:#fff;' +
            'font:600 12.5px/1.45 system-ui,sans-serif;padding:9px 16px;' +
            'display:flex;align-items:center;gap:10px;box-shadow:0 -2px 12px rgba(0,0,0,.3)';
        b.innerHTML = '<span style="font-size:15px">\\u26A0</span>' +
            '<span style="flex:1">MODE AMAN \\u2014 menu yang datanya masih milik <b>ULPL Ende</b> ' +
            'disembunyikan. Dashboard ini belum bisa dipakai untuk pelaporan ULPL Maumere.</span>' +
            '<button id="safeModeOff" style="background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.4);' +
            'color:#fff;font:600 11px system-ui;padding:5px 10px;border-radius:6px;cursor:pointer">Tampilkan semua</button>';
        document.body.appendChild(b);

        document.getElementById('safeModeOff').addEventListener('click', function () {
            try { localStorage.setItem('gesit_safe_mode', '0'); } catch (e) {}
            location.reload();
        });
    }

    function jalankan() {
        var n = sembunyikan();
        spanduk();
        window.__safeModeHidden = n;
    }

    // jalankan berulang: banyak menu dirender dinamis oleh JS
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', jalankan);
    } else {
        jalankan();
    }
    setInterval(jalankan, 1200);

    window.gesitSafeMode = {
        nyalakan: function () { localStorage.setItem('gesit_safe_mode', '1'); location.reload(); },
        matikan: function () { localStorage.setItem('gesit_safe_mode', '0'); location.reload(); },
        jumlahTersembunyi: function () { return window.__safeModeHidden || 0; }
    };
})();
</script>
""" % (
    repr([
        "openRKAP", "handleRKAPPasswordSubmit", "openKegiatanUsaha",
        "handleKegiatanUsahaPasswordSubmit", "openLogsheet", "checkPwP0P5",
        "handleP0P5UPKPasswordSubmit", "openAutoApproval",
        "openDriveFolder", "openDatabaseHar", "openPenyulang",
        "requestProtectedLink",
    ]),
    repr(LEGACY_IDS),
)

with io.open(P, "r", encoding="utf-8", newline="") as f:
    doc = f.read()

if MARK in doc:
    sys.exit("mode aman sudah terpasang")

assert doc.count("</body>") == 1, doc.count("</body>")
doc = doc.replace("</body>", BLOCK.replace("\n", "\r\n") + "</body>", 1)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(doc)

print("mode aman dipasang. ukuran:", len(doc))
