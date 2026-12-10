"""Day 9: Queue and breadth-first search.

A queue is a first-in, first-out (FIFO) collection: enqueue adds to
the back, dequeue removes from the front. One classic use is
breadth-first search (BFS), which visits a graph level by level.

Run it:
    python3 day-09/queue.py
"""

from collections import deque


class Queue:
    """A simple FIFO queue backed by a deque."""

    def __init__(self) -> None:
        self._items: deque = deque()

    def enqueue(self, item) -> None:
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return the nodes of graph in breadth-first order from start."""
    visited = {start}
    order = []
    queue = Queue()
    queue.enqueue(start)
    while not queue.is_empty():
        node = queue.dequeue()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.enqueue(neighbour)
    return order


def main() -> None:
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }
    print(bfs(graph, "A"))


if __name__ == "__main__":
    queue = Queue()
    assert queue.is_empty()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    assert len(queue) == 3
    assert queue.peek() == 1
    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3
    assert queue.is_empty()
    try:
        queue.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue from empty queue should raise")

    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }
    assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs(graph, "C") == ["C", "F"]
    assert bfs({"X": []}, "X") == ["X"]
    print("All tests passed.")
    main()
