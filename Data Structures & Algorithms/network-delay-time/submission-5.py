from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        directed_graph = defaultdict(list) # {node: [(neighbor, cost)]}
        for source, dest, weight in times:
            directed_graph[source].append((dest, weight))

        priority_q = []
        heapq.heappush(priority_q, (0, k))

        visited = set()
        result = 0
        while priority_q:
            time, node = heapq.heappop(priority_q)
            if node in visited:
                continue
            visited.add(node)
            result = time
            for neighbor, weight in directed_graph[node]:
                if neighbor not in visited:
                    heapq.heappush(priority_q, (time + weight, neighbor))

        return result if len(visited) == n else -1






