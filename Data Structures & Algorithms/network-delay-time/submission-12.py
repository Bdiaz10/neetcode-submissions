import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Dijkstra: 
        # - Track min time to reach each node
        # - Use minheap to process shorter times first
        # - Add a node to the heap if traveling through it minimizes costs

        # build weighted, directed graph
        graph = {node: [] for node in range(1, n+1)}
        for u, v, t in times:
            graph[u].append((v, t))
        
        # Initialize min times to reach each node
        min_time = {node: float('inf') for node in range(1, n+1)}
        min_time[k] = 0 # signal starts from k, costs 0

        # minheap for processing shorter times first
        minheap = [(0, k)] # init with starting node

        # Dijkstra Travesal
        while minheap:
            time, node = heapq.heappop(minheap)
            # if time > min_time[node]:
            #     continue
            for neighbor, cost in graph[node]:
                total = time + cost
                if total < min_time[neighbor]:
                    min_time[neighbor] = total
                    heapq.heappush(minheap, (total, neighbor))
        
        result = max(min_time.values())
        return result if result != float('inf') else -1