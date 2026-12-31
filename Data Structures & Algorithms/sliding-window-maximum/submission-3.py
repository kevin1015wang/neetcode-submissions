from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        result = []

        for r, value in enumerate(nums):
            while q and q[0] <= r - k:
                q.popleft()

            while q and nums[q[-1]] < value:
                q.pop()
            
            q.append(r)

            if r >= k - 1:
                result.append(nums[q[0]])
        
        return result
        
        