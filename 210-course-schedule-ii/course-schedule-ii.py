class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        n = numCourses
        p = prerequisites
        adj = [[] for _ in range(n)]
        indeg = [0 for _ in range(n)]
        for v,u in p:
            adj[u].append(v)
            indeg[v] +=1
        que = deque()
        res = []
        for i in range(n):
            if indeg[i] == 0:
                que.append(i)
        while que:
            node = que.popleft()
            res.append(node)
            for nei in adj[node]:
                indeg[nei] -=1
                if indeg[nei]== 0:
                    que.append(nei)
        if len(res) == n:
            return res
        else:
            return []



        