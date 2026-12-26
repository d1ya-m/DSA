class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:

        self.heap=[]
        for point in points:
            dist=point[0]**2+point[1]**2

            heapq.heappush(self.heap, [-dist, point[0], point[1]]) #maintains heap order

       

        while len(self.heap)>k:
            heapq.heappop(self.heap)

        return [[x,y] for dist,x,y in self.heap]
       


        