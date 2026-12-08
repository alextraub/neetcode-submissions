class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ''

        def helper(l, r, cur):
            val = cur
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if len(cur) < r - l + 1:
                    val = s[l:r+1]
                l -= 1
                r += 1
            return val

        for i in range(len(s)):
            odd = helper(i, i, res)
            if len(odd) > len(res):
                res = odd
            even = helper(i, i+1, res)
            if len(even) > len(res):
                res = even
            

        return res