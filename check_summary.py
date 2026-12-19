"""Verify conversion gaps, confidence intervals and sensitivity to individual users."""
import csv
from math import exp, hypot, sqrt
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent
Z = NormalDist().inv_cdf(0.975)


def wilson(k, n):
    p = k / n
    scale = 1 + Z**2 / n
    center = (p + Z**2 / (2*n)) / scale
    half = Z * sqrt(p*(1-p)/n + Z**2/(4*n*n)) / scale
    return center - half, center + half


def difference(a, n, b, m):
    """Return the difference and its Newcombe 95% interval in percentage points."""
    p, q = a/n, b/m
    lp, hp = wilson(a, n)
    lq, hq = wilson(b, m)
    d = p - q
    return [100*x for x in (d, d-hypot(p-lp, hq-q), d+hypot(hp-p, q-lq))]


def compare(groups):
    # The Pearson test for a 3 by 2 table has two degrees of freedom.
    if len(groups) != 3:
        raise ValueError('Expected three groups.')
    rate = sum(k for k, n in groups) / sum(n for k, n in groups)
    chi = sum((k-n*rate)**2/(n*rate*(1-rate)) for k, n in groups)
    (a, n), _, (b, m) = groups
    return 100 * (a/n - b/m), exp(-chi/2)


def main():
    with (ROOT / 'exposure_groups.csv').open(encoding='utf-8') as f:
        data = list(csv.DictReader(f))
    for row in data:
        values = [int(row[x]) for x in ('low_converted', 'low_total',
                                        'high_converted', 'high_total')]
        result = difference(*values)
        expected = [float(row[x]) for x in ('gap_pp', 'lower_pp', 'upper_pp')]
        if [round(v, 1) for v in result] != expected:
            raise ValueError(row['measure'] + ' check these values')
        print(f"{row['measure']:20} {result[0]:5.1f} pp   [{result[1]:5.1f}, {result[2]:5.1f}]")

    row = next(r for r in data if r['measure'] == 'ads_per_100_songs')
    a, n, b, m = [int(row[x]) for x in ('low_converted', 'low_total',
                                         'high_converted', 'high_total')]
    groups = [(a, n), (131-a-b, 195-n-m), (b, m)]
    print('Three-group p =', round(compare(groups)[1], 4))
    # With fixed groups, removing users with identical group and outcome gives identical results.
    trials = []
    for i, (k, count) in enumerate(groups):
        for converted, repeat in [(1, k), (0, count-k)]:
            sample = groups.copy()
            sample[i] = (k-converted, count-1)
            trials.extend([compare(sample)]*repeat)
    gaps, ps = zip(*trials)
    print(f'{len(trials)} leave-one-out checks  {min(gaps):.1f} to {max(gaps):.1f} pp, p={min(ps):.4f} to {max(ps):.4f}')
    if not (round(compare(groups)[1], 4) == 0.0028 and len(trials) == 195
            and round(min(gaps), 1) == 27.2 and round(max(gaps), 1) == 29.2
            and round(min(ps), 4) == 0.0017 and round(max(ps), 4) == 0.0041):
        raise ValueError('Check the group counts and reference values.')


if __name__ == '__main__':
    main()
