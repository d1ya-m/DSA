class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:

        self.heap=nums.copy()
        heapq.heapify(self.heap)

        while len(self.heap)>k:
            heapq.heappop(self.heap)
        
        return self.heap[0]

        