class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets = [[] for i in range(len(nums))]

        for num, count in counts.items():
            buckets[count - 1].append(num)
        
        output = []
        for i in range(len(nums) - 1, -1, -1):
            for num in buckets[i]:
                output.append(num)
                if len(output) == k:
                    return output



        return output
