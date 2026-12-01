a_ord = ord('a')

def getCounts(s: str):
    counts = [0] * 26

    for c in s:
        counts[ord(c) - a_ord] += 1
    
    return tuple(counts)

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            groups[getCounts(s)].append(s)
        
        return [group for group in groups.values()]