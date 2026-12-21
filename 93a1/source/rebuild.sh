#!/bin/sh
# SPDX-License-Identifier: AGPL-3.0-or-later
# Work only on private copies. Preserve the shipped SD-ROOT folders.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
echo "Build directory is $work"
cp -R hc sc preview.py "$work/"
cp -R ../01-SDHC/SD-ROOT "$work/hc/Card-data"
cp -R ../02-SDSC-1GB/SD-ROOT "$work/sc/Card-data"
mkdir "$work/sc/Original"
cp "$work/hc/Card-data/DGTAPP.BIN" "$work/sc/Original/"
for d in hc sc; do
 (cd "$work/$d" && sh build.sh)
done
cmp "$work/hc/beat.bin" ../01-SDHC/SD-ROOT/KORG/hacktribe/DGTBOOT.BIN
cmp "$work/sc/beat.bin" ../02-SDSC-1GB/SD-ROOT/KORG/hacktribe/DGTBOOT.BIN
cmp "$work/sc/Card-data/DGTAPP.BIN" ../02-SDSC-1GB/SD-ROOT/DGTAPP.BIN
echo "Both loaders and the SDSC application match byte for byte."
if [ "${1:-}" = test ]; then
 (cd "$work/hc" && sh verify.sh)
 (cd "$work/sc" && sh verify.sh)
fi
