class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort() # n log n
        res = []

        def dfs(i, curSum, curCombo):
            if curSum == target:
                res.append(curCombo.copy())
                return 
            
            for j in range(i, len(nums)):
                if curSum + nums[j] > target:
                    break
                
                curCombo.append(nums[j])
                dfs(j, curSum + nums[j], curCombo.copy())
                curCombo.pop()

        dfs(0, 0, [])

        return res