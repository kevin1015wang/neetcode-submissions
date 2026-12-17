class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        
        stack = []
        for element in tokens:
            if element not in ['+', '-', '*', '/']:
                stack.append(element)
            else:
                num2 = int(stack.pop())
                num1 = int(stack.pop())
                if element == '+':
                    stack.append(num1 + num2)
                elif element == '*':
                    stack.append(num1 * num2)
                elif element == '-':
                    stack.append(num1 - num2)
                elif element == '/':
                    stack.append(num1 / num2)
        return int(stack.pop())
