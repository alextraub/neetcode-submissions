class Solution:
    def binary_search(self, nums: List[int], target: int, start: int):
        l, r = start, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            
            if target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        return float('-inf')

    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i, n in enumerate(numbers):
            j = self.binary_search(numbers, target - n, i + 1)
            if j == float('-inf'):
                continue
            return [i+1, j+1]