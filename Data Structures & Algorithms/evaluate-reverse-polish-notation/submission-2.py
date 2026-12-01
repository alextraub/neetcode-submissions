class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {
            "+": lambda a,b: a + b,
            "-": lambda a,b: a - b,
            "*": lambda a,b: a * b,
            "/": lambda a,b: int(a / b)
        }

        stack = []
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
                continue
            
            b = stack.pop()
            a = stack.pop()
            c = operators[token](a, b)
            stack.append(c)

        return stack[-1]