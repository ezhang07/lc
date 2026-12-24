class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for s in stones:
            heapq.heappush(heap, -s)

        while len(heap) >= 2:
            diff = -heapq.heappop(heap) + heapq.heappop(heap)
            heapq.heappush(heap, -diff)
        
        return -heap[0]

        
        


