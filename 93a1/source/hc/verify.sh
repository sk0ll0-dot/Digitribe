#!/bin/sh
set -eu
mkdir test
truncate -s 16000000000 test/volume.img
mkfs.fat -F32 -s32 -n HC16TEST test/volume.img
mcopy -i test/volume.img -s Card-data/* ::
fsck.fat -n test/volume.img
python3 -u test_d3.py
python3 test_session.py
