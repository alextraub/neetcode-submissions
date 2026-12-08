class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        # 30,38,30,36,35,40,28
        # 0 , 0, 0, 0, 0, 0, 0
        # (6, 28)
        for i in range(len(temperatures) - 1, -1, -1):
            temp_i = temperatures[i]
            while stack and temp_i >= stack[-1][1]:
                stack.pop()
            
            if stack:
                res[i] = stack[-1][0] - i
            stack.append((i, temperatures[i]))

        return res