class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        def to_tuple(s: str):
            counts = [0] * 26
            for c in s:
                counts[ord(c) - ord('a')] += 1
            return tuple(counts)

        for s in strs:
            counts = to_tuple(s)
            if counts not in groups:
                groups[counts] = [s]
            else:
                groups[counts].append(s)
        
        return [list(group) for group in groups.values()]