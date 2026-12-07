#!/usr/bin/env python3
"""Baixa o código de um jogo na versão registrada e guarda/aplica as nossas alterações."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, urllib.request, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
from cortes import drop, drop_pos

RAIZ = os.path.dirname(os.path.dirname(AQUI))
ENV = dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_LFS_SKIP_SMUDGE='1', GIT_ALLOW_PROTOCOL='https', GIT_CONFIG_NOSYSTEM='1')
for _v in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
    ENV.pop(_v, None)
PASTAS = ('fonte', 'fonte_extra', 'fonte_zip')
# Nunca entram em alteracoes/: sobras de build, chaves e arquivos de jogos.
EXCLUIR = ['.DS_Store', '._*', 'local.properties', '.gradle/', '.cxx/', '.externalNativeBuild/', '.idea/', '*.apk', '*.aab',
           '*.keystore', '*.jks', '*.p12', '.env', '*.iso', '*.rvz', '*.wbfs', '*.chd', '*.cue', '*.nds', '*.3ds', '*.gba', '*.gb',
           '*.gbc', '*.sfc', '*.n64', '*.z64', '*.xci', '*.nsp', '*.pkg', '*.xex', '*.obb', '*.sav', '__pycache__/']


class Erro(Exception):
    pass


def git(gd, wt, *a, inp=None):
    cmd = ['git', '-c', 'core.hooksPath=/dev/null', '-c', 'gc.auto=0', '-c', 'core.autocrlf=false', '-c', 'core.safecrlf=false',
           '-c', 'core.excludesFile=/dev/null', '-c', 'core.attributesFile=/dev/null', '-c', 'core.quotePath=false', '--git-dir=' + gd, '--work-tree=' + wt]
    r = subprocess.run(cmd + list(a), input=inp, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=ENV, cwd=wt)
    if r.returncode:
        raise Erro('git %s: %s' % (a[0], r.stderr.decode(errors='replace')[-400:]))
    return r.stdout


def dentro(p, raiz):
    raiz = os.path.realpath(raiz)
    if os.path.commonpath([os.path.realpath(p), raiz]) != raiz:
        raise Erro('caminho fora da pasta do jogo: ' + p)


def baixa_git(e, dest, jogo_tmp):
    dentro(dest, jogo_tmp)
    os.makedirs(dest, exist_ok=True)
    if not e['url'].startswith('https://') or not re.fullmatch('[0-9a-f]{40}', e['commit']):
        raise Erro('origem inválida: ' + e['url'])
    with tempfile.TemporaryDirectory() as t:
        gd = os.path.join(t, 'g')
        subprocess.run(['git', 'init', '-q', '--bare', gd], check=True, env=ENV)
        for k, v in (('core.bare', 'false'), ('remote.origin.url', e['url']), ('remote.origin.promisor', 'true'), ('remote.origin.partialclonefilter', 'blob:none')):
            git(gd, dest, 'config', k, v)
        for k in range(3):
            try:
                git(gd, dest, 'fetch', '-q', '--no-tags', '--depth', '1', '--filter=blob:none', 'origin', e['commit'])
                break
            except Erro:
                if k == 2:
                    raise
        fica = []
        for l in git(gd, dest, 'ls-tree', '-r', '-z', e['commit']).split(b'\0'):
            if not l:
                continue
            m, p = l.split(b'\t', 1)
            modo, _, h = m.split()
            if modo != b'160000' and not drop(p.decode('utf8', 'surrogateescape'), e['projeto']):
                fica.append(modo + b' ' + h + b'\t' + p + b'\0')
        git(gd, dest, 'update-index', '-z', '--index-info', inp=b''.join(fica))
        arvore = git(gd, dest, 'write-tree', '--missing-ok').decode().strip()
        os.unlink(os.path.join(gd, 'index'))
        for k in range(3):
            try:
                git(gd, dest, 'read-tree', '--reset', '-u', arvore)
                break
            except Erro:
                if k == 2:
                    raise
    for rel in e.get('lfs', []):
        alvo = os.path.join(dest, rel)
        dentro(alvo, jogo_tmp)
        oid = re.search(r'oid sha256:([0-9a-f]{64})', open(alvo, encoding='utf8').read())
        dono = re.sub(r'^https://github\.com/|\.git$', '', e['url'])
        u = 'https://media.githubusercontent.com/media/%s/%s/%s' % (dono, e['commit'], urllib.request.quote(rel))
        d = urllib.request.urlopen(u, timeout=120).read()
        if not oid or hashlib.sha256(d).hexdigest() != oid.group(1):
            raise Erro('arquivo LFS não confere: ' + rel)
        with open(alvo, 'wb') as f:
            f.write(d)


def baixa_zip(e, dest, jogo_tmp):
    dentro(dest, jogo_tmp)
    with tempfile.TemporaryDirectory() as t:
        z = os.path.join(t, 'f.zip')
        with urllib.request.urlopen(e['zip'], timeout=300) as r, open(z, 'wb') as f:
            shutil.copyfileobj(r, f)
        if hashlib.sha256(open(z, 'rb').read()).hexdigest() != e['sha256']:
            raise Erro('o zip mudou no GitHub: ' + e['zip'])
        Z = zipfile.ZipFile(z)
        for i in Z.infolist():
            p, modo = i.filename, i.external_attr >> 16
            if i.is_dir() or modo & 0o170000 == 0o120000 or drop(p, e['projeto']) or ('third_party_sources/' in p and p.endswith('.xz')):
                continue
            alvo = os.path.join(dest, p)
            dentro(alvo, dest)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            with open(alvo, 'wb') as f:
                f.write(Z.read(i))
            if modo & 0o100:
                os.chmod(alvo, 0o755)


def original(jogo, tmp):
    """Monta em tmp o código original do jogo, já enxuto."""
    for e in json.load(open(os.path.join(RAIZ, jogo, 'origem.json'), encoding='utf8'))['codigo']:
        print('  ', e['projeto'], flush=True)
        (baixa_zip if 'zip' in e else baixa_git)(e, os.path.join(tmp, e['pasta']), tmp)
    for b, _, fs in os.walk(tmp):
        for f in fs:
            p = os.path.join(b, f)
            if drop_pos('/' + jogo + '/' + os.path.relpath(p, tmp)):
                os.unlink(p)


def patch_de(jogo):
    return os.path.join(RAIZ, jogo, 'alteracoes', 'alteracoes.patch')


def aplica(jogo, pasta):
    p = patch_de(jogo)
    if not os.path.exists(p) or not os.path.getsize(p):
        return False
    env = dict(ENV, GIT_CEILING_DIRECTORIES=os.path.dirname(os.path.realpath(pasta)))
    r = subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--whitespace=nowarn', p], cwd=os.path.realpath(pasta), env=env, stderr=subprocess.PIPE)
    if r.returncode:
        raise Erro('as alterações não encaixam nesta versão:\n' + r.stderr.decode(errors='replace'))
    return True


def baixar(jogo):
    d = os.path.join(RAIZ, jogo)
    if any(os.path.exists(os.path.join(d, x)) for x in PASTAS):
        print('%s: o código já está aqui. Para baixar de novo, renomeie ou apague a pasta fonte.' % jogo)
        return
    print('Baixando', jogo, flush=True)
    with tempfile.TemporaryDirectory(prefix='.baixando-', dir=d) as t:
        original(jogo, t)
        n = aplica(jogo, t)
        for x in PASTAS:
            if os.path.exists(os.path.join(t, x)):
                os.rename(os.path.join(t, x), os.path.join(d, x))
    print('Pronto.' + (' Alterações aplicadas.' if n else ''))


def salvar(jogo):
    d = os.path.join(RAIZ, jogo)
    if not any(os.path.isdir(os.path.join(d, x)) for x in PASTAS):
        raise Erro('baixe o código primeiro: ./baixar.sh "%s"' % jogo)
    print('Comparando %s com o original (baixa de novo, em pasta temporária)' % jogo, flush=True)
    # Mesmo disco do acervo: respeita a mesma regra de maiúsculas e espaço livre.
    with tempfile.TemporaryDirectory(prefix='.comparando-', dir=d) as t:
        orig, gd = os.path.join(t, 'o'), os.path.join(t, 'g')
        os.mkdir(orig)
        original(jogo, orig)
        subprocess.run(['git', 'init', '-q', '--bare', gd], check=True, env=ENV)
        git(gd, orig, 'config', 'core.bare', 'false')
        os.makedirs(os.path.join(gd, 'info'), exist_ok=True)
        with open(os.path.join(gd, 'info', 'attributes'), 'w') as f:
            f.write('* -text -filter -ident -working-tree-encoding !diff\n')
        git(gd, orig, 'add', '-A', '-f', '.')
        a = git(gd, orig, 'write-tree').decode().strip()
        with open(os.path.join(gd, 'info', 'exclude'), 'w') as f:
            f.write('\n'.join(EXCLUIR) + '\n/*\n' + '\n'.join('!/' + x for x in PASTAS) + '\n')
        git(gd, d, 'add', '-A', '.')
        b = git(gd, d, 'write-tree').decode().strip()
        patch = git(gd, d, 'diff', '--binary', '--full-index', '--no-ext-diff', '--no-textconv', '--no-color', a, b)
        resumo = git(gd, d, 'diff', '--stat=100', a, b).decode(errors='replace')
    p = patch_de(jogo)
    if not patch:
        if os.path.exists(p):
            print('Atenção: o código está igual ao original, mas existe %s. Não mexi nele.' % os.path.relpath(p, RAIZ))
        else:
            print('Nada mudou em relação ao original.')
        return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p + '.novo', 'wb') as f:
        f.write(patch)
    os.replace(p + '.novo', p)
    print(resumo + 'Salvo em ' + os.path.relpath(p, RAIZ))


def jogos():
    return sorted('%s/%s' % (c, x) for c in os.listdir(RAIZ) if re.fullmatch('[A-Z0-9]+', c) and os.path.isdir(os.path.join(RAIZ, c))
                  for x in os.listdir(os.path.join(RAIZ, c)) if os.path.exists(os.path.join(RAIZ, c, x, 'origem.json')))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('acao', choices=['baixar', 'salvar'])
    ap.add_argument('jogo', nargs='*')
    ap.add_argument('--todos', action='store_true')
    a = ap.parse_args()
    J = jogos()
    if a.todos:
        alvo = J
    elif a.jogo:
        alvo = []
        for x in a.jogo:
            x = '/'.join(x.rstrip('/').split('/')[-2:])
            c = [j for j in J if x in (j, j.split('/')[1])] or [j for j in J if x.lower() in j.lower()]
            if len(c) != 1:
                raise Erro(('"%s" não encontrado ou sem código publicado.' % x) if not c else '"%s" serve para vários:\n  %s' % (x, '\n  '.join(c)))
            alvo += c
    else:
        print('Uso: ./%s.sh "PS1/tomba_2"   (ou só parte do nome: tomba)\n\nJogos:' % a.acao)
        for j in J:
            print('  ' + j + ('   (baixado)' if any(os.path.isdir(os.path.join(RAIZ, j, p)) for p in PASTAS) else ''))
        return 0
    falhas = 0
    for j in alvo:
        try:
            (baixar if a.acao == 'baixar' else salvar)(j)
        except (Erro, OSError) as e:
            falhas += 1
            print('FALHOU %s: %s' % (j, e), file=sys.stderr)
    return 1 if falhas else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Erro as e:
        sys.exit('Erro: %s' % e)
