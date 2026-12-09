class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1 for i in range(n)]

    def find(self, x):
        if self.parent[x] != x:
            p = self.find(self.parent[x])
            self.parent[x] = self.find(self.parent[x])
            return p
        return x
    
    def union(self, x, y):
        xParent = self.find(x)
        yParent = self.find(y)
        
        if xParent == yParent:
            return False
        
        if self.rank[xParent] > self.rank[yParent]:
            xParent, yParent = yParent, xParent
        
        # xparent is smaller size than the yparent
        self.parent[xParent] = yParent
        self.rank[yParent] += self.rank[xParent]
        return True

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # no cyles
        # everything is connected
        # if we can verify there are no cycles, we can assert the number of edges == n-1
        uf = UnionFind(n)
        for x, y in edges:
            if not uf.union(x, y):
                return False
        return len(edges) == n-1
        
        