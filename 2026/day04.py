from functools import reduce
from itertools import product

from rich import print

INPUT_FILE_TEST_1 = "2026/inputs/day04.test1.in"
INPUT_FILE_TEST_2 = "2026/inputs/day04.test2.in"
INPUT_FILE = "2026/inputs/day04.in"


part1 = lambda f: sum(reduce(lambda p, i: i if p is None and any(all(r[j] == "?" or r[j] == b[j % i] for j in range(i, len(r))) for b in (reduce(lambda p, n: p.replace("?", n, 1), x, r[:i]) for x in product("roygbv", repeat=r[:i].count("?")))) else p, range(1, len(r) + 1), None) for r in open(f).read().splitlines())

print(part1(INPUT_FILE_TEST_1))  # 16
print(part1(INPUT_FILE))

part2 = lambda f: (r := "".join(open(f).read().splitlines())) and reduce(lambda p, i: i if p is None and all(len(set(r[j::i]) - {"?"}) <= 1 for j in range(i)) else p, range(1, len(r) + 1), None)


print(part2(INPUT_FILE_TEST_2))  # 16
print(part2(INPUT_FILE))
