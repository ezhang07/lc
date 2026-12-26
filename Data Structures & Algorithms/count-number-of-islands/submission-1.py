class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        bfs approach
        check that current grid is visited/unvisited
        if grid[i][j] is unvisited, is 1:
            check coord on top, right, left, bottom of grid[i][j]
            call to some helper to check this maybe ? 
            res += 1 for each
        return res

        
        helper/while loop?
        base case: if coord is 0: return
        keep track of the visited
        """

        visited = set()
        res = 0
        q = deque()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        def bfs(r, c):
            visited.add((r,c))
            q.append((r,c))
            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    if (
                        0 <= dr + row < len(grid)
                        and 0 <= dc + col < len(grid[0])
                        and (dr + row, dc + col) not in visited
                        and grid[dr + row][dc + col] == '1'
                    ):
                        q.append((dr + row, dc + col))
                        visited.add((dr + row, dc + col))
                

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in visited and grid[r][c] == '1':
                    bfs(r, c)
                    res += 1
        
        return res

