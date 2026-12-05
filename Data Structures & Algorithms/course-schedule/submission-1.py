class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegrees = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for nxt, pre in prerequisites:
            indegrees[nxt] += 1
            adj[pre].append(nxt)

        q = deque()
        for i in range(numCourses):
            if indegrees[i] == 0:
                q.append(i)
        
        finish = 0

        while q:
            course = q.popleft()
            finish += 1

            for nxt in adj[course]:
                indegrees[nxt] -= 1
                if indegrees[nxt] == 0:
                    q.append(nxt)

        return finish == numCourses
        
