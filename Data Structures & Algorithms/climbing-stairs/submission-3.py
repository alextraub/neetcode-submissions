class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 2:
            return n

        one, two = 1, 2
        dp = [0] * n
        dp[n-1] = 1
        dp[n-2] = 2
        for i in range(n-3, -1, -1):
            new_two = one + two
            one = two
            two = new_two
        
        return two
            