class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = (l + r) // 2

            i = 0
            t = 0
            while t < h and i < len(piles):
                t += math.ceil(piles[i] / k)
                i += 1

            if t > h or i < len(piles):
                l = k + 1
            else:
                res = min(res, k)
                r = k - 1
        
        return res
            


