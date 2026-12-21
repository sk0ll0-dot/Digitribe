#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Sk0ll0 Tek
"""Release checks and packaging.
  python3 tools/release.py check          header and consistency checks (no network, no KORG files)
  python3 tools/release.py build OUTDIR   check, then make the release files in OUTDIR
  python3 tools/release.py media OUTDIR   check, then copy the media release (media/*.zip) to OUTDIR
"""
import hashlib, re, shutil, struct, subprocess, sys, tempfile, zipfile
sys.dont_write_bytecode = True
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHA = lambda b: hashlib.sha256(b).hexdigest()
fails = []
def ok(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)

# Known firmware hashes. Hacktribe: github.com/bangcorrupt/hacktribe/tree/main/hash
STOCK      = '1d0f0689d5a12c8a8bde9f821f2a59adc5f6cd6012ddb201ebb192b72468a646'  # KORG E2S 2.02
HACK       = '7cb4825c184a7e3fa92224304be22a788c96c4b748c277e63a496baa9faae7ee'  # Hacktribe 2, sampler header
HACK_SYNTH = '2b2e1c2f928c1faf4cc2a6580292763a5282a37f19eb9165c1bdd05db832ddbe'  # Hacktribe 2, synth header
DUAL       = '40c0b6c6dd76bfb646cd53d0c2bce28c63934b883ee7230b8fb343aeec3b87ae'  # Digitribe dual boot, sampler header
DUAL_SYNTH = 'c61aacc504776aeacf06fe5d692e560263dc5854eba224db3c3e453dd2883534'  # same, synth header

def check_studio():
    zips = sorted((ROOT / 'studio').glob('Digitribe-Studio-*-Windows.zip')) + sorted((ROOT / 'studio').glob('Digitribe-Studio-*-Linux.zip')) + sorted((ROOT / 'studio').glob('Digitribe-Studio-*-macOS.zip'))
    ok(len(zips) == 3, 'studio: one Windows, Linux and macOS zip (%d)' % len(zips))
    tags = {re.sub(r'-(Windows|Linux|macOS)\.zip$', '', z.name) for z in zips}
    ok(len(tags) == 1, 'studio: all three zips are the same version ' + ', '.join(sorted(tags)))
    for z in zips:
        with zipfile.ZipFile(z) as f:
            ok(f.testzip() is None, z.name + ': zip intact')
            exe = [n for n in f.namelist() if n in ('Digitribe.exe', 'Digitribe', 'Digitribe.app/Contents/MacOS/Digitribe')]
            ok(len(exe) == 1, z.name + ': has the app')
            b = f.read(exe[0])
            magic = {'Digitribe.exe': b[:2] == b'MZ', 'Digitribe': b[:4] == b'\x7fELF', 'Digitribe.app/Contents/MacOS/Digitribe': b[:4] == b'\xca\xfe\xba\xbe'}[exe[0]]
            ok(magic, z.name + ': executable format matches the platform')
            page = b.decode('latin-1')
            for name, h in [('STOCK', STOCK), ('HACK', HACK), ('HACK_SYNTH', HACK_SYNTH), ('DUAL', DUAL)]:
                ok(page.count(name + "='" + h + "'") >= 1, z.name + ': ' + name + ' = ' + h[:8])
            ok("DUAL_SYNTH='" + DUAL_SYNTH + "'" in page, z.name + ': DUAL_SYNTH = ' + DUAL_SYNTH[:8])
            # Header rule = Hacktribe scripts/e2-header.py: synth 0x12=0x00 0x2E=0x23, sampler 0x12=0x53 0x2E=0x24
            ok('o[0x12]=synth?0x00:0x53;o[0x2E]=synth?0x23:0x24' in page, z.name + ': header bytes match Hacktribe e2-header.py')
            ok("SYSD=['KORG/hacktribe/System','KORG/electribe sampler/System','KORG/electribe/System']" in page, z.name + ': three System folders')
            # Synth header ONLY where KORG synth firmware reads; Hacktribe folders + backup keep the sampler header
            ok("synth&&d==='KORG/electribe/System'?out:dual" in page, z.name + ': synth header only in KORG/electribe/System')
            ok('ents.push([RESTORE,base])' in page and 'hdr(base,synth)' not in page, z.name + ': backup keeps the sampler header')

