class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [(-c, n) for n, c in Counter(nums).items()]

        heapq.heapify(counts)

        res = []

        while counts and len(res) < k:
            _, n = heapq.heappop(counts)
            res.append(n)
        
        return res