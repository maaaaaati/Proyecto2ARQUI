#!/bin/bash
# run_e5.sh - E5, coherencia de memoria (MESI_Two_Level vs MOESI_CMP_directory).
# Compara false_sharing (nopad vs pad) y gemm_omp (N=64) con 2, 4 y 8 núcleos.
#
# Uso (desde la raíz del repo):
#   bash scripts/run_e5.sh
#   CORES="2" ITERS=1000 bash scripts/run_e5.sh            # prueba de humo
#   JOBS=3 FORCE=1 bash scripts/run_e5.sh                  # repetir todo con 3 en paralelo
#
# Salida:
#   results/e5/arm_{mesi,moesi}/<bench>_<modo>_c<núcleos>/stats.txt
#   results/e5/e5.csv   (ROI; con Ruby agrega ruby_miss_latency, ruby_msgs y ruby_invalidations)
#   results/e5/e5_false_sharing_cycles.png, e5_false_sharing_misses.png, e5_gemm_omp.png

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$SCRIPT_DIR/.." && pwd)"
GEM5="${GEM5:-$HOME/gem5}"          # mismo nombre que usa common.sh
export GEM5
export JOBS="${JOBS:-2}"            # Ruby con 8 núcleos consume mucha RAM; 2 es seguro en laptop

CORES="${CORES:-2 4 8}"
ITERS="${ITERS:-10000}"
GEMM_N="${GEMM_N:-64}"
OUT_ROOT="${OUT_ROOT:-$REPO/results/e5}"

[ -x "$REPO/bin/gem5/false_sharing" ] || { echo "Falta bin/gem5/false_sharing. Compílalo con: make"; exit 1; }
[ -x "$REPO/bin/gem5/gemm_omp" ]      || { echo "Falta bin/gem5/gemm_omp. Compílalo con: make"; exit 1; }

VARIANTS=("ARM_MESI" "ARM_MOESI")

for var in "${VARIANTS[@]}"; do
    export VARIANT="$var"
    # common.sh define GEM5_BIN y SE_PY a partir de GEM5 y VARIANT
    source "$SCRIPT_DIR/common.sh"
    check_gem5

    for c in $CORES; do
        # 1) false_sharing en modo nopad
        out_nopad="$OUT_ROOT/${var,,}/false_sharing_nopad_c${c}"
        run_sim "$out_nopad" "exp=e5 protocol=$var bench=false_sharing mode=nopad cores=$c threads=$c iters=$ITERS" \
            -n "$c" --cpu-type=TimingSimpleCPU --ruby \
            -c "$REPO/bin/gem5/false_sharing" -o "$c nopad $ITERS"

        # 2) false_sharing en modo pad
        out_pad="$OUT_ROOT/${var,,}/false_sharing_pad_c${c}"
        run_sim "$out_pad" "exp=e5 protocol=$var bench=false_sharing mode=pad cores=$c threads=$c iters=$ITERS" \
            -n "$c" --cpu-type=TimingSimpleCPU --ruby \
            -c "$REPO/bin/gem5/false_sharing" -o "$c pad $ITERS"

        # 3) gemm_omp con N=64
        out_gemm="$OUT_ROOT/${var,,}/gemm_omp_n${GEMM_N}_c${c}"
        run_sim "$out_gemm" "exp=e5 protocol=$var bench=gemm_omp mode=default cores=$c threads=$c n=$GEMM_N" \
            -n "$c" --cpu-type=TimingSimpleCPU --ruby \
            -c "$REPO/bin/gem5/gemm_omp" -o "$GEMM_N $c"
    done
done

wait_all

# gem5 termina con código 0 aunque el benchmark imprima FAIL: se revisa la salida.
bad=$(grep -L "OK" "$OUT_ROOT"/*/false_sharing_*/sim.log 2>/dev/null || true)
if [ -n "$bad" ]; then
    echo "AVISO: estas corridas de false_sharing no terminaron con OK:"
    echo "$bad"
fi

python3 "$SCRIPT_DIR/parse_stats.py" "$OUT_ROOT" \
    -o "$OUT_ROOT/e5.csv" \
    --extra ".*(Misses|misses|Invalidat|Writeback|writeback|upgrades|Upgrade).*"

python3 "$SCRIPT_DIR/e5_plots.py" "$OUT_ROOT/e5.csv"

echo "Listo. CSV y gráficos en: $OUT_ROOT/"
