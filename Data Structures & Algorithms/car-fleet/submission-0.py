class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined = [(p,s) for p, s in zip(position, speed)]
        combined.sort(reverse=True)

        fleets = 1
        prevTime = (target - combined[0][0]) / combined[0][1]

        for i in range(1, len(combined)):
            time = (target - combined[i][0]) / combined[i][1]
            if time > prevTime:
                fleets += 1
                prevTime = time


        return fleets