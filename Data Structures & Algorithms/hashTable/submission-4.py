class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.array = [[]] * capacity

    def insert(self, key: int, value: int) -> None:
        if self.size + 1 >= self.capacity // 2:
            self.resize()
        i = key % self.capacity

        for j in range(len(self.array[i])):
            k, _ = self.array[i][j]

            if k == key:
                self.array[i][j] = [k, value]
                return
        self.array[i].append([key, value])
        self.size += 1

    def get(self, key: int) -> int:
        i = key % self.capacity
        for k, v in self.array[i]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> bool:
        i = key % self.capacity
        for j in range(len(self.array[i])):
            k, _ = self.array[i][j]
            if k == key:
                self.array[i].pop(j)
                self.size -= 1
                return True

        return False


    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        self.capacity *= 2
        oldArray = self.array.copy()
        self.size = 0
        self.array = [[] for _ in range(self.capacity)]
        for bucket in oldArray:
            for key, value in bucket:
                self.insert(key, value)
