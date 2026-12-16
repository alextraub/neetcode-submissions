class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        distance = lambda x, y: math.sqrt(x ** 2 + y ** 2)

        for x_i, y_i in points:
            heapq.heappush_max(heap, (distance(x_i, y_i), x_i, y_i))
        while len(heap) > k:
            heapq.heappop_max(heap)
        
        return [[x_i, y_i] for _, x_i, y_i in heap]