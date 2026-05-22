from typing import Any, Callable, Iterator, List, Optional, Tuple


class Stack:
    def __init__(self): self._items: List = []
    def push(self, item): self._items.append(item)
    def pop(self): return self._items.pop() if self._items else None
    def peek(self): return self._items[-1] if self._items else None
    def is_empty(self) -> bool: return len(self._items) == 0
    def size(self) -> int: return len(self._items)
    def __iter__(self): return iter(reversed(self._items))
    def __repr__(self): return f"Stack({self._items})"


class Queue:
    def __init__(self): self._items: List = []
    def enqueue(self, item): self._items.append(item)
    def dequeue(self): return self._items.pop(0) if self._items else None
    def front(self): return self._items[0] if self._items else None
    def is_empty(self) -> bool: return len(self._items) == 0
    def size(self) -> int: return len(self._items)
    def __iter__(self): return iter(self._items)
    def __repr__(self): return f"Queue({self._items})"


class LinkedList:
    class _Node:
        __slots__ = ("data", "next")
        def __init__(self, data): self.data = data; self.next = None

    def __init__(self): self.head: Optional[LinkedList._Node] = None; self._size = 0
    def append(self, data):
        node = self._Node(data)
        if not self.head: self.head = node
        else:
            curr = self.head
            while curr.next: curr = curr.next
            curr.next = node
        self._size += 1
    def prepend(self, data):
        node = self._Node(data); node.next = self.head; self.head = node; self._size += 1
    def remove(self, data):
        if not self.head: return False
        if self.head.data == data: self.head = self.head.next; self._size -= 1; return True
        curr = self.head
        while curr.next:
            if curr.next.data == data: curr.next = curr.next.next; self._size -= 1; return True
            curr = curr.next
        return False
    def __len__(self): return self._size
    def __iter__(self):
        curr = self.head
        while curr: yield curr.data; curr = curr.next
    def __repr__(self): return f"LinkedList({list(self)})"


class BinaryTree:
    class _Node:
        __slots__ = ("data", "left", "right")
        def __init__(self, data): self.data = data; self.left = self.right = None

    def __init__(self): self.root: Optional[BinaryTree._Node] = None
    def insert(self, data):
        node = self._Node(data)
        if not self.root: self.root = node; return
        queue = [self.root]
        while queue:
            curr = queue.pop(0)
            if not curr.left: curr.left = node; return
            elif not curr.right: curr.right = node; return
            queue.extend([curr.left, curr.right])
    def inorder(self) -> List:
        result = []
        def _traverse(node):
            if node: _traverse(node.left); result.append(node.data); _traverse(node.right)
        _traverse(self.root)
        return result
    def preorder(self) -> List:
        result = []
        def _traverse(node):
            if node: result.append(node.data); _traverse(node.left); _traverse(node.right)
        _traverse(self.root)
        return result
    def postorder(self) -> List:
        result = []
        def _traverse(node):
            if node: _traverse(node.left); _traverse(node.right); result.append(node.data)
        _traverse(self.root)
        return result
