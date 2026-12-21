class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # build weighted directed graph
        graph = {i: [] for i in range(n)}
        for s, d, p in flights:
            graph[s].append((d, p))
        
        # initialize min prices
        min_price = {i: float('inf') for i in range(n)}
        min_price[src] = 0

        # q: (cost, node, stops_taken)
        q = deque([(0, src, 0)])

        while q:
            price, node, stops = q.popleft()
            if stops > k:
                continue
            for neighbor, cost in graph[node]:
                total = price + cost
                if total < min_price[neighbor]:
                    q.append((total, neighbor, stops+1))
                    min_price[neighbor] = total
        
        return min_price[dst] if min_price[dst] != float('inf') else -1
