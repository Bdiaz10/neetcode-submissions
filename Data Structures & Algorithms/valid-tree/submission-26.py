class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)] 
        self.rank = [1] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        xParent = self.find(x)
        yParent = self.find(y)

        if xParent == yParent:
            return False
        
        # assert y is smaller than x
        if self.rank[yParent] > self.rank[xParent]:
            yParent, xParent = xParent, yParent
        
        # make ysParent xparent
        self.parent[yParent] = xParent
        return True
            

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UnionFind(n)
        for x, y in edges:
            if not uf.union(x, y):
                return False
        return len(edges) == n-1
        