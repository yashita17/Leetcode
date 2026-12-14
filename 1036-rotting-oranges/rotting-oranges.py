class Solution(object):
    def orangesRotting(self, grid):
        ngrid = deepcopy(grid)
        row = len(grid)
        col = len(grid[0])
        fresh_cnt = 0
        qu = deque()
        for r in range(row):
            for c in range(col):
                if ngrid[r][c] == 2:
                    qu.append((r,c))
                elif ngrid[r][c] == 1:
                    fresh_cnt +=1
        min = 0
        while qu and fresh_cnt > 0:
            min +=1
            size = len(qu)
            for _ in range(size):
                i, j = qu.popleft()
                for dx, dy in ((-1,0), (0,-1), (1,0), (0,1)):
                    ni, nj = i+dx, j+dy
                    if ni<0 or ni == row or nj<0 or nj == col:
                        continue
                    if ngrid[ni][nj] == 0 or ngrid[ni][nj]== 2:
                        continue
                    ngrid[ni][nj] = 2
                    fresh_cnt -=1
                    qu.append((ni, nj))
        if fresh_cnt >0:
            return -1
        return min

        