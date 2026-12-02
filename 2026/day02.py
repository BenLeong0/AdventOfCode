from functools import reduce

INPUT_FILE_TEST = "2026/inputs/day02.test.in"
INPUT_FILE = "2026/inputs/day02.in"


part1 = lambda f: reduce(lambda p, n: (p[0] + 6 - ("roygbv".index(p[1]) - "roygbv".index(n)) % 6, n), open(f).readline().strip(), (0, "r"))

print(part1(INPUT_FILE_TEST))
print(part1(INPUT_FILE))


part2 = lambda f: reduce(lambda p, n: (p[0] + 6 - ("roygbv".index(p[1]) - "roygbv".index(n)) % 6, n), sorted(open(f).readline().strip(), key=lambda x: "rvbgyo".index(x)), (0, "r"))

print(part2(INPUT_FILE_TEST))
print(part2(INPUT_FILE))
