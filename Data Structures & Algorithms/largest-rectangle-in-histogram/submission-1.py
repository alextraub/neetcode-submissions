# -
# ---
# -------

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        result = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            
            while stack and stack[-1][1] > h:
                prev = stack.pop()
                result = max(result, prev[1] * (i - prev[0]))
                start = prev[0]
            stack.append((start, h))
        

        for i, h in stack:
            result = max(result, h * (len(heights) - i))

            

            


        return result