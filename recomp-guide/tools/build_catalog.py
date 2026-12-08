#!/usr/bin/env python3
"""Rebuilds README.md, README.pt-BR.md, the two library indexes and the watchlist from catalog.json.

Usage: python3 recomp-guide/tools/build_catalog.py
To add or move a game: move its folder, edit catalog.json, run this script.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = json.load(open(os.path.join(HERE, 'catalog.json'), encoding='utf8'))
CONSOLES = DATA['consoles']          # display order
ORDER = list(CONSOLES)
ICON = {'ready': '🟢', 'almost': '🟡', 'adapt': '🔵', 'ours': '🟣'}
RANK = {'ready': 0, 'almost': 1, 'adapt': 2, 'ours': 3}
LIB = {'ready': 'games-recompiled', 'almost': 'games-in-progress', 'adapt': 'games-in-progress', 'ours': 'games-in-progress'}
GAMES = sorted(DATA['games'], key=lambda g: (ORDER.index(g['console']), RANK[g['status']], g['name'].lower().replace('the ', '', 1) if g['name'].startswith('The ') else g['name'].lower()))
READY = [g for g in GAMES if g['status'] == 'ready']
WIP = [g for g in GAMES if g['status'] != 'ready']
WATCH = DATA['watchlist']
NW = {k: sum(len(v) for v in WATCH.values()) if k == 'all' else len(WATCH[k]) for k in ['all'] + list(WATCH)}
DATE = DATA['checked']


def path(g, base=''):
    p = '%s/%s/%s/README.md' % (LIB[g['status']], g['console'], g['folder'])
    return os.path.relpath(p, base) if base else p


def apk(g, t):
    if g['status'] == 'ours' and not g.get('release'):
        return t['notyet']
    u = 'https://github.com/%s/releases' % g['repo']
    if not g.get('release'):
        return '[%s](%s)' % (t['build'], u)
    return '[⬇️ %s](%s)' % (g['release'], u) + (' · %d MB' % g['mb'] if g.get('mb') else '')


def by(g):
    return '[%s](https://github.com/%s)' % (g['repo'].split('/')[0], g['repo'])


def txt(g, f, lang):
    return (g.get(f + '_pt') if lang == 'pt' else None) or g.get(f) or '—'


def table(games, t, lang, base='', status=False, notes=False, console=True):
    h = (['']if status else []) + ([t['console']] if console else []) + [t['game'], t['bottom']] + ([t['know']] if notes else []) + [t['dl'], t['by']]
    o = ['| ' + ' | '.join(h) + ' |', '|' + '|'.join((':-:' if not x else ':--') for x in h) + '|']
    for g in games:
        r = ([ICON[g['status']]] if status else []) + ([CONSOLES[g['console']]] if console else [])
        r += ['**[%s](%s)**' % (txt(g, 'name', lang), path(g, base)), txt(g, 'bottom', lang)] + ([txt(g, 'note', lang)] if notes else []) + [apk(g, t), by(g)]
        o.append('| ' + ' | '.join(r) + ' |')
    return '\n'.join(o)


def grid(t):
    o = ['| %s | 🟢 %s | 🚧 %s |' % (t['console'], t['ready'], t['wip']), '|:--|:-:|:-:|']
    for c, n in CONSOLES.items():
        a, b = (sum(g['console'] == c for g in x) for x in (READY, WIP))
        if a or b:
            o.append('| **%s** | %s | %s |' % (n, '[%d](games-recompiled/README.md#%s)' % (a, anchor(n)) if a else '—', '[%d](games-in-progress/README.md#%s)' % (b, anchor(n)) if b else '—'))
    o.append('| **%s** | **%d** | **%d** |' % (t['total'], len(READY), len(WIP)))
    return '\n'.join(o)


def anchor(n):
    return n.lower().replace(' ', '-')


EN = dict(console='Console', game='Game', bottom='On the bottom screen', know='Good to know', dl='Download', by='Made by', build='Build it on a PC', notyet='Not yet', ready='Ready', wip='In progress', total='Total')
PT = dict(console='Console', game='Jogo', bottom='Na tela de baixo', know='Bom saber', dl='Baixar', by='Feito por', build='Montar no PC', notyet='Ainda não', ready='Prontos', wip='Em andamento', total='Total')


def library(games, title, intro, name, status):
    o = ['[← Home](../README.md)', '', '# ' + title, '', intro, '', '**Jump to:** ' + ' · '.join('[%s](#%s)' % (n, anchor(n)) for c, n in CONSOLES.items() if any(g['console'] == c for g in games)), '']
    for c, n in CONSOLES.items():
        x = [g for g in games if g['console'] == c]
        if x:
            o += ['## ' + n, '', table(x, EN, 'en', name, status, True, False), '']
    return '\n'.join(o)


def watchlist():
    o = ['[← Home](../README.md) · [🚧 In progress](README.md)', '', '# ⚪ Watchlist', '', '%d games that are **not native ports yet**, so they have no folder here. When one becomes a native, playable Android port, it moves to [In progress](README.md).' % NW['all'], '']
    for k, h, d in (('incomplete', 'Closest to ready', 'Native projects still missing an APK, a second screen or a public release.'),
                    ('embedded', 'Emulator inside', 'A single APK, but with an emulator or a Windows/x86 translator inside.'),
                    ('external', 'Needs an emulator or a PC', 'Needs another app or a computer. Useful as bottom-screen design references.')):
        o += ['## ' + h, '', d, '', '| Console | Game | How it runs today | Bottom screen | Project |', '|:--|:--|:--|:--|:--|']
        for g in sorted(WATCH[k], key=lambda g: (ORDER.index(g['console']) if g['console'] in ORDER else 99, g['name'].lower())):
            o.append('| %s | %s | %s | %s | %s |' % (CONSOLES.get(g['console'], g['console']), g['name'], g['how'] + ('. ' + g['note'] if g['note'] else ''), g['bottom'], ', '.join('[%s](https://github.com/%s)' % (r.split('/')[1], r) if r not in DATA['offline'] else r.split('/')[1] + ' (offline)' for r in g['repos'])))
        o.append('')
    return '\n'.join(o)


def fill(tpl, t, lang):
    s = open(os.path.join(HERE, tpl), encoding='utf8').read()
    for k, v in dict(N_READY=len(READY), N_WIP=len(WIP), N_WATCH=NW['all'], N_ALL=len(GAMES), DATE=DATE if lang == 'en' else '/'.join(reversed(DATE.split('-'))), GRID=grid(t), READY=table(READY, t, lang), WIP=table(WIP, t, lang, status=True, notes=True)).items():
        s = s.replace('{{%s}}' % k, str(v))
    assert '{{' not in s
    return s


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf8') as f:
        f.write(s.rstrip() + '\n')


for g in GAMES:
    assert os.path.isfile(os.path.join(ROOT, path(g))), path(g)
write('README.md', fill('readme.en.md', EN, 'en'))
write('README.pt-BR.md', fill('readme.pt.md', PT, 'pt'))
write('games-recompiled/README.md', library(READY, '🟢 Ready to play', 'Native Android games, finished and stable **according to their authors**, that use both Thor screens. Bring your own copy of the game.', 'games-recompiled', False))
write('games-in-progress/README.md', library(WIP, '🚧 In progress', 'Native games that are not 100% yet.\n\n| | Status | Meaning |\n|:-:|:--|:--|\n| 🟡 | Almost ready | Made for the Thor, still alpha, beta or an early version |\n| 🔵 | Needs Thor work | Runs on two screens, but was not made for the Thor, or comes in two pieces |\n| 🟣 | Being made by us | Our own port, not tested on a real Thor yet |\n\nLooking for games with no native port yet? See the [watchlist](WATCHLIST.md).', 'games-in-progress', True))
write('games-in-progress/WATCHLIST.md', watchlist())
print('%d ready, %d in progress, %d on the watchlist' % (len(READY), len(WIP), NW['all']))
