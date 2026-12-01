class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        elements = set(nums)
        result = 0

        for n in nums:
            size = 1
            cur = n
            while cur - 1 in elements:
                size += 1
                cur -= 1
            result = max(result, size)

        return result