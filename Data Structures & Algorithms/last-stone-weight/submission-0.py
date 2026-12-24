class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()
        while len(stones) >= 2:
            difference = stones[-1] - stones[-2]
            stones.pop()
            stones.pop()
            stones.append(difference)
            stones.sort()
        
        return stones[0]
