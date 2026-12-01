class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []

        for i, a in enumerate(nums):
            if a > 0:
                break
            
            if i > 0 and nums[i-1] == a:
                continue
            
            j, k = i+1, len(nums) - 1

            while j < k:
                total = a + nums[j] + nums[k]

                if total < 0:
                    j += 1
                    continue
                
                if total > 0:
                    k -= 1
                    continue
                
                output.append([a, nums[j], nums[k]])

                j += 1
                
                while j < k and nums[j] == nums[j-1]:
                    j += 1

        return output