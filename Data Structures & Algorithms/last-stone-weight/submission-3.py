class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        heapq.heapify(heap)

        while len(heap) >= 2:
            diff = -heapq.heappop(heap) + heapq.heappop(heap)
            heapq.heappush(heap, -diff)
        
        return -heap[0]

        
        


