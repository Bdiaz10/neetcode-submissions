import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # build weighted directed graph
        graph = {i: [] for i in range(1, n+1)}
        for src, dst, time in times:
            graph[src].append((dst, time))

        # initialize min distance to reach each node from k
        min_time = {i: float('inf') for i in range(1, n+1)}
        min_time[k] = 0

        # initialize minheap, process smaller times first
        minheap = [(0, k)] # 'cost 0 to reach k'
        # Dijstras
        while minheap:
            time, node = heapq.heappop(minheap)
            if min_time[node] < time:
                continue
            for neighbor, cost in graph[node]:
                total = time + cost
                if total < min_time[neighbor]:
                    min_time[neighbor] = total
                    heapq.heappush(minheap, (total, neighbor))
                    
        result = max(min_time.values())
        return result if result != float('inf') else -1