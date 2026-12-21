# SPDX-License-Identifier: AGPL-3.0-or-later
"""Embed the exact 93a1 Sk0ll0 Tek splash. Skip only empty left/right columns."""
from pathlib import Path
import hashlib
bitmap = Path("Card-data/DGTAPP.BIN").read_bytes()[92316:93340]
assert hashlib.sha256(bitmap).hexdigest()=="1cb8618651caaa058a7103efb1d293ae9f7d8219fa207a1ae09e1b1bf795c7e1"
data = bytearray()
for start in range(0,1024,128):
    page = bitmap[start:start+128]
    ink = page.strip(b'\x00')
    offset = 128-len(page.lstrip(b'\x00'))
    assert ink and offset+len(ink)<=128
    data.extend([offset,len(ink)])
    data.extend(ink)
Path("knot.h").write_text("static const unsigned char knot[]={"+','.join(map(str,data))+"};\n")
