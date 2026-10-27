from flask import Flask, render_template, render_template_string, request

from stack import Stack, reverse_string, convert_base, infix_to_postfix, undo_typing_simulation

from linklist_ans import LinkedList

from queue_deque import LinkedListQueue, LinkedListDeque


app = Flask(__name__)

my_linked_list = LinkedList()

my_stack = Stack()

my_queue = LinkedListQueue()
my_deque = LinkedListDeque()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/works')
def works():
    return render_template('works.html')


@app.route('/works/circle', methods=['GET', 'POST'])
def acircle():
    result = None
    if request.method == 'POST':
        radius = request.form.get('radius', '')
        result = int(radius)*3.14*int(radius)
    return render_template('circle.html', result=result)

@app.route('/works/triangle', methods=['GET', 'POST'])
def atriangle():
    result = None
    if request.method == 'POST':
        base = request.form.get('base', '')
        height = request.form.get('height', '')
        if base and height:
            result = 0.5 * float(base) * float(height)
    return render_template('triangle.html', result=result)

@app.route('/works/touppercase', methods=['GET', 'POST'])
def touppercase():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        result = text.upper()
    return render_template('touppercase.html', result=result)

linked_list_elements = []

@app.route('/works/linkedlist', methods=['GET', 'POST'])
def linkedlist():
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'append':
            val = request.form.get('value')
            if val:
                my_linked_list.append(val)
                message = f"Appended '{val}' to the list."
        elif action == 'insert_after':
            target = request.form.get('nodedata')
            val = request.form.get('value')
            result = my_linked_list.insert_after(target, val)
            if result is None:
                message = f"Error: Target node '{target}' not found."
            else:
                message = f"Inserted '{val}' after '{target}'."
        # ... handle other actions (remove_beginning, remove_at_end, remove_at)
        
    # Collect nodes for display
    nodes = []
    curr = my_linked_list.head
    while curr:
        nodes.append(curr.data)
        curr = curr.next
        
    return render_template('linkedlist.html', nodes=nodes, message=message)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/works/stack', methods=['GET', 'POST'])
def stack():
    tool = request.args.get('tool', 'basic')
    result = None
    message = None
    
    if request.method == 'POST':
        if tool == 'basic':
            action = request.form.get('action')
            if action == 'push':
                val = request.form.get('value')
                if val:
                    my_stack.push(val)
                    message = f"Pushed '{val}' onto the stack."
            elif action == 'pop':
                popped = my_stack.pop()
                message = f"Popped '{popped}' from the stack." if popped is not None else "Stack is empty, nothing to pop."
            elif action == 'peek':
                top_val = my_stack.peek()
                message = f"Top element (Peek): {top_val}" if top_val is not None else "Stack is empty."
        elif tool == 'undo':
            raw_actions = request.form.get('actions', '')
            actions = [a.strip() for a in raw_actions.split(',') if a.strip()]
            result = undo_typing_simulation(actions)
        elif tool == 'reverse':
            text = request.form.get('input_text', '')
            result = reverse_string(text)
        elif tool == 'base':
            num = int(request.form.get('decimal_num', 0))
            base = int(request.form.get('base_num', 2))
            result = convert_base(num, base)
        elif tool == 'postfix':
            expr = request.form.get('expression', '')
            result = infix_to_postfix(expr)
            
    # Collect elements from top to bottom for display
    stack_elements = []
    curr = my_stack.top
    while curr:
        stack_elements.append(curr.data)
        curr = curr.next
            
    return render_template('stack.html', tool=tool, result=result, message=message, stack_elements=stack_elements)

@app.route('/works/queue_deque', methods=['GET', 'POST'])
def queue_deque_view():
    message = None
    if request.method == 'POST':
        tool = request.form.get('tool') # 'queue' or 'deque'
        action = request.form.get('action')
        val = request.form.get('value')

        if tool == 'queue':
            if action == 'enqueue':
                if val:
                    my_queue.enqueue(val)
                    message = f"Enqueued '{val}' to Queue."
            elif action == 'dequeue':
                rem = my_queue.dequeue()
                message = f"Dequeued '{rem}' from Queue." if rem else "Queue is empty."

        elif tool == 'deque':
            if action == 'add_front':
                if val:
                    my_deque.add_front(val)
                    message = f"Added '{val}' to Deque front."
            elif action == 'add_rear':
                if val:
                    my_deque.add_rear(val)
                    message = f"Added '{val}' to Deque rear."
            elif action == 'remove_front':
                rem = my_deque.remove_front()
                message = f"Removed '{rem}' from Deque front." if rem else "Deque is empty."
            elif action == 'remove_rear':
                rem = my_deque.remove_rear()
                message = f"Removed '{rem}' from Deque rear." if rem else "Deque is empty."

    queue_items = my_queue.get_items()
    deque_items = my_deque.get_items()

    return render_template('queue_deque.html', 
                           queue_items=queue_items, 
                           deque_items=deque_items, 
                           message=message)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
