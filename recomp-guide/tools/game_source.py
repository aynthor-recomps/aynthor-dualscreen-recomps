#!/usr/bin/env python3
"""Downloads a game's source at the recorded version, and saves/applies our changes."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from trim_rules import drop, drop_pos

ROOT = os.path.dirname(os.path.dirname(HERE))
ENV = dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_LFS_SKIP_SMUDGE='1', GIT_ALLOW_PROTOCOL='https', GIT_CONFIG_NOSYSTEM='1')
for _v in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
    ENV.pop(_v, None)
FOLDERS = ('source', 'source-extra', 'source-zip')
LIBRARIES = ('games-recompiled', 'games-in-progress')
# Never saved in changes/: build leftovers, keys and game files.
EXCLUDE = ['.DS_Store', '._*', 'local.properties', '.gradle/', '.cxx/', '.externalNativeBuild/', '.idea/', '*.apk', '*.aab',
           '*.keystore', '*.jks', '*.p12', '.env', '*.iso', '*.rvz', '*.wbfs', '*.chd', '*.cue', '*.nds', '*.3ds', '*.gba', '*.gb',
           '*.gbc', '*.sfc', '*.n64', '*.z64', '*.xci', '*.nsp', '*.pkg', '*.xex', '*.obb', '*.sav', '__pycache__/']


class SourceError(Exception):
    pass


def git(gd, wt, *a, inp=None):
    cmd = ['git', '-c', 'core.hooksPath=/dev/null', '-c', 'gc.auto=0', '-c', 'core.autocrlf=false', '-c', 'core.safecrlf=false',
           '-c', 'core.excludesFile=/dev/null', '-c', 'core.attributesFile=/dev/null', '-c', 'core.quotePath=false', '--git-dir=' + gd, '--work-tree=' + wt]
    r = subprocess.run(cmd + list(a), input=inp, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=ENV, cwd=wt)
    if r.returncode:
        raise SourceError('git %s: %s' % (a[0], r.stderr.decode(errors='replace')[-400:]))
    return r.stdout


def check_inside(p, raiz):
    raiz = os.path.realpath(raiz)
    if os.path.commonpath([os.path.realpath(p), raiz]) != raiz:
        raise SourceError('path outside the game folder: ' + p)


def fetch_git(e, dest, game_tmp):
    check_inside(dest, game_tmp)
    os.makedirs(dest, exist_ok=True)
    if not e['url'].startswith('https://') or not re.fullmatch('[0-9a-f]{40}', e['commit']):
        raise SourceError('invalid source: ' + e['url'])
    with tempfile.TemporaryDirectory() as t:
        gd = os.path.join(t, 'g')
        subprocess.run(['git', 'init', '-q', '--bare', gd], check=True, env=ENV)
        for k, v in (('core.bare', 'false'), ('remote.origin.url', e['url']), ('remote.origin.promisor', 'true'), ('remote.origin.partialclonefilter', 'blob:none')):
            git(gd, dest, 'config', k, v)
        for k in range(3):
            try:
                git(gd, dest, 'fetch', '-q', '--no-tags', '--depth', '1', '--filter=blob:none', 'origin', e['commit'])
                break
            except SourceError:
                if k == 2:
                    raise
        keep = []
        for l in git(gd, dest, 'ls-tree', '-r', '-z', e['commit']).split(b'\0'):
            if not l:
                continue
            m, p = l.split(b'\t', 1)
            mode, _, h = m.split()
            if mode != b'160000' and not drop(p.decode('utf8', 'surrogateescape'), e['project']):
                keep.append(mode + b' ' + h + b'\t' + p + b'\0')
        git(gd, dest, 'update-index', '-z', '--index-info', inp=b''.join(keep))
        tree = git(gd, dest, 'write-tree', '--missing-ok').decode().strip()
        os.unlink(os.path.join(gd, 'index'))
        for k in range(3):
            try:
                git(gd, dest, 'read-tree', '--reset', '-u', tree)
                break
            except SourceError:
                if k == 2:
                    raise
    for rel in e.get('lfs', []):
        target = os.path.join(dest, rel)
        check_inside(target, game_tmp)
        oid = re.search(r'oid sha256:([0-9a-f]{64})', open(target, encoding='utf8').read())
        owner = re.sub(r'^https://github\.com/|\.git$', '', e['url'])
        u = 'https://media.githubusercontent.com/media/%s/%s/%s' % (owner, e['commit'], urllib.request.quote(rel))
        d = urllib.request.urlopen(u, timeout=120).read()
        if not oid or hashlib.sha256(d).hexdigest() != oid.group(1):
            raise SourceError('LFS file does not match: ' + rel)
        with open(target, 'wb') as f:
            f.write(d)


def fetch_zip(e, dest, game_tmp):
    check_inside(dest, game_tmp)
    with tempfile.TemporaryDirectory() as t:
        z = os.path.join(t, 'f.zip')
        with urllib.request.urlopen(e['zip'], timeout=300) as r, open(z, 'wb') as f:
            shutil.copyfileobj(r, f)
        if hashlib.sha256(open(z, 'rb').read()).hexdigest() != e['sha256']:
            raise SourceError('the zip changed on GitHub: ' + e['zip'])
        Z = zipfile.ZipFile(z)
        for i in Z.infolist():
            p, mode = i.filename, i.external_attr >> 16
            if i.is_dir() or mode & 0o170000 == 0o120000 or drop(p, e['project']) or ('third_party_sources/' in p and p.endswith('.xz')):
                continue
            target = os.path.join(dest, p)
            check_inside(target, dest)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, 'wb') as f:
                f.write(Z.read(i))
            if mode & 0o100:
                os.chmod(target, 0o755)


def build_original(game, tmp):
    """Builds the original (trimmed) source of the game inside tmp."""
    for e in json.load(open(os.path.join(ROOT, game, 'source.json'), encoding='utf8'))['source']:
        print('  ', e['project'], flush=True)
        (fetch_zip if 'zip' in e else fetch_git)(e, os.path.join(tmp, e['path']), tmp)
    for b, _, fs in os.walk(tmp):
        for f in fs:
            p = os.path.join(b, f)
            if drop_pos('/' + game + '/' + os.path.relpath(p, tmp)):
                os.unlink(p)


def patch_path(game):
    return os.path.join(ROOT, game, 'changes', 'changes.patch')


def apply_changes(game, folder):
    p = patch_path(game)
    if not os.path.exists(p) or not os.path.getsize(p):
        return False
    env = dict(ENV, GIT_CEILING_DIRECTORIES=os.path.dirname(os.path.realpath(folder)))
    r = subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--whitespace=nowarn', p], cwd=os.path.realpath(folder), env=env, stderr=subprocess.PIPE)
    if r.returncode:
        raise SourceError('the changes do not apply to this version:\n' + r.stderr.decode(errors='replace'))
    return True


def download(game):
    d = os.path.join(ROOT, game)
    if any(os.path.exists(os.path.join(d, x)) for x in FOLDERS):
        print('%s: the source is already here. To download again, rename or delete its source folders.' % game)
        return
    print('Downloading', game, flush=True)
    with tempfile.TemporaryDirectory(prefix='.downloading-', dir=d) as t:
        build_original(game, t)
        n = apply_changes(game, t)
        for x in FOLDERS:
            if os.path.exists(os.path.join(t, x)):
                os.rename(os.path.join(t, x), os.path.join(d, x))
    print('Done.' + (' Changes applied.' if n else ''))


def save(game):
    d = os.path.join(ROOT, game)
    if not any(os.path.isdir(os.path.join(d, x)) for x in FOLDERS):
        raise SourceError('download the source first: ./download.sh %s' % game)
    print('Comparing %s with the original (downloaded again to a temporary folder)' % game, flush=True)
    # Same disk as the repository: same case-sensitivity rules and free space.
    with tempfile.TemporaryDirectory(prefix='.comparing-', dir=d) as t:
        orig, gd = os.path.join(t, 'o'), os.path.join(t, 'g')
        os.mkdir(orig)
        build_original(game, orig)
        subprocess.run(['git', 'init', '-q', '--bare', gd], check=True, env=ENV)
        git(gd, orig, 'config', 'core.bare', 'false')
        os.makedirs(os.path.join(gd, 'info'), exist_ok=True)
        with open(os.path.join(gd, 'info', 'attributes'), 'w') as f:
            f.write('* -text -filter -ident -working-tree-encoding !diff\n')
        git(gd, orig, 'add', '-A', '-f', '.')
        a = git(gd, orig, 'write-tree').decode().strip()
        with open(os.path.join(gd, 'info', 'exclude'), 'w') as f:
            f.write('\n'.join(EXCLUDE) + '\n/*\n' + '\n'.join('!/' + x for x in FOLDERS) + '\n')
        git(gd, d, 'add', '-A', '.')
        b = git(gd, d, 'write-tree').decode().strip()
        patch = git(gd, d, 'diff', '--binary', '--full-index', '--no-ext-diff', '--no-textconv', '--no-color', a, b)
        summary = git(gd, d, 'diff', '--stat=100', a, b).decode(errors='replace')
    p = patch_path(game)
    if not patch:
        if os.path.exists(p):
            print('Warning: the source matches the original, but %s exists. Left untouched.' % os.path.relpath(p, ROOT))
        else:
            print('No changes from the original.')
        return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p + '.new', 'wb') as f:
        f.write(patch)
    os.replace(p + '.new', p)
    print(summary + 'Saved to ' + os.path.relpath(p, ROOT))


def prepare(game):
    found = False
    for x in FOLDERS:
        src = os.path.join(ROOT, game, x)
        if not os.path.isdir(src):
            continue
        found = True
        base = os.environ.get('THOR_BUILD') or os.path.join(os.path.expanduser('~'), 'thor-build')
        dest = os.path.join(base, *game.split('/')[1:], x)
        os.makedirs(dest, exist_ok=True)
        # No --delete: keeps anything already built there.
        subprocess.run(['rsync', '-a', src + '/', dest + '/'], check=True)
        print('Ready to build in', dest)
    if not found:
        raise SourceError('download the source first: ./download.sh %s' % game)


def games():
    return sorted(os.path.relpath(b, ROOT) for l in LIBRARIES for b, ds, fs in _game_dirs(os.path.join(ROOT, l)) if 'source.json' in fs)


def _game_dirs(lib):
    """library/CONSOLE/game, without descending into the source folders."""
    for c in os.listdir(lib):
        for x in os.listdir(os.path.join(lib, c)) if os.path.isdir(os.path.join(lib, c)) else ():
            d = os.path.join(lib, c, x)
            if os.path.isdir(d):
                yield d, (), os.listdir(d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('action', choices=['download', 'prepare-build', 'save'])
    ap.add_argument('game', nargs='*')
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    J = games()
    if a.all:
        target = J
    elif a.game:
        target = []
        for x in a.game:
            x = '/'.join(x.rstrip('/').split('/')[-2:])
            c = [j for j in J if x in (j.split('/', 1)[1], j.split('/')[2])] or [j for j in J if x.lower() in j.split('/', 1)[1].lower()]
            if len(c) != 1:
                raise SourceError(('"%s" was not found, or its source is not public.' % x) if not c else '"%s" matches several games:\n  %s' % (x, '\n  '.join(c)))
            target += c
    else:
        print('Usage: ./%s.sh PS1/tomba_2   (or just part of the name: tomba)\n\nGames:' % a.action)
        for j in J:
            print('  ' + j + ('   (downloaded)' if any(os.path.isdir(os.path.join(ROOT, j, p)) for p in FOLDERS) else ''))
        return 0
    failures = 0
    for j in target:
        try:
            {'download': download, 'prepare-build': prepare, 'save': save}[a.action](j)
        except (SourceError, OSError, subprocess.CalledProcessError) as e:
            failures += 1
            print('FAILED %s: %s' % (j, e), file=sys.stderr)
    return 1 if failures else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except SourceError as e:
        sys.exit('Error: %s' % e)
