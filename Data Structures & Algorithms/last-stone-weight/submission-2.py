class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            y, x = heapq.heappop_max(stones), heapq.heappop_max(stones)
            if x < y:
                heapq.heappush_max(stones, y - x)
        
        return 0 if not stones else stones[0]