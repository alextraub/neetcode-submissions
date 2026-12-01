class Solution:
    def get_counts(self, s):
        counts = [0] * 26
        for c in s:
            counts[ord(c) - ord('a')] += 1

        return tuple(counts)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = {}
        for s in strs:
            counts = self.get_counts(s)
            if counts in output:
                output[counts].append(s)
            else:
                output[counts] = [s]

        return list(output.values())