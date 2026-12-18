class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        adj = [[] for _ in range(numCourses)]
        indeg = [0]*(numCourses)
        for v,u in prerequisites:
            adj[u].append(v)
            indeg[v] +=1
        que = deque()
        res= []
        for i in range(0,numCourses):
            if indeg[i] == 0:
                que.append(i)
        while que:
            node = que.popleft()
            res.append(node)
            for nei in adj[node]:
                indeg[nei] -=1
                if indeg[nei] == 0:
                    que.append(nei)
        return len(res) == numCourses
            
        
        