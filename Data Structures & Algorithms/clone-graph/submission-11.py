"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        copies = {}

        def dfs(root):
            if root in copies:
                return copies[root]
            copies[root] = Node(root.val)
            for neighbor in root.neighbors:
                n = dfs(neighbor)
                copies[root].neighbors.append(n)
            return copies[root]
        
        return dfs(node) if node else None