class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()

        for c in s:
            if c == '[':
                stack.append(']')
                continue
            if c == '{':
                stack.append('}')
                continue
            if c == '(':
                stack.append(')')
                continue

            if len(stack) == 0:
                return False
            
            if stack[-1] != c:
                return False
            stack.pop()

        return len(stack) == 0
            
