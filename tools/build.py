#!/usr/bin/env python3
"""Build www/index.html (what the Android app loads) from src/game.html.
Wraps the game in a full HTML page and swaps the Google Fonts link for the bundled font files,
so the app works with no internet."""
import pathlib,re
root=pathlib.Path(__file__).resolve().parent.parent
src=(root/'src'/'game.html').read_text(encoding='utf-8')
faces=[]
for fam,name,weights in (('Rozha One','rozha-one',(400,)),('Mukta','mukta',(400,600,800))):
    for w in weights:
        for sub,rng in (('devanagari','U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF'),('latin','U+0000-00FF,U+2013-2014,U+2018-201D,U+2022,U+2026,U+2212')):
            faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:swap;src:url(fonts/{name}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}")
src,n=re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>','<style>'+''.join(faces)+'</style>',src)
assert n==1,'font link not found'
head='<!doctype html>\n<html lang="hi">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">\n<style>html,body{margin:0}img{max-width:100%}[hidden]{display:none!important}:root{padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px);box-sizing:border-box}</style>\n</head>\n<body>\n'
(root/'www'/'index.html').write_text(head+src+'\n</body>\n</html>\n',encoding='utf-8')
print('built www/index.html')
