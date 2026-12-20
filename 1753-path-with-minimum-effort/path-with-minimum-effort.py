class Solution(object):
    def minimumEffortPath(self, heights):
        row = len(heights)
        cols = len(heights[0])
        effort = [[float('inf') for _ in range(cols)] for _ in range(row)]
        effort[0][0] = 0
        pq = [[0,0,0]]
        while pq:
            eff, i, j = heapq.heappop(pq)
            if i == row-1 and j == cols-1:
                return eff
            for dx, dy in [(-1, 0), (0,-1), (0, 1), (1, 0)]:
                ni, nj = i+dx, j+dy
                if ni<0 or ni>= row or nj <0 or nj>= cols:
                    continue
                new_eff = max(eff, abs(heights[ni][nj]- heights[i][j]))
                if new_eff < effort[ni][nj]:
                    effort[ni][nj] = new_eff
                    heapq.heappush(pq,[new_eff, ni, nj])


