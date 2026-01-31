import os
from binarytree import (
    Node,
    add_node_by_path,
    print_tree,
    build_tree_from_yaml
)

if __name__ == "__main__":
    root = Node(10)
    print("Initial tree:")
    print_tree(root)

    add_node_by_path(root, "L", 5)
    add_node_by_path(root, "R", 15)
    add_node_by_path(root, "LL", 3)
    add_node_by_path(root, "LR", 7)
    add_node_by_path(root, "RR", 18)

    print("\nTree after additions:")
    print_tree(root)

    print("\nTree from YAML:")
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(BASE_DIR, "test.yaml")

    yaml_root = build_tree_from_yaml(yaml_path)
    print_tree(yaml_root)
