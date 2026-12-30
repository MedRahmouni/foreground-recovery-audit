"""Exact analytic solution for a zero-overlap display pattern."""
from fractions import Fraction as F
from math import floor, ceil


def solve(n, scores, rule, defined, epsilon):
    a = F(scores["accuracy"])
    unit = F(1, 10 ** len(scores["accuracy"].split(".")[1]))
    trunc = rule == "truncate"
    even = rule == "half_even"
    width = unit if trunc else unit / 2
    lo, hi = a if trunc else a - width, a + width
    left = not even or int(a / unit) % 2 == 0
    right = even and left
    tmin = ceil(lo*n) if left else floor(lo*n)+1
    tmax = floor(hi*n) if right else ceil(hi*n)-1
    interval = ("[" if left else "(") + str(lo) + "," + str(hi) + ("]" if right else ")")
    # Specificity first bounds FP even before TP is known.
    s = 1 if trunc else 1-width
    if 1 / F(1+floor(n*(1-s))) <= width:
        raise ValueError("positive TP needs a general solver")
    low = int(defined)

    def cap(t):
        return floor(t*(1-s)/s - epsilon)

    high = cap(tmax)
    if high < low:
        return dict(interval=interval, feasible=False)
    assert tmin <= tmax and cap(tmin) >= low and n-tmax-high > 0
    fn = [n-tmax-high, n-tmin-low]
    bounds = dict(tp=[0, 0], fp=[low, high], fn=fn, tn=[tmin, tmax])
    witnesses = []
    size = 0
    for t in range(tmin, tmax+1):
        size += cap(t)-low+1
    for t in (tmin, tmax):
        for p in sorted({low, cap(t)}):
            f = n-t-p
            ratios = dict(accuracy=F(t,n), specificity=t/(F(t+p)+epsilon),
                          precision=F(0,p or 1), sensitivity=F(0,f), f1=F(0,p+f))
            for k, x in ratios.items():
                y = x/unit
                rounded = floor(y) if trunc else round(y) if even else floor(y+F(1,2))
                assert rounded*unit == F(scores[k])
            witnesses.append([0,p,f,t,*map(str,ratios.values())])
    baseline = [1-F(v,n) for v in reversed(fn)]
    rates = dict(foreground=[F(v,n) for v in fn], background=baseline,
                 all_background=baseline, gain=[F(v,n) for v in bounds["fp"]])
    return dict(interval=interval, feasible=True, matrices=size, bounds=bounds,
                rates={k:list(map(str,v)) for k,v in rates.items()}, witnesses=witnesses)

