class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance_points = []
        for p in points:
            dist = math.sqrt(p[0]**2 + p[1]**2)
            distance_points.append((-dist, p))
        
        maxHeap = distance_points
        heapq.heapify(maxHeap)

        while len(maxHeap) > k:
            heapq.heappop(maxHeap)
        
        res = []
        for d in maxHeap: # d: (-dist, coords)
            res.append(d[1])
        
        return res
