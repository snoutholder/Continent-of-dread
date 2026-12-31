#!/usr/bin/env python3
"""Freeze the current main game (index.html) into beta/, the copy that beta players get.

    python3 tools/make_beta.py 1 "27 Dec 2026"

beta/ changes only when this is run, so work on the main game never reaches beta players by accident.
Beta saves have their own keys. Keep them the same from one beta to the next, or players lose their games.
beta/preview.jpg, the picture shown with a shared link, is kept as it is.
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT, ROOT / 'beta'
URL = 'https://snoutholder.github.io/Continent-of-dread/beta/'
ABOUT = 'Lead a stranded colony on a hostile continent. Found towns, learn from the enemies you beat, and stop what sleeps at its heart.'


def main(number, date):
    label = f'Beta {int(number)}, {date}'
    s = (SRC / 'index.html').read_text(encoding='utf-8')

    def swap(old, new, count=1):
        nonlocal s
        found = s.count(old)
        if found != count:
            sys.exit(f'Expected {count} of this in index.html, found {found}: {old[:90]}')
        s = s.replace(old, new)

    def swap_re(pattern, new):
        nonlocal s
        s, found = re.subn(pattern, lambda m: new, s)
        if found != 1:
            sys.exit(f'Expected 1 match in index.html, found {found}: {pattern}')

    # name, and the card that chat apps show for the link
    swap('<title>Continent of Dread</title>', f'''<title>Continent of Dread (beta)</title>
<meta name="robots" content="noindex">
<meta name="description" content="{ABOUT}">
<meta property="og:type" content="website">
<meta property="og:title" content="Continent of Dread (beta)">
<meta property="og:description" content="{ABOUT}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}preview.jpg">
<meta name="twitter:card" content="summary_large_image">''')
    swap_re(r'<meta name="claude:search"[^>]*>\n', '')
    swap("const COPY='';", f"const COPY='<p class=\"m\">{label}</p>';")
    swap_re(r'// this address had another version until [^\n]*\nfunction classicNote\(\)[^\n]*\n[^\n]*\n', '')
    swap('${classicNote()}', '')

    # its own saves and settings, apart from the main game on the same site
    swap("'continent-of-dread-bold-save-v1'", "'continent-of-dread-beta-save-v1'")
    s = s.replace("'codbold-", "'codbeta-").replace("'cod-sound'", "'codbeta-sound'")

    # the sound files are shared with the main game, one folder up
    swap("const AMB_DIR='sounds/'", "const AMB_DIR='../sounds/'")

    # no way out to the other versions, and the menu says which beta this is
    swap('<button data-m="versions">All versions</button>', '')
    swap("showModal(`<h2>Menu</h2><div class=\"menu\">", f"showModal(`<h2>Menu</h2><p class=\"m\">{label}</p><div class=\"menu\">")

    # phones: a first screen that gets rid of the browser's bars
    swap('<meta name="mobile-web-app-capable" content="yes">', '''<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Dread">''')
    register = "<script>if('serviceWorker' in navigator"
    swap(register, (ROOT / 'tools' / 'beta_start.html').read_text(encoding='utf-8') + register)

    # words meant for the developer
    swap_re(r'<button data-m="late" class="sm"[^>]*>Late-game test start</button>', '')
    swap('Please tell Claude this message.', f'Please send this message to whoever shared the game with you ({label}).')
    swap('Turn 60: the prototype checkpoint', 'You have lasted 60 turns')
    swap_re(r"<p>This is where the prototype's 60-turn test ends\..*?</p>",
            '<p>The game goes on, but this is a good time to tell whoever shared it with you what you think. What was fun? What was confusing? Was it too easy or too hard?</p>')

    OUT.mkdir(exist_ok=True)
    (OUT / 'index.html').write_text(s, encoding='utf-8')
    for icon in ('icon-192.png', 'icon-512.png'):
        shutil.copyfile(SRC / icon, OUT / icon)
    m = json.loads((SRC / 'manifest.webmanifest').read_text(encoding='utf-8'))
    m.update(id='/Continent-of-dread/beta/', name='Continent of Dread (beta)', short_name='Dread', description=ABOUT)
    (OUT / 'manifest.webmanifest').write_text(json.dumps(m, separators=(',', ':')) + '\n', encoding='utf-8')
    sw = (SRC / 'sw.js').read_text(encoding='utf-8')
    if sw.count("'cod-v1'") != 1:
        sys.exit('sw.js no longer names its cache cod-v1')
    (OUT / 'sw.js').write_text(sw.replace("'cod-v1'", "'cod-beta-v1'"), encoding='utf-8')
    print(f'beta/ is now {label}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
