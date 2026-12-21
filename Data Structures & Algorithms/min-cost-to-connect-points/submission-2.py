import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # build weighted, undirected graph with manhatten distances
        graph = {node: [] for node in range(len(points))}
        for i, (xi, yi) in enumerate(points):
            for j, (xj, yj) in enumerate(points):
                if i != j:
                    distance = abs(xi - xj) + abs(yi - yj)
                    graph[i].append((j, distance))
                    graph[j].append((i, distance))
        
        # use minheap to continuosly process the shortest distance
        minheap = [(0,0)] # (distance, node)
        # track visited nodes
        visited = set()
        result = 0
        # connect edge with the shortest possible distance, then add neighbors to fronteir
        while len(visited) < len(points):
            distance, node = heapq.heappop(minheap)
            if node in visited:
                continue
            result += distance
            visited.add(node)
            for neighbor, cost in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(minheap, (cost, neighbor))
        return result