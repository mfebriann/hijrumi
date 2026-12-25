# Website Hijrumi

Situs statis: beranda dengan 5 video terbaru, Kebijakan Privasi, dan Ketentuan Layanan.

- Ubah isi halaman di `build.py`, lalu jalankan `python build.py`.
- `python update_videos.py` menyegarkan `videos.js` dari RSS channel.

## Terbit di GitHub Pages
Repositori: https://github.com/mfebriann/hijrumi (branch `main`).
Aktifkan sekali: Settings → Pages → Source: **GitHub Actions**. Alamatnya https://mfebriann.github.io/hijrumi/

Daftar video diperbarui otomatis tiap 6 jam. GitHub mematikan jadwal otomatis bila repositori tidak berubah selama 60 hari; aktifkan lagi di tab Actions.
