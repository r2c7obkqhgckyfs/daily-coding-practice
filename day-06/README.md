# Day 6 — Word Count

Date: 2026-12-07

A small Python exercise: count word frequencies in a piece of text
with a dictionary, and list the most common words.

## How it works

`word_count(text)` lowercases the text, pulls out words with a
regular expression (`[a-z0-9]+`, so punctuation and spaces are
ignored), then tallies them in a `dict` — `counts.get(word, 0) + 1`
for each word. `most_common(text, n)` sorts the items by frequency
(highest first, ties broken alphabetically) and returns the top `n`.

## Run it

```sh
python3 day-06/word_count.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then counts the words in an example sentence.
