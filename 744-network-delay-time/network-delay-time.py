import heapq
class Solution(object):
    def networkDelayTime(self, times, n, k):
        adj = [[] for _ in range(n+1)]
        for u, v, e in times:
            adj[u].append([v,e])
        dist = [ float('inf')for _ in range(n+1)]
        dist[k] = 0
        pq = [[0,k]]
        while pq:
            d, n = heapq.heappop(pq)
            if d > dist[n]:
                continue
            for nei, weight in adj[n]:
                curr_d = d+weight
                if curr_d < dist[nei]:
                    dist[nei] = curr_d
                    heapq.heappush(pq, [curr_d, nei])
        flag = 1
        for i in dist[1:]:
            if i == float('inf'):
                flag = 0
                break
        return -1 if flag == 0 else max(dist[1:])

        