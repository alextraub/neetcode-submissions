class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums))]

        for num in counts.keys():
            count = counts[num]
            buckets[count - 1].append(num)
        
        res = []

        for bucket in reversed(buckets):
            if len(res) == k:
                break

            for n in bucket:
                if len(res) == k:
                    return res
                res.append(n)
        
        return res

