class Solution:
    def get_counts(self, s: str) -> tuple[int, ...]:
        counts = [0] * 26

        for c in s:
            counts[ord(c) - ord('a')] += 1

        return tuple(counts)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = collections.defaultdict(list[str])

        for s in strs:
            groups[self.get_counts(s)].append(s)

        return [g for g in groups.values()]