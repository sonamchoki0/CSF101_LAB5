# task2_balanced_parentheses.py
def check_balance(expr):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for char in expr:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0
test1 = "(a+b)*(c+d)"
test2 = "(a+b)*(c+d"
print(f"{test1}: {'Balanced' if check_balance(test1) else 'Not Balanced'}")
print(f"{test2}: {'Balanced' if check_balance(test2) else 'Not Balanced'}")
print("{[]}: {'Balanced' if check_balance('{[]}') else 'Not Balanced'}")