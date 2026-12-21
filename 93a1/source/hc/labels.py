# SPDX-License-Identifier: AGPL-3.0-or-later
from pathlib import Path
names=Path('labels.txt').read_text().splitlines()
assert len(names)==8
ok=set(" 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ>.-:?")
for n in names:assert 1<=len(n)<=9 and set(n.upper())<=ok,n
Path('labels.h').write_text('static const char labels[8][10]={'+','.join('"%s"'%n.upper() for n in names)+'};\n')
