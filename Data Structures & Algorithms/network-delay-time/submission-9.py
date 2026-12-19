from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # use dijksta to calculate the minimum time to reach each node

        # build weighted directed graph
        graph = defaultdict(list)
        for src, dst, t in times:
            graph[src].append((dst, t))
        
        # initialize time to reach each node
        min_time = {node: float('inf') for node in range(1, n+1)}
        
        # use minheap for processing order
        minheap = []

        # initlize q and min_time for k
        min_time[k] = 0
        heapq.heappush(minheap, (0, k)) # cost, node

        # Dijkstra:
        # 1. Process the node with the smallest known distance.
        # 2. For each of its neighbors:
        #       If traveling through the current node creates a shorter path:
        #           Update its distance and push it to the min-heap.
        while minheap:
            time, node = heapq.heappop(minheap)
            # if time > min_time[node]:
            #     continue
            
            for neighbor, cost in graph[node]:
                total = cost + time
                if total < min_time[neighbor]:
                    min_time[neighbor] = total
                    heapq.heappush(minheap, (total, neighbor))

        result = max(min_time.values())
        return result if result != float('inf') else -1
            


