from functools import reduce
from math import sqrt

from rich import print

INPUT_FILE_TEST = "2026/inputs/day08.test.in"
INPUT_FILE = "2026/inputs/day08.in"

part1 = lambda f: (i := [(x := open(f).read().splitlines())[0][6:], int(x[1][16:]), int(x[2][17:])]) and reduce(lambda p, n: p + p[n : 2 * n + 1][::-1], range(int(sqrt(2 * (i[1] + i[2])))), i[0])[i[1] - 1 : i[1] + i[2] - 1]

print(part1(INPUT_FILE_TEST))  # dceacbed
print(part1(INPUT_FILE))

part2 = lambda f: (i := [(x := open(f).read().splitlines())[0][6:], 100000000000000 + int(x[1][16:]), int(x[2][17:])]) and (gof := lambda n: int((1 + sqrt(1 + (n - len(i[0])) * 8)) / 2) - 1) and (val := lambda n: i[0][n] if n < len(i[0]) else i[0][0] if n == len(i[0]) else ((g := gof(n) or True) and val(g - 1 - (n - (len(i[0]) + ((g + 2) * (g + 1)) // 2))))) and "".join(val(n) for n in range(i[1] - 1, i[1] + i[2] - 1))

print(part2(INPUT_FILE_TEST))  # edebcaac
print(part2(INPUT_FILE))
