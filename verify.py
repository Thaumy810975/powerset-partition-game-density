"""Recompute the exact sufficient bounds in the paper."""

from itertools import combinations
from math import comb


def threshold(n: int, k: int) -> int:
    return (1 << (n - k + 1)) - 2


def binomial_tail(q: int, d: int) -> int:
    return sum(comb(q, i) for i in range(d + 1))


def largest_size_sum(n: int, count: int) -> int:
    total = 0
    for size in range(n, 0, -1):
        take = min(count, comb(n, size))
        total += take * size
        count -= take
        if count == 0:
            return total
    raise ValueError("count exceeds the number of nonempty subsets")


def lower_witness_bound(n: int, h: int) -> int:
    total = (1 << n) - 1
    return max(total - h, 2 * total - 2 * h - largest_size_sum(n, h))


def next_step(n: int, k: int) -> tuple[int, int]:
    return (
        lower_witness_bound(n, threshold(n, k) - 1),
        n * binomial_tail(n - 1, k - 2),
    )


def certified_length(n: int) -> int:
    k = 5  # The previously proved five-point range applies for n >= 7.
    while k < n:
        lower, upper = next_step(n, k)
        if lower <= upper:
            break
        k += 1
    return k


def verify() -> None:
    # Derive both counting primitives independently from the actual cube.
    for n in range(1, 10):
        sizes = sorted(
            (mask.bit_count() for mask in range(1, 1 << n)), reverse=True
        )
        subtotal = 0
        for count, size in enumerate(sizes, start=1):
            subtotal += size
            assert largest_size_sum(n, count) == subtotal, (n, count)
        assert largest_size_sum(n, 0) == 0
        for d in range(n + 1):
            direct = sum(len(list(combinations(range(n), i))) for i in range(d + 1))
            assert binomial_tail(n, d) == direct, (n, d)

    assert next_step(10, 5) == (1429, 1300)
    assert next_step(11, 5) == (2764, 1936)
    assert 12 * binomial_tail(11, 3) == 2784 < 15 * (1 << 8)

    rows = {8: 5, 10: 6, 12: 6, 16: 8, 20: 10, 32: 14, 64: 27, 128: 55}
    for n, expected in rows.items():
        k = certified_length(n)
        assert k == expected, (n, k, expected)
        print(f"n={n:3d}: k={k:2d}, m >= 2^{n - k + 1} - 2")
    print("PASS: exact finite thresholds and counting identities")


if __name__ == "__main__":
    verify()
