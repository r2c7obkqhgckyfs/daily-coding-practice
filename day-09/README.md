# Day 9 — Queue and Breadth-First Search

Date: 2026-12-10

A small Python exercise: a first-in, first-out (FIFO) queue, used
for breadth-first search (BFS) over a graph.

## How it works

`Queue` wraps a `collections.deque`: `enqueue` appends to the back,
`dequeue` pops from the front, `peek` looks at the front without
removing it. Dequeuing or peeking an empty queue raises
`IndexError`.

`bfs(graph, start)` visits nodes level by level: it keeps a queue
of nodes to visit and a `visited` set. Each round it dequeues a
node, records it, and enqueues any unvisited neighbours. Because
neighbours are always appended behind everything already waiting,
nodes are visited in order of distance from `start`.

## Run it

```sh
python3 day-09/queue.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then prints the BFS order of an example graph.
