#!/bin/sh
# Run only against test images in a new private subdirectory.
set -eu
mkdir test
truncate -s 960M test/base.img
mkfs.fat -F32 -s8 -n D4TEST test/base.img
mcopy -i test/base.img -s Card-data/* ::
python3 test_d4.py
fsck.fat -n test/after.img
mcopy -i test/after.img ::DT128S.DGT test/save.dgt
mcopy -i test/after.img ::DTRIBE_A.DGT test/session.dgt
python3 - <<'PY'
from pathlib import Path
s=Path('Card-data/DT128S.DGT').read_bytes()
assert Path('test/save.dgt').read_bytes()==s[:512]+bytes((i*3+7)%256 for i in range(512))+s[1024:]
assert Path('test/session.dgt').read_bytes()==Path('Card-data/DTRIBE_A.DGT').read_bytes()[:512]+b''.join(bytes([n])*512 for n in range(1,7))
print('Extracted file checks passed')
PY
