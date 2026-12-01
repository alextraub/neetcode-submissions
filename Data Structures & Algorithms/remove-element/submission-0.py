class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        r = len(nums) - 1

        # 1 2 3 2 2 3 3 1 1 1 1 1
        # l
        #             r
        while r >= 0 and nums[r] == val:
            r -= 1
        
        if r < 0:
            return 0
        
        end = r
        for l in range(r, -1, -1):
            if nums[l] != val:
                continue
            
            nums[l] = nums[r]
            nums[r] = val
            r -= 1
        

        return r + 1
