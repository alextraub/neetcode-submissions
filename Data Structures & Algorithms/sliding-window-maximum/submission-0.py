class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = [0] * (len(nums) - k + 1)

        window = deque([nums[i] for i in range(k - 1)])
        for i in range(len(res)):
            window.append(nums[k + i - 1])
            res[i] = max(window)
            window.popleft()
        
        return res


