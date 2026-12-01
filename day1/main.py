import collections
from functools import reduce
from operator import mul

product = lambda x: reduce(mul, x, 1)



rows = [int(line) for line in open("input.txt").read().strip().split("\n")]

freq = collections.Counter(rows)

t3 = freq.most_common(3)
prod_t3 = product([t3[i][0] for i in range(3)])

print(prod_t3)


b3 = freq.most_common()[-3:]
prod_b3 = product([b3[i][0] for i in range(3)])

print(prod_b3)
