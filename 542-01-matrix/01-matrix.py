class Solution(object):
    def updateMatrix(self, mat):
        row, col = len(mat), len(mat[0])
        vis = [[0]*col for _ in range(row)]
        dist = [[0]*col for _ in range(row)]
        que = deque()
        for r in range(row):
            for c in range(col):
                if mat[r][c] == 0:
                    vis[r][c] = 1
                    que.append((r,c,0))
        while que:
            i, j, d = que.popleft()
            for dx, dy in [(-1,0), (0, -1), (0, 1), (1, 0)]:
                ni , nj = i+ dx, j + dy
                if ni <0 or ni>= row or nj <0 or nj>= col:
                    continue
                if vis[ni][nj] == 0:
                    if mat[ni][nj] == 1:
                        que.append((ni, nj, d+1))
                        dist[ni][nj] = d+1
                        vis[ni][nj] = 1
        return dist
