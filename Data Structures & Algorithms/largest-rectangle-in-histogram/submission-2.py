class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][0] > h:
                prev_h, prev_i = stack.pop()
                res = max(res, prev_h * (i - prev_i))
                start = prev_i
            stack.append((h, start))

        for h, i in stack:
            res = max(res, h * (len(heights) - i))

        return res