def dgt_parts(raw):
    n = struct.unpack_from('<I', raw, 44)[0]
    return n, raw[64:64 + n], raw[64 + n:]

def check_dgt():
    page = (ROOT / 'digitribe').glob('Studio-Audio-*.html')
    page = sorted(page)
    ok(len(page) == 1, 'digitribe: one Studio-Audio updater page')
    cat = page[0].read_text(encoding='utf-8')
    entries = re.findall(r"\{build:(\d+),name:'([^']+)',rev:'([^']+)',sha:'([0-9a-f]{64})',app:'([0-9a-f]{64})',dsp:'([0-9a-f]{64})'\}", cat)
    ok(len(entries) >= 2, 'updater catalog has %d entries' % len(entries))
    ups = sorted((ROOT / 'digitribe' / 'UPDATE').glob('*.dgt'))
    ok(len(ups) == 2, 'two UPDATE .dgt files')
    for u in ups:
        raw = u.read_bytes(); n, app, dsp = dgt_parts(raw)
        ok(256 <= n <= 130560 and n % 4 == 0, u.name + ': app size %d in range' % n)
        ok(app[:4] == bytes.fromhex('9c009fe5'), u.name + ': app starts with the reset word')
        hit = [e for e in entries if e[3] == SHA(raw)]
        ok(len(hit) == 1, u.name + ': listed in the updater catalog')
        if hit:
            ok(hit[0][4] == SHA(app) and hit[0][5] == SHA(dsp), u.name + ': catalog app and DSP hashes match the file')
            kind = 'Pulse10' if 'Pulse' in hit[0][1] else 'LegacySD'
            ok(kind in u.name, u.name + ': name matches catalog kit ' + hit[0][1])
    # The card's Digitribe (pad 1) must be the Pulse 10 update, byte for byte
    a = (ROOT / 'apps/SD-ROOT/DGTAPP.BIN').read_bytes(); an = struct.unpack_from('<I', a, 8)[0]
    e = (ROOT / 'apps/SD-ROOT/DGTEXT.BIN').read_bytes(); en = struct.unpack_from('<I', e, 4)[0]
    pulse = [u for u in ups if 'Pulse10' in u.name]
    if pulse:
        n, app, dsp = dgt_parts(pulse[0].read_bytes())
        ok(app == a[512:512 + an] and dsp == e[512:512 + en], 'SD card Digitribe == Pulse 10 update (app and DSP)')

def card_dir(tmp):
    c = Path(tmp) / 'card'
    shutil.copytree(ROOT / 'apps/SD-ROOT', c)
    shutil.copytree(ROOT / 'bootloader/SD-ROOT/KORG', c / 'KORG')
    return c

def check_card():
    with tempfile.TemporaryDirectory() as t:
        c = card_dir(t)
        for f in (ROOT / 'apps/CARD-ONCE').glob('*.D*'): shutil.copy(f, c)
        ok((c / 'DIGIBOOT.DGT').read_bytes()[:16] == b'DIGITRIBE-S35-01', 'card: DIGIBOOT.DGT marker')
        ok((c / 'DGTLOG/BOOT.TXT').exists(), 'card: DGTLOG folder')
        r = subprocess.run([sys.executable, str(ROOT / 'apps/check_card.py'), str(c)], capture_output=True, text=True)
        ok(r.returncode == 0 and 'File checks passed' in r.stdout, 'card: check_card.py (DGT1 headers, load address, CRC, slots) ' + (r.stdout + r.stderr).strip().splitlines()[-1])

