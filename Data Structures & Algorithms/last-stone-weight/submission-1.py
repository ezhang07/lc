class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for s in stones:
            heapq.heappush(heap, -s)

        while len(heap) >= 2:
            stone_one = -heapq.heappop(heap) # O(logn)
            stone_two = -heapq.heappop(heap) # O(logn)
            diff = stone_one - stone_two
            heapq.heappush(heap, -diff) # O(logn)
        
        return -heap[0]

        
        


