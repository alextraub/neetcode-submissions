

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()

        for c in s:
            if c == '{':
                stack.append('}')
            elif c == '(':
                stack.append(')')
            elif c == '[':
                stack.append(']')
            elif len(stack) == 0:
                return False
            elif c != stack.pop():
                return False
            


        return len(stack) == 0