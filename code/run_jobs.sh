#!/usr/bin/env bash
# Runs the certifier job by job, at most 4 at a time, and joins the logs in a fixed order.
# Usage: run_jobs.sh BINARY WORK_DIR OUTPUT_FILE
set -euo pipefail
export BIN=$(realpath "$1") DIR=$2; mkdir -p "$DIR"
jobs() {
  local d m
  for d in 2 3 4; do
    for ((m = 2; m < 2 * d; m++)); do echo "$d I $m"; done
    for ((m = 2; m <= 2 * d - 2; m++)); do echo "$d R $m"; done
    for ((m = 2; m <= d + (d > 2); m++)); do echo "$d D $m"; done
  done
}
one() { "$BIN" "$1" "$2" "$3" > "$DIR/$1$2$3.txt" || { echo "job $1 $2 $3 failed" >&2; tail -1 "$DIR/$1$2$3.txt" >&2; return 1; }; }
export -f one
# long jobs first
jobs | sort -k2,2r -k1,1nr | xargs -P 4 -L 1 bash -c 'one "$@"' _
jobs | while read -r d p m; do
  [ "$(tail -1 "$DIR/$d$p$m.txt")" = "CERTIFIED d=$d part $p" ] || { echo "job $d $p $m not certified" >&2; exit 1; }
  # the profile of each degree is printed once
  if [ "$p$m" = I2 ]; then grep -v '^CERTIFIED' "$DIR/$d$p$m.txt"
  else grep -v '^CERTIFIED' "$DIR/$d$p$m.txt" | awk '/^(DISC|INDEX|REAL)/{on=1} on'; fi
done > "$3"
echo "CERTIFIED: all $(jobs | wc -l) jobs" >> "$3"
