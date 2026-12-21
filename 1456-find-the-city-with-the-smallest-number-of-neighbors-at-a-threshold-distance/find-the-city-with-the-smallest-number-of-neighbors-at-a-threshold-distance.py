class Solution(object):
    def findTheCity(self, n, edges, distanceThreshold):
        dist = [[float('inf') for _ in range(n)] for _ in range(n)]
        for u, v, w in  edges:
            dist[u][v] = w
            dist[v][u] = w
        for via in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][via] != float('inf') and dist[via][j]!= float('inf'):
                        dist[i][j] = min(dist[i][j], dist[i][via]+dist[via][j])
        
        min_neigh = n
        city = -1
        for i in range(n):
            count = 0
            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    count +=1
            if count <= min_neigh:
                min_neigh = count
                city = i
        return city
            


        