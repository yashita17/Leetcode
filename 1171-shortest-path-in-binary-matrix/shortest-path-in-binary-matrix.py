class Solution(object):
    def shortestPathBinaryMatrix(self, grid):
        row = len(grid)
        cols = len(grid[0])
        if grid[0][0] == 1:
            return -1
        dist = [[float('inf') for _ in range(cols)] for _ in range(row)]
        dist[0][0] = 1
        que = deque([(1, 0, 0)])
        directions = [(-1,0),(0,-1), (0,1), (1,0), (-1,1), (1,-1), (1,1), (-1,-1)]
        while que:
            d, i, j = que.popleft()
            for dx, dy in directions:
                ni, nj = i+dx, j+dy
                if ni <0 or ni >= row or nj<0 or nj>=cols:
                    continue
                if grid[ni][nj] == 1:
                    continue
                nd = d + 1
                if nd < dist[ni][nj]:
                    if ni == row-1 and nj == cols-1:
                        return nd
                    dist[ni][nj] = nd
                    que.append((nd, ni, nj))
        return -1 if dist[row-1][cols-1] == float('inf') else dist[row-1][cols-1]
                
                
        