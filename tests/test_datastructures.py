import pytest
from dev_toolkit.datastructures import Stack, Queue, LinkedList, BinaryTree


class TestStack:
    def test_push_pop(self):
        s = Stack(); s.push(1); s.push(2)
        assert s.pop() == 2 and s.pop() == 1
    def test_peek(self):
        s = Stack(); s.push(1)
        assert s.peek() == 1 and s.size() == 1
    def test_empty_pop(self):
        assert Stack().pop() is None

class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue(); q.enqueue(1); q.enqueue(2)
        assert q.dequeue() == 1 and q.dequeue() == 2
    def test_front(self):
        q = Queue(); q.enqueue(1); q.enqueue(2)
        assert q.front() == 1

class TestLinkedList:
    def test_append(self):
        ll = LinkedList(); ll.append(1); ll.append(2)
        assert list(ll) == [1, 2]
    def test_prepend(self):
        ll = LinkedList(); ll.prepend(2); ll.prepend(1)
        assert list(ll) == [1, 2]
    def test_remove(self):
        ll = LinkedList(); ll.append(1); ll.append(2); ll.append(3)
        ll.remove(2); assert list(ll) == [1, 3]

class TestBinaryTree:
    def test_insert_and_traversal(self):
        bt = BinaryTree()
        for v in [1, 2, 3, 4, 5]: bt.insert(v)
        assert bt.inorder() == [4, 2, 5, 1, 3]
    def test_empty(self):
        bt = BinaryTree()
        assert bt.inorder() == []
