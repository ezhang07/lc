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
        
        def bfs(r, c):
            visited.add((r,c))
            q.append((r,c))
            while q:
                # pop from it
                # check the adjacent vertices 
                    # first that they're in bounds
                    # second that they're visited
                    # then whether they're 1 or 0
                row, col = q.popleft()
                if (row + 1 < len(grid) 
                and (row + 1,col) not in visited
                and grid[row + 1][col] == '1'):
                    visited.add((row + 1, col))
                    q.append((row + 1, col))
                if (row >= 1 
                and (row - 1,col) not in visited
                and grid[row - 1][col] == '1'):
                    visited.add((row - 1, col))
                    q.append((row - 1, col))
                if (col >= 1 
                and (row,col - 1) not in visited
                and grid[row][col - 1] == '1'):
                    visited.add((row, col - 1))
                    q.append((row, col - 1))
                if (col + 1 < len(grid[0]) 
                and (row,col + 1) not in visited
                and grid[row][col + 1] == '1'):
                    visited.add((row, col + 1))
                    q.append((row, col + 1))
                




        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in visited and grid[r][c] == '1':
                    bfs(r, c)
                    res += 1
        
        return res

