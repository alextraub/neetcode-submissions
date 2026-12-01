class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        buckets = [[] for i in range(len(nums))]

        for n, count in counts.items():
            buckets[count-1].append(n)
        
        result = []

        for i in range(len(buckets) - 1, -1, -1):
            if len(result) == k:
                break
            for n in buckets[i]:
                result.append(n)
                if len(result) == k:
                    return result
        
        return result