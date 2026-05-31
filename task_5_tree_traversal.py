import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

# Допоміжна функція для генерації кольорів (від темного до світлого)
def get_color(step, total_steps):
    # Генеруємо відтінки синього від темного до світлого
    intensity = int(255 * (step / total_steps))
    return f"#{intensity:02x}{intensity:02x}ff"

def dfs_visualize(root):
    stack = [root]
    visited = []
    step = 0
    while stack:
        node = stack.pop()
        if node not in visited:
            node.color = get_color(step, 10)
            visited.append(node)
            step += 1
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)
    return visited

def bfs_visualize(root):
    queue = deque([root])
    visited = []
    step = 0
    while queue:
        node = queue.popleft()
        if node not in visited:
            node.color = get_color(step, 10)
            visited.append(node)
            step += 1
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return visited

# Створення дерева для візуалізації
root = Node(0)
root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)
root.right = Node(1)
root.right.left = Node(3)

# Виберіть один з обходів: dfs_visualize(root) або bfs_visualize(root)
bfs_visualize(root)

# Відображення (використовуємо функцію draw_tree з попереднього завдання)
# draw_tree(root)