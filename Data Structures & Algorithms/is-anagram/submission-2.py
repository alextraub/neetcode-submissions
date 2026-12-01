class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts_s = Counter(s)
        counts_t = Counter(t)
        if len(counts_t) != len(counts_s):
            return False
        for c, count in counts_s.items():
            if c not in counts_t:
                return False
            if counts_t[c] != count:
                return False
        return True