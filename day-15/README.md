# Day 15 — Bank Account Class

Date: 2026-12-16

A small Python exercise in classes and objects: a `BankAccount`
that tracks an owner and a balance.

## How it works

`BankAccount(owner, balance=0.0)` starts an account; a negative
starting balance is rejected with `ValueError`. `deposit(amount)`
and `withdraw(amount)` update the balance and return the new one.
Both reject non-positive amounts, and `withdraw` also rejects
amounts larger than the current balance, so the balance can never
go below zero. `__repr__` gives a readable summary of the account.

## Run it

```sh
python3 day-15/bank_account.py
```

The script first runs a set of `assert` self-tests, including checks
that invalid operations raise `ValueError` (passing prints
`All tests passed.`), then prints an example account.
