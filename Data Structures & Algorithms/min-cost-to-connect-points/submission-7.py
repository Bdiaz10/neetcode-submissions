import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # create undirected, weighted graph
        graph = {node: [] for node in range(len(points))}
        for i, (xi, yi) in enumerate(points):
            for j, (xj, yj) in enumerate(points):
                if i == j: continue

                manhatten_distance = abs(xi-xj) + abs(yi-yj)
                graph[i].append((j, manhatten_distance))
                graph[j].append((i, manhatten_distance))
        
        # track the total cost while connecting points
        total_cost = 0

        # process shortest distance first with minheap
        minheap = [(0, 0)] # init, cost 0 to reach node 0

        # Track visited to eliminate redundant connections
        visited = set()

        # Connect closest points, add neighbors to fronteir
        while len(visited) < len(points):
            distance, node = heapq.heappop(minheap)
            if node in visited:
                continue
            total_cost += distance
            visited.add(node)
            for neighbor, cost in graph[node]:
                if neighbor in visited:
                    continue
                heapq.heappush(minheap, (cost, neighbor))

        return total_cost

