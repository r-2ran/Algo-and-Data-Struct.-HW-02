import pytest
from stack import Stack


def test_new_stack_is_empty() -> None:
    s: Stack[int] = Stack()
    assert len(s) == 0


def test_pop_on_empty() -> None:
    s: Stack[int] = Stack()
    with pytest.raises(IndexError):
        s.pop()


def test_top_on_empty() -> None:
    s: Stack[int] = Stack()
    with pytest.raises(IndexError):
        s.top()


def test_length_top() -> None:
    s: Stack[int] = Stack()
    s.push(10)
    assert len(s) == 1
    assert s.top() == 10

    s.push(20)
    assert len(s) == 2
    assert s.top() == 20 



def test_pop() -> None:
    s: Stack[int] = Stack()
    s.push(1)
    s.push(2)
    s.push(3)

    assert len(s) == 3

    assert s.pop() == 3
    assert len(s) == 2

    assert s.pop() == 2
    assert len(s) == 1

    assert s.top() == 1


def test_init_from_iter() -> None:
    s: Stack[int] = Stack([1, 2, 3])
    assert len(s) == 3
    assert s.top() == 3

    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert len(s) == 0

    with pytest.raises(IndexError):
        s.pop()


def test_len() -> None:
    s: Stack[int] = Stack()
    for i in range(100):
        s.push(i)
    assert len(s) == 100

    for _ in range(60):
        s.pop()
    assert len(s) == 40