import yaml
from .node import Node

def build_tree_from_yaml(file_path):
    with open(file_path) as f:
        data = yaml.safe_load(f)
    return _build(data)

def _build(data):
    if data is None:
        return None
    node = Node(data.get("value"))
    node.left = _build(data.get("left"))
    node.right = _build(data.get("right"))
    return node

def write_tree_to_yaml(root, file_path):
    def serialize(node):
        if node is None:
            return None
        return {
            "value": node.value,
            "left": serialize(node.left),
            "right": serialize(node.right)
        }

    with open(file_path, "w") as f:
        yaml.dump(serialize(root), f)
