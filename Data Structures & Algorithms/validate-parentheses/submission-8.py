class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        
        stack = []

        mappings = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for c in s:
            if c not in mappings:
                stack.append(c)
                continue
            
            if not stack:
                return False
            
            if stack.pop() != mappings[c]:
                return False



        return not stack