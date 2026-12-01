class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        maxLen = 0
        seen = {}
        # abba
        # l
        # r
        # seen: (a,0)
        # maxLen: 0

        while r < len(s):
            if s[r] in seen and seen[s[r]] >= l:
                l = 1 + seen[s[r]]
            maxLen = max(maxLen, r - l + 1)
            seen[s[r]] = r
            r += 1
        
        return maxLen