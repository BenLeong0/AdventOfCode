from functools import reduce
from itertools import batched
from math import sqrt

from rich import print

INPUT_FILE_TEST = "2026/inputs/day06.test.in"
INPUT_FILE = "2026/inputs/day06.in"

part1 = lambda f: (edges := set.union(*[{((x.split("-"))[0], y) for y in x.split("-")[1].split(",")} for x in open(f).read().splitlines()])) and (points := set.union({e[0] for e in edges}, {e[1] for e in edges})) and list(reduce(lambda p, _: {x for x, y in reduce(lambda a, b: {**a, b[0]: a.get(b[0], 0) + 1, b[1]: a.get(b[1], 0) + 1} if b[0] in p and b[1] in p else a, edges, {}).items() if y == 4}, range(int(sqrt(len(points)) / 2)), points))[0]

print(part1(INPUT_FILE_TEST))  # 6
print(part1(INPUT_FILE))

part2 = lambda f, t, cs: (edges := sum([[{int(r.split("-")[0]), int(y)} for y in r.split("-")[1].split(",")] for r in open(f).read().splitlines()], [])) and (points := set.union(*edges)) and (nbs := [p for p in points if {1, p} in edges]) and (coords := {1: (0, 0)}) and (n := lambda a, b: bool([p for p in points if p not in coords and {a, p} in edges and {b, p} in edges])) and (coords := {**coords, nbs[0]: (1, 0)}) and (coords := {**coords, nbs[1]: (0, 1) if n(nbs[0], nbs[1]) else (-1, 0)}) and (coords := coords if len(nbs) < 3 else {**coords, nbs[2]: (0, 1) if coords[nbs[1]] == (-1, 0) else (0, -1) if n(nbs[2], 1) else (-1, 0)}) and (coords := coords if len(nbs) < 4 else {**coords, nbs[3]: [x for x in [(1, 0), (-1, 0), (0, 1), (0, -1)] if x not in coords.values()][0]}) and ([p for p in points if p not in coords and len([e for e in edges if p in e and any(c in e for c in coords)]) == 1], [p for p in points if p not in coords and len([e for e in edges if p in e and any(c in e for c in coords)]) == 2]) and (rel := reduce(lambda a, _: a if not ((newedges := sorted((sorted(e, key=lambda p: p not in a) for e in edges if len(e & set(a)) == 1), key=lambda x: x[1])) and (newpoints := [x[1] for x in newedges]) and ((axes := [e for e in newedges if newpoints.count(e[1]) == 1]) or True) and (nonaxes := list(batched((e for e in newedges if e not in axes), 2)))) else (a | {e[1]: (a[e[0]][0] and a[e[0]][0] * (abs(a[e[0]][0]) + 1) // abs(a[e[0]][0]), a[e[0]][1] and a[e[0]][1] * (abs(a[e[0]][1]) + 1) // abs(a[e[0]][1])) for e in axes} | {e1[1]: (max(a[e1[0]][0], a[e2[0]][0], key=abs), max(a[e1[0]][1], a[e2[0]][1], key=abs)) for e1, e2 in nonaxes}), range(2 * int(sqrt(len(points)))), coords)) and (diff := ((cs[1][0] - cs[0][0]), cs[1][1] - cs[0][1])) and (i := tuple([0 if abs(x) != abs(rel[2][0]) else rel[2][0] // x for x in diff])) and (j := tuple([0 if abs(x) != abs(rel[2][1]) else rel[2][1] // x for x in diff])) and (c := (cs[0][0] + i[0] * rel[t][0] + j[0] * rel[t][1], cs[0][1] + i[1] * rel[t][0] + j[1] * rel[t][1])) and f"{c[0]},{c[1]}"

print(part2(INPUT_FILE_TEST, 7, ((11, 20), (10, 22), (12, 20))))  # 12,22
print(part2(INPUT_FILE, 2026, ((47, 30), (29, 59), (56, 35))))
