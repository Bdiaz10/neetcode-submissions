class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n+1)]
        print(self.parent)
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        xParent = self.find(x)
        yParent = self.find(y)

        # redundant
        if xParent == yParent:
            return False
        
        self.parent[yParent] = xParent
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))
        result = []
        for x,y in edges:
            if not uf.union(x,y):
                result = [x,y]
        return result
        