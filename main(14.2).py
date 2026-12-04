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
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node


    def pop(self):
        if self.head is None:
            return None

        if self.head.next is None:
            data = self.head.data
            self.head = None
            return data

        current = self.head

        while current.next.next is not None:
            current = current.next

        data = current.next.data
        current.next = None
        return data


    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result


    def __str__(self):
        return str(self.to_list())


    def __len__(self):
        return len(self.to_list())



my_list = LinkedList()

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print("Список:", my_list)
print("Видалений елемент:", my_list.pop())
print("Список після видалення:", my_list)
print("Кількість елементів:", len(my_list))
