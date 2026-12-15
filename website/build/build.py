#!/usr/bin/env python3
"""sleepyduckgame.com sitesini üretir:  python3 build.py  →  ../public altına HTML yazar.
Ana dil İngilizce (/), Türkçe /tr/ altında. Mağaza linkleri hazır olunca PLAY_URL / APPSTORE_URL doldurulup tekrar çalıştırılır."""
import html, os, re, json, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'public')
DOMAIN = 'sleepyduckgame.com'
SITE = 'https://' + DOMAIN
EMAIL = 'destek.sleepyduck@gmail.com'
DEV = 'Sefa Gök'
PLAY_URL = None      # örn. 'https://play.google.com/store/apps/details?id=com.sleepyduck.game'
APPSTORE_URL = None  # örn. 'https://apps.apple.com/app/idXXXXXXXXX'
PLAY_PAGE = 'https://play.google.com/store/apps/details?id=com.sleepyduck.game'
APPSTORE_PAGE = 'https://apps.apple.com/app/id6844482632'
LAUNCH = '2027-01-11T00:00:00+03:00'  # davet sayfasındaki mağaza düğmeleri bu anda açılır
HANDLE = 'sleepyduckgame'
YEAR = datetime.date.today().year
import hashlib
CSS_V = hashlib.md5(open(os.path.join(ROOT, 'css', 'site.css'), 'rb').read()).hexdigest()[:8]
e = html.escape

# Sayfa eşleri: (EN yolu, TR yolu)
PAIRS = {'home': ('/', '/tr/'), 'privacy': ('/privacy', '/tr/gizlilik'), 'terms': ('/terms', '/tr/kosullar'),
         'delete': ('/delete-account', '/tr/hesap-silme'), 'support': ('/support', '/tr/destek')}
IDX = {'en': 0, 'tr': 1}

UI = {
 'en': dict(nav=[('game', 'The game'), ('dangers', 'Dangers'), ('themes', 'Themes'), ('shop', 'Shop'), ('rewards', 'Rewards'), ('dreams', 'Dreams'), ('friends', 'Friends'), ('coins', 'Duck Coins'), ('privacy', 'Privacy')],
            privacy='Privacy Policy', terms='Terms of Use', delete='Delete account', support='Support',
            get_on='Get it on', coming_to='January 11 on', rights='All rights reserved.', dev=f'Developer: {DEV}',
            skip='Skip to content', contents='Contents', follow='Follow us',
            trademark='Google Play is a trademark of Google LLC. App Store is a trademark of Apple Inc.'),
 'tr': dict(nav=[('game', 'Oyun'), ('dangers', 'Tehlikeler'), ('themes', 'Temalar'), ('shop', 'Market'), ('rewards', 'Ödüller'), ('dreams', 'Rüyalar'), ('friends', 'Arkadaşlar'), ('coins', 'Duck Coin'), ('privacy', 'Gizlilik')],
            privacy='Gizlilik Politikası', terms='Kullanım Koşulları', delete='Hesap silme', support='Destek',
            get_on='Hemen indir', coming_to='11 Ocak\'ta', rights='Tüm hakları saklıdır.', dev=f'Geliştirici: {DEV}',
            skip='İçeriğe geç', contents='İçindekiler', follow='Bizi takip et',
            trademark='Google Play, Google LLC\'nin; App Store, Apple Inc.\'in ticari markasıdır.'),
}

ICON_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#ffd84a" d="M5 3.5v17a1 1 0 0 0 1.5.86l14-8.5a1 1 0 0 0 0-1.72l-14-8.5A1 1 0 0 0 5 3.5z"/></svg>'
ICON_APP = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="#7ff2e9"/><path d="M8 16.5l4-9 4 9M9.4 13.4h5.2" stroke="#0f5068" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

