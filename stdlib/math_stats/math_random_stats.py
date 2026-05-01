import math
import random
import statistics
from decimal import Decimal, getcontext
from fractions import Fraction

# --- math ---
print(math.pi, math.e, math.tau, math.inf, math.nan)
print(math.sqrt(2), math.pow(2, 10))
print(math.log(math.e), math.log2(1024), math.log10(1000))
print(math.ceil(3.1), math.floor(3.9), math.trunc(-3.9))
print(math.gcd(48, 18), math.lcm(4, 6))
print(math.factorial(10))
print(math.comb(10, 3))    # n choose k
print(math.perm(10, 3))    # permutations
print(math.hypot(3, 4))    # Euclidean distance
print(math.isclose(0.1 + 0.2, 0.3))   # float comparison
print(math.isfinite(math.inf), math.isinf(math.inf), math.isnan(math.nan))
print(math.prod([1, 2, 3, 4, 5]))


# --- random ---
random.seed(42)
print(random.random())            # [0.0, 1.0)
print(random.uniform(1, 10))     # float in range
print(random.randint(1, 6))      # inclusive both ends
print(random.randrange(0, 10, 2))

items = list(range(10))
print(random.choice(items))
print(random.choices(items, k=5))            # with replacement
print(random.sample(items, k=5))            # without replacement

random.shuffle(items)
print(items)

# Gaussian
samples = [random.gauss(mu=0, sigma=1) for _ in range(5)]
print([round(x, 2) for x in samples])


# --- statistics ---
data = [2, 4, 4, 4, 5, 5, 7, 9]
print(statistics.mean(data))
print(statistics.median(data))
print(statistics.mode(data))
print(statistics.stdev(data))        # sample std dev
print(statistics.variance(data))
print(statistics.quantiles(data, n=4))    # quartiles
print(statistics.correlation([1,2,3,4,5], [2,4,5,4,5]))


# --- Decimal: arbitrary precision ---
getcontext().prec = 50
d = Decimal("1") / Decimal("7")
print(d)
print(Decimal("0.1") + Decimal("0.2"))   # exact: 0.3


# --- Fraction: exact rational arithmetic ---
f = Fraction(1, 3) + Fraction(1, 6)
print(f)            # 1/2
print(float(f))     # 0.5
print(Fraction(0.1).limit_denominator(100))
