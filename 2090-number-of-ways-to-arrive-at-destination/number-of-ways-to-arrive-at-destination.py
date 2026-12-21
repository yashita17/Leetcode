class Solution(object):
    def countPaths(self, n, roads):
        MOD = (10**9)+7
        adj = [[] for _ in range(n)]
        dist = [float('inf') for _ in range(n)]
        ways = [0 for _ in range(n)]
        for u, v, w in roads:
            adj[u].append((v,w))
            adj[v].append((u,w))
        pq = [(0, 0)]
        dist[0] = 0
        ways[0] = 1
        while pq:
            time, node = heapq.heappop(pq)
            if time > dist[node]:
                continue
            for nei, weight in adj[node]:
                new_d = time + weight
                if new_d < dist[nei]:
                    dist[nei] = new_d
                    heapq.heappush(pq, (new_d, nei))
                    ways[nei] = ways[node]
                elif new_d == dist[nei]:
                    ways[nei] = (ways[nei]+ways[node]) % MOD
        return ways[n-1]%MOD
