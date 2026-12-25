"""Rakit halaman dengan kepala dan kaki yang sama. Jalankan setelah mengubah isi di sini."""
from pathlib import Path
YT='https://www.youtube.com/channel/UCO-dcYNQgtnYDgcRjX9W4OQ'
TG='https://t.me/hijrumi'
# Isi alamat akun, lalu jalankan `python build.py`. Yang kosong tampil sebagai "Segera hadir".
SOCIAL=[('Telegram',TG,'Channel pengingat harian'),('YouTube',YT,'Video singkat'),('Instagram','https://www.instagram.com/hijrumi/','Reels'),('TikTok','https://www.tiktok.com/@hijrumi18','Video pendek'),('Facebook','https://www.facebook.com/profile.php?id=61597596555778','Reels & kabar')]
def social():
    cards=[]
    for name,url,note in SOCIAL:
        inner=f'<b>{name}</b><small>{note if url else "Segera hadir"}</small>'
        cards.append(f'<li><a class="{name.lower()}" href="{url}" target="_blank" rel="noopener">{inner}<span>Ikuti ↗</span></a></li>' if url else f'<li><div class="{name.lower()}">{inner}</div></li>')
    return ''.join(cards)
def follow():
    return ''.join(f'<a href="{url}" target="_blank" rel="noopener">{name}</a>' for name,url,_ in SOCIAL if url)
def page(name,title,description,body):
    Path(__file__).with_name(name).write_text(f'''<!doctype html>
<html lang="id">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
<header><nav class="wrap"><a class="brand" href="index.html"><img src="assets/logo.png" alt="Hijrumi"></a><a href="index.html#video">Video</a><a href="index.html#ikuti">Ikuti</a><a href="index.html#tentang">Tentang</a></nav></header>
<main>
{body}
</main>
<footer><div class="wrap"><a href="privacy.html">Kebijakan Privasi</a><a href="terms.html">Ketentuan Layanan</a><p class="ikon">Follow: {follow()}</p><p>© Hijrumi</p></div></footer>
</html>
''','utf8')

page('index.html','Hijrumi · Pengingat kebaikan dalam video singkat','Video singkat berbahasa Indonesia tentang ibadah dan kebiasaan baik.',f'''<div class="hero"><div class="wrap">
<h1>Jeda sebentar, ingat kebaikan.</h1>
<p>Hijrumi membuat video singkat tentang ibadah dan kebiasaan baik, dengan bahasa yang ringan untuk menemani hari.</p>
<a class="btn" href="{YT}">Tonton di YouTube</a><a class="btn ghost" href="{TG}">Gabung channel Telegram</a>
</div></div>
<section id="video"><div class="wrap"><h2>Video terbaru</h2>
<ul class="videos" id="daftar"></ul>
<noscript><p><a href="{YT}">Lihat semua video di channel YouTube Hijrumi.</a></p></noscript>
</div></section>
<section id="ikuti" class="follow"><div class="wrap"><h2>Ikuti Hijrumi untuk menjadi lebih baik</h2>
<p>Satu pengingat kecil setiap kali kamu membuka media sosial. Pilih yang paling sering kamu pakai.</p>
<ul class="social">{social()}</ul></div></section>
<section id="tentang"><div class="wrap legal"><h2>Tentang Hijrumi</h2>
<p>Setiap video dibuat pendek, maksimal sekitar satu menit, dengan ilustrasi bergerak dan narasi berbahasa Indonesia. Rujukan diperiksa sebelum naskah ditulis. Sebagian ilustrasi dan suara dibuat dengan bantuan AI.</p>
<p>Menemukan kekeliruan? Sampaikan lewat komentar video atau <a href="{TG}">channel Telegram</a>.</p></div></section>
<script src="videos.js"></script>
<script>
const list=document.getElementById('daftar');
for(const v of (window.VIDEOS||[]).slice(0,5)){{
  const item=document.createElement('li'),link=document.createElement('a'),img=document.createElement('img'),title=document.createElement('b'),date=document.createElement('small');
  link.href=v.url;link.target='_blank';link.rel='noopener';
  img.src='https://i.ytimg.com/vi/'+v.id+'/hqdefault.jpg';img.alt='';img.loading='lazy';
  title.textContent=v.title;
  date.textContent=new Date(v.date+'T00:00:00').toLocaleDateString('id-ID',{{day:'numeric',month:'long',year:'numeric'}});
  link.append(img,title,date);item.append(link);list.append(item);
}}
if(!list.children.length)list.innerHTML='<li><a href="{YT}">Lihat video di YouTube</a></li>';
</script>''')

