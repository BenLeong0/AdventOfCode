from functools import reduce
from itertools import product

from rich import print

INPUT_FILE_TEST = "2026/inputs/day05.test.in"
INPUT_FILE = "2026/inputs/day05.in"

part1 = lambda f: (c := open(f).readline().split()) and (bs := lambda b: (lambda x: x + b[1]) if len(b) == 3 else (lambda x: str(int(x) * int(b[2]))) if b[1] == "*" else (lambda x: str(int(x) // int(b[2]))) if b[1] == "/" else (lambda x: oct(int(x))[2:]) if b == "[oct]" else (lambda x: x[:-1] or "0") if b == "[bksp]" else lambda x: x.replace(b[1], b[-2])) and sum({int(bs(f)(bs(g)(bs(h)("0")))) for (g, f, h) in product(c, repeat=3)})

print(part1(INPUT_FILE_TEST))  # 4268
print(part1(INPUT_FILE))

part2 = lambda f: (c := open(f).readline().split()) and (bs := lambda b: (lambda x: x + b[1]) if len(b) == 3 else (lambda x: str(int(x) * int(b[2]))) if b[1] == "*" else (lambda x: str(int(x) // int(b[2]))) if b[1] == "/" else (lambda x: oct(int(x))[2:]) if b == "[oct]" else (lambda x: x[:-1] or "0") if b == "[bksp]" else lambda x: x.replace(b[1], b[-2])) and (res := reduce(lambda p, _: ({*p[0], *p[1]}, set.union(p[1], *[{r.lstrip("0") or "0" if int(r := bs(x)(y)) < 10000 else y for x in c} for y in p[1]]) - p[1] - p[0]) if p[1] else p, range(10000), (set(), {"0"}))[0]) and sum(int(x) for x in res)

print(part2(INPUT_FILE_TEST))  # 35332647
print(part2(INPUT_FILE))
