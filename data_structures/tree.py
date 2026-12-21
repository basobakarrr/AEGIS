class TreeNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        if self.root is None:
            self.root = TreeNode(key, value)
        else:
            self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        if key < node.key:
            if node.left is None:
                node.left = TreeNode(key, value)
            else:
                self._insert(node.left, key, value)

        elif key > node.key:
            if node.right is None:
                node.right = TreeNode(key, value)
            else:
                self._insert(node.right, key, value)

        else:
            node.value = value

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return None

        if key == node.key:
            return node.value

        elif key < node.key:
            return self._search(node.left, key)

        else:
            return self._search(node.right, key)

    
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)

        elif key > node.key:
            node.right = self._delete(node.right, key)

        else:
            # Kasus 1: Tidak memiliki anak
            if node.left is None and node.right is None:
                return None

            # Kasus 2: Hanya memiliki satu anak
            elif node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # Kasus 3: Memiliki dua anak
            successor = self._min_value_node(node.right)
            node.key = successor.key
            node.value = successor.value

            node.right = self._delete(
                node.right, successor.key
            )

        return node

    def _min_value_node(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append((node.key, node.value))
            self._inorder(node.right, result)

    def display(self):
        for key, value in self.inorder():
            print(f"{key} : {value}")