def check_traces():
    words = [b'anth' + b'ropic', b'cla' + b'ude-', b'/tmp/cla' + b'ude', b'co-auth' + b'ored-by']
    bad = re.compile(b'|'.join(words), re.I)
    hits = []
    # files that would be published: tracked plus new, not ignored (local AGENTS.md is ignored)
    listed = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '-co', '--exclude-standard'], capture_output=True, text=True).stdout.splitlines()
    for p in (ROOT / n for n in listed):
        if not p.is_file(): continue
        data = p.read_bytes()
        blobs = [data]
        if p.suffix == '.zip':
            with zipfile.ZipFile(p) as z: blobs = [z.read(n) for n in z.namelist()]
        if any(bad.search(b) for b in blobs): hits.append(str(p.relative_to(ROOT)))
    ok(not hits, 'no agent traces in any file ' + ' '.join(hits))

# Only Sk0ll0 Tek may appear as author or committer. The GitHub account sk0ll0-dot
# (web edits, committed by GitHub) is Sk0ll0 Tek's own account.
OWNER = {('Sk0ll0 Tek', 'sk0ll0tek@gmail.com')}
WEB = ('sk0ll0-dot', 'GitHub', 'noreply@github.com')
def check_authors():
    if not (ROOT / '.git').exists():
        ok(False, 'authors: no git history to check'); return
    if subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--is-shallow-repository'], capture_output=True, text=True).stdout.strip() == 'true':
        ok(False, 'authors: shallow clone, full history needed'); return
    log = subprocess.run(['git', '-C', str(ROOT), 'log', '--all', '--format=%h%x09%an%x09%ae%x09%cn%x09%ce'], capture_output=True, text=True).stdout.splitlines()
    bad = []
    for line in log:
        h, an, ae, cn, ce = line.split('\t')
        own = (an, ae) in OWNER and (cn, ce) in OWNER
        web = an == WEB[0] and cn == WEB[1] and ce == WEB[2]
        if not (own or web): bad.append(h + ' ' + an + ' / ' + cn)
    ok(log and not bad, 'authors: %d commits, all by Sk0ll0 Tek' % len(log) if not bad else 'authors: not by Sk0ll0 Tek: ' + ', '.join(bad))

