class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        min-heap of size k

        pop to access the kth largest element

        pseudo:
        heapify
        while loop until heap is of size k
        pop to get the kth largest element
        """

        heapq.heapify(nums)

        while len(nums) > k:
            heapq.heappop(nums)
        
        return heapq.heappop(nums)
        