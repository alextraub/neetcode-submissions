class Solution:
    # [-4,-1,-1,0,1,2]
    #   i
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        ordered = sorted(nums)

        i = 0
        while i < len(nums) - 2:
            if ordered[i] > 0:
                break
            
            if i > 0 and ordered[i] == ordered[i - 1]:
                i += 1
                continue
            
            j = i+1
            while j < len(nums) - 1:
                if j > i+1  and ordered[j] == ordered[j-1]:
                    j += 1
                    continue

                target = 0 - ordered[i] - ordered[j]

                l, r = j + 1, len(nums) - 1
                while l <= r:
                    m = (l + r) // 2

                    if ordered[m] == target:
                        res.append([ordered[i], ordered[j], target])
                        break
                    
                    if ordered[m] > target:
                        r = m - 1
                    else:
                        l = m + 1

                j += 1
            
            i += 1

        return res