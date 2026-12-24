class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.stream = nums
        heapq.heapify(self.stream)
        self.k = k
        while len(self.stream) > self.k:
            heapq.heappop(self.stream) 

    def add(self, val: int) -> int:
        if len(self.stream) < self.k:
            heapq.heappush(self.stream, val)
        elif val > self.stream[0]:
            heapq.heappop(self.stream)
            heapq.heappush(self.stream, val)
            
        return self.stream[0]
        
