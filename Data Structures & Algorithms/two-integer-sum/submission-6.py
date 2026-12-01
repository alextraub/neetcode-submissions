class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()

        for j, num in enumerate(nums):
            needed = target - num
            if needed in seen:
                return [seen[needed], j]
            seen[num] = j 
        
        return [-1, -1]