class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = { c: set() for w in words for c in w }

        # build adjacency list
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]

            # invalid order edge case (common prefixes should be listed in lengths smaller to larger, if not it is invalid)
            l = min(len(w1), len(w2))
            if len(w1) > len(w2) and w2 == w1[:l]:
                return ""

            for j in range(l):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visited = dict()
        res = []

        def dfs(c):
            if c in visited:
                return visited[c]
            
            visited[c] = True

            for neighbor in adj[c]:
                if dfs(neighbor):
                    return True
            
            visited[c] = False
            res.append(c)


        for c in adj.keys():
            if dfs(c):
                return ""

        return "".join(res)[::-1]