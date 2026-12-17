class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = [[1] * (n+1) for n in range(numRows)]
        if numRows < 3:
            return res

        for n in range(2, numRows):
            prevRow = res[n-1]

            for i in range(len(prevRow) - 1):
                res[n][i+1] = prevRow[i] + prevRow[i+1]

        return res