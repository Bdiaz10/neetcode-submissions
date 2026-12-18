from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # create weighted directed graph
        graph = defaultdict(list)
        for src, dst, time in times:
            graph[src].append((dst, time))
        
        # store the min distance to reach each node
        # initialized to inf
        distances = {i: float('inf') for i in range(1, n+1)}

        # initialize minheap
        q = [(0, k)] # cost 0 to reach k
        distances[k] = 0

        # dijkstra
        while q:
            time, node = heapq.heappop(q)
            if time > distances[node]:
                continue

            for neighbor, cost in graph[node]:
                total = time + cost
                if total < distances[neighbor]:
                    distances[neighbor] = total
                    heapq.heappush(q, (total, neighbor))
        
        result = max(distances.values())
        return result if result != float('inf') else -1

        