class Solution:
    def lcs(self, s1: str, s2: str) -> int:
        dp = [[0] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        for r in range(len(s1) - 1, -1, -1):
            for c in range(len(s2) -1, -1, -1):
                if s1[r] == s2[c]:
                    dp[r][c] = 1 + dp[r+1][c+1]
                else:
                    dp[r][c] = max(dp[r+1][c], dp[r][c+1])
        
        return dp[0][0]

    def longestPalindromeSubseq(self, s: str) -> int:
        return self.lcs(s, s[::-1])