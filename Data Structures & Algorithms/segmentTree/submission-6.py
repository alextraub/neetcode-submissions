class SegmentTree:    

    def __init__(self, nums: List[int], L=None, R=None):
        self.L = 0 if L is None else L
        self.R = len(nums) - 1 if R is None else R
        self.left = None
        self.right = None
        self.sum = 0

        if self.L == self.R:
            self.sum = nums[self.L]
        else:
            M = (self.L + self.R) // 2
            self.left = SegmentTree(nums, L, M)
            self.right = SegmentTree(nums, M + 1, R)
            self.sum = self.left.sum + self.right.sum
    
    def update(self, index: int, val: int) -> None:
        if self.L == self.R:
            self.sum = val
            return
        
        M = (self.L + self.R) // 2
        if index > M:
            self.right.update(index, val)
        else:
            self.left.update(index, val)
        self.sum = self.left.sum + self.right.sum
    
    def query(self, L: int, R: int) -> int:
        if self.L == L and self.R == R:
            return self.sum
        M = (self.L + self.R) // 2
        if L > M:
            return self.right.query(L, R)
        elif R <= M:
            return self.left.query(L, R)
        else:
            return self.left.query(L, M) + self.right.query(M + 1, R)


