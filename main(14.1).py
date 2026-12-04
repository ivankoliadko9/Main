class Stack:
    def __init__(self):
        self.items = []


    def push(self, item):
        self.items.append(item)


    def pop(self):
        if len(self.items) > 0:
            return self.items.pop()
        return None


    def is_empty(self):
        return len(self.items) == 0



class Queue:
    def __init__(self):
        self.items = []


    def enqueue(self, item):
        self.items.append(item)


    def dequeue(self):
        if len(self.items) > 0:
            return self.items.pop(0)
        return None


    def is_empty(self):
        return len(self.items) == 0



stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)

print("Стек:", stack.items)
print("Видалений елемент зі стеку:", stack.pop())


queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

print("Черга:", queue.items)
print("Видалений елемент з черги:", queue.dequeue())
print("Черга після видалення:", queue.items)
