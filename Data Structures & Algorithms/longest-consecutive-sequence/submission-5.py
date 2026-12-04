class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)

        res = 0
        cur = 0

        for n in vals:
            cur = 1
            if n + 1 not in vals:
                while n - cur in vals:
                    cur += 1
            
            res = max(res, cur)


        return res