class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # pwwkew
        # res 2
        l, r = 0, 0
        res = 0
        seen = dict()

        while r < len(s):
            if s[r] in seen and seen[s[r]] >= l:
                l = 1 + seen[s[r]]

            seen[s[r]] = r
            res = max(res, r - l + 1)
            r += 1

        return res