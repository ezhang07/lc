class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
        26 different tasks
        highest priority -> frequency

        heap based off of freq

        streak
        hashmap for cooldown/array size 26.
        """
        freq = [0]*26
        for t in tasks:
            freq[ord(t)-ord('A')] += 1

        heap = []
        for f in freq:
            if f != 0:
                heapq.heappush(heap, -f)
        
        time = 0
        q = deque()
        while heap or q:
            time += 1
            if heap:
                fr = heapq.heappop(heap) # f is still negative
                if fr + 1 != 0:
                    q.append([fr + 1, time + n])
            if q and q[0][1] <= time:
                heapq.heappush(heap, q.popleft()[0])
        
        return time

