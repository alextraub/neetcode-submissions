class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = float("inf")
        l, r = 1, max(piles)

        while l <= r:
            m = (l + r) // 2

            t = 0
            for p in piles:
                t += math.ceil(p / m)
                if t > h:
                    break
            
            if t > h:
                l = m + 1
            else:
                k = min(k, m)
                r = m - 1             




        
        return k