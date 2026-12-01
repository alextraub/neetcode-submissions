a_ord = ord('a')

def getCounts(s: str):
    counts = [0] * 26

    for c in s:
        counts[ord(c) - a_ord] += 1
    
    return tuple(counts)

class Solution:
    


    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        return getCounts(s) == getCounts(t)
        
