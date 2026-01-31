from .node import Node

def create_tree(value):
    return Node(value)

def add_node_by_path(root, path, value):
    current = root
    for p in path[:-1]:
        if p == "L":
            if current.left is None:
                current.left = Node(None)
            current = current.left
        elif p == "R":
            if current.right is None:
                current.right = Node(None)
            current = current.right

    if path[-1] == "L":
        current.left = Node(value)
    elif path[-1] == "R":
        current.right = Node(value)

def print_tree(root, level=0, label="Root:"):
    if root:
        print(" " * (level * 4) + label + str(root.value))
        print_tree(root.left, level + 1, "L---")
        print_tree(root.right, level + 1, "R---")

def edit_node(root, old, new):
    if root is None:
        return
    if root.value == old:
        root.value = new
    edit_node(root.left, old, new)
    edit_node(root.right, old, new)

def delete_tree(root):
    root.value = None
    root.left = None
    root.right = None
