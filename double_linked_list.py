from node import Node
from typing import TypeVar, Generic
T = TypeVar("T")


class DoubleLinkedList(Generic[T]):
    def __init__(self) -> None:
        self._head: Node[T] | None = None
        self._tail: Node[T] | None = None
        self.size: int = 0


    def head(self) -> Node[T] | None:
        """
        вернуть первую ноду в списке или None
        O(1)
        """
        return self._head


    def tail(self) -> Node[T] | None:
        """
        вернуть последнюю ноду в списке или None
        O(1)
        """
        return self._tail


    def push_front(self, x: T) -> Node[T]:
        """
        добавить элемент x в голову списка, вернуть созданную ноду
        O(1)
        """
        new_head = Node(x)

        if self._head is None:          
            self._head = new_head
            self._tail = new_head
            new_head.prev = None
            new_head.next = None
        else:
            new_head.next = self._head
            new_head.prev = None
            self._head.prev = new_head  
            self._head = new_head      

        self.size += 1      

        return new_head


    def push_back(self, x: T) -> Node[T]:
        """
        добавить элемент x в конец списка, вернуть созданную ноду
        O(1)
        """
        new_tail = Node(x)

        if self._tail is None:          
            self._tail = new_tail
            self._head = new_tail
            new_tail.prev = None
            new_tail.next = None
        else:
            new_tail.next = None
            new_tail.prev = self._tail
            self._tail.next = new_tail  
            self._tail = new_tail       

        self.size += 1      

        return new_tail


    def pop_back(self) -> None:
        """
        удалить последнюю ноду в списке
        O(1)
        """
        if self._tail == None:
            raise ValueError('tail = None')
        
        new_tail =  self._tail.prev
        new_tail.next = None
        self._tail = new_tail
        self.size -= 1


    def pop_front(self) -> None:
        """
        удалить первую ноду в списке
        O(1)
        """

        if self._head == None:
            raise ValueError('head = None')
        
        new_head =  self._head.next
        new_head.prev = None
        self._head = new_head
        self.size -= 1


    def find(self, x: T) -> Node[T] | None:
        """
        найти и вернуть ноду, содержащую ключ x или None
        O(n)
        """
        curr = self._head
        while curr is not None:
            if curr.value == x:
                return curr
            curr = curr.next
        return None
    

    def insert(self, x: T, node: Node[T]) -> Node[T]:
        """
            вставить новый элемент x после ноды node
            O(1)
        """
        new_node = Node(x)

        new_node.prev = node
        new_node.next = node.next

        if node.next is not None:
            node.next.prev = new_node
        else:
            self._tail = new_node

        node.next = new_node
        self.size += 1

        return new_node


    def remove(self, x: T) -> None:
        """
         удалить первый найденный элемент с ключом x
         O(n)
        """
        curr = self._head
        while curr is not None and curr.value != x:
            curr = curr.next

        if curr is None:
            raise ValueError("value not found")

        prev_node = curr.prev
        next_node = curr.next

        if prev_node is None:
            self._head = next_node
        else:
            prev_node.next = next_node

        if next_node is None:
            self._tail = prev_node
        else:
            next_node.prev = prev_node
        self.size -= 1


    def __len__(self) -> int:
        """
        вернуть количество элементов
        O(1)
        """
        return self.size
