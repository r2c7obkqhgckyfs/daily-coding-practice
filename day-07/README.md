# Day 7 — Stack and Balanced Parentheses

Date: 2026-12-08

A small Python exercise: a last-in, first-out (LIFO) stack, used to
check whether the brackets in a string are balanced.

## How it works

`Stack` wraps a list: `push` appends, `pop` removes and returns the
top element, `peek` looks at it without removing it. Popping or
peeking an empty stack raises `IndexError`.

`is_balanced(text)` walks through the string pushing every opener
`(`, `[`, `{` onto the stack. When it meets a closer, it pops the
top: if the stack was empty or the popped opener does not match, the
string is unbalanced. At the end the string is balanced only when
the stack is empty again.

## Run it

```sh
python3 day-07/stack.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then checks a few example strings.
