"""Core Data Structures & Algorithms implementations for DS TUTOR backend.

Pure Python, no external dependencies. Each function returns the result plus
a step trace so the frontend can visualise what happened.
"""
from collections import deque


def linear_search(values, target):
    steps = []
    for i, v in enumerate(values):
        steps.append({"index": i, "value": v, "match": v == target})
        if v == target:
            return {"found": True, "index": i, "steps": steps}
    return {"found": False, "index": -1, "steps": steps}


def binary_search(values, target):
    arr = sorted(values)
    lo, hi, steps = 0, len(arr) - 1, []
    while lo <= hi:
        mid = (lo + hi) // 2
        steps.append({"lo": lo, "hi": hi, "mid": mid, "value": arr[mid]})
        if arr[mid] == target:
            return {"found": True, "index": mid, "sorted": arr, "steps": steps}
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return {"found": False, "index": -1, "sorted": arr, "steps": steps}


def bubble_sort(values):
    arr, steps = list(values), []
    for i in range(len(arr)):
        swapped = False
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                steps.append({"swap": [j, j + 1], "array": list(arr)})
        if not swapped:
            break
    return {"sorted": arr, "steps": steps}


def selection_sort(values):
    arr, steps = list(values), []
    for i in range(len(arr)):
        m = min(range(i, len(arr)), key=lambda k: arr[k])
        if m != i:
            arr[i], arr[m] = arr[m], arr[i]
            steps.append({"swap": [i, m], "array": list(arr)})
    return {"sorted": arr, "steps": steps}


def merge_sort(values):
    steps = []

    def sort(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left, right = sort(a[:mid]), sort(a[mid:])
        merged, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
        merged += left[i:] + right[j:]
        steps.append({"merged": list(merged)})
        return merged

    return {"sorted": sort(list(values)), "steps": steps}


def quick_sort(values):
    steps = []

    def sort(a):
        if len(a) <= 1:
            return a
        pivot = a[len(a) // 2]
        low = [x for x in a if x < pivot]
        mid = [x for x in a if x == pivot]
        high = [x for x in a if x > pivot]
        steps.append({"pivot": pivot, "low": low, "high": high})
        return sort(low) + mid + sort(high)

    return {"sorted": sort(list(values)), "steps": steps}


class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)
        return list(self.items)

    def pop(self):
        return self.items.pop() if self.items else None

    def peek(self):
        return self.items[-1] if self.items else None


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, value):
        self.items.append(value)
        return list(self.items)

    def dequeue(self):
        return self.items.popleft() if self.items else None


def bst_insert(values):
    """Insert values into a Binary Search Tree, return in-order traversal."""
    class Node:
        def __init__(self, v):
            self.v, self.left, self.right = v, None, None

    root, steps = None, []
    for v in values:
        node = Node(v)
        if root is None:
            root = node
            steps.append({"inserted": v, "as": "root"})
            continue
        cur = root
        while True:
            if v < cur.v:
                if cur.left is None:
                    cur.left = node
                    steps.append({"inserted": v, "as": f"left of {cur.v}"})
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    steps.append({"inserted": v, "as": f"right of {cur.v}"})
                    break
                cur = cur.right

    def inorder(n):
        return inorder(n.left) + [n.v] + inorder(n.right) if n else []

    return {"inorder": inorder(root), "steps": steps}


def bfs(graph, start):
    seen, order, queue = {start}, [], deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return {"order": order}


def dfs(graph, start):
    seen, order = set(), []

    def visit(node):
        seen.add(node)
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt not in seen:
                visit(nxt)

    if start in graph:
        visit(start)
    return {"order": order}
