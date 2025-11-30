from typing import Generic, TypeVar
T = TypeVar("T")


class Node(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value: T = value
        self.prev: Node[T] | None = None
        self.next: Node[T] | None = None