class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) < 3:
            return 0
        res = 0
        
        l, r = 0, len(height) - 1
        maxL, maxR = height[l], height[r]

        for i in range(1, len(height) - 1):
            if maxL < maxR:
                l += 1
                maxL = max(maxL, height[l])
                res += maxL - height[i]
            else:
                r -= 1
                maxR = max(maxR, height[r])
                res += maxR - height[i]
        
        return res
