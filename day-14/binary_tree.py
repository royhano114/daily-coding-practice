"""Day 14: binary tree.

A small binary tree node with the three depth-first traversals
(in-order, pre-order, post-order) plus height and node count.

Usage: python3 day-14/binary_tree.py
"""


class Node:
    """One node of a binary tree."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(node: Node | None) -> list:
    """Left subtree, node, right subtree."""
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def preorder(node: Node | None) -> list:
    """Node, left subtree, right subtree."""
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def postorder(node: Node | None) -> list:
    """Left subtree, right subtree, node."""
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


def height(node: Node | None) -> int:
    """Longest root-to-leaf path, counted in nodes. Empty tree is 0."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def count_nodes(node: Node | None) -> int:
    """Total number of nodes in the tree."""
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def main() -> None:
    tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
    print("inorder:  ", inorder(tree))
    print("preorder: ", preorder(tree))
    print("postorder:", postorder(tree))
    print("height:", height(tree), "nodes:", count_nodes(tree))


if __name__ == "__main__":
    main()


# Self-tests.
tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
assert height(tree) == 3
assert count_nodes(tree) == 7

assert inorder(None) == []
assert preorder(None) == []
assert postorder(None) == []
assert height(None) == 0
assert count_nodes(None) == 0

single = Node("x")
assert inorder(single) == ["x"]
assert height(single) == 1
assert count_nodes(single) == 1

chain = Node(1, None, Node(2, None, Node(3)))
assert inorder(chain) == [1, 2, 3]
assert preorder(chain) == [1, 2, 3]
assert postorder(chain) == [3, 2, 1]
assert height(chain) == 3
