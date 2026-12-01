class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts_s, counts_t = Counter(s), Counter(t)

        return counts_s == counts_t 