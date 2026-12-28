"""Hermetic exact computation script for the (a, a) Wythoff Grid Conjecture refutation."""

# Standard Library
import json
from pathlib import Path

# First Party
from ouropen_emit import Emitter


def solve_involution(a: int, max_rows: int) -> list[int]:
    """Return cold partners for rows 0 <= x < max_rows in the reported runs.

    We use a^2 rows for 1 <= a <= 100 and a = 297, a^2 + 4 rows for
    1 <= a <= 8, and a^2 + 25 rows for a = 47. The fixed mask offset
    requires every recorded difference y - x to be at least -(2*a + 64).
    Longer runs can violate this bound and cause a negative shift.
    """
    limit = max_rows + 4 * a + 64
    partner = [-1] * limit
    offset = 2 * a + 64
    diag_mask = [0] * a
    for x in range(max_rows):
        r = x % a
        if partner[x] != -1:
            y = partner[x]
            diag_mask[r] |= 1 << (y - x + offset)
            continue
        dmask = diag_mask[r]
        y = x
        while True:
            if y >= len(partner):
                partner.extend([-1] * (a + 64))
            if partner[y] == -1 and not ((dmask >> (y - x + offset)) & 1):
                break
            y += 1
        partner[x] = y
        partner[y] = x
        diag_mask[r] = dmask | (1 << (y - x + offset))
    return partner[:max_rows]


def solve_bitset_exact(a: int, max_rows: int) -> tuple[list[int], int]:
    """Run the exact bitset recurrence mirrored in Wythoff/Proof.lean (State, row, step, run)."""
    cols = 0
    diag = [0] * a
    partners: list[int] = []
    for _ in range(max_rows):
        b = cols | diag[0]
        p = (b + 1) & ((b + 1) ^ b)
        partners.append(p.bit_length() - 1)
        cols |= p
        diag = diag[1:] + [(diag[0] | p) << a]
    return partners, cols


def solve_naive_dp(a: int, size: int) -> list[list[bool]]:
    """Direct backward-scan 2D normal-play DP on [0, size)^2 with zero symmetry shortcuts."""
    cold = [[False] * size for _ in range(size)]
    for x in range(size):
        for y in range(size):
            ok = True
            for u in range(x):
                if cold[u][y]:
                    ok = False
                    break
            if ok:
                for v in range(y):
                    if cold[x][v]:
                        ok = False
                        break
            if ok:
                d = a
                while d <= x and d <= y:
                    if cold[x - d][y - d]:
                        ok = False
                        break
                    d += a
            cold[x][y] = ok
    return cold


