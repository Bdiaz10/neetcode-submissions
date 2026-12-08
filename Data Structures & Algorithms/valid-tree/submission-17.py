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
        self.parent[y] = x

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UnionFind(n)
        edgeCount = 0
        for x, y in edges:
            xParent = uf.find(x)
            yParent = uf.find(y)

            if xParent == yParent:
                return False

            uf.union(xParent, yParent)
            edgeCount += 1
        return edgeCount == n-1
        