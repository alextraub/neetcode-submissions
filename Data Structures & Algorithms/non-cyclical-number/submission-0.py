class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        cur = n
        while cur not in seen:
            seen.add(cur)
            total = sum([int(d) * int(d) for d in str(cur)])
            if total == 1:
                return True
            cur = total

        return False