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
            
            copy = Node(root.val)
            copies[root] = copy
            for neighbor in root.neighbors:
                copy.neighbors.append(dfs(neighbor))
            
            return copy
        
        if not node:
            return None
        return dfs(node)