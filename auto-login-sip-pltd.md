TAMBAHKAN AUTO-LOGIN PADA APLIKASI SiP-PLTD
============================================

Masalah
-------
Aplikasi SiP-PLTD (proyek Google Apps Script milik akun ulplmaumere26) selalu
menampilkan form Username/Password setiap kali dibuka dari perangkat/ browser
baru. Itu tidak bisa dihilangkan dari sisi dashboard GESIT, karena:

  1. GESIT memuat aplikasi lewat rantai iframe berlapis
     (github.io -> script.google.com/exec -> *.googleusercontent.com/userCodeAppPanel
      -> iframe#userHtmlFrame). Halaman GESIT tidak boleh membaca/menulis ke dalamnya
      (cross-origin, contentDocument = null).
  2. Login disimpan di localStorage kunci 'sip_pltd_user' MILIK SANDBOX
     googleusercontent, yang dipartisi per situs induk. Skrip dari GESIT tidak
     bisa menulis ke sana.
  3. Aplikasi tidak membaca parameter URL. Sudah diuji:
     /exec?u=Master_pln&p=pln123&username=...&password=...&auto=1
     -> overlay login TETAP muncul. Tidak ada URLSearchParams/location.search/
        doGet(e.parameter) di kode klien.

Jadi perubahan harus dilakukan DI DALAM proyek Apps Script SiP-PLTD.


Perubahan yang perlu ditambahkan (3 baris)
------------------------------------------
Di file HTML aplikasi (Code.gs -> file .html yang dirender doGet), cari blok:

    document.addEventListener('DOMContentLoaded', () => {
      const todayStr = new Date().toISOString().split('T')[0];
      const formTgl = document.getElementById('formTanggal');
      if (formTgl) formTgl.value = todayStr;

      const savedUser = localStorage.getItem('sip_pltd_user');
      if (savedUser) {
        try {
          APP_STATE.currentUser = JSON.parse(savedUser);
          initUserSessionUI();
          loadInitialData();
          return;
        } catch (e) {
          localStorage.removeItem('sip_pltd_user');
        }
      }

      document.getElementById('loginOverlay').style.display = 'flex';
    });

Sisipkan SEBELUM baris terakhir (`loginOverlay ... 'flex'`):

    /* ==== AUTO-LOGIN (ditambahkan) ==== */
    const AUTO_LOGIN_USER = 'Master_pln';
    const AUTO_LOGIN_PASS = 'pln123';
    if (AUTO_LOGIN_USER) {
      performLogin(AUTO_LOGIN_USER, AUTO_LOGIN_PASS);
      return;
    }
    /* ==== akhir auto-login ==== */

Hasil: aplikasi langsung memanggil performLogin() saat dimuat, yang memvalidasi
lewat google.script.run.apiLogin() di server, lalu memanggil setSession() ->
overlay disembunyikan dan dashboard tampil (persis seperti gambar 2).


Varian yang lebih aman (disarankan)
-----------------------------------
Jangan menulis password di HTML. Tambahkan parameter di doGet:

    function doGet(e) {
      const tpl = HtmlService.createTemplateFromFile('index');
      tpl.autoUser  = e && e.parameter && e.parameter.u ? e.parameter.u : '';
      tpl.autoPass  = e && e.parameter && e.parameter.p ? e.parameter.p : '';
      return tpl.evaluate().setTitle('SiP-PLTD');
    }

lalu di HTML ganti tiga baris sisipan di atas dengan template Apps Script:

    const AUTO_LOGIN_USER = '<?= autoUser ?>';
    const AUTO_LOGIN_PASS = '<?= autoPass ?>';

Sehingga GESIT cukup menautkan:
    https://.../exec?u=Master_pln&p=pln123

Catatan keamanan: cara ini membuat kredensial tampil di URL dan riwayat browser.
Karena akun ini hanya dipakai untuk menampilkan dashboard (bukan mengubah data),
risikonya terbatas — tetapi sebaiknya dibuatkan akun khusus ber-role ROLE_MASTER
yang hanya punya hak baca.


Alternatif tanpa mengubah aplikasi
----------------------------------
Login SEKALI per browser, lalu sesi bertahan. Sudah diuji:
  - login di dalam GESIT -> dashboard tampil
  - GESIT di-reload / iframe dimuat ulang -> tetap masuk (overlay tidak muncul),
    karena 'sip_pltd_user' masih tersimpan di localStorage sandbox.
  - sesi hilang bila: ganti browser, mode incognito, bersihkan data situs,
    atau akses lewat perangkat lain.

Artinya: untuk komputer kerja yang dipakai sehari-hari, cukup login sekali;
selebihnya dashboard langsung terbuka tanpa password.
