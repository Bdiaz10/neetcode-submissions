from collections import defaultdict
import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # minimum spanning Tree
        # build undirected, weighted graph
        # use min heap to process next min distance
        # push all neighbors (not visited) to fronteir, duplicates may exist
        graph = defaultdict(list)
        for i, (xi, yi) in enumerate(points):
            for j, (xj, yj) in enumerate(points):
                if i == j:
                    continue
                distance = abs(xi-xj) + abs(yi-yj)
                graph[i].append((j, distance))
                graph[j].append((i, distance))
        
        visited = set()
        minheap = [(0,0)] # cost, node
        result = 0
        while len(visited) < len(points):
            cost, node = heapq.heappop(minheap)
            if node in visited:
                continue
            result += cost
            visited.add(node)
            for neighbor, distance in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(minheap, (distance, neighbor))
        
        return result