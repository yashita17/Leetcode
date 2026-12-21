class Solution(object):
    def secondMinimum(self, n, edges, time, change):
        adj = [[] for _ in range(n+1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        dist1 = [float('inf') for _ in range(n+1)]
        dist2 = [float('inf') for _ in range(n+1)]
        dist1[1] = 0
        q = deque([(1, 0)])
        while q:
            node, d = q.popleft()
            for nei in adj[node]:
                nd = d+1
                if nd < dist1[nei]:
                    dist2[nei] = dist1[nei]
                    dist1[nei] = nd
                    q.append((nei, nd))
                elif dist1[nei]<nd < dist2[nei]:
                    dist2[nei] = nd
                    q.append((nei, nd))
        curr = 0
        for _ in range(dist2[n]):
            if (curr//change)% 2 == 1:
                curr += change- (curr % change)
            curr += time
        return curr
        