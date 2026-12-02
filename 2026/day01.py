from functools import reduce

INPUT_FILE_TEST = "2026/inputs/day01.test.in"
INPUT_FILE = "2026/inputs/day01.in"

part1 = lambda f: reduce(lambda a, b: a * int(b[0]), sorted(reduce(lambda a, b: {**a, b: a[b] + 1 if b in a else 1}, open(f).read().splitlines(), {}).items(), key=lambda x: x[1])[-3:], 1)

print(part1(INPUT_FILE_TEST))
print(part1(INPUT_FILE))


part2 = lambda f: reduce(lambda a, b: a * int(b[0]), sorted(reduce(lambda a, b: {**a, b: a[b] + 1 if b in a else 1}, open(f).read().splitlines(), {}).items(), key=lambda x: x[1])[:3], 1)

print(part2(INPUT_FILE_TEST))
print(part2(INPUT_FILE))
