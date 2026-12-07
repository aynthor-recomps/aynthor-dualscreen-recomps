"""What is not downloaded: only data the Android build does not use. Code and build files always stay."""
import re

KEEPNAME=re.compile(r'(^|/)(licen[sc]e|copying|notice|authors|credits|cmakelists|makefile|gradlew|readme)[^/]*$',re.I)
CODE=re.compile(r'\.(c|cc|cpp|cxx|h|hh|hpp|hxx|inc|inl|java|kt|kts|cs|rs|py|lua|s|asm|gradle|cmake|toml|sh|glsl|hlsl|hlsli|vert|frag|comp|pro|properties|csproj|sln|patch|mk|in|def|gd|gml|js|ts|xml|proto)$',re.I)
X=[ # (repo regex, path regex, reason)
 (r'com\.mobilerpgpack',r'^app/src/main/assets/game_files/(widelands|opus-ct2|doom64ex|doombfa|ArxLibertatis|com\.codelobster)','data for other games'),
 (r'com\.mobilerpgpack',r'\.pot?$','translation'),
 (r'com\.mobilerpgpack',r'^third_party/(boost|icu4c|ffmpeg|openssl|fmod|yquake2|ode|bullet|glbinding|glob|libtiff|sdl2-(mixer|ttf|image))/','library for other games'),
 (r'AM2ARM$',r'^(game/linux|game/android/standard|autopatcher/linux|dependencies/darkos-audio)/','build for another device'),
 (r'OpenMW-DS',r'^outputs/|\.afphoto$','promo image'),
 (r'OpenFF3',r'^Test Assets/','test data'),
 (r'totk-android',r'prebuilt/linux-x64/','binary for another system'),
 (r'oracles-decomp',r'^tas/|\.gbc$','test data'),
 (r'Might-and-Magic',r'^test/Data/','test data'),
 (r'zelda3-android',r'assets/saves/.*\.(png|jpg)$','image'),
]
def drop(p,repo=''):
    l=p.lower()
    if KEEPNAME.search(l): return None
    for r,q,m in X:
        if re.search(r,repo) and re.search(q,p): return m
    if re.search(r'(^|/)(armeabi-v7a|armeabi|x86_64|x86|mips|mips64|riscv64)/.*\.(so|a)$',l): return 'other architecture'
    if re.search(r'\.(dll|lib|pdb|exe|msi|dmg|icns|ipa|appimage|deb|rpm|nro|vpk|3dsx|cia|apk|aab)$',l) or re.search(r'assets\.car$|\.xcassets/|\.xcodeproj/|\.(xc)?framework/',l): return 'binary for another system'
    if re.search(r'\.(gb|gbc|nds|z64|n64|iso|sfc|smc|wbfs|rvz|xci|nsp|gcm|chd)$',l) : return 'ROM/ISO'
    if re.search(r'\.(pdf|docx?|odt|psd|xcf|kra|blend|afphoto|mp4|mov|webm|mkv|avi|chm)$',l) and not re.search(r'/(res|assets)/',l): return 'manual or video'
    if l.endswith('.blend'): return 'manual or video'
    if re.search(r'(^|/)fastlane/',l): return 'promo image'
    if re.search(r'(^|/)(docs?|documentation|screenshots?|showcase|wiki|manuals?|\.github)/.*\.(png|jpe?g|webp|svg|bmp|gif|mp4|wav|mp3)$',l) and not re.search(r'src/main/|/res/|assets/',l): return 'documentation image'
    if re.search(r'(^|/)(tests?|testdata|testing|fuzz(ing)?|fuzzers?)/',l) and not CODE.search(l) and not re.search(r'src/main/|/res/',l) and not re.search(r'\.(txt|cfg|ini|md)$',l): return 'test data'
    return None


# Second pass, with the full path (/game/source/...). (rule, reason, spare assets and licenses)
POS = [
    (r'/CTranslate2/third_party/(cutlass|thrust)/', 'NVIDIA-only library', False),
    (r'/(docs?|documentation)/.*\.(html|png|jpe?g|svg|gif|webp|bmp|js|css|pdf)$', 'documentation', True),
    (r'/RmlUi/Samples/.*\.(tga|wav|png|ttf|otf)$', 'test data', False),
    (r'/(spirv-cross|SPIRV-Cross)/reference/', 'test data', False),
    (r'\.apk\.zip$', 'old APK', False),
    (r'/fex-[a-z-]+-bins/|/FEX/External/vixl/test/|/range-v3/doc/', 'test data', False),
    (r'/fluidsynth-android/test/manual/|/(NG-GL4ES|gl4es)/traces/', 'test data', True),
    (r'/oboe/(samples|apps)/.*\.(wav|mp3|png|jpe?g|webp|raw)$', 'test data', False),
    (r'/ogre/Samples/Media/', 'test data', False),
    (r'/dxc/lib/(x64|arm64)/.*\.so|/dxc/bin/.*linux|/mupen64plus-win32-deps/.*\.(bin|exp|def|a|zip)', 'binary for another system', False),
    (r'/registry/validusage\.json$', 'documentation', False),
    (r'/sol2/documentation/', 'documentation', False),
    (r'/(tests?|testdata)/.*\.(sf2|dls|wav|mp3|ogg|flac|bmp|png|jpe?g|elf|hex|gz|zip|tgz|xz|obj|glb|raw|bin|y4m)$', 'test data', True),
    # Other projects' AI instructions must not apply here.
    (r'/(CLAUDE\.md|AGENTS\.md|GEMINI\.md|\.mcp\.json|\.cursorrules|copilot-instructions\.md)$|/\.(claude|cursor|codex|agents)/', 'AI instructions', False),
]
_SPARE = re.compile(r'/(assets|res)/|licen[sc]e|copying|notice', re.I)


def drop_pos(rel):
    name = rel.rsplit('/', 1)[-1]
    for rule, reason, spare in POS:
        if re.search(rule, rel) and not (spare and _SPARE.search(rel)):
            if reason != 'AI instructions' and re.search(r'licen[sc]e|copying', name, re.I):
                continue
            return reason
    return None