def main() -> None:
    e = Emitter()

    # 1. Cross-validate naive 2D DP vs bitset recurrence vs involution on a = 1..8
    dp_cross_max = 8
    for a in range(1, dp_cross_max + 1):
        sz = a * a + 4
        dp = solve_naive_dp(a, sz)
        p_bit, _ = solve_bitset_exact(a, sz)
        p_inv = solve_involution(a, sz)
        e.check(f'cross_alg_a{a}', p_bit == p_inv)
        for x in range(sz):
            for y in range(sz):
                if dp[x][y] != (p_inv[x] == y):
                    raise AssertionError(f'DP mismatch at a={a}, ({x},{y})')

    # Verify Tables 1 and 2 of arXiv:1612.03068v2 (a = 2 and a = 4 differences on 0..a^2-1)
    p2 = solve_involution(2, 4)
    d2 = [p2[i] - i for i in range(4)]
    e.check('table1_a2_match', d2 == [0, 0, 1, -1])

    p4 = solve_involution(4, 16)
    d4 = [p4[i] - i for i in range(16)]
    e.check('table2_a4_match', d4 == [0, 0, 0, 0, 1, -1, 1, -1, 2, 2, -2, -2, 3, 1, -1, -3])

    # 2. Full exact scan for a = 1..100 (derives smallest counterexample and all failures)
    scan_max = 100
    scan_rows = []
    fails = []
    pow2_checked = []
    for a in range(1, scan_max + 1):
        n_box = a * a
        partner = solve_involution(a, n_box)
        esc = [(x, partner[x]) for x in range(n_box) if partner[x] >= n_box]
        inside = n_box - len(esc)
        deficit = len(esc)
        fixed = sum(1 for x in range(n_box) if partner[x] == x)
        if fixed != a:
            raise AssertionError(f'Fixed point count mismatch at a={a}: {fixed}')
        if deficit % 2 != 0:
            raise AssertionError(f'Odd deficit at a={a}: {deficit}')
        scan_rows.append({'a': a, 'a2': n_box, 'inside': inside, 'deficit': deficit, 'escapes': esc})
        if (a & (a - 1)) == 0:
            pow2_checked.append(a)
            if deficit != 0:
                raise AssertionError(f'Power of two failed at a={a}')
        if deficit > 0:
            fails.append((a, n_box, inside, deficit, esc))

    e.check('scan_fails_exact', [f[0] for f in fails] == [47, 81, 89, 91])
    e.check('pow2_all_zero', pow2_checked == [1, 2, 4, 8, 16, 32, 64])

    # 3. Exact smallest-counterexample bitset + involution + obstruction audit (derived from scan)
    a_min, box_n, _in_scan, _def_scan, _esc_scan = fails[0]
    box_max = box_n - 1
    max_ok_below = a_min - 1

    p47_bit, cols_2209 = solve_bitset_exact(a_min, box_n)
    p47_full = solve_involution(a_min, box_n + 25)
    e.check('a47_bitset_matches_involution', p47_bit == p47_full[:box_n])

    inside_pairs_47 = [(x, p47_bit[x]) for x in range(box_n) if p47_bit[x] < box_n]
    escapes_47 = [(x, p47_bit[x]) for x in range(box_n) if p47_bit[x] >= box_n]
    box_count = len(inside_pairs_47)
    box_deficit = box_n - box_count
    fixed_47 = sum(1 for x, y in inside_pairs_47 if x == y)
    offdiag_pairs_47 = (box_count - fixed_47) // 2

    miss_r1, esc1_y = escapes_47[0]
    miss_r2, esc2_y = escapes_47[1]
    esc1_diff = esc1_y - miss_r1
    esc2_diff = esc2_y - miss_r2
    miss_r1_mod = miss_r1 % a_min
    miss_r2_mod = miss_r2 % a_min
    fixed_mult_47 = (miss_r1 - miss_r1_mod) // a_min

    # Verify the three Lean kernel evaluations (witness, board_mask, second_witness)
    expected_mask = ((1 << box_n) - 1) ^ ((1 << miss_r1) | (1 << miss_r2))
    e.check('lean_board_mask_exact', (cols_2209 % (1 << box_n)) == expected_mask)
    e.check('lean_witness_2187', p47_full[miss_r1] == 2209)
    e.check('lean_second_witness_2203', p47_full[miss_r2] == 2224)
    e.check('a47_symmetric_twins', p47_full[esc1_y] == miss_r1 and p47_full[esc2_y] == miss_r2)
    e.check('a47_exact_counts', box_count == 2207 and box_deficit == 2 and fixed_47 == 47)
    e.check('a47_offdiag_pairs', fixed_47 + 2 * offdiag_pairs_47 == box_count)
    e.check('a47_escapes_exact', escapes_47 == [(2187, 2209), (2203, 2224)])
    e.check('a47_mod_fixed_check', fixed_mult_47 == 46 and (miss_r2 - miss_r2_mod) == 46 * a_min)

    # Full Independence + Absorbency verification on [0, esc2_y]^2 (4,950,625 states)
    audit_side = esc2_y + 1
    audit_states = audit_side * audit_side
    col_owner = [-1] * (max(p47_full[:audit_side]) + 1)
    diag_seen: list[dict[int, int]] = [{} for _ in range(a_min)]
    for x in range(audit_side):
        y = p47_full[x]
        if col_owner[y] != -1:
            raise AssertionError(f'Column collision at ({x},{y})')
        diff = y - x
        r = x % a_min
        if diff in diag_seen[r]:
            raise AssertionError(f'Diagonal collision at ({x},{y})')
        for v in range(min(y, audit_side)):
            if col_owner[v] == -1 and (v - x) not in diag_seen[r]:
                raise AssertionError(f'Unabsorbed N-position ({x},{v})')
        col_owner[y] = x
        diag_seen[r][diff] = x
    e.check('a47_full_box_axioms', audit_side == 2225 and audit_states == 4950625)

    # Derive all unoccupied columns and diagonal blockers in rows miss_r1 and miss_r2
    occ_before_2187 = {p47_full[t] for t in range(miss_r1)}
    unocc_2187 = [y for y in range(box_n) if y not in occ_before_2187]
    blockers_2187 = []
    for y in unocc_2187:
        hits = []
        k = 1
        while miss_r1 - a_min * k >= 0 and y - a_min * k >= 0:
            px, py = miss_r1 - a_min * k, y - a_min * k
            if p47_full[px] == py:
                hits.append((k, px, py))
            k += 1
        if not hits:
            raise AssertionError(f'Missing diagonal blocker at ({miss_r1}, {y})')
        blockers_2187.append({'y': y, 'diff': y - miss_r1, 'k': hits[0][0], 'px': hits[0][1], 'py': hits[0][2]})

    occ_before_2203 = {p47_full[t] for t in range(miss_r2)}
    unocc_2203 = [y for y in range(box_n) if y not in occ_before_2203]
    blockers_2203 = []
    for y in unocc_2203:
        hits = []
        k = 1
        while miss_r2 - a_min * k >= 0 and y - a_min * k >= 0:
            px, py = miss_r2 - a_min * k, y - a_min * k
            if p47_full[px] == py:
                hits.append((k, px, py))
            k += 1
        if not hits:
            raise AssertionError(f'Missing diagonal blocker at ({miss_r2}, {y})')
        blockers_2203.append({'y': y, 'diff': y - miss_r2, 'k': hits[0][0], 'px': hits[0][1], 'py': hits[0][2]})

    # Derive decisive cross-pair obstruction from blockers_2187
    obs_rec = next(b for b in blockers_2187 if b['y'] == miss_r2)
    obs_mult = obs_rec['k']
    obs_shift = obs_mult * a_min
    obs_x = obs_rec['px']
    obs_y = obs_rec['py']
    e.check('a47_obstruction_exact', obs_mult == 15 and obs_x == 1482 and obs_y == 1498 and p47_full[obs_x] == obs_y)
    e.check('a47_obstruction_twin', p47_full[obs_y] == obs_x)

    e.check('unocc_counts_exact', len(unocc_2187) == 22 and len(unocc_2203) == 7)
    max_diff_47 = max(y - x for x, y in inside_pairs_47)
    max_diff_47_x, max_diff_47_y = next((x, y) for x, y in inside_pairs_47 if y - x == max_diff_47)
    miss_gap = miss_r2 - miss_r1
    e.check('max_diff_47_exact', max_diff_47 == 26 and max_diff_47_x == 2166 and max_diff_47_y == 2192)
    e.check('miss_gap_exact', miss_gap == 16)

    # 4. Exact computational witness for deficit D_a = 4 at a = 297 (outside Lean)
    a_d4 = 297
    p297 = solve_involution(a_d4, a_d4 * a_d4)
    d4_box_n = len(p297)
    esc_297 = [(x, p297[x]) for x in range(d4_box_n) if p297[x] >= d4_box_n]
    d4_in_box = d4_box_n - len(esc_297)
    d4_deficit = len(esc_297)
    e.check(
        'a297_deficit4_exact',
        d4_box_n == 88209
        and d4_in_box == 88205
        and d4_deficit == 4
        and esc_297 == [(88064, 88209), (88065, 88210), (88096, 88238), (88110, 88254)],
    )

    # Save structured cache for matplotlib figure scripts
    fig_data = {
        'a_min': a_min,
        'box_n': box_n,
        'p47': p47_full,
        'blockers_2187': blockers_2187,
        'blockers_2203': blockers_2203,
        'scan': scan_rows,
    }
    (Path(__file__).resolve().parent / 'wythoff_data.json').write_text(json.dumps(fig_data))

    # Emit ONLY derived values or explicitly tagged input parameters
    e.emit('a_min', a_min, note='Smallest counterexample parameter derived from scan')
    e.emit('a_d4', a_d4, note='input_param: explicit parameter verified for deficit D_a = 4')
    e.emit('d4_box_n', d4_box_n, note='Side length of the square at the deficit-4 witness (a^2)')
    e.emit('d4_in_box', d4_in_box, note='Exact in-box ordered P-position count for deficit-4 witness')
    e.emit('d4_deficit', d4_deficit, note='Exact grid deficit at deficit-4 witness')
    for idx, (ex, ey) in enumerate(esc_297, start=1):
        e.emit(f'd4_e{idx}x', ex, note=f'Deficit-4 witness escape #{idx} row')
        e.emit(f'd4_e{idx}y', ey, note=f'Deficit-4 witness escape #{idx} col')
    e.emit('box_n', box_n, note='Side length of the square at a_min (a_min^2)')
    e.emit('box_max', box_max, note='Maximum in-box coordinate a_min^2 - 1')
    e.emit('box_count', box_count, note='Exact ordered P-position count in [0, box_max]^2')
    e.emit('box_deficit', box_deficit, note='Exact grid deficit box_n - box_count')
    e.emit('fixed_47', fixed_47, note='Diagonal fixed points (r, r) counted in box')
    e.emit('offdiag_pairs_47', offdiag_pairs_47, note='Symmetric off-diagonal in-box pairs at a_min')
    e.emit('miss_r1', miss_r1, note='First omitted row/column in [0, box_max]')
    e.emit('miss_r2', miss_r2, note='Second omitted row/column in [0, box_max]')
    e.emit('miss_gap', miss_gap, note='Difference miss_r2 - miss_r1 between omitted coordinates')
    e.emit('esc1_y', esc1_y, note='Escaping partner of first omitted row')
    e.emit('esc2_y', esc2_y, note='Escaping partner of second omitted row')
    e.emit('esc1_diff', esc1_diff, note='Offset esc1_y - miss_r1')
    e.emit('esc2_diff', esc2_diff, note='Offset esc2_y - miss_r2')
    e.emit('miss_r1_mod', miss_r1_mod, note='Residue miss_r1 mod a_min')
    e.emit('miss_r2_mod', miss_r2_mod, note='Residue miss_r2 mod a_min')
    e.emit('fixed_mult_47', fixed_mult_47, note='Diagonal step multiple from fixed-point blocker')
    e.emit('obs_mult', obs_mult, note='Diagonal step multiple blocking (miss_r1, miss_r2)')
    e.emit('obs_shift', obs_shift, note='Coordinate shift obs_mult * a_min')
    e.emit('obs_x', obs_x, note='First coordinate of cross-pair blocking P-position')
    e.emit('obs_y', obs_y, note='Second coordinate of cross-pair blocking P-position')
    e.emit('unocc_2187_count', len(unocc_2187), note='Unoccupied in-box columns before first omitted row')
    e.emit('lower_unocc_2187', sum(1 for y in unocc_2187 if y < miss_r1), note='Lower unoccupied columns before first omitted row')
    e.emit('unocc_2203_count', len(unocc_2203), note='Unoccupied in-box columns before second omitted row')
    e.emit('lower_unocc_2203', sum(1 for y in unocc_2203 if y < miss_r1), note='Lower unoccupied columns before second omitted row')
    e.emit('max_diff_47', max_diff_47, note='Maximum in-box coordinate difference y - x at a_min')
    e.emit('max_diff_47_x', max_diff_47_x, note='Row attaining max in-box difference at a_min')
    e.emit('max_diff_47_y', max_diff_47_y, note='Column attaining max in-box difference at a_min')
    e.emit('audit_side', audit_side, note='Side length of full Independence/Absorbency audit grid')
    e.emit('audit_states', audit_states, note='Total states audit_side^2 checked for axioms')
    e.emit('dp_cross_max', dp_cross_max, note='input_param: maximum a cross-checked against raw 2D DP')
    e.emit('max_ok_below', max_ok_below, note='Largest parameter below smallest counterexample')
    e.emit('scan_max', scan_max, note='input_param: upper limit of exact Python scan')
    e.emit('fail_count_100', len(fails), note='Count of counterexamples found in scan')
    e.emit('pow2_count_100', len(pow2_checked), note='Count of powers of two verified in scan')

    for idx, (fa, fn, fin, _fd, fesc) in enumerate(fails[1:], start=2):
        e.emit(f'fail{idx}', fa, note=f'Counterexample #{idx} parameter')
        e.emit(f'fail{idx}_n', fn, note=f'Counterexample #{idx} square side length a^2')
        e.emit(f'fail{idx}_in', fin, note=f'Counterexample #{idx} in-box count')
        e.emit(f'fail{idx}_e1x', fesc[0][0], note=f'Counterexample #{idx} first escape row')
        e.emit(f'fail{idx}_e1y', fesc[0][1], note=f'Counterexample #{idx} first escape col')
        e.emit(f'fail{idx}_e2x', fesc[1][0], note=f'Counterexample #{idx} second escape row')
        e.emit(f'fail{idx}_e2y', fesc[1][1], note=f'Counterexample #{idx} second escape col')

    e.save()


if __name__ == '__main__':
    main()
