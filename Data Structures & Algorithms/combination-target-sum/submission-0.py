class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []

        def dfs(i, curSum, combination):
            if curSum == target:
                res.append(combination.copy())
                return

            if i >= len(nums) or curSum > target:
                return
            
            combination.append(nums[i])
            dfs(i, curSum + nums[i], combination)
            combination.pop()
            dfs(i+1, curSum, combination)
        
        dfs(0, 0, [])
        return res
            

            

            


        return res