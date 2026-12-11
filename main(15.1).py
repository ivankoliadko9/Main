class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None


    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert(node.left, value)

        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert(node.right, value)


    def search(self, value):
        node = self.root

        while node is not None:
            if node.value == value:
                return True
            elif value < node.value:
                node = node.left
            else:
                node = node.right

        return False


    def in_order(self, node):
        if node:
            self.in_order(node.left)
            print(node.value, end=" ")
            self.in_order(node.right)


    def pre_order(self, node):
        if node:
            print(node.value, end=" ")
            self.pre_order(node.left)
            self.pre_order(node.right)


    def post_order(self, node):
        if node:
            self.post_order(node.left)
            self.post_order(node.right)
            print(node.value, end=" ")


tree = BST()

numbers = [10, 5, 15, 3, 7, 12, 18]

for number in numbers:
    tree.insert(number)

print("In-Order:")
tree.in_order(tree.root)

print("\nPre-Order:")
tree.pre_order(tree.root)

print("\nPost-Order:")
tree.post_order(tree.root)

print("\nПошук числа 7:")
print(tree.search(7))
