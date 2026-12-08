from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # valid tree: no cycles
        # all nodes are connected

        graph = defaultdict(list)
        for x, y in edges:
            graph[x].append(y)
            graph[y].append(x)
        

        # dfs: visit all neighbors except the source
        cycle = set()
        nodeCount = 0
        def dfs(node, source):
            nonlocal nodeCount
            if node in cycle:
                return False
            cycle.add(node)
            nodeCount += 1
            for neighbor in graph[node]:
                if neighbor == source:
                    continue
                if not dfs(neighbor, node):
                    return False
            cycle.remove(node)
            return True
        

        
        res = dfs(0, -1)
        return res if nodeCount == n else False