"""Generate wythoff_mechanism.png (difference envelope & row-2187 diagonal obstruction)."""

# Standard Library
import json
from pathlib import Path

# Third Party
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


NAVY = '#1B365D'
TEAL = '#00798C'
CRIMSON = '#C1292E'
AMBER = '#D97706'
SLATE = '#475569'
GRID_COL = '#E2E8F0'


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    data = json.loads((root / 'wythoff_data.json').read_text())
    p47 = data['p47']
    blockers = data['blockers_2187']

    plt.rcParams.update({
        'font.family': 'sans-serif',
        'font.sans-serif': ['DejaVu Sans', 'Helvetica', 'Arial'],
        'axes.edgecolor': SLATE,
        'axes.linewidth': 0.8,
        'xtick.color': '#1E293B',
        'ytick.color': '#1E293B',
    })

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(7.60, 3.00), dpi=300,
        gridspec_kw={'width_ratios': [1.12, 1.16], 'wspace': 0.28},
    )
    fig.patch.set_facecolor('white')

    # --- Panel A: Difference profile y - x across x in [0, 2208] ---
    xs = np.arange(2209)
    ys = np.array(p47[:2209])
    diffs = ys - xs

    in_mask = ys < 2209
    esc_mask = ~in_mask

    # Conjectured reciprocal asymptotic rays (Aggarwal et al., Section 4):
    # upper ray y ~ alpha * x => offset (alpha - 1) * x;
    # lower ray y ~ (1/alpha) * x => offset (1/alpha - 1) * x.
    x_line = np.array([0, 2208])
    alpha = (1.0 + np.sqrt(4 * 47 * 47 + 1)) / (2 * 47)
    slope_hi = alpha - 1.0
    slope_lo = (1.0 / alpha) - 1.0
    ax1.plot(x_line, slope_hi * x_line, color=NAVY, ls='--', lw=0.95, alpha=0.75,
             label=r'Conj. rays $(\alpha_{47}-1)x,\,(1/\alpha_{47}-1)x$')
    ax1.plot(x_line, slope_lo * x_line, color=NAVY, ls='--', lw=0.95, alpha=0.75)

    # Box ceiling boundary y <= 2208 <=> y - x <= 2208 - x
    x_ceil = np.arange(2175, 2209)
    ax1.plot(x_ceil, 2208 - x_ceil, color=CRIMSON, ls=':', lw=1.1,
             label=r'Box cap $y \leq 2208$')

    ax1.scatter(xs[in_mask], diffs[in_mask], s=2.2, color=TEAL, alpha=0.55,
                edgecolors='none', zorder=2)
    ax1.scatter(xs[:47], diffs[:47], s=5.0, color=AMBER, alpha=0.9,
                edgecolors='none', zorder=3, label='47 fixed pts ($x < 47$)')
    ax1.scatter([2187], [22], s=22, marker='D', color=CRIMSON,
                edgecolors='white', linewidths=0.5, zorder=5, label='Escape 2187 (+22)')
    ax1.scatter([2203], [21], s=22, marker='s', color='#991B1B',
                edgecolors='white', linewidths=0.5, zorder=6, label='Escape 2203 (+21)')

    ax1.annotate('2187 (+22)', xy=(2187, 22.5), xytext=(1430, 27.2),
                 fontsize=6.3, fontweight='bold', color=CRIMSON,
                 arrowprops=dict(arrowstyle='->', color=CRIMSON, lw=0.75, shrinkB=2.5))
    ax1.annotate('2203\n(+21)', xy=(2208, 21), xytext=(2295, 13.0),
                 fontsize=6.2, fontweight='bold', color='#991B1B', ha='left',
                 arrowprops=dict(arrowstyle='->', color='#991B1B', lw=0.75, shrinkB=2.5))

    ax1.set_xlim(-30, 2580)
    ax1.set_ylim(-29, 32)
    ax1.set_xticks([0, 500, 1000, 1500, 2208])
    ax1.set_yticks([-25, -15, 0, 15, 25])
    ax1.tick_params(labelsize=6.8)
    ax1.set_xlabel(r'Row index $x \in [0, 2208]$', fontsize=7.5, labelpad=2)
    ax1.set_ylabel(r'Partner offset $\pi_{47}(x) - x$', fontsize=7.5, labelpad=2)
    ax1.set_title(r'A. Partner offset profile at $a = 47$',
                  fontsize=8.0, fontweight='bold', color=NAVY, pad=6)
    ax1.grid(axis='y', color=GRID_COL, lw=0.6, zorder=0)
    ax1.legend(loc='center right', bbox_to_anchor=(0.985, 0.47), fontsize=5.3, frameon=True, facecolor='white',
               edgecolor='#E2E8F0', framealpha=0.95, handletextpad=0.35, borderpad=0.35)
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)

    # --- Panel B: All 22 unoccupied columns in row 2187 blocked diagonally ---
    col_y = [b['y'] for b in blockers]
    step_k = [b['k'] for b in blockers]

    colors = []
    for b in blockers:
        if b['y'] == 2203:
            colors.append(CRIMSON)
        elif b['y'] == 2187:
            colors.append(AMBER)
        else:
            colors.append(TEAL)

    ax2.axvline(2208.5, color=NAVY, ls='--', lw=1.0, zorder=2)
    ax2.vlines(col_y, 0, step_k, color=colors, lw=1.6, alpha=0.85, zorder=3)
    ax2.scatter(col_y, step_k, s=22, color=colors, edgecolors='white',
                linewidths=0.4, zorder=4)

    # Mark first unblocked slot y = 2209 outside box
    ax2.scatter([2209], [0], s=42, marker='D', color=CRIMSON,
                edgecolors='white', linewidths=0.5, zorder=5)

    ax2.annotate(r'$(25,25)$' + '\n' + r'$k=46$', xy=(2187, 46), xytext=(2173.5, 45),
                 ha='center', fontsize=6.3, fontweight='bold', color=AMBER,
                 arrowprops=dict(arrowstyle='->', color=AMBER, lw=0.75, shrinkB=2.5))
    ax2.annotate(r'$(1482,1498)$' + '\n' + r'$k=15$', xy=(2203, 15.6), xytext=(2196.0, 29.5),
                 ha='center', fontsize=6.4, fontweight='bold', color=CRIMSON,
                 arrowprops=dict(arrowstyle='->', color=CRIMSON, lw=0.75, shrinkB=2.5))
    ax2.annotate('First unblocked:\n' + r'$y = 2209$', xy=(2209.3, 1.5), xytext=(2210.8, 13.5),
                 ha='left', fontsize=6.3, fontweight='bold', color=CRIMSON,
                 arrowprops=dict(arrowstyle='->', color=CRIMSON, lw=0.75, shrinkB=2.5))
    ax2.text(2168.8, 35.0, '20 lower cols\n' + r'($y < 2187$)' + '\ndiag. blocked',
             ha='center', fontsize=6.0, color=TEAL)

    ax2.set_xlim(2160, 2227)
    ax2.set_ylim(-2.5, 52)
    ax2.set_xticks([2165, 2175, 2187, 2203, 2209])
    ax2.set_yticks([0, 15, 30, 46])
    ax2.tick_params(axis='x', labelsize=6.3)
    ax2.tick_params(axis='y', labelsize=6.8)
    ax2.set_xlabel(r'Unoccupied column $y$ at row $x = 2187$', fontsize=7.5, labelpad=2)
    ax2.set_ylabel(r'Blocking step multiple $k$ ($-k(47,47)$)', fontsize=7.2, labelpad=2)
    ax2.set_title(r'B. All 22 open columns blocked in row 2187',
                  fontsize=7.8, fontweight='bold', color=NAVY, pad=6)
    ax2.grid(axis='y', color=GRID_COL, lw=0.6, zorder=0)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)

    fig.subplots_adjust(left=0.085, right=0.975, top=0.87, bottom=0.16)
    out = Path(__file__).resolve().parent / 'wythoff_mechanism.png'
    fig.savefig(out, dpi=300)
    plt.close(fig)


if __name__ == '__main__':
    main()
