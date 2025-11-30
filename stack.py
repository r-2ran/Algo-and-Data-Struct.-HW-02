from typing import TypeVar, Generic, Iterable
T = TypeVar("T")


class Stack(Generic[T]):
    def __init__(self, iterable: Iterable[T] | None = None) -> None:
        self.arr: list[T] = []
        self.length: int = 0

        if iterable is not None:
            for x in iterable:
                self.arr.append(x)
                self.length += 1


    def push(self, x: T) -> None:
        """
        добавить x в стек
        O(1)
        """
        self.arr.append(x)
        self.length += 1


    def pop(self) -> T:
        """
        удалить верхний элемент и вернуть его
        O(1)
        """
        if self.length == 0:
            raise IndexError('empty stack')
        self.length -= 1
        last = self.arr[-1]
        del self.arr[-1]
        return last


    def top(self) -> T:
        """
        вернуть верхний элемент без удаления
        O(1)
        """
        if self.length == 0:
            raise IndexError('empty stack')
        return self.arr[-1]


    def __len__(self) -> int:
        """
        вернуть количество элементов в стеке
        O(1)
        """
        return self.length