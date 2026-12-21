# SPDX-License-Identifier: AGPL-3.0-or-later
# Render the full 128x64 SPI0 frame captures. Backlight colors are illustrative.
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
def panel(profile,n):
    return Path(profile,'shots' if profile=='hc' else 'test',f'lcd{n}.bin').read_bytes()
assert panel('hc',1)==panel('sc',1)
img=Image.new("RGB",(1296,326),"#111414")
d=ImageDraw.Draw(img)
font=ImageFont.truetype("DejaVuSansMono-Bold.ttf",17)
for j,(label,fb) in enumerate([("01   KNOT  /  BOTH CARDS",panel('hc',1)),("02   SDHC  /  APP MENU",panel('hc',2)),("02   1 GB SDSC  /  AUTO START",panel('sc',2))]):
    x=40+j*416
    d.text((x,33),label,font=font,fill="#f7f5e9")
    d.rectangle((x-5,76,x+388,277),fill="#282300")
    for row in range(64):
        for col in range(128):
            on=fb[128*(row//8)+col]>>(row%8)&1
            r,t=x+col*3,81+row*3
            d.rectangle((r,t,r+1,t+1),fill="#ffdf24" if on else "#39320a")
img.save('DIGIBOOT.png')
