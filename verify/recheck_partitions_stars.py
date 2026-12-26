"""Second independent check of arXiv 1304.6563 at (n, k) = (29, 8) (written 25 Dec 2026): own partition generator, the stored
family is pairwise intersecting and larger than the star of every part, not only the part 1. usage: python verify/recheck_partitions_stars.py"""
import json, itertools
d = json.load(open("verify/results/partitions_29_8.json")); W = {frozenset(s) for s in d["supports"]}
def parts(n, k, mx):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n - (k - 1), mx), 0, -1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
allp = list(parts(29, 8, 29)); fam = [p for p in allp if frozenset(p) in W]
inter = all(set(a) & set(b) for a, b in itertools.combinations(fam, 2))
stars = {s: sum(1 for p in allp if s in p) for s in range(1, 23)}
print(f"{len(allp)} partitions of 29 into 8 parts; family {len(fam)}, pairwise intersecting: {inter}; largest star {max(stars.values())} (part {max(stars, key=stars.get)}); family larger: {inter and len(fam) > max(stars.values())}")
