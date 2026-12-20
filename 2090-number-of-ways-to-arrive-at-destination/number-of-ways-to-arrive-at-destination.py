class Solution(object):
    def countPaths(self, n, roads):
        MOD = (10**9)+7
        adj = [[] for _ in range(n)]
        for u, v, w in roads:
            adj[u].append([v, w])
            adj[v].append([u, w])
        dist = [float('inf') for _ in range(n)]
        ways = [0 for _ in range(n)]
        pq = [[0, 0]]
        dist[0] = 0
        ways[0] = 1
        while pq:
            d, node = heapq.heappop(pq)
            if d > dist[node]:
                continue
            for nei, weight in adj[node]:
                new_d = d+ weight
                if new_d < dist[nei]:
                    dist[nei] = new_d
                    ways[nei] = ways[node]
                    heapq.heappush(pq, [new_d, nei])
                elif new_d == dist[nei]:
                    ways[nei] = (ways[nei] + ways[node])%MOD
        return ways[n-1]%MOD
                

        