#!/usr/bin/env bash
# Repeats the computations behind the theorems and compares them with the logs.
# Usage: run_checks.sh first|red|second OUTPUT_DIR [record]
#   first   certifier at -O0, -O2, -O3 (4 processes)      red     mutation tests
#   second  independent mpmath check (4 processes)
set -euo pipefail
mode=${1:?first, red or second}
mkdir -p "${2:?output directory}"
OUT=$(cd "$2" && pwd)
CODE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$CODE/.." && pwd)
LOGS="$ROOT/logs"
[ -d "$LOGS" ] || LOGS="$CODE/logs"
FLAGS=(-std=c99 -msse2 -mfpmath=sse -mno-avx -mno-fma -ffp-contract=off -frounding-math -fno-fast-math -fno-builtin -Wall)
check() { if [ "$3" = record ]; then cp "$1" "$2"; else cmp "$1" "$2"; fi; }
rec=${3:-compare}
case "$mode" in
  first)
    for O in O0 O2 O3; do
      gcc "${FLAGS[@]}" "-$O" -o "$OUT/cert_$O" "$CODE/gp_highdeg_evans_cert.c"
      bash "$CODE/run_jobs.sh" "$OUT/cert_$O" "$OUT/jobs_$O" "$OUT/certifier_$O.txt"
    done
    cmp "$OUT/certifier_O0.txt" "$OUT/certifier_O2.txt"
    cmp "$OUT/certifier_O2.txt" "$OUT/certifier_O3.txt"
    check "$OUT/certifier_O2.txt" "$LOGS/certifier_output.txt" "$rec"
    {
      echo "output: -O0 == -O2 == -O3, SHA-256 $(sha256sum < "$OUT/certifier_O2.txt" | cut -d' ' -f1)"
      for O in O0 O2 O3; do
        objdump -d "$OUT/cert_$O" > "$OUT/asm_$O.txt"
        grep -q mulsd "$OUT/asm_$O.txt" || { echo "no code disassembled at -$O" >&2; exit 1; }
        fma=$(grep -cE 'vfn?m(add|sub)' "$OUT/asm_$O.txt" || true)
        sq=$(grep -cE 'sqrt[sp][sd]' "$OUT/asm_$O.txt" || true)
        x87=$(grep -cE '\sf(ld|st|add|sub|mul|div|sqrt|xch)[a-z]*\s' "$OUT/asm_$O.txt" || true)
        libm=$(readelf -d "$OUT/cert_$O" | grep -c 'libm\.' || true)
        echo "-$O: FMA=$fma hardware sqrt=$sq x87=$x87 libm=$libm"
        [ "$fma$sq$x87$libm" = 0000 ] || { echo "forbidden instruction at -$O" >&2; exit 1; }
      done
    } > "$OUT/build_record.txt"
    check "$OUT/build_record.txt" "$CODE/build_record.txt" "$rec"
    ;;
  red)
    bash "$CODE/red_tests.sh" "$OUT/red" > "$OUT/red_tests.txt"
    if grep -E 'WRONGLY|NOT APPLY|BUILD ERROR|NO VERDICT' "$OUT/red_tests.txt"; then exit 1; fi
    check "$OUT/red_tests.txt" "$LOGS/red_tests.txt" "$rec"
    ;;
  second)
    python3 -B "$CODE/crosscheck_mpmath.py" "$LOGS/certifier_output.txt" 4 > "$OUT/crosscheck_mpmath.txt"
    check "$OUT/crosscheck_mpmath.txt" "$LOGS/crosscheck_mpmath.txt" "$rec"
    ;;
  *) echo "usage: run_checks.sh first|red|second OUTPUT_DIR [record]" >&2; exit 2 ;;
esac
echo "$mode: the output agrees with the log"
