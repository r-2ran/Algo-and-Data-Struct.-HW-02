import pytest
from double_linked_list import DoubleLinkedList


def test_new_list_is_empty() -> None:
    lst = DoubleLinkedList[int]()
    assert len(lst) == 0
    assert lst.head() is None
    assert lst.tail() is None


def test_push_front() -> None:
    lst = DoubleLinkedList[int]()
    n = lst.push_front(10)

    assert len(lst) == 1
    assert lst.head() is n
    assert n.value == 10
    assert n.prev is None
    assert n.next is None


def test_push_back() -> None:
    lst = DoubleLinkedList[int]()
    n = lst.push_back(20)

    assert len(lst) == 1
    assert lst.tail() is n
    assert n.value == 20
    assert n.prev is None
    assert n.next is None


def test_push_front_back() -> None:
    lst = DoubleLinkedList[int]()
    n1 = lst.push_front(1)
    n2 = lst.push_back(2)

    assert len(lst) == 2
    assert lst.head() is n1
    assert lst.tail() is n2
    assert n1.next is n2
    assert n2.prev is n1


def test_pop_front_two_elements() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)
    lst.push_back(2)

    lst.pop_front()

    assert len(lst) == 1
    assert lst.head().value == 2
    assert lst.tail().value == 2
    assert lst.head().prev is None
    assert lst.tail().next is None


def test_pop_back_two_elements() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)
    lst.push_back(2)

    lst.pop_back()

    assert len(lst) == 1
    assert lst.head().value == 1
    assert lst.tail().value == 1
    assert lst.head().next is None
    assert lst.tail().prev is None


def test_pop_front_empty() -> None:
    lst = DoubleLinkedList[int]()
    with pytest.raises(ValueError):
        lst.pop_front()


def test_pop_back_empty() -> None:
    lst = DoubleLinkedList[int]()
    with pytest.raises(ValueError):
        lst.pop_back()


def test_find_exist() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)
    node = lst.push_back(2)
    lst.push_back(3)

    found = lst.find(2)
    assert found is node


def test_find_none() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)
    lst.push_back(2)

    assert lst.find(3) is None


def test_remove_head() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)
    lst.push_back(2)

    lst.remove(1)

    assert len(lst) == 1
    assert lst.head().value == 2
    assert lst.head().prev is None


def test_remove_tail() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)
    lst.push_back(2)

    lst.remove(2)

    assert len(lst) == 1
    assert lst.tail().value == 1
    assert lst.tail().next is None


def test_remove_empty() -> None:
    lst = DoubleLinkedList[int]()
    lst.push_back(1)

    with pytest.raises(ValueError):
        lst.remove(5)