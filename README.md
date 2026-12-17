# divisor-sum-128-big

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/zichen1003/divisor-sum-128-big/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/zichen1003/divisor-sum-128-big/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

A fast Python program that writes the exact sum of all positive divisors of each of up to 128 integers below 2^62, one answer per line, reading `/input/<id>.in` and writing `/output/<id>.out`. Each number is factored with a deterministic Miller-Rabin test for 64-bit integers, trial division by the primes below 1000, an exact square-root check for squares, and Pollard's rho with Brent's cycle search (batched gcd, restarting with the next polynomial constant when a cycle closes without a factor); sigma is then the product of (p^(e+1) - 1) / (p - 1) over the prime powers, in exact integer arithmetic so answers past 2^64 stay correct.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=njekrd0d&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
