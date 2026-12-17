"""Sum of positive divisors sigma(X) for up to 128 integers X < 2^62.

Reads the single /input/<id>.in file (first line N, then N lines) and
writes one answer per line to /output/<id>.out.

Method: deterministic Miller-Rabin for 64-bit integers (the seven-base
set known to decide every n < 2^64; bases 2, 7, 61 below 2^32), trial
division by the primes below 1000 to strip small factors, an exact
integer square-root check for squares, and Pollard's rho with Brent's
cycle search (batched gcd every 128 steps, restarting with the next
polynomial constant whenever a cycle closes without a factor) for the
remaining composite part.  Sigma is then the product over prime powers
of (p**(e+1) - 1) // (p - 1), in exact Python integers, so answers
past 2^64 stay correct.  Repeated inputs are answered from a cache.
"""

import os
from math import gcd, isqrt

# Primes below 1000, sieved at startup (cheaper to ship than a table).
_bs = bytearray(b"\x01" * 1001)
_bs[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _bs[_i]:
        _bs[_i * _i :: _i] = b"\x00" * len(_bs[_i * _i :: _i])
SMALL = [i for i in range(1001) if _bs[i]]
del _bs, _i


def is_prime(n):
    """Deterministic primality test for n < 2^64."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    # Write n - 1 = d * 2**s with d odd.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    bases = (2, 7, 61) if n < 4294967296 else (
        2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Return a nontrivial factor of composite n (Pollard-Brent)."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:  # restart with x^2 + c, c = 1, 2, ... until a split
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # batch overshot: replay it one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    """Sum of all positive divisors of n, from its prime factorization."""
    factors = {}
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            factors[v] = factors.get(v, 0) + 1
            continue
        r = isqrt(v)
        if r * r == v:  # square: factor the root twice instead
            stack.append(r)
            stack.append(r)
            continue
        rest = v
        for p in SMALL:  # strip small prime factors with multiplicity
            if p * p > rest:
                break
            while rest % p == 0:
                factors[p] = factors.get(p, 0) + 1
                rest //= p
            if rest == 1:
                break
        if rest == 1:
            continue
        if rest < v:  # something was stripped; re-examine the remainder
            stack.append(rest)
        else:  # no small factor: split with Pollard's rho
            d = rho(v)
            stack.append(d)
            stack.append(v // d)
    result = 1
    for p, e in factors.items():
        result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read().split()
    count = int(data[0])
    cache = {}
    lines = []
    for token in data[1:1 + count]:
        x = int(token)
        answer = cache.get(x)
        if answer is None:
            answer = cache[x] = sigma(x)
        lines.append(str(answer))
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
