class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # a. remove_beginning(self)
    def remove_beginning(self):
        """This will return the data that was removed at the beginning[cite: 7]."""
        if not self.head:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    # b. remove_at_end(self)
    def remove_at_end(self):
        """This will return the data that was removed at the end[cite: 7]."""
        if not self.head:
            return None
        if not self.head.next:
            removed_data = self.head.data
            self.head = None
            return removed_data
        
        current = self.head
        while current.next and current.next.next:
            current = current.next
        
        removed_data = current.next.data
        current.next = None
        return removed_data

    # c. remove_at(self, data)
    def remove_at(self, data):
        """This will return the data that was removed else return null if data not found[cite: 7]."""
        if not self.head:
            return None
        
        if self.head.data == data:
            return self.remove_beginning()
        
        current = self.head
        while current.next:
            if current.next.data == data:
                removed_data = current.next.data
                current.next = current.next.next
                return removed_data
            current = current.next
            
        return None  # return null/None if data not found

    # d. insert_after(self, nodedata, data)
    def insert_after(self, nodedata, data):
        """This will insert the data as new node after the nodedata. If nodedata is not found return null[cite: 7]."""
        current = self.head
        while current:
            if current.data == nodedata:
                new_node = Node(data)
                new_node.next = current.next
                current.next = new_node
                return new_node
            current = current.next
            
        return None  # return null/None if nodedata is not found