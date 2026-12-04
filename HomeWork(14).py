class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node


    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node


    def pop_first(self):
        if self.head is None:
            return None

        removed_data = self.head.data
        self.head = self.head.next
        return removed_data


    def pop(self):
        if self.head is None:
            return None

        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data

        current = self.head
        while current.next.next:
            current = current.next

        removed_data = current.next.data
        current.next = None
        return removed_data


    def display(self):
        current = self.head
        print("Linked List: ", end="")

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")



linked_list = LinkedList()

linked_list.append(10)
linked_list.append(20)
linked_list.pop_first()
linked_list.prepend(5)
linked_list.append(30)
linked_list.pop()
linked_list.append(40)

linked_list.display()
