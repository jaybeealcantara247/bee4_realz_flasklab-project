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
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # a. Remove from the beginning and return the removed data
    def remove_beginning(self):
        if not self.head:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    # b. Remove from the end and return the removed data
    def remove_at_end(self):
        if not self.head:
            return None
        if not self.head.next:
            removed_data = self.head.data
            self.head = None
            return removed_data
        
        curr = self.head
        while curr.next and curr.next.next:
            curr = curr.next
        
        removed_data = curr.next.data
        curr.next = None
        return removed_data

    # c. Remove specific data node and return it, else return None
    def remove_at(self, data):
        if not self.head:
            return None
        
        # If head is the target data
        if str(self.head.data) == str(data):
            removed_data = self.head.data
            self.head = self.head.next
            return removed_data

        curr = self.head
        while curr.next:
            if str(curr.next.data) == str(data):
                removed_data = curr.next.data
                curr.next = curr.next.next
                return removed_data
            curr = curr.next
            
        return None

    # d. Insert data as a new node after nodedata. Return None if nodedata not found.
    def insert_after(self, nodedata, data):
        curr = self.head
        while curr:
            if str(curr.data) == str(nodedata):
                new_node = Node(data)
                new_node.next = curr.next
                curr.next = new_node
                return data
            curr = curr.next
        return None