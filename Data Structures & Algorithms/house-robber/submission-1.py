class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        dp = [n for n in nums]
        # 4 1 1 4
        # 4 1 5 4

        for i in range(2, len(nums)):
            if i > 2:
                dp[i] += max(dp[i-2], dp[i-3])
            else:
                dp[i] += dp[i-2]


        return max(dp[len(nums) - 1], dp[len(nums) - 2])


