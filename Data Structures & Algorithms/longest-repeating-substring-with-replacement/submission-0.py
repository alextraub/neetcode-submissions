class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLen = 1

        l = 0
        counts = {}
        curMaxFreq = 0

        for r in range(len(s)):
            counts[s[r]] = 1 + counts.get(s[r], 0)
            curMaxFreq = max(curMaxFreq, counts[s[r]])
            while l < r and r - l + 1 - curMaxFreq > k:
                counts[s[l]] -= 1
                l += 1
                curMaxFreq = max(counts.values())
            
            if r - l + 1 - curMaxFreq <= k:
                maxLen = max(maxLen, r - l + 1)

        return maxLen
        
        
        