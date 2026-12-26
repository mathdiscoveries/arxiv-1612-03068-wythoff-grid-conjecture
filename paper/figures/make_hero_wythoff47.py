"""Generate hero_wythoff47.png (two-panel compact hero figure for Wythoff a=47 refutation)."""

# Standard Library
import json
from pathlib import Path

# Third Party
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


NAVY = '#1B365D'
TEAL = '#00798C'
CRIMSON = '#C1292E'
AMBER = '#D97706'
SLATE = '#475569'
LIGHT_BG = '#F8FAFC'
GRID_COL = '#E2E8F0'


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    data = json.loads((root / 'wythoff_data.json').read_text())
    p47 = data['p47']
    scan = data['scan']

    plt.rcParams.update({
        'font.family': 'sans-serif',
        'font.sans-serif': ['DejaVu Sans', 'Helvetica', 'Arial'],
        'axes.edgecolor': SLATE,
        'axes.linewidth': 0.8,
        'xtick.color': '#1E293B',
        'ytick.color': '#1E293B',
    })

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(7.60, 2.25), dpi=300,
        gridspec_kw={'width_ratios': [1.05, 1.25], 'wspace': 0.30},
    )
    fig.patch.set_facecolor('white')

    # --- Panel A: Top-right corner [2170, 2228]^2 of (47, 47) board ---
    lo, hi = 2170, 2228
    box_edge = 2208.5
    ax1.set_facecolor('white')
    # Shaded interior box [lo, 2208.5]^2
    ax1.add_patch(Rectangle((lo, lo), box_edge - lo, box_edge - lo,
                            facecolor=LIGHT_BG, edgecolor='none', zorder=0))
    # Subtle highlight bands for empty row/col 2187 and 2203 inside box
    for m in (2187, 2203):
        ax1.plot([lo, box_edge], [m, m], color=AMBER, lw=1.1, alpha=0.35, zorder=1)
        ax1.plot([m, m], [lo, box_edge], color=AMBER, lw=1.1, alpha=0.35, zorder=1)

    # Box boundary x=2209, y=2209 (drawn at 2208.5)
    ax1.axvline(box_edge, color=NAVY, ls='--', lw=1.1, zorder=2)
    ax1.axhline(box_edge, color=NAVY, ls='--', lw=1.1, zorder=2)

    # In-box P-positions in view window
    in_x, in_y = [], []
    for x in range(lo, 2209):
        y = p47[x]
        if lo <= y <= 2208:
            in_x.append(x)
            in_y.append(y)
    ax1.scatter(in_x, in_y, s=11, color=TEAL, alpha=0.85, edgecolors='none',
                zorder=3, label=r'In-box $\mathcal{P}$-pos.')

    # Blocked candidate (2187, 2203) and twin (2203, 2187)
    ax1.scatter([2187, 2203], [2203, 2187], s=32, marker='x', color=AMBER,
                linewidths=1.4, zorder=4, label='Blocked candidates')

    # Escaping P-positions outside [0, 2208]^2
    esc_pts = [(2187, 2209), (2209, 2187), (2203, 2224), (2224, 2203)]
    ax1.scatter([p[0] for p in esc_pts], [p[1] for p in esc_pts],
                s=34, marker='D', color=CRIMSON, edgecolors='white',
                linewidths=0.5, zorder=5, label=r'Escaping $\mathcal{P}$-pos.')

    # Clean non-overlapping annotations
    ax1.annotate('(2187, 2209)', xy=(2187, 2209), xytext=(2172, 2219.5),
                 fontsize=6.4, fontweight='bold', color=CRIMSON,
                 arrowprops=dict(arrowstyle='->', color=CRIMSON, lw=0.7, shrinkA=0, shrinkB=2.5))
    ax1.annotate('(2203, 2224)', xy=(2203, 2224), xytext=(2209.5, 2222.5),
                 fontsize=6.4, fontweight='bold', color=CRIMSON,
                 arrowprops=dict(arrowstyle='->', color=CRIMSON, lw=0.7, shrinkA=0, shrinkB=2.5))
    ax1.text(2210.0, 2210.3, r'$y = 2209\;(47^2)$', fontsize=6.0, color=NAVY, fontweight='bold')
    ax1.legend(loc='lower left', fontsize=4.8, frameon=True, facecolor='white',
               edgecolor='#E2E8F0', framealpha=0.95, handletextpad=0.20, borderpad=0.24,
               labelspacing=0.18)

    ax1.set_xlim(lo, hi)
    ax1.set_ylim(lo, hi)
    ax1.set_xticks([2175, 2187, 2203, 2220])
    ax1.set_yticks([2175, 2187, 2203, 2220])
    ax1.tick_params(labelsize=6.8)
    ax1.set_xlabel('First heap $x$', fontsize=7.5, color='#1E293B', labelpad=2)
    ax1.set_ylabel('Second heap $y$', fontsize=7.5, color='#1E293B', labelpad=2)
    ax1.set_title(r'A. Escape corner at $a = 47$ (2,207 of 2,209 in box)',
                  fontsize=7.8, fontweight='bold', color=NAVY, pad=5)
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)

    # --- Panel B: Grid deficit D_a across a = 1..100 ---
    ax2.set_facecolor('white')
    xs = [row['a'] for row in scan]
    ds = [row['deficit'] for row in scan]
    pow2 = {1, 2, 4, 8, 16, 32, 64}

    ax2.axhline(0, color='#CBD5E1', lw=0.9, zorder=1)
    ax2.axhline(2, color=GRID_COL, ls=':', lw=0.9, zorder=1)

    # Plot zero-deficit parameters (distinguish powers of 2)
    ok_non2 = [a for a, d in zip(xs, ds) if d == 0 and a not in pow2]
    ok_2 = [a for a, d in zip(xs, ds) if d == 0 and a in pow2]
    ax2.scatter(ok_non2, [0] * len(ok_non2), s=10, color='#94A3B8', zorder=2,
                label=r'Exact $a^2$ ($D_a = 0$)')
    ax2.scatter(ok_2, [0] * len(ok_2), s=24, marker='s', color=TEAL, zorder=3,
                label=r'Powers $a = 2^b$ ($D_a = 0$)')

    # Plot counterexamples as bold crimson stems
    fails = [(a, d) for a, d in zip(xs, ds) if d > 0]
    for idx, (fa, fd) in enumerate(fails):
        ax2.vlines(fa, 0, fd, color=CRIMSON, lw=2.0, zorder=4)
        ax2.scatter([fa], [fd], s=36, color=CRIMSON, edgecolors='white',
                    linewidths=0.6, zorder=5,
                    label=r'Counterexample ($D_a = 2$)' if idx == 0 else None)

    # Label the four counterexamples without colliding (clear legend and separate 89/91)
    ax2.annotate(r'$a=47$' + '\n(Lean)', xy=(47, 2.08), xytext=(53.5, 2.28),
                 ha='center', va='bottom', fontsize=6.3, fontweight='bold', color=CRIMSON,
                 arrowprops=dict(arrowstyle='->', color=CRIMSON, lw=0.65, shrinkB=2.0))
    ax2.text(79.5, 2.22, r'$81$', ha='center', va='bottom',
             fontsize=6.4, fontweight='bold', color=CRIMSON)
    ax2.text(87.2, 2.22, r'$89$', ha='right', va='bottom',
             fontsize=6.4, fontweight='bold', color=CRIMSON)
    ax2.text(92.8, 2.22, r'$91$', ha='left', va='bottom',
             fontsize=6.4, fontweight='bold', color=CRIMSON)

    # Subtle shaded verified-zero region 1..46
    ax2.axvspan(1, 46.4, color=LIGHT_BG, zorder=0)
    ax2.text(23.5, 1.12, r'$a \leq 46$: all $D_a = 0$', ha='center', va='center',
             fontsize=6.5, color=SLATE, style='italic')

    ax2.set_xlim(0, 104)
    ax2.set_ylim(-0.32, 3.12)
    ax2.set_xticks([1, 20, 47, 64, 81, 91, 100])
    ax2.set_yticks([0, 1, 2])
    ax2.tick_params(labelsize=6.8)
    ax2.set_xlabel(r'Diagonal step parameter $a$', fontsize=7.5, color='#1E293B', labelpad=2)
    ax2.set_ylabel(r'Deficit $D_a = a^2 - |\mathcal{P}_a \cap [0,a^2)^2|$',
                   fontsize=7.0, color='#1E293B', labelpad=2)
    ax2.set_title(r'B. Grid deficit across $1 \leq a \leq 100$ (Python scan)',
                  fontsize=7.8, fontweight='bold', color=NAVY, pad=5)
    ax2.legend(loc='upper left', fontsize=5.6, frameon=True, facecolor='white',
               edgecolor='#E2E8F0', framealpha=0.95, handletextpad=0.28, borderpad=0.30)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)

    fig.subplots_adjust(left=0.085, right=0.985, top=0.85, bottom=0.19)
    out = Path(__file__).resolve().parent / 'hero_wythoff47.png'
    fig.savefig(out, dpi=300)
    plt.close(fig)


if __name__ == '__main__':
    main()
