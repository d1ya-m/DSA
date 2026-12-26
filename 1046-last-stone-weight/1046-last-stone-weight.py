class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        self.heap=[-x for x in stones]

        heapq.heapify(self.heap)

        while len(self.heap)>1:
            a=-heapq.heappop(self.heap)
            b=-heapq.heappop(self.heap)

            if a==b:
                pass
            if a>b:
                heapq.heappush(self.heap, -(a-b))
            else:
                heapq.heappush(self.heap, -(b-a))
        return -self.heap[0]

        