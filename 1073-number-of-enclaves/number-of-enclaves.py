class Solution(object):
    def numEnclaves(self, grid):
        row, col = len(grid), len(grid[0])
        vis = [[0 for _ in range(col)] for _ in range(row)]
        def dfs(r, c):
            if r <0 or r>= row or c< 0 or c >= col:
                return
            if vis[r][c] == 1:
                return
            if grid[r][c] == 0: 
                return
            vis[r][c] = 1
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
            
        for c in range(col):
            if grid[0][c] == 1 and vis[0][c] == 0:
                dfs(0, c)
            if grid[row-1][c] == 1 and vis[row-1][c] == 0:
                dfs(row-1, c) 
        for r in range(row):
            if grid[r][0] == 1 and vis[r][0] == 0:
                dfs(r, 0)
            if grid[r][col-1] == 1 and vis[r][col-1] == 0:
                dfs(r, col-1) 
        count = 0 
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and vis[r][c] == 0:
                    count +=1
        return count
