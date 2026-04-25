# task1_stack.py
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print(f"Stack after pushing elements: {stack}")
print(f"Top element: {stack[-1]}")
popped = stack.pop()
print(f"Popped element: {popped}")
print(f"Stack after popping: {stack}")