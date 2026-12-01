class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) == 2:
            return [nums[1], nums[0]]

        res = [0] * len(nums)
        prefixes = [0] * len(nums)

        prefixes[0] = 1
        for i in range(1, len(nums)):
            prefixes[i] = prefixes[i-1] * nums[i-1]
        res[-1] = prefixes[-1]

        postfix = 1
        for i in range(len(nums) - 2, -1, -1):
            postfix *= nums[i+1]
            res[i] = prefixes[i] * postfix

        return res