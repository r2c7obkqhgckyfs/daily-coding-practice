# Day 3: 素数判断 (Prime Check)

## 做法

`is_prime(n)` 用试除法判断一个整数是否为素数：小于 2 的不是素数；
2 是唯一的偶素数；其他偶数直接排除；其余只需试除到 `sqrt(n)` 的奇数，
因为若 `n` 有大于 `sqrt(n)` 的因子，必有对应的小于 `sqrt(n)` 的因子。

`primes_up_to(limit)` 用 `is_prime` 筛出所有小于等于 `limit` 的素数。

## 运行方法

```bash
python3 day-03/prime.py
```

脚本先跑一组 `assert` 自测（通过后打印 `All tests passed.`），
再输出几个数的判断结果和 30 以内的全部素数。
