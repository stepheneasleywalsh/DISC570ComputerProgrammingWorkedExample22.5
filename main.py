import random


def f(x):
    return 4 / (1 + x ** 2)


s = 0

for i in range(1000000):
    x = random.uniform(0, 1)
    s += f(x)

print(s / 1000000)
