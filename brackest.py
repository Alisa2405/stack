from stack import Stack


def check_brackets(brackets: str) -> str:
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in brackets:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty():
                return "Несбалансированно"
            if stack.pop() != pairs[char]:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"