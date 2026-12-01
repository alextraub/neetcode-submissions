class MinHeap:
    
    def __init__(self):
        self.arr = [float("-inf")]
        
    def push(self, val: int) -> None:
        self.arr.append(val)
        i = len(self.arr) - 1
        while self.arr[i] < self.arr[i // 2]:
            self.arr[i], self.arr[i // 2] = self.arr[i // 2], self.arr[i]
            i = i // 2

    def pop(self) -> int:
        if len(self.arr) == 1:
            return -1
        if len(self.arr) == 2:
            return self.arr.pop()
        
        res = self.arr[1]
        self.arr[1] = self.arr.pop()
        
        i = 1
        while 2 * i < len(self.arr):
            if 2 * i + 1 < len(self.arr) and self.arr[2 * i + 1] < self.arr[2 * i]\
                and self.arr[i] > self.arr[2 * i + 1]:
                tmp = self.arr[i]
                self.arr[i] = self.arr[2*i+1]
                self.arr[2*i+1] = tmp
                i = 2 * i + 1
            elif self.arr[i] > self.arr[2*i]:
                tmp = self.arr[i]
                self.arr[i] = self.arr[2*i]
                self.arr[2*i] = tmp
                i *= 2
            else:
                break

        return res
        

    def top(self) -> int:
        if len(self.arr) > 1:
            return self.arr[1]
        return -1

    def heapify(self, nums: List[int]) -> None:
        self.arr = [0]
        for n in nums:
            self.push(n)
        