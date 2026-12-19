class Solution(object):
    def dfs(self, node, adj, vis, path, is_safe):
        vis[node] = 1
        path[node] = 1
        for nei in adj[node]:
            if vis[nei] == 0:
                ans = self.dfs(nei, adj, vis, path, is_safe)
                if ans == False:
                    return False
            else:
                if path[nei] == 1:
                    return False
        is_safe[node] = 1
        path[node] = 0
        return True
    def eventualSafeNodes(self, graph):
        n = len(graph)
        vis = [0 for _ in range(n)]
        path = [0 for _ in range(n)]
        is_safe = [0 for _ in range(n)]
        for i in range(n):
            if vis[i] == 0:
                self.dfs(i, graph, vis, path, is_safe)
        res = []
        for i in range(n):
            if is_safe[i] == 1:
                res.append(i)
        return res
        
        