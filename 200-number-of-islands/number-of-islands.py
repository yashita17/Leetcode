class Solution(object):
    def numIslands(self, grid):
        row = len(grid)
        col = len(grid[0])
        vis = [[0 for _ in range(col)] for _ in range(row)]
        def bfs(r, c):
            que = deque([(r, c)])
            while que:
                i, j = que.popleft()
                for dx, dy in [(1,0), (0,1), (-1,0), (0,-1)]:
                    ni, nj = i+dx, j+dy
                    if ni <0 or ni>= row or nj <0 or nj >=col:
                        continue
                    if vis[ni][nj] == 1:
                        continue
                    if grid[ni][nj] == "0":
                        continue
                    que.append((ni, nj))
                    vis[ni][nj] =1
    
        count = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1" and vis[r][c] == 0:
                    count +=1
                    bfs(r, c)
        return count
        