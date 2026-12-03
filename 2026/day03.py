from collections import defaultdict
from functools import reduce
from itertools import combinations

from rich import print

INPUT_FILE_TEST_1 = "2026/inputs/day03.test1.in"
INPUT_FILE_TEST_2 = "2026/inputs/day03.test2.in"
INPUT_FILE_TEST_3 = "2026/inputs/day03.test3.in"
INPUT_FILE_TEST_4 = "2026/inputs/day03.test4.in"
INPUT_FILE = "2026/inputs/day03.in"


part1 = lambda f: (m := [{i for i in range(len(r)) if r[i] == "#"} for r in open(f).read().splitlines()]) and reduce(lambda x, n: x + len([p for p in combinations(n[1], 2) if (i := n[0] + abs(p[0] - p[1])) < len(m) and set(p) < m[i]]), enumerate(m), 0)

print(part1(INPUT_FILE_TEST_1))  # 1
print(part1(INPUT_FILE_TEST_2))  # 2
print(part1(INPUT_FILE_TEST_3))  # 5
print(part1(INPUT_FILE_TEST_4))  # 30
print(part1(INPUT_FILE))


part2 = lambda f: (m := reduce(lambda p, n: p if [p[k].append(v) for k, v in n.items()] else p, ({((p := sorted(c)) is not None) and (p[1][0] - p[0][0], p[1][1] - p[0][1]): p} for c in combinations(set.union(*[{(r[0], i) for i in range(len(r[1])) if r[1][i] == "#"} for r in enumerate(open(f).read().splitlines())]), 2)), defaultdict(list))) and sum(len([q for x in combinations(ps, 2) if (q := sorted(x)) and q[1][0][0] - q[0][0][0] == v[1] and q[1][0][1] - q[0][0][1] == -v[0]]) for (v, ps) in m.items())

print(part2(INPUT_FILE_TEST_1))  # 1
print(part2(INPUT_FILE_TEST_3))  # 6
print(part2(INPUT_FILE))
