class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1

        one, two = 1, 2
       
        for i in range(n-3, -1, -1):
            two, one = one + two, two
        
        return two