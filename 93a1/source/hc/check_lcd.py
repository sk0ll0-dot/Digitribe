# SPDX-License-Identifier: AGPL-3.0-or-later
# Compare SPI0 data with independent reference bytes from the supplied app and font.
from pathlib import Path
import re
def verify(frames):
    assert frames[0]==bytes(1024)
    assert frames[1]==Path("Card-data/DGTAPP.BIN").read_bytes()[92316:93340]
    font=Path('font.h').read_text()
    chars=font.split('font_chars[]="')[1].split('"')[0]
    cols=bytes(map(int,re.findall(r'\d+',font.split('font_cols[]={')[1])))
    def label(s):
        return b''.join(cols[chars.index(c)*5:chars.index(c)*5+5]+b'\0' for c in s)
    title=bytes(x^127 for x in bytes(40)+label('DIGIBOOT')+bytes(40))
    assert frames[2][:128]==title
    for frame in frames[3:]:
        assert frame[:128]==title or label('DIGIBOOT') in frame[:256]