SOCIAL = [
 ('Instagram', f'https://www.instagram.com/{HANDLE}',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.5" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="17.4" cy="6.6" r="1.3" fill="currentColor"/></svg>'),
 ('X', f'https://x.com/{HANDLE}',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.8 3h3.1l-6.8 7.8L22 21h-6.3l-4.9-6.4L5.2 21H2.1l7.3-8.3L2 3h6.4l4.4 5.9L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/></svg>'),
 ('TikTok', f'https://www.tiktok.com/@{HANDLE}',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.6 3c.4 2.2 1.8 3.7 4 3.9v3.2c-1.5 0-2.8-.4-4-1.2v6.3c0 3.5-2.7 5.8-5.8 5.8-3.2 0-5.8-2.5-5.8-5.7 0-3.6 3.1-6.2 6.7-5.6v3.3c-1.6-.4-3.4.6-3.4 2.3 0 1.4 1.1 2.5 2.5 2.5 1.5 0 2.6-1.1 2.6-2.8V3h3.2z"/></svg>'),
 ('YouTube', f'https://www.youtube.com/@{HANDLE}',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4.5" fill="currentColor"/><path d="M10 9v6l5.2-3z" fill="#fff"/></svg>'),
]


def socials():
    return '<ul class="socials">' + ''.join(
        f'<li><a href="{u}" rel="noopener me" target="_blank" title="{n} @{HANDLE}">{svg}<span class="vh">{n} @{HANDLE}</span></a></li>' for n, u, svg in SOCIAL) + '</ul>'


def store_buttons(L):
    u = UI[L]
    out = []
    for name, url, icon in (('Google Play', PLAY_URL, ICON_PLAY), ('App Store', APPSTORE_URL, ICON_APP)):
        if url:
            out.append(f'<a class="store" href="{e(url)}" rel="noopener">{icon}<span><small>{u["get_on"]}</small>{name}</span></a>')
        else:
            out.append(f'<a class="store" role="link" aria-disabled="true">{icon}<span><small>{u["coming_to"]}</small>{name}</span></a>')
    return '<div class="stores">' + ''.join(out) + '</div>'


def logo(tag='h1', cls=''):
    return (f'<{tag} class="logo {cls}" aria-label="Sleepy Duck"><span class="w w1" data-t="Sleepy" aria-hidden="true">Sleepy</span>'
            f'<span class="w w2" data-t="Duck" aria-hidden="true">Duck</span></{tag}>')


def head(L, key, title, desc, extra=''):
    en, tr = PAIRS[key]
    canon = SITE + (en if L == 'en' else tr)
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="alternate" hreflang="tr" href="{SITE}{tr}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en}">
<meta name="theme-color" content="#78c1ef">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png?v=2">
<link rel="icon" type="image/png" sizes="64x64" href="/img/favicon-64.png?v=2">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png?v=2">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sleepy Duck">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta property="og:image:width" content="1024"><meta property="og:image:height" content="500">
<meta property="og:locale" content="{'en_US' if L == 'en' else 'tr_TR'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@{HANDLE}">
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
{extra}</head>
<body>
<a class="skip" href="#main">{UI[L]['skip']}</a>
'''


def topbar(L, key):
    u = UI[L]
    i = IDX[L]
    home = PAIRS['home'][i]
    en, tr = PAIRS[key]
    nav = ''.join(f'<a href="{home}#{a}">{t}</a>' for a, t in u['nav'])
    if L == 'en':
        lang = f'<span aria-current="true">EN</span><a href="{tr}" hreflang="tr" lang="tr" title="Türkçe">TR</a>'
    else:
        lang = f'<a href="{en}" hreflang="en" lang="en" title="English">EN</a><span aria-current="true">TR</span>'
    return f'''<header class="top"><div class="wrap">
<a class="brand ol" href="{home}"><img src="/img/icon-192.png?v=2" alt="" width="42" height="42">Sleepy Duck</a>
<nav class="nav" aria-label="Menu">{nav}</nav>
<div class="lang" aria-label="Language">{lang}</div>
<details class="mnav"><summary aria-label="Menu"><span></span><span></span><span></span></summary><nav aria-label="Menu">{nav}</nav></details>
</div></header>
<script>document.addEventListener('click',function(e){{var d=document.querySelector('.mnav');if(d&&d.open&&(e.target.closest('.mnav nav a')||!e.target.closest('.mnav')))d.open=false}});</script>
'''


def footer(L):
    u = UI[L]
    i = IDX[L]
    links = ''.join(f'<li><a href="{PAIRS[k][i]}">{u[k]}</a></li>' for k in ('privacy', 'terms', 'delete', 'support'))
    return f'''<footer><div class="wrap">
<div class="fb"><img src="/img/icon-192.png?v=2" alt="" width="40" height="40">Sleepy Duck</div>
<ul class="links">{links}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
{socials()}
<div class="small">© {YEAR} {DEV}. {u['rights']} {u['dev']}. {u['trademark']}</div>
</div></footer>
</body>
</html>
'''


def img_v(m):
    f = os.path.join(ROOT, m.group(1).lstrip('/'))
    return f'{m.group(1)}?v={hashlib.md5(open(f, "rb").read()).hexdigest()[:8]}"'


def write(path, text):
    if path.endswith('.html'):
        text = re.sub(r'(/img/[\w-]+\.(?:webp|svg))"', img_v, text)
    full = os.path.join(ROOT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def page_path(key, L):
    p = PAIRS[key][IDX[L]]
    return p + 'index.html' if p.endswith('/') else p + '.html'


# ---------------------------------------------------------------- Ana sayfa metinleri
HOME = {
 'en': dict(
  title='Sleepy Duck – Don\'t let the duck fall asleep!',
  desc='A one-tap arcade game about a very sleepy duck. Keep it awake, dodge hunters, sleep attacks and wild weather, and earn medals and duel your friends. Coming to Android and iOS on January 11, 2027.',
  tag='Don\'t let the duck <span class="hl">fall asleep!</span>',
  lead='A one-tap arcade game about a very sleepy duck. Keep it awake, fly through the gaps and chase the highest score.',
  launch='Launching January 11, 2027 on Android and iOS',
  g_k='The game', g_t='One tap. One very sleepy duck.',
  g_p='Every tap makes your duck flap its wings. Stop tapping and it starts to drift off: its eyelids get heavier and heavier, and if they close all the way, your duck falls asleep and the run is over. Fly through the gaps, collect Duck Coins and set a new high score. Then challenge your friends to beat it.',
  points=[('Tap to fly', 'Each tap lifts your duck. Simple to learn, hard to master.'),
          ('Keep it awake', 'Let it fall without tapping and its eyes start to close.'),
          ('Chase the high score', 'How far can you get before it dozes off?')],
  swipe='← Swipe to see more →',
  d_k='Dangers', d_t='Watch out up there!',
  d_s='Sleep isn\'t the only thing after your duck. Every run brings sleep attacks and changing weather, but hunters are the most dangerous!',
  mechs=[
   ('shot-hunt', 'Hunting grounds', 'Most dangerous', 'Every so often you fly into a hunting ground. A warning pops up, then someone takes aim: follow the red laser line and get out of the way before they shoot! Every world has its own hunters.',
    [('Pond', 'hunters hiding in the reeds'), ('Farm', 'farmers with slingshots'), ('City', 'park rascals'), ('Polar', 'bears throwing fish'), ('Space', 'aliens with ray guns'), ('Dreamland', 'a pillow fight')],
    'Hunting ground in the Space theme: an alien aims at the duck'),
   ('shot-sleep', 'Sleep attacks', None, 'Out of nowhere, your duck is hit by a huge yawn. Its eyes droop, its wings grow weak and every flap counts. Hang on until it passes, and grab a cup of coffee floating by to wake your duck up!',
    [('Yawns', 'weaker flaps'), ('Coffee', 'wakes your duck up'), ('Timer', 'shows how long the attack lasts')],
    'Sleep attack in the Polar theme: the duck yawns while a coffee cup floats nearby'),
   ('shot-weather', 'Changing weather', None, 'The sky doesn\'t stay calm for long. A warning icon appears, then the weather turns, and every world has its own storm to fly through.',
    [('Pond', 'rain and thunder'), ('Farm', 'scorching heat'), ('City', 'strong wind'), ('Polar', 'freezing frost'), ('Space', 'meteor showers'), ('Dreamland', 'feather storms')],
    'Scorching heat in the Farm theme: the duck is sweating'),
  ],
  t_k='Themes', t_t='6 worlds to fly through',
  t_s='Each theme pack changes the background, the obstacles and the duck. Keep flying and day turns into night. The Pond is free; the other five unlock with Duck Coins you earn in the game. You can try any theme with a free preview run before you buy it.',
  themes=[('pond', 'Pond', 'Reeds', 'Free'), ('polar', 'Polar', 'Icicles', None), ('farm', 'Farm', 'Sheep towers', None),
          ('city', 'City', 'Traffic lights', None), ('space', 'Space', 'Asteroids', None), ('dream', 'Dreamland', 'Pillow stacks', None)],
  coin_word='Duck Coins', free='Free',
  t_more='🎉 New theme packs with new worlds, obstacles and ducks will be added over time with updates.',
  s_k='Shop', s_t='Make the duck yours',
  s_p='Visit the Wardrobe in the shop to give your duck a whole new look. Mix and match an afro with angel wings, a galaxy body with a crown, or phoenix wings with a tiara.',
  cats=[('Hairstyles', 'curly, afro, mohawk, rasta…'), ('Eyes', 'blue, green, glasses, hypno, angry…'), ('Beaks', 'pink, parrot, lips, vampire, hooked'),
        ('Patterns', 'rainbow, camo, zebra, galaxy, leopard'), ('Wings', 'bat, butterfly, silver, angel, phoenix'), ('Accessories', 'horn, mask, crown, halo, cape…')],
  s_ducks='Every theme pack also comes with its own duck:',
  packducks=[('farmer', 'Farmer'), ('urban', 'City'), ('snowy', 'Polar'), ('astro', 'Astronaut'), ('dreamer', 'Dreamer')],
  looks_alt=['Duck with an afro, galaxy pattern, angel wings and a crown', 'White duck with glasses, a pink beak, angel wings and a halo',
             'Green duck with a mohawk, hypno eyes, bat wings and a cape', 'Duck with long hair, leopard pattern, phoenix wings and a tiara'],
  r_k='Levels and rewards', r_t='Every flight counts',
  r_s='Level up, collect badges and medals, and earn Duck Coins along the way.',
  r_lv=('Level up', 'Every obstacle you pass fills your level bar. Every 5th level pays out: level 5 gives 5 coins, level 50 gives 50. Link your account so your levels and play days start counting.'),
  r_b='Badges for loyal ducks', r_m='Medals for high scores',
  badges=[('loyal', 'Loyal Duck', '7 days in a row', 5), ('d28', 'Pond Pal', '28 days', 20), ('d182', 'Pond Regular', '182 days', 50), ('d365', 'Duck of the Year', '365 days', 100), ('d1825', 'Legendary Duck', '1825 days', 500)],
  medals=[('iron', 'Iron', '50 points', 5), ('bronze', 'Bronze', '100 points', 10), ('silver', 'Silver', '250 points', 25), ('gold', 'Gold', '500 points', 50), ('plat', 'Platinum', '1000 points', 100), ('diamond', 'Diamond', '2000 points', 200)],
  r_alt='Badges, medals and rewards screen in the game',
  y_k='Dream Album', y_t='Your duck dreams, too',
  y_p='When you leave the game, your duck falls asleep and has one dream a day. What happened in your flights becomes the dream. Come back, wake your duck up and it tells you what it dreamed. Every dream is a card for your Dream Album.',
  y_points=[('Fly', 'What happens in flight becomes the dream.'), ('Let it sleep', 'Your duck falls asleep when you leave. It has one dream a day.'),
            ('Wake it up', 'Tap to wake your duck. It tells you its dream and the card joins your album.'), ('Collect', 'Gather different cards and claim Duck Coins on the Rewards page. You can claim again each time you gather more.')],
  y_tiers=[('Common', '20 dreams'), ('Rare', '5 dreams'), ('Legendary', '5 dreams')],
  y_rw=[('Common reward', '10 different cards', 10), ('Rare reward', '5 different cards', 30), ('Legendary reward', '3 different cards', 100)],
  y_note='The more obstacles you pass in a day, the better your chance of a rare dream.',
  y_alt='A dream card in the game: the duck sits on a throne of pillows, wearing a crown',
  f_k='Friends', f_t='Better with friends',
  f_s='Add friends by username and find out whose duck stays awake the longest.',
  vs_alt='Two ducks facing each other in a duel',
  fcards=[('⚔️', 'Live duels', 'Race a friend on the same course at the same time. No bets, just fun.'), ('🏆', 'Global leaderboard', 'See how your best score ranks against players around the world.'),
          ('🎁', 'Invite and earn', 'When a friend installs from your link and links a Google or Apple account, you both get 10 Duck Coins. Up to 10 invites.')],
  c_k='Duck Coins', c_t='The game\'s economy',
  c_s='Duck Coin is the in-game currency. You earn it by playing and spend it on new worlds and looks. Everything in the shop can be unlocked by playing.',
  earn_t='Earn', earn=['Fly further: every 10 obstacles, a Duck Coin waits for you the first time you get there.', 'Daily reward: log in every day and the reward grows. Day 7 is a surprise chest with 5 to 10 coins.', 'Badges, medals, levels and friend invites all pay out in Duck Coins.', 'Dream Album: collect different dream cards and claim Duck Coins.', 'Watch & earn: up to 4 short, optional ads a day.'],
  spend_t='Spend', spend=['Theme packs, obstacles and ducks', 'Wardrobe items: hair, eyes, beaks, patterns, wings and accessories', 'Continue after a crash. The price goes up each time, so skill still matters.'],
  opt_t='Optional purchases', opt=['Duck Coin packs through the App Store or Google Play', 'Remove ads forever with a one-time purchase', 'All purchases are optional; the whole game is free to play.'],
  c_note='Most prices are between 10 and 100 Duck Coins.',
  p_k='Privacy', p_t='Your privacy and your account',
  p_s='Everything about your data, your rights and your account in one place.',
  cards=[('privacy', '🔒', 'What data we collect, why, and your rights.'), ('terms', '📜', 'The rules for playing Sleepy Duck.'),
         ('delete', '🗑️', 'Delete your account and data, in the game or here.'), ('support', '💬', 'Questions, bugs or ideas? Write to us.')],
  safe=['Made for ages 13 and up.', 'Your age and gender stay on your phone and are never sent to our servers.',
        'Players under 16 only see non-personalized ads.', 'You can report or block any player; reports are reviewed within 24 hours.',
        'You can play without an account.', 'You can delete your account and all its data at any time.'],
 ),
 'tr': dict(
  title='Sleepy Duck – Ördeğin uyumasına izin verme!',
  desc='Çok uykucu bir ördeğin tek dokunuşla oynanan arcade oyunu. Onu uyanık tut; avcılardan, uyku krizlerinden ve hava değişimlerinden kaç, madalyaları topla, arkadaşlarınla düello yap. 11 Ocak 2027\'de Android ve iOS\'ta.',
  tag='Ördeğin <span class="hl">uyumasına</span> izin verme!',
  lead='Çok uykucu bir ördeğin tek dokunuşla oynanan arcade oyunu. Onu uyanık tut, engellerin arasından geç ve en yüksek skoru hedefle.',
  launch='11 Ocak 2027\'de Android ve iOS\'ta',
  g_k='Oyun', g_t='Tek dokunuş. Çok uykucu bir ördek.',
  g_p='Ekrana her dokunuşunda ördeğin kanat çırpar. Dokunmayı bırakırsan uykuya dalmaya başlar: göz kapakları gittikçe ağırlaşır ve tamamen kapanırsa ördeğin uyuyakalır, oyun biter. Engellerin arasından geç, Duck Coin topla ve yeni bir rekor kır. Sonra arkadaşlarına meydan oku.',
  points=[('Dokun ve uç', 'Her dokunuş ördeğini yükseltir. Öğrenmesi kolay, ustalaşması zor.'),
          ('Uyanık tut', 'Dokunmadan düşmesine izin verirsen gözleri kapanmaya başlar.'),
          ('Rekoru kovala', 'Uyuyakalmadan önce ne kadar uzağa gidebilirsin?')],
  swipe='← Kaydırarak diğerlerini gör →',
  d_k='Tehlikeler', d_t='Yukarıda dikkatli ol!',
  d_s='Ördeğinin peşindeki tek şey uyku değil. Her turda uyku krizleri ve hava değişimleri seni bekliyor, ama en tehlikelisi avcılar!',
  mechs=[
   ('shot-hunt', 'Av alanları', 'En tehlikelisi', 'Arada bir bir av alanına girersin. Önce bir uyarı çıkar, sonra biri nişan alır: kırmızı lazer çizgisini takip et ve ateş etmeden önce yolundan çekil! Her dünyanın kendi avcıları var.',
    [('Gölet', 'sazlıkta pusuya yatmış avcılar'), ('Çiftlik', 'sapanlı çiftçiler'), ('Şehir', 'parktaki afacanlar'), ('Kutup', 'balık fırlatan ayılar'), ('Uzay', 'ışın tabancalı uzaylılar'), ('Rüya Diyarı', 'yastık savaşı')],
    'Uzay temasında av alanı: bir uzaylı ördeğe nişan alıyor'),
   ('shot-sleep', 'Uyku krizleri', None, 'Hiç beklemediğin bir anda ördeğine kocaman bir esneme gelir. Gözleri düşer, kanatları güçsüzleşir ve her kanat çırpış önemli hale gelir. Kriz geçene kadar dayan, yanından süzülen kahveyi kapıp ördeğini uyandır!',
    [('Esneme', 'kanatlar güçsüzleşir'), ('Kahve', 'ördeğini uyandırır'), ('Sayaç', 'krizin ne kadar süreceğini gösterir')],
    'Kutup temasında uyku krizi: ördek esnerken yanında bir kahve fincanı süzülüyor'),
   ('shot-weather', 'Hava değişimleri', None, 'Gökyüzü uzun süre sakin kalmaz. Önce bir uyarı simgesi belirir, sonra hava döner. Her dünyanın içinden uçman gereken kendi fırtınası var.',
    [('Gölet', 'yağmur ve gök gürültüsü'), ('Çiftlik', 'kavurucu sıcak'), ('Şehir', 'sert rüzgâr'), ('Kutup', 'dondurucu ayaz'), ('Uzay', 'meteor yağmuru'), ('Rüya Diyarı', 'tüy fırtınası')],
    'Çiftlik temasında kavurucu sıcak: ördek terliyor'),
  ],
  t_k='Temalar', t_t='Uçabileceğin 6 dünya',
  t_s='Her tema paketi arka planı, engelleri ve ördeği değiştirir. Uçmaya devam ettikçe gündüz geceye döner. Gölet ücretsiz; diğer beşi oyunda kazandığın Duck Coin\'lerle açılır. Satın almadan önce her temayı ücretsiz bir önizleme turuyla deneyebilirsin.',
  themes=[('pond', 'Gölet', 'Sazlıklar', 'Ücretsiz'), ('polar', 'Kutup', 'Buz sarkıtları', None), ('farm', 'Çiftlik', 'Koyun kuleleri', None),
          ('city', 'Şehir', 'Trafik ışıkları', None), ('space', 'Uzay', 'Göktaşları', None), ('dream', 'Rüya Diyarı', 'Yastık yığınları', None)],
  coin_word='Duck Coin', free='Ücretsiz',
  t_more='🎉 Yeni dünyaları, engelleri ve ördekleriyle yeni tema paketleri zamanla güncellemelerle eklenecek.',
  s_k='Market', s_t='Ördeğini kendine benzet',
  s_p='Marketteki Gardırop\'tan ördeğine bambaşka bir görünüm ver. Afro saçla melek kanatlarını, galaksi desenle tacı ya da anka kuşu kanatlarıyla kraliçe tacını birleştir.',
  cats=[('Saç modelleri', 'kıvırcık, afro, mohikan, rasta…'), ('Gözler', 'mavi, yeşil, gözlük, hipnoz, sinirli…'), ('Gagalar', 'pembe, papağan, dudak, vampir, kanca'),
        ('Desenler', 'gökkuşağı, kamuflaj, zebra, galaksi, leopar'), ('Kanatlar', 'yarasa, kelebek, gümüş, melek, anka kuşu'), ('Aksesuarlar', 'boynuz, maske, taç, melek halkası, pelerin…')],
  s_ducks='Her tema paketi kendi ördeğiyle de gelir:',
  packducks=[('farmer', 'Çiftçi'), ('urban', 'Şehirli'), ('snowy', 'Kutup'), ('astro', 'Astronot'), ('dreamer', 'Uykucu')],
  looks_alt=['Afro saçlı, galaksi desenli, melek kanatlı ve taçlı ördek', 'Gözlüklü, pembe gagalı, melek kanatlı ve halkalı beyaz ördek',
             'Mohikan saçlı, hipnoz gözlü, yarasa kanatlı ve pelerinli yeşil ördek', 'Uzun saçlı, leopar desenli, anka kuşu kanatlı ve kraliçe taçlı ördek'],
  r_k='Seviye ve ödüller', r_t='Her uçuş bir şey kazandırır',
  r_s='Seviye atla, rozetleri ve madalyaları topla, uçtukça Duck Coin kazan.',
  r_lv=('Seviye atla', 'Geçtiğin her engel seviye barını doldurur. Her 5 seviyede bir ödül var: 5. seviye 5 coin, 50. seviye 50 coin verir. Seviyelerin ve oynadığın günler, hesabını bağladığında sayılmaya başlar.'),
  r_b='Sadık ördeklere rozet', r_m='Yüksek skorlara madalya',
  badges=[('loyal', 'Sadık Ördek', '7 gün üst üste', 5), ('d28', 'Gölün Dostu', '28 gün', 20), ('d182', 'Gölün Müdavimi', '182 gün', 50), ('d365', 'Yılın Ördeği', '365 gün', 100), ('d1825', 'Efsane Ördek', '1825 gün', 500)],
  medals=[('iron', 'Demir', '50 skor', 5), ('bronze', 'Bronz', '100 skor', 10), ('silver', 'Gümüş', '250 skor', 25), ('gold', 'Altın', '500 skor', 50), ('plat', 'Platin', '1000 skor', 100), ('diamond', 'Elmas', '2000 skor', 200)],
  r_alt='Oyundaki rozetler, madalyalar ve ödüller ekranı',
  y_k='Rüya Albümü', y_t='Ördeğin de rüya görüyor',
  y_p='Oyundan çıkınca ördeğin uykuya dalar ve günde bir rüya görür. Uçarken yaşadıkların rüyasının konusu olur. Geri döndüğünde ördeğini uyandır, sana ne gördüğünü anlatsın. Her rüya, Rüya Albümün için bir karttır.',
  y_points=[('Uç', 'Uçarken yaşadıkların rüyanın konusu olur.'), ('Uyut', 'Oyundan çıkınca ördeğin uyur. Günde tek rüya görür.'),
            ('Uyandır', 'Dokunarak ördeğini uyandır. Rüyasını anlatır, kartı albümüne girer.'), ('Topla', 'Farklı kartlar biriktir, Ödüller sayfasından Duck Coin al. Biriktirdikçe yeniden alırsın.')],
  y_tiers=[('Sıradan', '20 rüya'), ('Nadir', '5 rüya'), ('Efsane', '5 rüya')],
  y_rw=[('Sıradan rüya ödülü', '10 farklı kart', 10), ('Nadir rüya ödülü', '5 farklı kart', 30), ('Efsane rüya ödülü', '3 farklı kart', 100)],
  y_note='Bir günde ne kadar çok engel geçersen nadir rüya görme şansın o kadar artar.',
  y_alt='Oyundaki bir rüya kartı: ördek taç takmış, yastıklardan bir tahtta oturuyor',
  f_k='Arkadaşlar', f_t='Arkadaşlarınla daha eğlenceli',
  f_s='Arkadaşlarını kullanıcı adıyla ekle, kimin ördeği daha uzun süre uyanık kalacak görün.',
  vs_alt='Düelloda karşı karşıya iki ördek',
  fcards=[('⚔️', 'Canlı düello', 'Arkadaşınla aynı anda, aynı parkurda yarış. Bahis yok, sadece eğlence.'), ('🏆', 'Dünya sıralaması', 'Rekorunla dünyadaki oyuncular arasında kaçıncı olduğunu gör.'),
          ('🎁', 'Davet et, kazan', 'Arkadaşın oyunu senin linkinden kurup Google veya Apple hesabını bağlayınca ikiniz de 10 Duck Coin kazanırsınız. En fazla 10 davet.')],
  c_k='Duck Coin', c_t='Oyunun ekonomisi',
  c_s='Duck Coin oyunun para birimi. Oynayarak kazanır, yeni dünyalara ve görünümlere harcarsın. Marketteki her şey oynayarak açılabilir.',
  earn_t='Kazan', earn=['Daha uzağa uç: her 10 engelde bir, oraya ilk ulaştığında seni bir Duck Coin bekler.', 'Günlük ödül: her gün gir, ödülün büyüsün. 7. gün 5-10 coinlik sürpriz sandık.', 'Rozetler, madalyalar, seviyeler ve arkadaş davetleri de Duck Coin kazandırır.', 'Rüya Albümü: farklı rüya kartları biriktir, Duck Coin al.', 'İzle kazan: günde en fazla 4 kısa reklam, tamamen isteğe bağlı.'],
  spend_t='Harca', spend=['Tema paketleri, engeller ve ördekler', 'Gardırop eşyaları: saç, göz, gaga, desen, kanat ve aksesuarlar', 'Çarptıktan sonra devam et. Fiyat her seferinde artar, yani asıl önemli olan yine yetenek.'],
  opt_t='İsteğe bağlı satın alımlar', opt=['App Store veya Google Play üzerinden Duck Coin paketleri', 'Tek seferlik ödemeyle reklamları sonsuza dek kaldır', 'Tüm satın alımlar isteğe bağlıdır; oyunun tamamı ücretsiz oynanır.'],
  c_note='Fiyatların çoğu 10 ile 100 Duck Coin arasındadır.',
  p_k='Gizlilik', p_t='Gizliliğin ve hesabın',
  p_s='Verilerin, hakların ve hesabınla ilgili her şey tek yerde.',
  cards=[('privacy', '🔒', 'Hangi verileri neden topladığımız ve hakların.'), ('terms', '📜', 'Sleepy Duck\'ı oynamanın kuralları.'),
         ('delete', '🗑️', 'Hesabını ve verilerini oyunda ya da buradan sil.'), ('support', '💬', 'Sorun, hata ya da fikir mi? Bize yaz.')],
  safe=['13 yaş ve üzeri için tasarlandı.', 'Yaşın ve cinsiyetin sadece telefonunda kalır, sunucularımıza gönderilmez.',
        '16 yaş altı oyunculara sadece kişiselleştirilmemiş reklam gösterilir.', 'Her oyuncuyu bildirebilir veya engelleyebilirsin; bildirimler 24 saat içinde incelenir.',
        'Hesap açmadan oynayabilirsin.', 'Hesabını ve tüm verilerini istediğin an silebilirsin.'],
 ),
}


def build_home(L):
    c = HOME[L]
    u = UI[L]
    i = IDX[L]
    points = ''.join(f'<div class="point"><b>{n+1}</b><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for n, (t, d) in enumerate(c['points']))
    mechs = ''
    for img, t, badge, p, chips, alt in c['mechs']:
        b = f'<span class="badge">{e(badge)}</span><br>' if badge else ''
        ch = ''.join(f'<li><strong>{e(a)}</strong> · {e(d)}</li>' for a, d in chips)
        mechs += f'<div class="mech"><div class="phone"><img src="/img/{img}.webp" alt="{e(alt)}" width="540" height="960" loading="lazy"></div><div>{b}<h3>{e(t)}</h3><p>{e(p)}</p><ul class="chips">{ch}</ul></div></div>'
    themes = ''
    for k, n, ob, free in c['themes']:
        price = f'<span class="price free">{e(free)}</span>' if free else f'<span class="price">{e(c["coin_word"])}</span>'
        themes += f'<figure class="theme"><div class="phone"><img src="/img/theme-{k}.webp" alt="{e(n)}" width="540" height="960" loading="lazy"></div><figcaption>{e(n)}<small>{e(ob)}</small>{price}</figcaption></figure>'
    looks = ''.join(f'<div class="duckcard"><img src="/img/duck-s{n+1}.webp" alt="{e(a)}" loading="lazy"></div>' for n, a in enumerate(c['looks_alt']))
    cats = ''.join(f'<li><strong>{e(t)}</strong>{e(d)}</li>' for t, d in c['cats'])
    pd = ''.join(f'<figure><img src="/img/duck-{k}.webp" alt="" loading="lazy"><figcaption>{e(n)}</figcaption></figure>' for k, n in c['packducks'])
    lst = lambda xs: '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
    cards = ''.join(f'<a class="lcard" href="{PAIRS[k][i]}"><div class="ic" aria-hidden="true">{ic}</div><h3>{e(u[k])}</h3><p>{e(d)}</p></a>' for k, ic, d in c['cards'])
    aws = lambda kind, xs: ''.join(f'<li><img src="/img/{kind}-{k}.svg" alt="" width="56" height="56" loading="lazy"><strong>{e(n)}</strong><small>{e(d)}</small><span class="price">+{co}<span class="vh"> {e(c["coin_word"])}</span></span></li>' for k, n, d, co in xs)
    ypoints = ''.join(f'<div class="point"><b>{n+1}</b><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for n, (t, d) in enumerate(c['y_points']))
    ytiers = ''.join(f'<li class="t{n}"><strong>{e(t)}</strong> · {e(d)}</li>' for n, (t, d) in enumerate(c['y_tiers']))
    yrw = ''.join(f'<li class="t{n}"><strong>{e(t)}</strong><small>{e(d)}</small><span class="price">+{co}<span class="vh"> {e(c["coin_word"])}</span></span></li>' for n, (t, d, co) in enumerate(c['y_rw']))
    fcards = ''.join(f'<div class="ecard"><h3><span aria-hidden="true">{ic}</span>{e(t)}</h3><p>{e(d)}</p></div>' for ic, t, d in c['fcards'])
    safe = ''.join(f'<li>{e(s)}</li>' for s in c['safe'])
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Sleepy Duck", "operatingSystem": "Android, iOS",
          "applicationCategory": "GameApplication", "description": c['desc'], "image": SITE + "/img/icon-512.png?v=2", "inLanguage": L,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@type": "Person", "name": DEV},
          "sameAs": [s[1] for s in SOCIAL]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
    body = f'''<main id="main">
<section class="hero"><div class="cloud c1"></div><div class="cloud c2"></div><div class="cloud c3"></div>
<div class="wrap">
<div class="hero-duck"><img src="/img/duck-sleepy.webp" alt="" width="760" height="494" fetchpriority="high"><span class="zz a" aria-hidden="true">z</span><span class="zz b" aria-hidden="true">z</span><span class="zz c" aria-hidden="true">Z</span></div>
<div class="hero-text">
{logo('h1')}
<p class="tag ol">{c['tag']}</p>
<p class="lead">{e(c['lead'])}</p>
<p class="launch">{e(c['launch'])}</p>
{store_buttons(L)}
{socials()}
</div>
</div><div class="ground" aria-hidden="true"></div></section>

<section class="s-cream" id="game"><div class="wrap intro">
<div><span class="kicker">{e(c['g_k'])}</span><h2 class="ol">{e(c['g_t'])}</h2><p class="sub" style="margin-bottom:0">{e(c['g_p'])}</p>
<div class="points">{points}</div></div>
<div class="phone"><img src="/img/shot-pond.webp" alt="" width="540" height="960" loading="lazy"></div>
</div></section>

<section class="s-sky" id="dangers"><div class="wrap">
<div class="center"><span class="kicker">{e(c['d_k'])}</span><h2 class="ol">{e(c['d_t'])}</h2><p class="sub">{e(c['d_s'])}</p></div>
<div class="mechs">{mechs}</div>
<p class="swipe" aria-hidden="true">{e(c['swipe'])}</p>
</div></section>

<section class="s-cream" id="themes"><div class="wrap">
<div class="center"><span class="kicker">{e(c['t_k'])}</span><h2 class="ol">{e(c['t_t'])}</h2><p class="sub">{e(c['t_s'])}</p></div>
<div class="themes">{themes}</div>
<p class="swipe" aria-hidden="true">{e(c['swipe'])}</p>
<p class="more">{e(c['t_more'])}</p>
</div></section>

<section class="s-white" id="shop"><div class="wrap">
<div class="wardrobe">
<div><span class="kicker">{e(c['s_k'])}</span><h2 class="ol">{e(c['s_t'])}</h2><p class="sub" style="margin-bottom:0">{e(c['s_p'])}</p><ul class="cats">{cats}</ul></div>
<div class="duckgrid">{looks}</div>
</div>
<p class="center sub" style="margin:44px auto 0;font-weight:700">{e(c['s_ducks'])}</p>
<div class="packducks" style="margin-top:14px">{pd}</div>
</div></section>

<section class="s-cream" id="rewards"><div class="wrap">
<div class="center"><span class="kicker">{e(c['r_k'])}</span><h2 class="ol">{e(c['r_t'])}</h2><p class="sub">{e(c['r_s'])}</p></div>
<div class="rew">
<div class="phone"><img src="/img/shot-badges-{L}.webp" alt="{e(c['r_alt'])}" width="540" height="960" loading="lazy"></div>
<div>
<div class="lvbox"><div class="lvbar" aria-hidden="true"><i></i><span class="lvstar"><svg viewBox="0 0 40 40"><defs><linearGradient id="lvSG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ff6ec"/><stop offset=".55" stop-color="#1cc4cf"/><stop offset="1" stop-color="#0f97ab"/></linearGradient></defs><path d="M20.00 1.20L24.59 8.91L33.29 6.71L31.09 15.41L38.80 20.00L31.09 24.59L33.29 33.29L24.59 31.09L20.00 38.80L15.41 31.09L6.71 33.29L8.91 24.59L1.20 20.00L8.91 15.41L6.71 6.71L15.41 8.91Z"/></svg><b>8</b></span></div><h3>{e(c['r_lv'][0])}</h3><p>{e(c['r_lv'][1])}</p></div>
<h3 class="awt">{e(c['r_b'])}</h3><ul class="aws b5">{aws('badge', c['badges'])}</ul>
<h3 class="awt">{e(c['r_m'])}</h3><ul class="aws">{aws('medal', c['medals'])}</ul>
</div></div>
</div></section>

<section class="s-dream" id="dreams"><div class="wrap intro">
<div><span class="kicker">{e(c['y_k'])}</span><h2 class="ol">{e(c['y_t'])}</h2><p class="sub" style="margin-bottom:0">{e(c['y_p'])}</p>
<div class="points">{ypoints}</div>
<ul class="chips ytiers">{ytiers}</ul>
<ul class="yrw">{yrw}</ul>
<p class="ynote">{e(c['y_note'])}</p></div>
<div class="phone"><img src="/img/shot-dream-{L}.webp" alt="{e(c['y_alt'])}" width="540" height="960" loading="lazy"></div>
</div></section>

<section class="s-white" id="friends"><div class="wrap">
<div class="center"><span class="kicker">{e(c['f_k'])}</span><h2 class="ol">{e(c['f_t'])}</h2><p class="sub">{e(c['f_s'])}</p></div>
<div class="vs" role="img" aria-label="{e(c['vs_alt'])}"><img src="/img/duel-a.webp" alt="" width="420" height="253" loading="lazy"><span aria-hidden="true">VS</span><img class="flip" src="/img/duel-b.webp" alt="" width="420" height="259" loading="lazy"></div>
<div class="econ">{fcards}</div>
</div></section>

<section class="s-sky" id="coins"><div class="wrap">
<div class="center"><span class="kicker" lang="en">{e(c['c_k'])}</span><h2 class="ol">{e(c['c_t'])}</h2><p class="sub">{e(c['c_s'])}</p></div>
<div class="econ">
<div class="ecard"><h3><span class="coin" aria-hidden="true">+</span>{e(c['earn_t'])}</h3>{lst(c['earn'])}</div>
<div class="ecard"><h3><span class="coin" aria-hidden="true">−</span>{e(c['spend_t'])}</h3>{lst(c['spend'])}</div>
<div class="ecard"><h3><span class="coin" aria-hidden="true">★</span>{e(c['opt_t'])}</h3>{lst(c['opt'])}</div>
</div>
<p class="note">{e(c['c_note'])}</p>
</div></section>

<section class="s-cream" id="privacy"><div class="wrap">
<div class="center"><span class="kicker">{e(c['p_k'])}</span><h2 class="ol">{e(c['p_t'])}</h2><p class="sub">{e(c['p_s'])}</p></div>
<div class="legal">{cards}</div>
<ul class="safe">{safe}</ul>
</div></section>
</main>
'''
    write(page_path('home', L), head(L, 'home', c['title'], c['desc'], extra) + topbar(L, 'home') + body + footer(L))


# ---------------------------------------------------------------- Hukuki metinler (legal.md'den)
def fix_domain(s, L):
    del_url = f'{DOMAIN}/delete-account' if L == 'en' else f'{DOMAIN}/tr/hesap-silme'
    s = s.replace('sleepyduck.com.tr/hesap-silme', del_url)
    return s.replace('sleepyduck.com.tr', DOMAIN)


def md_inline(s, L):
    s = e(fix_domain(s, L))
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]', r'<span class="fill">[\1]</span>', s)  # doldurulacak alanlar
    dl = PAIRS['delete'][IDX[L]]
    s = re.sub(re.escape(DOMAIN) + r'(/delete-account|/tr/hesap-silme)', lambda m: f'<a href="{dl}">{DOMAIN}{m.group(1)}</a>', s)
    s = s.replace(EMAIL, f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return s


def md_block(lines, L):
    out, toc, i = [], [], 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('### '):
            t = ln[4:].strip(); hid = 's' + str(len(toc) + 1); toc.append((hid, t))
            out.append(f'<h2 id="{hid}">{md_inline(t, L)}</h2>'); i += 1
        elif ln.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append(f'<li>{md_inline(lines[i][2:], L)}</li>'); i += 1
            out.append('<ul>' + ''.join(items) + '</ul>')
        elif ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            th = ''.join(f'<th scope="col">{md_inline(c, L)}</th>' for c in rows[0])
            tb = ''.join('<tr>' + ''.join(f'<td>{md_inline(c, L)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
        elif ln.strip():
            out.append(f'<p>{md_inline(ln, L)}</p>'); i += 1
        else:
            i += 1
    return out, toc


def legal_sections():
    secs, cur = {}, None
    for ln in open(os.path.join(HERE, 'legal.md'), encoding='utf-8').read().split('\n'):
        if ln.startswith('## '):
            cur = ln[3:].strip(); secs[cur] = []
        elif cur:
            secs[cur].append(ln)
    return secs


LEGAL = [
 ('privacy', 'en', 'Privacy Policy (English)', 'Privacy Policy', 'What personal data Sleepy Duck collects, why, and the rights you have.'),
 ('privacy', 'tr', 'Gizlilik Politikası ve KVKK Aydınlatma Metni (Türkçe)', 'Gizlilik Politikası ve KVKK Aydınlatma Metni', 'Sleepy Duck\'ın hangi kişisel verileri neden işlediği ve haklarını nasıl kullanabileceğin.'),
 ('terms', 'en', 'Terms of Use (English)', 'Terms of Use', f'The terms for using the Sleepy Duck game and the {DOMAIN} website.'),
 ('terms', 'tr', 'Kullanım Koşulları (Türkçe)', 'Kullanım Koşulları', f'Sleepy Duck oyununu ve {DOMAIN} sitesini kullanma koşulları.'),
]


def build_legal():
    secs = legal_sections()
    for key, L, src, title, desc in LEGAL:
        lines = list(secs[src])
        eff = ''
        if lines and (lines[0].startswith('Yürürlük') or lines[0].startswith('Effective')):
            eff = lines.pop(0)
        blocks, toc = md_block(lines, L)
        tocl = ''.join(f'<li><a href="#{h}">{e(t)}</a></li>' for h, t in toc)
        tocbox = f'<nav class="toc" aria-label="{UI[L]["contents"]}"><strong>{UI[L]["contents"]}</strong><ul>{tocl}</ul></nav>' if toc else ''
        body = f'''<main id="main">
<div class="page-head"><div class="wrap" style="max-width:840px"><h1 class="ol">{e(title)}</h1><p>{md_inline(eff, L)}</p></div></div>
<div class="doc"><div class="wrap">
{tocbox}
{''.join(blocks)}
</div></div>
</main>
'''
        write(page_path(key, L), head(L, key, f'{title} – Sleepy Duck', desc) + topbar(L, key) + body + footer(L))


# ---------------------------------------------------------------- Hesap silme
DELETE = {
 'en': dict(title='Delete your account and data', desc='How to delete your Sleepy Duck account and its data.',
  intro=f'This page explains how to delete your account and data in <strong>Sleepy Duck</strong>, a game developed by {DEV}.',
  a_t='In the game (fastest)',
  a_steps=['Open Sleepy Duck.', 'Open the menu at the top left and go to <span class="path">Profile</span>.', 'Tap <span class="path">Delete my account and data</span> and confirm.'],
  a_note='Your account and data start being deleted right away.',
  b_t='If the game is not installed',
  b_text=f'Email <a href="mailto:{EMAIL}">{EMAIL}</a> from the email address linked to your account, with <strong>Account deletion request</strong> as the subject, and include your username. After verifying it\'s you, we delete your account within 30 days and confirm by email.',
  b_btn='Send a request by email', subj='Account deletion request', mbody='Hello, I would like my Sleepy Duck account and data to be deleted.\nMy username: ',
  c_t='What gets deleted', c_list=['Your account and sign-in details (email, Google or Apple link)', 'Your username and avatar', 'Your scores and leaderboard records', 'Your friends list, friend requests and duel results', 'Your Duck Coin balance and unlocked packs, themes, ducks and purchased content', 'Your badges and medals'],
  d_t='What we keep, and for how long', d_list=['Purchase records (product ID, transaction ID, date): for the legally required period. Your payment details never reach us.', 'Backups: fully removed within 30 days after deletion.', 'Age and gender stored on your phone: removed when you uninstall the app.'],
  e_t='Good to know', e_text='Deletion cannot be undone. Deleted Duck Coins and unlocked content cannot be restored, and no refund is given except where the law requires it. See our <a href="/privacy">Privacy Policy</a> for details.'),
 'tr': dict(title='Hesabını ve verilerini sil', desc='Sleepy Duck hesabını ve ona bağlı verileri silme adımları.',
  intro=f'Bu sayfa, {DEV} tarafından geliştirilen <strong>Sleepy Duck</strong> oyunundaki hesabını ve verilerini nasıl silebileceğini anlatır.',
  a_t='Oyunun içinden (en hızlı yol)',
  a_steps=['Sleepy Duck\'ı aç.', 'Sol üstteki menüden <span class="path">Profilim</span> bölümüne gir.', '<span class="path">Hesabımı ve verilerimi sil</span> düğmesine dokun ve onayla.'],
  a_note='Hesabın ve verilerin hemen silinmeye başlar.',
  b_t='Oyun telefonunda yüklü değilse',
  b_text=f'Hesabına bağlı e-posta adresinden <a href="mailto:{EMAIL}">{EMAIL}</a> adresine, konu kısmına <strong>Hesap silme talebi</strong> yazarak e-posta gönder ve kullanıcı adını ekle. Kimliğini doğruladıktan sonra hesabını en geç 30 gün içinde sileriz ve sana e-postayla haber veririz.',
  b_btn='E-posta ile talep gönder', subj='Hesap silme talebi', mbody='Merhaba, Sleepy Duck hesabımın ve verilerimin silinmesini istiyorum.\nKullanıcı adım: ',
  c_t='Neler silinir?', c_list=['Hesabın ve giriş bilgilerin (e-posta, Google veya Apple bağlantısı)', 'Kullanıcı adın ve avatarın', 'Skorların ve sıralama kayıtların', 'Arkadaş listen, arkadaşlık istekleri ve düello sonuçların', 'Duck Coin bakiyen, açtığın paketler, temalar, ördekler ve satın aldığın içerikler', 'Rozetlerin ve madalyaların'],
  d_t='Neler saklanır, ne kadar süre?', d_list=['Satın alım kayıtları (ürün kodu, işlem numarası, tarih): yasal saklama süreleri boyunca. Ödeme bilgilerin bize hiç gelmez.', 'Yedekler: silmeden sonra en geç 30 gün içinde tamamen kalkar.', 'Telefonunda kalan yaş ve cinsiyet bilgisi: uygulamayı sildiğinde kendiliğinden silinir.'],
  e_t='Bilmen gerekenler', e_text='Silme işlemi geri alınamaz. Silinen Duck Coin\'ler ve açılan içerikler geri getirilemez; kanunun zorunlu kıldığı haller dışında bunun için iade yapılmaz. Ayrıntılar için <a href="/tr/gizlilik">Gizlilik Politikası</a>\'na bakabilirsin.'),
}


def build_delete(L):
    from urllib.parse import quote
    c = DELETE[L]
    steps = ''.join(f'<li>{s}</li>' for s in c['a_steps'])
    mailto = f'mailto:{EMAIL}?subject={quote(c["subj"])}&amp;body={quote(c["mbody"])}'
    body = f'''<main id="main">
<div class="page-head"><div class="wrap" style="max-width:840px"><h1 class="ol">{e(c['title'])}</h1><p>{c['intro']}</p></div></div>
<div class="doc"><div class="wrap">
<div class="box"><h2>{e(c['a_t'])}</h2><ol class="steps-list">{steps}</ol><p>{e(c['a_note'])}</p></div>
<div class="box"><h2>{e(c['b_t'])}</h2><p>{c['b_text']}</p><p><a class="btn" href="{mailto}">{e(c['b_btn'])}</a></p></div>
<h2>{e(c['c_t'])}</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in c['c_list'])}</ul>
<h2>{e(c['d_t'])}</h2><ul>{''.join(f'<li>{x}</li>' for x in c['d_list'])}</ul>
<h2>{e(c['e_t'])}</h2><p>{c['e_text']}</p>
</div></div>
</main>
'''
    write(page_path('delete', L), head(L, 'delete', f'{c["title"]} – Sleepy Duck', c['desc']) + topbar(L, 'delete') + body + footer(L))


# ---------------------------------------------------------------- Destek
SUPPORT = {
 'en': dict(title='Support', desc='Help and contact for Sleepy Duck.', intro='Got a problem or an idea? Don\'t hesitate to get in touch.',
  mail_t='Email us', mail_text=f'Send an email to <a href="mailto:{EMAIL}">{EMAIL}</a>. We usually reply within a few days. If you\'re reporting a bug, please include your phone model, the game version (at the bottom of Settings) and a short description of what happened.',
  report_t='Reporting a player', report_text='If you see an inappropriate username or behaviour, open that player\'s profile in the game and tap <span class="path">Report</span> or <span class="path">Block</span>. Reports are reviewed within 24 hours.',
  social_t='Follow Sleepy Duck', social_text=f'News, updates and new theme packs are announced on our social media accounts: <strong>@{HANDLE}</strong>',
  links_t='Useful links'),
 'tr': dict(title='Destek', desc='Sleepy Duck için yardım ve iletişim.', intro='Bir sorun mu var, yoksa bir fikrin mi? Yazmaktan çekinme.',
  mail_t='Bize yaz', mail_text=f'<a href="mailto:{EMAIL}">{EMAIL}</a> adresine e-posta gönderebilirsin. Genellikle birkaç gün içinde cevap veririz. Bir hata bildiriyorsan telefon modelini, oyunun sürümünü (Ayarlar\'ın en altında) ve neler olduğunu kısaca yazarsan çok yardımcı olur.',
  report_t='Bir oyuncuyu bildirmek', report_text='Uygunsuz bir kullanıcı adı ya da davranış gördüysen oyunda o oyuncunun profilini aç ve <span class="path">Bildir</span> veya <span class="path">Engelle</span>\'ye dokun. Bildirimler 24 saat içinde incelenir.',
  social_t='Sleepy Duck\'ı takip et', social_text=f'Haberler, güncellemeler ve yeni tema paketleri sosyal medya hesaplarımızda duyurulur: <strong>@{HANDLE}</strong>',
  links_t='Faydalı bağlantılar'),
}


def build_support(L):
    c = SUPPORT[L]
    u = UI[L]
    i = IDX[L]
    links = ''.join(f'<li><a href="{PAIRS[k][i]}">{u[k]}</a></li>' for k in ('delete', 'privacy', 'terms'))
    body = f'''<main id="main">
<div class="page-head"><div class="wrap" style="max-width:840px"><h1 class="ol">{e(c['title'])}</h1><p>{e(c['intro'])}</p></div></div>
<div class="doc"><div class="wrap">
<div class="box"><h2>{e(c['mail_t'])}</h2><p>{c['mail_text']}</p><p><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="box"><h2>{e(c['report_t'])}</h2><p>{c['report_text']}</p></div>
<div class="box"><h2>{e(c['social_t'])}</h2><p>{c['social_text']}</p>{socials().replace('class="socials"', 'class="socials" style="justify-content:flex-start"')}</div>
<h2>{e(c['links_t'])}</h2><ul>{links}</ul>
</div></div>
</main>
'''
    write(page_path('support', L), head(L, 'support', f'{c["title"]} – Sleepy Duck', c['desc']) + topbar(L, 'support') + body + footer(L))


# ---------------------------------------------------------------- Davet (/invite/<kullanıcı adı> ve /davet/<kullanıcı adı>)
def build_invite():
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>You're invited to Sleepy Duck!</title>
<meta name="description" content="Your friend invited you to Sleepy Duck. Keep the sleepy duck awake and duel each other!">
<meta name="robots" content="noindex">
<meta property="og:title" content="You're invited to Sleepy Duck! · Sleepy Duck'a davet edildin!">
<meta property="og:description" content="Don't let the duck fall asleep! · Ördeğin uyumasına izin verme!">
<meta property="og:image" content="{SITE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#78c1ef">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png?v=2">
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
</head>
<body>
<header class="top"><div class="wrap"><a class="brand ol" href="/"><img src="/img/icon-192.png?v=2" alt="" width="42" height="42">Sleepy Duck</a></div></header>
<main class="invite">
<div class="icard">
<img class="duckimg" src="/img/duck-awake.webp" alt="" width="420" height="275">
<div data-l="en">
<h1><span class="who"></span> invited you to Sleepy Duck!</h1>
<p>Get the game, then search for this username in <span class="path">Social › Add friend</span> to become friends and duel.</p>
{store_buttons('en')}
</div>
<div data-l="tr" hidden>
<h1><span class="who"></span> seni Sleepy Duck'a davet ediyor!</h1>
<p>Oyunu indir, sonra <span class="path">Sosyal › Arkadaş ekle</span> bölümünde bu kullanıcı adını arayıp arkadaş ol ve düelloda karşılaşın.</p>
{store_buttons('tr')}
</div>
<div class="code"><code class="uname"></code><button class="btn ghost" type="button" id="cp"></button></div>
</div>
</main>
<script>
(function(){{
  var L=(navigator.language||'en').toLowerCase().indexOf('tr')===0?'tr':'en';
  document.documentElement.lang=L;
  document.querySelectorAll('[data-l]').forEach(function(d){{d.hidden=d.getAttribute('data-l')!==L}});
  if(L==='tr')document.title="Sleepy Duck'a davet edildin!";
  var m=location.pathname.match(/\\/(?:davet|invite)\\/([^\\/?#]+)/);
  var seg=m?decodeURIComponent(m[1]).toLowerCase():'';
  var ok=/^[a-z0-9_]{{3,16}}$/.test(seg);
  var name=ok?'@'+seg:(L==='tr'?'Bir arkadaşın':'A friend');
  document.querySelectorAll('.who').forEach(function(s){{s.textContent=name}});
  var box=document.querySelector('.code'),b=document.getElementById('cp');
  if(!ok){{box.hidden=true;return}}
  document.querySelector('.uname').textContent='@'+seg;
  b.textContent=L==='tr'?'Kopyala':'Copy';
  b.addEventListener('click',function(){{
    if(navigator.clipboard)navigator.clipboard.writeText(seg).then(function(){{b.textContent=L==='tr'?'Kopyalandı!':'Copied!'}},function(){{}});
  }});
}})();
</script>
</body>
</html>
'''
    write('/invite.html', page)


def build_ref():
    """Davet et, kazan: https://sleepyduckgame.com/d/KOD . Android kodu Play kurulum bilgisine (referrer) yazar,
    iPhone'da İndir düğmesi linki panoya kopyalar; oyun ilk açılışta okur. Mağazalar LAUNCH tarihinde açılır (?test=1 hemen açar)."""
    txt = {'en': dict(h='Your friend invited you to Sleepy Duck!', p='Install the game from this page and link your Google or Apple account: you both get <b>10 Duck Coins</b>!',
                      soon='The game launches on January 11. Keep this link and install from here that day.', get='Get it on', when='January 11 on', tip='On iPhone, tap "Allow Paste" when the game opens for the first time, so your gift is not lost.'),
           'tr': dict(h='Arkadaşın seni Sleepy Duck\'a davet ediyor!', p='Oyunu bu sayfadan kur, Google veya Apple hesabını bağla: ikiniz de <b>10 Duck Coin</b> kazanın!',
                      soon='Oyun 11 Ocak\'ta çıkıyor. Bu linki sakla, o gün oyunu buradan kur.', get='Hemen indir', when='11 Ocak\'ta', tip='iPhone\'da oyun ilk açıldığında "Yapıştırmaya İzin Ver"e dokun, hediyen kaybolmasın.')}
    blocks = ''
    for L, t in txt.items():
        btn = ''.join(f'<a class="store" data-s="{s}" role="link" aria-disabled="true" data-get="{e(t["get"])}">{ic}<span><small>{e(t["when"])}</small>{n}</span></a>'
                      for s, n, ic in (('play', 'Google Play', ICON_PLAY), ('ios', 'App Store', ICON_APP)))
        blocks += f'<div data-l="{L}" lang="{L}"{"" if L == "en" else " hidden"}><h1>{e(t["h"])}</h1><p>{t["p"]}</p><p class="soon"><b>{e(t["soon"])}</b></p><div class="stores">{btn}</div><p class="tip" hidden style="margin:16px 0 0;font-size:15px">{e(t["tip"])}</p></div>'
    write('/d.html', f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>You're invited to Sleepy Duck!</title>
<meta name="description" content="Install Sleepy Duck from your friend's link and you both get 10 Duck Coins.">
<meta name="robots" content="noindex">
<meta property="og:title" content="You're invited to Sleepy Duck! · Sleepy Duck'a davet edildin!">
<meta property="og:description" content="Install from this link and you both get 10 coins! · Bu linkten kur, ikiniz de 10 coin kazanın!">
<meta property="og:image" content="{SITE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#78c1ef">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png?v=2">
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
</head>
<body>
<header class="top"><div class="wrap"><a class="brand ol" href="/"><img src="/img/icon-192.png?v=2" alt="" width="42" height="42">Sleepy Duck</a></div></header>
<main class="invite"><div class="icard">
<img class="duckimg" src="/img/duck-awake.webp" alt="" width="420" height="275">
{blocks}
</div></main>
<script>
(function(){{
  var L=(navigator.language||'en').toLowerCase().indexOf('tr')===0?'tr':'en',D=document;
  D.documentElement.lang=L;
  D.querySelectorAll('[data-l]').forEach(function(d){{d.hidden=d.getAttribute('data-l')!==L}});
  if(L==='tr')D.title="Sleepy Duck'a davet edildin!";
  var m=location.pathname.match(/\\/d\\/([A-Za-z2-9]{{6}})\\/?$/),code=m?m[1].toUpperCase():'';
  var open=Date.now()>=Date.parse('{LAUNCH}')||/[?&]test=1/.test(location.search);
  var ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1),and=/Android/.test(ua);
  if(!open)return;
  D.querySelectorAll('.soon').forEach(function(x){{x.hidden=true}});
  if(ios&&code)D.querySelectorAll('.tip').forEach(function(x){{x.hidden=false}});
  D.querySelectorAll('.store').forEach(function(a){{
    var s=a.getAttribute('data-s');
    if((ios&&s==='play')||(and&&s==='ios')){{a.style.display='none';return}}
    a.removeAttribute('aria-disabled');a.removeAttribute('role');
    a.querySelector('small').textContent=a.getAttribute('data-get');
    a.href=s==='play'?'{PLAY_PAGE}'+(code?'&referrer='+encodeURIComponent('sdref='+code):''):'{APPSTORE_PAGE}';
    if(s==='ios'&&code)a.addEventListener('click',function(ev){{
      if(!navigator.clipboard)return;
      ev.preventDefault();var go=function(){{location.href=a.href}};
      navigator.clipboard.writeText('{SITE}/d/'+code).then(go,go);
    }});
  }});
}})();
</script>
</body>
</html>
''')


# ---------------------------------------------------------------- 404, manifest, robots, sitemap
def build_misc():
    write('/404.html', f'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found · Sayfa bulunamadı – Sleepy Duck</title><meta name="robots" content="noindex">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png?v=2"><link rel="stylesheet" href="/fonts/fonts.css"><link rel="stylesheet" href="/css/site.css?v={CSS_V}"></head>
<body>
<header class="top"><div class="wrap"><a class="brand ol" href="/"><img src="/img/icon-192.png?v=2" alt="" width="42" height="42">Sleepy Duck</a></div></header>
<main class="invite"><div class="icard">
<img class="duckimg" src="/img/duck-sleepy.webp" alt="" width="760" height="494">
<h1>Zzz… This page fell asleep.</h1><p>We couldn't find the page you were looking for.</p>
<p lang="tr" style="margin-top:-8px">Zzz… Bu sayfa uyuyakalmış. Aradığın sayfa bulunamadı.</p>
<p><a class="btn" href="/">Home</a> &nbsp; <a class="btn ghost" href="/tr/">Ana sayfa</a></p>
</div></main>
</body></html>
''')
    write('/site.webmanifest', json.dumps({"name": "Sleepy Duck", "short_name": "Sleepy Duck", "icons": [
        {"src": "/img/icon-192.png?v=2", "sizes": "192x192", "type": "image/png"}, {"src": "/img/icon-512.png?v=2", "sizes": "512x512", "type": "image/png"}],
        "theme_color": "#78c1ef", "background_color": "#78c1ef", "display": "browser"}, indent=1))
    write('/robots.txt', f'User-agent: *\nDisallow: /davet/\nDisallow: /invite/\nDisallow: /d/\nSitemap: {SITE}/sitemap.xml\n')
    urls = ''
    for k, (en, tr) in PAIRS.items():
        for u in (en, tr):
            urls += (f'<url><loc>{SITE}{u}</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>'
                     f'<xhtml:link rel="alternate" hreflang="tr" href="{SITE}{tr}"/></url>\n')
    write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')


if __name__ == '__main__':
    for L in ('en', 'tr'):
        build_home(L); build_delete(L); build_support(L)
    build_legal(); build_invite(); build_ref(); build_misc()
    print('Site üretildi:', os.path.abspath(ROOT))
