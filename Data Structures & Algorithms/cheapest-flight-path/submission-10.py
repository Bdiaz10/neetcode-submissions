class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # build weighted, directed graph
        graph = {node: [] for node in range(n)}
        for s, d, t in flights:
            graph[s].append((d,t))
        
        # Initialize and track min cost to reach each node
        min_cost = {node: float('inf') for node in range(n)}
        min_cost[src] = 0

        # q for bfs
        q = deque([(0, src)]) # (cost, node)
        
        # Level Order BFS: add to Q if traveling through neighbor creates a smaller cost
        # incrementing stops at each level
        stops = 0
        while q and stops <= k:
            for i in range(len(q)):
                price, node = q.popleft()
                for neighbor, cost in graph[node]:
                    total = price + cost
                    if total < min_cost[neighbor]:
                        min_cost[neighbor] = total
                        q.append((total, neighbor))
            stops += 1
            
        return min_cost[dst] if min_cost[dst] != float('inf') else -1
