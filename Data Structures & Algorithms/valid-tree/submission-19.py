class UnionFind:

    def __init__(self, n):
        self.parent = [i for i in range(n)]

    def find(self, x):
        if self.parent[x] != x:
            res = self.find(self.parent[x])
            self.parent[x] = res
            return res
        return x

    def union(self, x, y):
        xParent = self.find(x)
        yParent = self.find(y)
        if xParent == yParent:
            return False
        self.parent[yParent] = xParent
        return True

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UnionFind(n)
       
        for x, y in edges:
            if not uf.union(x,y):
                return False
           
        return len(edges) == n-1
        