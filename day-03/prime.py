"""Day 3: 素数判断 (prime check)

判断一个整数是否为素数，并找出给定范围内的全部素数。

运行方法：
    python3 day-03/prime.py
"""


def is_prime(n: int) -> bool:
    """试除法判断 n 是否为素数（只需试除到 sqrt(n)）。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """返回所有小于等于 limit 的素数。"""
    return [n for n in range(2, limit + 1) if is_prime(n)]


def main() -> None:
    for n in [0, 1, 2, 3, 4, 17, 25, 97, 100, 101]:
        print(f"{n:>4} -> {'prime' if is_prime(n) else 'not prime'}")
    print("primes up to 30:", primes_up_to(30))


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(97) is True
    assert is_prime(101) is True
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(4) is False
    assert is_prime(25) is False
    assert is_prime(100) is False
    assert is_prime(-7) is False
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert primes_up_to(1) == []
    print("All tests passed.")
    main()
