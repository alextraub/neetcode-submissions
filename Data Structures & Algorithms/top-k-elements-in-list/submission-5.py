class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        freqs = [[] for _ in range(len(nums))]

        for num, freq in counts.items():
            freqs[freq - 1].append(num)

        res = [-1] * k
        bucket = len(freqs) - 1
        i = 0
        while i < k and bucket >= 0:
            for num in freqs[bucket]:
                res[i] = num
                i += 1
                if i >= k:
                    break
            bucket -= 1

        return res


        
