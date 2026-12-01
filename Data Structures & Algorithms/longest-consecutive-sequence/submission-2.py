class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)
        res = 0

        for n in arr:
            if n - 1 in arr:
                continue
            
            size = 1
            cur = n
            while cur + 1 in arr:
                size += 1
                cur += 1
            res = max(res, size)
        

        return res