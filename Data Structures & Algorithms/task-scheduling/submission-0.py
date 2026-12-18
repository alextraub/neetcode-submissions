class Solution:
    # "X","X","Y","Y"
    # maxHeap: 2
    # q: (3, 1)
    # t = 0
    
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        maxHeap = [c for c in counts.values()]
        q = deque()
        heapq.heapify_max(maxHeap)

        time = 0
        while maxHeap or q:
            time += 1

            if not maxHeap:
                time = q[0][0]
            else:
                c = heapq.heappop_max(maxHeap) - 1
                if c > 0:
                    q.append((time + n, c))
            
            if q and q[0][0] == time:
                heapq.heappush_max(maxHeap, q[0][1])
                q.popleft()
        
        return time