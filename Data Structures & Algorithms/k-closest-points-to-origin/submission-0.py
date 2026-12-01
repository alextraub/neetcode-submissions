class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []

        for i, point in enumerate(points):
            x, y = point[0], point[1]
            d = pow(x ** 2 + y ** 2, 0.5)
            heapq.heappush(maxHeap, (-d, i))

            if len(maxHeap) > k:
                heapq.heappop(maxHeap)
            
        
        return [points[i] for d, i in maxHeap]
