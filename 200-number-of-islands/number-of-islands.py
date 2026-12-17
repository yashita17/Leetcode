class Solution(object):
    def numIslands(self, grid):
        row = len(grid)
        col = len(grid[0])
        vis = [[0 for _ in range(col)] for _ in range(row)]
        def dfs(ni, nj):
 
            if ni <0 or ni>= row or nj <0 or nj >=col:
                return
            if vis[ni][nj] == 1:
                return
            if grid[ni][nj] == "0":
                return
            vis[ni][nj] = 1
            dfs(ni+1, nj)
            dfs(ni-1, nj)
            dfs(ni, nj+1)
            dfs(ni, nj-1)
    
        count = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1" and vis[r][c] == 0:
                    count +=1
                    dfs(r, c)
        return count
        