page('privacy.html','Kebijakan Privasi · Hijrumi','Bagaimana situs dan alat unggah Hijrumi memperlakukan data.',f'''<section><div class="wrap legal"><h1>Kebijakan Privasi</h1>
<p>Berlaku sejak 25 Desember 2026.</p>
<h2>Situs ini</h2>
<p>Situs Hijrumi tidak memiliki akun pengguna, formulir, cookie pelacak, maupun analitik. Gambar kecil video dimuat dari server YouTube dan penyedia hosting dapat mencatat data teknis seperti alamat IP sesuai kebijakan masing-masing.</p>
<h2>Studio Hijrumi (alat unggah)</h2>
<p>Studio Hijrumi adalah aplikasi yang berjalan di komputer pengelola Hijrumi untuk mengunggah video milik Hijrumi ke akun Hijrumi sendiri di YouTube, Facebook, Instagram, Telegram, dan TikTok. Aplikasi ini tidak disediakan untuk publik.</p>
<ul><li>Data yang diakses: identitas channel atau akun, daftar playlist, serta izin untuk mengunggah video, memasang sampul, dan mengelola playlist.</li>
<li>Token akses disimpan terenkripsi di komputer pengelola. Data tidak dijual atau dibagikan, selain dikirim ke platform tujuan untuk mengunggah.</li>
<li>Akses dapat dicabut kapan saja di <a href="https://myaccount.google.com/permissions">pengaturan akun Google</a> atau di pengaturan aplikasi pada platform terkait. Token yang tersimpan dapat dihapus dari Studio.</li></ul>
<p>Studio memakai YouTube API Services. Penggunaannya tunduk pada <a href="https://www.youtube.com/t/terms">Ketentuan Layanan YouTube</a> dan <a href="https://policies.google.com/privacy">Kebijakan Privasi Google</a>.</p>
<h2>Kontak</h2><p>Hubungi kami lewat <a href="{TG}">channel Telegram Hijrumi</a>.</p>
<h2 lang="en">Summary in English</h2>
<p lang="en">This website collects no personal data. Hijrumi Studio is a private tool used by the Hijrumi team to upload its own videos to its own social accounts. Access tokens are stored encrypted on the operator's computer, are never sold or shared, and can be revoked at any time.</p></div></section>''')

page('terms.html','Ketentuan Layanan · Hijrumi','Ketentuan penggunaan situs dan konten Hijrumi.',f'''<section><div class="wrap legal"><h1>Ketentuan Layanan</h1>
<p>Berlaku sejak 25 Desember 2026.</p>
<h2>Konten</h2><p>Video Hijrumi bersifat pengingat dan edukasi umum, bukan fatwa. Untuk persoalan ibadah yang khusus, tanyakan kepada guru atau ulama yang Anda percaya.</p>
<h2>Penggunaan</h2><p>Anda boleh menonton dan membagikan tautan video. Mengunggah ulang video atau memakai nama dan logo Hijrumi memerlukan izin.</p>
<h2>Alat unggah</h2><p>Studio Hijrumi hanya digunakan oleh pengelola Hijrumi untuk akun milik Hijrumi. Penggunaan setiap platform tetap mengikuti ketentuan platform tersebut.</p>
<h2>Perubahan dan kontak</h2><p>Ketentuan ini dapat diperbarui di halaman ini. Hubungi kami lewat <a href="{TG}">channel Telegram Hijrumi</a>.</p>
<h2 lang="en">Summary in English</h2><p lang="en">Hijrumi videos are general reminders, not religious rulings. You may share links to them. Hijrumi Studio is used only by the Hijrumi team for its own accounts.</p></div></section>''')
print('3 halaman dirakit')
