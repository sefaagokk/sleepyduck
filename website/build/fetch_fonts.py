#!/usr/bin/env python3
"""Baloo 2 yazı tipini (latin + latin-ext) Google Fonts'tan indirip public/fonts/ altına koyar.
GitHub Actions yayın sırasında çalıştırır; elle çalıştırmak da serbest: python3 build/fetch_fonts.py"""
import os, re, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'public', 'fonts')
CSS = 'https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&display=swap'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30).read()
os.makedirs(OUT, exist_ok=True)
css = get(CSS).decode()
blocks = re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*{[^}]*})', css)
out = []
for subset, block in blocks:
    if subset not in ('latin', 'latin-ext'):
        continue
    url = re.search(r'url\((https://[^)]+\.woff2)\)', block).group(1)
    name = 'baloo2-' + subset + '-' + re.search(r'font-weight:\s*([\d ]+);', block).group(1).replace(' ', '-') + '.woff2'
    path = os.path.join(OUT, name)
    if not os.path.exists(path):
        open(path, 'wb').write(get(url))
    out.append(f'/* {subset} */\n' + block.replace(url, '/fonts/' + name))
if not out:
    raise SystemExit('Font CSS içinde latin bloğu bulunamadı')
open(os.path.join(OUT, 'fonts.css'), 'w').write('\n'.join(out) + '\n')
print(len(out), 'font bloğu yazıldı')
