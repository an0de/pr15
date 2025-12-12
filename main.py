class TreeNode:
    def __init__(self, key):
        self.value = key
        self.left = None
        self.right = None

    def __str__(self):
        left = self.left.value if self.left else None
        right = self.right.value if self.right else None
        return f"({self.value} ({left} {right}))"


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
            return

        node = self.root
        while True:
            if value < node.value:
                if node.left is None:
                    node.left = TreeNode(value)
                    return
                node = node.left
            elif value > node.value:
                if node.right is None:
                    node.right = TreeNode(value)
                    return
                node = node.right

    def search(self, key):
        node = self.root
        while node:
            if key == node.value:
                return node
            if key < node.value:
                node = node.left
            else:
                node = node.right
        return None

    def delete(self, key):
        def get_successor(node):
            node = node.right
            while node is not None and node.left is not None:
                node = node.left
            return node

        def _delete(node, key):
            if node is None:
                return None
            if node.value > key:
                node.left = _delete(node.left, key)
            elif node.value < key:
                node.right = _delete(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                succ = get_successor(node)
                node.value = succ.value
                node.right = _delete(node.right, succ.value)
            return node

        node = self.search(key)
        if node is not None:
            _delete(node, key)
            return key
        return None

    def height(self):
        def _get_max_height(node):
            if node is None:
                return 0
            left_height = _get_max_height(node.left)
            right_height = _get_max_height(node.right)
            return 1 + max(left_height, right_height)

        return _get_max_height(self.root)

    def is_balanced(self):
        def _is_balanced(node):
            if node is None:
                return (True, 0)

            left_balanced, left_height = _is_balanced(node.left)
            if not left_balanced:
                return (False, 0)

            right_balanced, right_height = _is_balanced(node.right)
            if not right_balanced:
                return (False, 0)

            height_diff = abs(left_height - right_height)
            if height_diff > 1:
                return (False, 0)

            current_height = 1 + max(left_height, right_height)
            return (True, current_height)

        is_balanced, _height = _is_balanced(self.root)
        return is_balanced


def main():
    bst = BinarySearchTree()
    bst.insert(18)
    bst.insert(13)
    bst.insert(21)
    bst.insert(7)
    bst.insert(14)
    bst.insert(19)
    bst.insert(23)
    bst.insert(16)
    e = bst.search(14)
    print(e)
    e = bst.search(100)
    print(e)
    n = bst.delete(13)
    print(n)
    n = bst.delete(100)
    print(n)
    r = bst.is_balanced()
    print(r)
    r = bst.height()
    print(r)


if __name__ == "__main__":
    main()
