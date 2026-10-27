class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        if self.top:
            new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        else:
            popped_node = self.top
            self.top = self.top.next
            popped_node.next = None
            return popped_node.data

    def peek(self):
        if self.top:
            return self.top.data
        else:
            return None

    def is_empty(self):
        return self.top is None

    def print_stack(self):
        if self.top is None:
            print("Stack is empty")
        else:
            current = self.top
            print("Stack elements (top → bottom):")
            while current:
                print(current.data)
                current = current.next


# --- Stack Application Functions for your Web UI ---

def undo_typing_simulation(actions):
    stack = Stack()
    current_text = []
    for action in actions:
        if action.startswith("ADD:"):
            char = action.split(":")[1]
            stack.push(char)
            current_text.append(char)
        elif action == "UNDO" and not stack.is_empty():
            stack.pop()
            if current_text:
                current_text.pop()
    return "".join(current_text)


def reverse_string(text):
    stack = Stack()
    for char in text:
        stack.push(char)
    
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += str(stack.pop())
    return reversed_text


def convert_base(decimal_num, base):
    try:
        num = int(decimal_num)
    except ValueError:
        return "Invalid number"
        
    if num == 0:
        return "0"
        
    stack = Stack()
    digits = "0123456789ABCDEF"
    while num > 0:
        remainder = num % base
        stack.push(digits[remainder])
        num //= base
    
    result = ""
    while not stack.is_empty():
        result += str(stack.pop())
    return result


def infix_to_postfix(expression):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    ops_stack = Stack()
    output = []
    
    tokens = [char for char in expression if char != ' ']
    
    for token in tokens:
        if token.isalnum():  # Operand
            output.append(token)
        elif token == '(':
            ops_stack.push(token)
        elif token == ')':
            while not ops_stack.is_empty() and ops_stack.peek() != '(':
                output.append(ops_stack.pop())
            if not ops_stack.is_empty() and ops_stack.peek() == '(':
                ops_stack.pop()  # Remove '('
        else:  # Operator
            while (not ops_stack.is_empty() and ops_stack.peek() != '(' and
                   precedence.get(token, 0) <= precedence.get(ops_stack.peek(), 0)):
                output.append(ops_stack.pop())
            ops_stack.push(token)
            
    while not ops_stack.is_empty():
        output.append(ops_stack.pop())
        
    return "".join(output)