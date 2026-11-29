#!/usr/bin/env python3
"""
e5_plots.py — gráficos de E5 (coherencia) a partir de results/e5/e5.csv.

Uso:
    python3 scripts/e5_plots.py results/e5/e5.csv            # escribe en results/e5/
    python3 scripts/e5_plots.py results/e5/e5.csv -d otra/carpeta

Genera:
    e5_false_sharing_cycles.png   ciclos de false_sharing (nopad vs. pad) por protocolo
    e5_false_sharing_misses.png   fallos de L1D de false_sharing por protocolo
    e5_gemm_omp.png               gemm_omp: ciclos y fallos de L2 por protocolo

Requiere las columnas protocol, bench, mode, cores, cycles, l1d_misses y l2_misses
(parse_stats.py las llena también para corridas con Ruby).
"""
import argparse
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROT = {"ARM_MESI": "MESI", "ARM_MOESI": "MOESI"}
FS_SERIES = [  # (protocolo, modo, etiqueta, color)
    ("ARM_MESI", "nopad", "MESI - nopad", "#d62728"),
    ("ARM_MOESI", "nopad", "MOESI - nopad", "#ff7f0e"),
    ("ARM_MESI", "pad", "MESI - pad (64 B)", "#1f77b4"),
    ("ARM_MOESI", "pad", "MOESI - pad (64 B)", "#2ca02c"),
]
GEMM_SERIES = [("ARM_MESI", "MESI_Two_Level", "#1f77b4"),
               ("ARM_MOESI", "MOESI_CMP_dir", "#2ca02c")]


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def fmt_millions(v):
    return f"{v / 1e6:.2f}M"


def fmt_k(v):
    return f"{v / 1e3:.1f}k" if v >= 10000 else f"{v:.0f}"


def bars(ax, cores, series, value, fmt, scale=1.0, legend="upper left"):
    """series: lista de (filtro(row)->bool, etiqueta, color). value: columna."""
    width = 0.8 / len(series)
    for i, (rows, label, color) in enumerate(series):
        ys = []
        for c in cores:
            r = next((r for r in rows if int(num(r["cores"])) == c), None)
            ys.append(num(r[value]) if r else None)
        xs = [j + (i - (len(series) - 1) / 2) * width for j in range(len(cores))]
        pts = [(x, y) for x, y in zip(xs, ys) if y is not None]
        if not pts:
            continue
        bx = ax.bar([p[0] for p in pts], [p[1] / scale for p in pts], width,
                    label=label, color=color)
        for rect, (_, y) in zip(bx, pts):
            ax.annotate(fmt(y), (rect.get_x() + rect.get_width() / 2, rect.get_height()),
                        xytext=(0, 3), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8)
    ax.set_xticks(range(len(cores)))
    ax.set_xticklabels([f"{c} núcleos" for c in cores])
    ax.grid(alpha=0.3)
    ax.set_axisbelow(True)
    ax.margins(y=0.15)
    ax.legend(loc=legend)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("-d", "--outdir", help="carpeta de salida (por defecto, la del CSV)")
    args = ap.parse_args()
    outdir = args.outdir or os.path.dirname(os.path.abspath(args.csv))
    os.makedirs(outdir, exist_ok=True)

    with open(args.csv, newline="", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r.get("roi_ok", "1") == "1"]
    cores = sorted({int(num(r["cores"])) for r in rows})

    def sel(prot, bench, mode=None):
        return [r for r in rows if r["protocol"] == prot and r["bench"] == bench
                and (mode is None or r["mode"] == mode)]

    fs = [(sel(p, "false_sharing", m), lab, col) for p, m, lab, col in FS_SERIES]

    # 1) ciclos de false_sharing
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    bars(ax, cores, fs, "cycles", fmt_millions, scale=1e6)
    ax.set_ylabel("Ciclos de ejecución en ROI (millones)")
    ax.set_title("E5: Impacto del Falso Compartido (nopad vs. pad 64 B) en Ciclos")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "e5_false_sharing_cycles.png"), dpi=200)
    plt.close(fig)

    # 2) fallos de L1D de false_sharing
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    bars(ax, cores, fs, "l1d_misses", fmt_k)
    ax.set_ylabel("Fallos de demanda L1D totales (Ruby)")
    ax.set_title("E5: Fallos de Coherencia L1D en false_sharing (MESI vs. MOESI)")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "e5_false_sharing_misses.png"), dpi=200)
    plt.close(fig)

    # 3) gemm_omp: ciclos y fallos de L2
    gm = [(sel(p, "gemm_omp"), lab, col) for p, lab, col in GEMM_SERIES]
    n = next((r.get("n") for r in rows if r["bench"] == "gemm_omp" and r.get("n")), "")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 4.4))
    bars(a1, cores, gm, "cycles", fmt_millions, scale=1e6, legend="upper right")
    a1.set_ylabel("Ciclos en ROI (millones)")
    a1.set_title(f"GEMM paralelo (N={n}): Ciclos")
    bars(a2, cores, [(r, f"{PROT[p]} - L2 Misses", c)
                     for (r, _, c), (p, _, _) in zip(gm, GEMM_SERIES)], "l2_misses", fmt_k)
    a2.set_ylabel("Fallos de demanda L2 (Ruby)")
    a2.set_title(f"GEMM paralelo (N={n}): Fallos L2 (Ruby)")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "e5_gemm_omp.png"), dpi=200)
    plt.close(fig)

    print(f"gráficos de E5 -> {outdir}")


if __name__ == "__main__":
    main()
