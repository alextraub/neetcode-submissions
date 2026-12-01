class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_counts = Counter(s)
        t_counts = Counter(t)

        if len(s_counts) != len(t_counts):
            return False
        
        for char, count in s_counts.items():
            if char not in t_counts:
                return False
            if t_counts[char] != count:
                return False
        
        return True