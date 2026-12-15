class Solution(object):
    def validPath(self, n, edges, source, destination):
        adj = [[] for _ in range(n+1)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        que = deque([source])
        vis = [False]*(n+1)
        vis[source] = True
        while que:
            node = que.popleft()
            if node == destination:
                return True
            for nei in adj[node]:
                if not vis[nei]:
                    vis[nei] = True
                    que.append(nei)
        return False
        