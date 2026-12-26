#!/bin/sh
# Start RMFIT with the 2SBPL as term 32. Builds libtwosbpl.so first if it is missing or older than two_sbpl.c.
# RMFIT_DIR overrides the default location; --check builds and tests the model without starting RMFIT.
set -e
here=$(cd "$(dirname "$0")" && pwd)
rmfit_dir=${RMFIT_DIR:-$HOME/rmfit_v432_64bit/rmfit_v432}
lib=$here/libtwosbpl.so

if [ ! -f "$lib" ] || [ "$here/two_sbpl.c" -nt "$lib" ]; then
    gcc -O2 -Wall -fPIC -shared -o "$lib" "$here/two_sbpl.c" -lm
fi
if [ "$1" = "--check" ]; then
    exec python3 "$here/check_two_sbpl.py"
fi
if [ ! -x "$rmfit_dir/rmfit_v432" ]; then
    echo "RMFIT not found in $rmfit_dir; set RMFIT_DIR." >&2
    exit 1
fi
LD_PRELOAD="$lib${LD_PRELOAD:+:$LD_PRELOAD}" exec "$rmfit_dir/rmfit_v432" "$@"
