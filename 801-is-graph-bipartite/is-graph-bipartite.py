class Solution(object):
    def dfs(self, node, graph, vis, color):
        vis[node] = color
        for nei in graph[node]:
            if vis[nei] != -1:
                if vis[nei] == color:
                    return False
            else:
                ans = self.dfs(nei, graph, vis, 1-color)
                if ans == False:
                    return False
        return True

    def isBipartite(self, graph):
        n = len(graph)
        vis = [-1]*(n)
        for node in range(0,n):
            if vis[node] == -1:
                ans = self.dfs(node, graph, vis, 0)
                if ans == False:
                    return False
        return True

        