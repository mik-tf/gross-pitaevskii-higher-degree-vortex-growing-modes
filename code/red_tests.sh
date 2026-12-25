#!/usr/bin/env bash
# Each mutation of the certifier must be caught: the program stops with FAIL, or its answer
# differs from the recorded one. Usage: red_tests.sh BUILD_DIR
set -u
B=${1:?build dir}; mkdir -p "$B"; H="$(cd "$(dirname "$0")" && pwd)"; S="$H/gp_highdeg_evans_cert.c"; LOG="$H/../logs/certifier_output.txt"; export B S LOG
one() {
  IFS='|' read -r name args ex <<<"$1"
  sed "$ex" "$S" > "$B/red_$name.c"
  if cmp -s "$S" "$B/red_$name.c"; then echo "$name: MUTATION DID NOT APPLY"; return; fi
  gcc -std=c99 -msse2 -mfpmath=sse -mno-avx -mno-fma -ffp-contract=off -frounding-math -fno-fast-math -fno-builtin -O2 "$B/red_$name.c" -o "$B/red_$name" || { echo "$name: BUILD ERROR"; return; }
  out=$(timeout 100 "$B/red_$name" $args)
  if grep -q '^FAIL' <<<"$out"; then echo "$name [$args]: rejected ($(grep '^FAIL' <<<"$out"))"
  elif ! grep -q '^CERTIFIED' <<<"$out"; then echo "$name [$args]: NO VERDICT"
  else
    idx=$(grep '^INDEX' <<<"$out")
    if [ -n "$idx" ] && ! grep -qxF "$idx" "$LOG"; then echo "$name [$args]: caught, recorded index differs (${idx%%,*})"
    else echo "$name [$args]: WRONGLY CERTIFIED"; fi
  fi
}
export -f one
printf '%s\n' \
 'shifted_centre|3 D 3|s/disc(3, 0.6646779,/disc(3, 0.6696779,/' \
 'wrong_channel|3 D 3|s/disc(3, 0.6646779, 5.6796e-4, 4e-4, 40)/disc(3, 0.28700331, 2.1888e-3, 1.5e-3, 50)/' \
 'stable_side_disc|3 D 2|s/disc(2, 0.28700331, 2.1888e-3,/disc(2, 0.28700331, 5.2e-3,/' \
 'no_coupling|3 D 2|s/{ { 2, 1 }, { 1, 2 } }/{ { 2, 0 }, { 0, 2 } }/' \
 'wrong_centrifugal|3 D 2|s/(double)AU \* AU - 0.25/(double)AU * AU - 1.25/' \
 'plucker_sign|3 D 2|s/sg\[6\] = { 1, -1, 1, 1, -1, 1 }/sg[6] = { 1, -1, 1, 1, 1, 1 }/' \
 'nearest_rounding|3 D 2|s/| 0x4000u;/| 0x0000u;/' \
 'downward_rounding|3 D 2|s/| 0x4000u;/| 0x2000u;/' \
 'bad_bracket|3 D 2|s/(d == 3 ? 0.015625 :/(d == 3 ? 0.028 :/' \
 'thin_tail|3 D 2|s/DEL = ms \* 1.0625;/DEL = ms * 1e-3;/;s/DEL = dmax(DEL, 1.0625/DEL = dmax(DEL, 0.5/' \
 'zero_order_sign|3 D 2|s/(-3.0 \* bl) \* bl + 1.0/(-3.0 * bl) * bl + 3.0/' \
 'index_no_coupling|3 I 3|s/{ { 2, 1 }, { 1, 2 } }/{ { 2, 0 }, { 0, 2 } }/' \
 'index_shallow_core|4 I 4|s/{ { 2, 1 }, { 1, 2 } }/{ { 3, 1 }, { 1, 3 } }/' \
 'index_coarse_substep|4 I 4|s/enum { NS = 64 }/enum { NS = 2 }/' \
 'index_heavy_tail|4 I 2|s/double al = -((-a.c/B_DUMMY/;s/{ double y = -((-(double)(m \* m)) + B \* s1)/B *= 40; { double y = -((-(double)(m * m)) + B * s1)/;s/B_DUMMY/double al = -((-a.c/' \
 'real_planted_eigenfunction|3 R 3|s/tm C\[4\]; double nl = 0/tm E0[4]; for (int i = 0; i < 4; i++) E0[i] = t0(); E0[0] = tc(1, 0); wedge(Y, E0, L); tm C[4]; double nl = 0/' \
 'real_wide_cells|3 R 4|s/if (dep > 24)/if (dep > -1)/;s/for (int j = -36; j < 36; j++) real_rec(j \* 0.03125, (j + 1) \* 0.03125, 0)/for (int j = -9; j < 9; j++) real_rec(j * 0.125, (j + 1) * 0.125, 0)/' \
 | xargs -d '\n' -P 4 -I{} bash -c 'one "$1"' _ {} | LC_ALL=C sort
