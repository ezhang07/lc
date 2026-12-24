class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        for p in points: # O(n)
            dist = math.sqrt(p[0]**2 + p[1]**2)
            heapq.heappush(maxHeap, [-dist, p])
            if len(maxHeap) > k: # O(logk)
                heapq.heappop(maxHeap)

        res = []
        for d in maxHeap: # O(k)
            res.append(d[1])
        
        return res
