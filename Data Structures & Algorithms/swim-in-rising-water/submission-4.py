import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # value in the grid elevation

        # rain starts at time=0
        # t=0: water level is 0 on the whole grid
        # t=1: water level is 1 on the whole grid
        
        # can swim to an adjacent square, if elevation is <= water level

        # result is the max elevation in the path

        # create a valid path from (0,0) to (-1,-1), minimizing the max in the path

        # prioritize going down or right
        # process the next step with minheap where maxinpath is key

        # heap = [(0, (0,0))]

        # heap = [(1, (0,1)), (9, (1,0))]
        # heap = [(2, (0,2)), (9, (1,0)), (14, (1,1))]
        # heap = [(4, (1,2)), (9, (1,0)), (10, (0,3)), (14, (1,1))]
        # heap = [(8, (2,2)), (9, (1,0)), (10, (0,3)), (12, (1,3)) (14, (1,1))]
        # key = max(pathmax, neighbor). Add both idx

        neighbors = [(0,1), (1,0), (0,-1), (-1,0)]
        minheap = [(grid[0][0], (0,0))]
        visited = set()
        while minheap:
            path_max, coords = heapq.heappop(minheap)
            if coords == (len(grid)-1, len(grid[0])-1):
                return path_max

            if coords in visited:
                continue
            visited.add(coords)
            for x, y in neighbors:
                new_x = coords[0] + x
                new_y = coords[1] + y
                if (
                    new_x < 0 or new_y < 0 or
                    new_x >= len(grid) or new_y >= len(grid[0]) or
                    (new_x, new_y) in visited
                ):
                    continue
                new_max = max(path_max, grid[new_x][new_y])
                heapq.heappush(minheap, (new_max, (new_x, new_y)))

        return -1