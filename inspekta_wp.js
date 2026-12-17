/* Monitoring Inspekta — WP Waiting Approval ULPL Maumere.
   Data dari window.INSPEKTA_WP (inspekta_wp_data.js), diperbarui harian. */
(function () {
    var modeHambat = true;

    function d() {
        return window.INSPEKTA_WP || { total: 0, semua: [], hambat: [], wp: [], tanggal: null, subunit: 'ULPL MAUMERE' };
    }

    function esc(s) {
        return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
            return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
        });
    }

    function tglID(iso) {
        if (!iso) return '-';
        var b = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli',
                 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
        var p = iso.split('-');
        if (p.length !== 3) return iso;
        return parseInt(p[2], 10) + ' ' + b[parseInt(p[1], 10) - 1] + ' ' + p[0];
    }

    function barisHtml(it) {
        return '<div class="flex items-center gap-2 px-2 py-1.5 rounded-lg bg-slate-800/70 border border-slate-700">' +
            '<span class="k3-mono text-sm font-bold text-amber-300 w-8 text-right flex-shrink-0">' + it.jumlah + '</span>' +
            '<span class="flex-1 min-w-0">' +
            '<span class="block k3-font text-[12px] text-slate-100 truncate">' + esc(it.nama) + '</span>' +
            '<span class="block k3-mono text-[10px] text-slate-400 truncate">' + esc(it.tahap) + '</span>' +
            '</span></div>';
    }

    function renderRingkas() {
        var el = document.getElementById('insWpList');
        if (!el) return;
        var x = d();
        var arr = modeHambat ? (x.hambat || []) : (x.semua || []);
        el.innerHTML = arr.length
            ? arr.map(barisHtml).join('')
            : '<div class="text-xs text-slate-500 px-2 py-3">Tidak ada WP yang menunggu.</div>';
    }

    function renderAngka() {
        var x = d();
        function set(id, v) { var e = document.getElementById(id); if (e) e.textContent = v; }
        set('insWpTotal', x.total || 0);
        set('insWpHambat', (x.wp || []).length);
        set('insWpPic', (x.semua || []).length);
        set('insWpTahap', (x.semua || []).reduce(function (a, b) { return a + b.jumlah; }, 0));
        var p = document.getElementById('insWpPeriode');
        if (p) {
            p.innerHTML = 'Data per ' + tglID(x.tanggal) + (x.subunit ? ' &middot; ' + esc(x.subunit) : '');
        }
        var b = document.getElementById('insWpModeBtn');
        if (b) b.textContent = modeHambat ? 'SEMUA PIC' : 'PENGHAMBAT';
    }

    function renderWp() {
        var el = document.getElementById('insWpWpList');
        if (!el) return;
        var wp = d().wp || [];
        if (!wp.length) { el.innerHTML = '<div class="text-xs text-slate-500">Kosong.</div>'; return; }
        el.innerHTML = wp.map(function (w) {
            var tunggu = (w.tunggu || []).map(function (t) {
                var q = t.split('|');
                return esc(q[1] || '') + ' <span class="text-slate-500">(' + esc(q[0] || '') + ')</span>';
            }).join('; ');
            return '<div class="px-2 py-1.5 rounded-lg bg-slate-800/60 border border-slate-700">' +
                '<div class="k3-mono text-[11px] text-amber-300">' + esc(w.no) +
                ' <span class="text-slate-500">' + esc(w.tanggal || '') + '</span></div>' +
                '<div class="k3-font text-[11px] text-slate-200 truncate">' + esc(w.pekerjaan || '') + '</div>' +
                '<div class="text-[10px] text-slate-400 leading-tight mt-0.5">' + tunggu + '</div></div>';
        }).join('');
    }

    /* Pesan WhatsApp — mengikuti gaya pesan yang biasa dipakai user */
    function susunWa() {
        var x = d();
        var L = [];
        L.push('Semangat pagi.');
        L.push('Mohon bantuan approval WPnya bapak-bapak serta rekan-rekan sekalian');
        L.push('');
        L.push('REKAP WP MENUNGGU APPROVAL');
        L.push('ULPL Maumere \u2014 per ' + tglID(x.tanggal));
        L.push('Total: ' + (x.total || 0) + ' WP (Internal Unit)');
        L.push('');
        (x.semua || []).forEach(function (it) {
            L.push(it.nama + ' \u2014 ' + it.tahap + ' \u2014 ' + it.jumlah + ' WP');
        });
        var h = x.hambat || [];
        if (h.length && x.total && h[0].jumlah >= x.total * 0.5) {
            L.push('Catatan: ' + h[0].nama + ' menahan ' + h[0].jumlah + ' dari ' + x.total + ' WP di tahap ' + h[0].tahap + ',');
            L.push('jadi beliau prioritas utama agar WP bisa lanjut ke tahap berikutnya.');
        }
        L.push('');
        L.push('Mohon dibuka di Inspekta:');
        L.push('Menu Working Permit \u2192 Unit Pelaksana UPK Flores \u2192 Subunit ' + (x.subunit || 'ULPL Maumere'));
        L.push('\u2192 Status: Waiting Approval \u2192 Tipe: Internal Unit \u2192 Cari');
        L.push('');
        L.push('Terima kasih atas bantuannya \uD83D\uDE4F');
        return L.join('\n');
    }

    function salinTeks(teks) {
        if (navigator.clipboard && navigator.clipboard.writeText) {
            return navigator.clipboard.writeText(teks);
        }
        return new Promise(function (ok, gagal) {
            try {
                var t = document.createElement('textarea');
                t.value = teks;
                t.style.position = 'fixed';
                t.style.opacity = '0';
                document.body.appendChild(t);
                t.select();
                document.execCommand('copy');
                document.body.removeChild(t);
                ok();
            } catch (e) { gagal(e); }
        });
    }

    window.insWpToggleMode = function () {
        modeHambat = !modeHambat;
        renderRingkas();
        renderAngka();
    };

    window.insWpToggleWp = function () {
        var w = document.getElementById('insWpWpWrap');
        if (!w) return;
        w.classList.toggle('hidden');
        if (!w.classList.contains('hidden')) renderWp();
    };

    window.insWpCopyWa = function () {
        var teks = susunWa();
        var lab = document.getElementById('insWpWaLabel');
        function sukses() {
            if (!lab) return;
            var asli = 'Salin Pesan WhatsApp';
            lab.textContent = 'Tersalin \u2713';
            setTimeout(function () { lab.textContent = asli; }, 1800);
        }
        salinTeks(teks).then(function () {
            sukses();
            var enc = encodeURIComponent(teks);
            if (enc.length < 2000) {
                window.open('https://wa.me/?text=' + enc, '_blank', 'noopener');
            } else {
                window.open('https://wa.me/', '_blank', 'noopener');
            }
        }).catch(function () {
            window.prompt('Salin manual:', teks);
        });
    };

    window.insWpRefresh = function () { renderAngka(); renderRingkas(); };

    function mulai() { renderAngka(); renderRingkas(); }
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', mulai);
    } else { mulai(); }
})();
