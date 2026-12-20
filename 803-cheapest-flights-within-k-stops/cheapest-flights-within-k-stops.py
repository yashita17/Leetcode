class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):
        adj = [[] for _ in range(n)]
        for u, v, p in flights:
            adj[u].append([v,p])
        price = [[float('inf')]*(k+2) for _ in range(n)]
        price[src][0] = 0
        pq = [[0, src, 0]]
        while pq :
            cost, node, stops = heapq.heappop(pq)
            if node == dst:
                return cost
            if stops == k+1:
                continue
            if cost > price[node][stops]:
                continue
            for v, p in adj[node]:
                curr_cost = cost+p
                new_stops = stops +1
                if curr_cost< price[v][new_stops]:
                    price[v][new_stops] = curr_cost
                    heapq.heappush(pq, [curr_cost, v, new_stops])
        return -1
        

        
        