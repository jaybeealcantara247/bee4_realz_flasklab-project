class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListQueue:
    def __init__(self):
        self.head = None  # Front of queue
        self.tail = None  # Rear of queue

    def is_empty(self):
        return self.head is None

    def enqueue(self, item):
        new_node = Node(item)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def dequeue(self):
        if self.is_empty():
            return None
        removed_data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return removed_data

    def get_items(self):
        items = []
        current = self.head
        while current:
            items.append(current.data)
            current = current.next
        return items


class LinkedListDeque:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def add_front(self, item):
        new_node = Node(item)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def add_rear(self, item):
        new_node = Node(item)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove_front(self):
        if self.is_empty():
            return None
        removed_data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return removed_data

    def remove_rear(self):
        if self.is_empty():
            return None
        if self.head == self.tail:
            removed_data = self.head.data
            self.head = self.tail = None
            return removed_data
        
        current = self.head
        while current.next != self.tail:
            current = current.next
        
        removed_data = self.tail.data
        self.tail = current
        self.tail.next = None
        return removed_data

    def get_items(self):
        items = []
        current = self.head
        while current:
            items.append(current.data)
            current = current.next
        return items