def check_media():
    import importlib.util
    spec = importlib.util.spec_from_file_location('m98', ROOT / 'tools/make_media98.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    zips = sorted((ROOT / 'media').glob('Digitribe92-MEDIA-FILES-rev*.zip'))
    ok(len(zips) == 1, 'media: one media zip (%d)' % len(zips))
    for zp in zips:
        top = zp.stem
        with zipfile.ZipFile(zp) as z:
            ok(z.testzip() is None, zp.name + ': zip intact')
            names = z.namelist()
            ok(all(n.startswith(top + '/') for n in names), zp.name + ': one top folder ' + top)
            t = z.read(top + '/CARD-ROOT/DTTAKES.DGT'); s = z.read(top + '/CARD-ROOT/DTSAMPLE.DGT')
            ok(len(t) == 1153 * 512 and len(s) == 2305 * 512, zip_name(zp) + ': sizes the firmware wants (1153 and 2305 sectors)')
            ok(t[:8] == b'DTTAKE72' and struct.unpack_from('<I', t, 508)[0] == __import__('zlib').crc32(t[:508]), zp.name + ': DTTAKES header DTTAKE72 + CRC')
            ok(s[:8] == b'DTSMP070' and struct.unpack_from('<I', s, 8)[0] == 0 and struct.unpack_from('<I', s, 508)[0] == __import__('zlib').crc32(s[:508]), zp.name + ': DTSAMPLE header DTSMP070, 0 samples, CRC')
            ok(not any(t[512:]) and not any(s[512:]), zp.name + ': all slots empty')
            ok(t == m.takes() and s == m.samples(), zp.name + ': same bytes as tools/make_media98.py')
            sums = [n for n in names if '/SHA256SUMS' in n]
            ok(len(sums) == 1, zp.name + ': has a checksum file')
            bad = [l for l in z.read(sums[0]).decode().splitlines() if l and SHA(z.read(top + '/' + l.split('  ', 1)[1])) != l.split()[0]]
            ok(not bad, zp.name + ': checksum file matches ' + ' '.join(bad))
            ok(any(n.startswith(top + '/READ-ME') for n in names), zp.name + ': has a readme')
def zip_name(p): return p.name

def media(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for z in (ROOT / 'media').glob('*.zip'): shutil.copy(z, out)
    sums = ''.join('%s  %s\n' % (SHA(p.read_bytes()), p.name) for p in sorted(out.glob('*.zip')))
    tag = sorted(out.glob('*.zip'))[0].stem.replace('Digitribe92-MEDIA-FILES-', '')
    (out / ('SHA256SUMS-media-%s.txt' % tag)).write_text(sums); print(sums, end='')
    return not fails

def check():
    check_authors(); check_studio(); check_dgt(); check_card(); check_media(); check_traces()
    print('FAILED %d' % len(fails) if fails else 'ALL RELEASE CHECKS PASS')
    return not fails

def build(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    rel = (ROOT / 'release/VERSION').read_text().split()
    tag, rev = rel[0], rel[1]           # e.g. 92a7-fix5 rev1
    for z in (ROOT / 'studio').glob('Digitribe-Studio-*.zip'): shutil.copy(z, out)
    def zipdir(name, files):
        with zipfile.ZipFile(out / (name + '.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
            for src, dst in files:
                i = zipfile.ZipInfo(name + '/' + dst, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(i, Path(src).read_bytes())
    sd = 'Digitribe%s-SD-CARD-%s' % (tag, rev)
    files = [(p, 'SD-ROOT/' + str(p.relative_to(ROOT / 'apps/SD-ROOT'))) for p in sorted((ROOT / 'apps/SD-ROOT').rglob('*')) if p.is_file()]
    files += [(p, 'SD-ROOT/' + str(p.relative_to(ROOT / 'bootloader/SD-ROOT'))) for p in sorted((ROOT / 'bootloader/SD-ROOT').rglob('*')) if p.is_file()]
    files += [(p, 'NEW-CARD-ONLY/' + p.name) for p in sorted((ROOT / 'apps/CARD-ONCE').glob('*.D*'))]
    files += [(ROOT / 'release/SD-CARD-READ-ME-FIRST.txt', 'READ-ME-FIRST.txt')]
    zipdir(sd, files)
    up = 'Digitribe%s-UPDATE-%s' % (tag, rev)
    d = ROOT / 'digitribe'
    files = [(p, p.name) for p in sorted(d.glob('Studio-Audio-*.html')) + sorted(d.glob('HOW-TO-UPDATE-*.txt')) + sorted(d.glob('README-fix*.txt'))]
    files += [(p, 'UPDATE/' + p.name) for p in sorted((d / 'UPDATE').glob('*.dgt'))]
    files += [(ROOT / 'apps/CARD-ONCE' / n, 'CARD-ONCE/' + n) for n in ('DT128S.DGT', 'DT128P.DGT')]
    zipdir(up, files)
    sums = ''.join('%s  %s\n' % (SHA(p.read_bytes()), p.name) for p in sorted(out.glob('*.zip')))
    (out / ('SHA256SUMS-v%s-%s.txt' % (tag, rev))).write_text(sums)
    # second pass: the built card zip must pass the card check too
    with tempfile.TemporaryDirectory() as t, zipfile.ZipFile(out / (sd + '.zip')) as z:
        z.extractall(t); c = Path(t) / sd
        for f in (c / 'NEW-CARD-ONLY').iterdir(): shutil.copy(f, c / 'SD-ROOT')
        r = subprocess.run([sys.executable, str(ROOT / 'apps/check_card.py'), str(c / 'SD-ROOT')], capture_output=True, text=True)
        ok(r.returncode == 0, 'built ' + sd + '.zip passes check_card.py')
    print(sums, end='')
    return not fails

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    good = check() and (build(sys.argv[2]) if cmd == 'build' else media(sys.argv[2]) if cmd == 'media' else True)
    sys.exit(0 if good else 1)
