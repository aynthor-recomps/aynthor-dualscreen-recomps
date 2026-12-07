"""O que não é baixado: só dados que o build do Android não usa. Código e arquivos de build sempre ficam."""
import re

KEEPNAME=re.compile(r'(^|/)(licen[sc]e|copying|notice|authors|credits|cmakelists|makefile|gradlew|readme)[^/]*$',re.I)
CODE=re.compile(r'\.(c|cc|cpp|cxx|h|hh|hpp|hxx|inc|inl|java|kt|kts|cs|rs|py|lua|s|asm|gradle|cmake|toml|sh|glsl|hlsl|hlsli|vert|frag|comp|pro|properties|csproj|sln|patch|mk|in|def|gd|gml|js|ts|xml|proto)$',re.I)
X=[ # (repo regex, path regex, motivo)
 (r'com\.mobilerpgpack',r'^app/src/main/assets/game_files/(widelands|opus-ct2|doom64ex|doombfa|ArxLibertatis|com\.codelobster)','dados de outros jogos'),
 (r'com\.mobilerpgpack',r'\.pot?$','tradução'),
 (r'com\.mobilerpgpack',r'^third_party/(boost|icu4c|ffmpeg|openssl|fmod|yquake2|ode|bullet|glbinding|glob|libtiff|sdl2-(mixer|ttf|image))/','biblioteca de outros jogos'),
 (r'AM2ARM$',r'^(game/linux|game/android/standard|autopatcher/linux|dependencies/darkos-audio)/','versão para outro aparelho'),
 (r'OpenMW-DS',r'^outputs/|\.afphoto$','imagem de divulgação'),
 (r'OpenFF3',r'^Test Assets/','dados de teste'),
 (r'totk-android',r'prebuilt/linux-x64/','binário de outro sistema'),
 (r'oracles-decomp',r'^tas/|\.gbc$','dados de teste'),
 (r'Might-and-Magic',r'^test/Data/','dados de teste'),
 (r'zelda3-android',r'assets/saves/.*\.(png|jpg)$','imagem'),
]
def drop(p,repo=''):
    l=p.lower()
    if KEEPNAME.search(l): return None
    for r,q,m in X:
        if re.search(r,repo) and re.search(q,p): return m
    if re.search(r'(^|/)(armeabi-v7a|armeabi|x86_64|x86|mips|mips64|riscv64)/.*\.(so|a)$',l): return 'outra arquitetura'
    if re.search(r'\.(dll|lib|pdb|exe|msi|dmg|icns|ipa|appimage|deb|rpm|nro|vpk|3dsx|cia|apk|aab)$',l) or re.search(r'assets\.car$|\.xcassets/|\.xcodeproj/|\.(xc)?framework/',l): return 'binário de outro sistema'
    if re.search(r'\.(gb|gbc|nds|z64|n64|iso|sfc|smc|wbfs|rvz|xci|nsp|gcm|chd)$',l) : return 'ROM/ISO'
    if re.search(r'\.(pdf|docx?|odt|psd|xcf|kra|blend|afphoto|mp4|mov|webm|mkv|avi|chm)$',l) and not re.search(r'/(res|assets)/',l): return 'manual ou vídeo'
    if l.endswith('.blend'): return 'manual ou vídeo'
    if re.search(r'(^|/)fastlane/',l): return 'imagem de divulgação'
    if re.search(r'(^|/)(docs?|documentation|screenshots?|showcase|wiki|manuals?|\.github)/.*\.(png|jpe?g|webp|svg|bmp|gif|mp4|wav|mp3)$',l) and not re.search(r'src/main/|/res/|assets/',l): return 'imagem de documentação'
    if re.search(r'(^|/)(tests?|testdata|testing|fuzz(ing)?|fuzzers?)/',l) and not CODE.search(l) and not re.search(r'src/main/|/res/',l) and not re.search(r'\.(txt|cfg|ini|md)$',l): return 'dados de teste'
    return None


# Segunda passada, com o caminho completo (/jogo/fonte/...). (regra, motivo, poupa assets e licenças)
POS = [
    (r'/CTranslate2/third_party/(cutlass|thrust)/', 'biblioteca para placa NVIDIA', False),
    (r'/(docs?|documentation)/.*\.(html|png|jpe?g|svg|gif|webp|bmp|js|css|pdf)$', 'documentação', True),
    (r'/RmlUi/Samples/.*\.(tga|wav|png|ttf|otf)$', 'dados de teste', False),
    (r'/(spirv-cross|SPIRV-Cross)/reference/', 'dados de teste', False),
    (r'\.apk\.zip$', 'APK antigo', False),
    (r'/fex-[a-z-]+-bins/|/FEX/External/vixl/test/|/range-v3/doc/', 'dados de teste', False),
    (r'/fluidsynth-android/test/manual/|/(NG-GL4ES|gl4es)/traces/', 'dados de teste', True),
    (r'/oboe/(samples|apps)/.*\.(wav|mp3|png|jpe?g|webp|raw)$', 'dados de teste', False),
    (r'/ogre/Samples/Media/', 'dados de teste', False),
    (r'/dxc/lib/(x64|arm64)/.*\.so|/dxc/bin/.*linux|/mupen64plus-win32-deps/.*\.(bin|exp|def|a|zip)', 'binário de outro sistema', False),
    (r'/registry/validusage\.json$', 'documentação', False),
    (r'/sol2/documentation/', 'documentação', False),
    (r'/(tests?|testdata)/.*\.(sf2|dls|wav|mp3|ogg|flac|bmp|png|jpe?g|elf|hex|gz|zip|tgz|xz|obj|glb|raw|bin|y4m)$', 'dados de teste', True),
    # Instruções para IA de outros projetos: não devem valer aqui.
    (r'/(CLAUDE\.md|AGENTS\.md|GEMINI\.md|\.mcp\.json|\.cursorrules|copilot-instructions\.md)$|/\.(claude|cursor|codex|agents)/', 'instrução para IA', False),
]
_POUPA = re.compile(r'/(assets|res)/|licen[sc]e|copying|notice', re.I)


def drop_pos(rel):
    nome = rel.rsplit('/', 1)[-1]
    for regra, motivo, poupa in POS:
        if re.search(regra, rel) and not (poupa and _POUPA.search(rel)):
            if motivo != 'instrução para IA' and re.search(r'licen[sc]e|copying', nome, re.I):
                continue
            return motivo
    return None
