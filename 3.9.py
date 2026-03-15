import math
Summe = 0
for a in range(1, 100 + 1):
    for b in range(a, int(1e6)):
        c2 = (a**2 * b**2) // (a**2 + b**2)
        c = math.isqrt(c2)
        if c**2 == c2:
            Summe += a
print(Summe)