from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Notes:
        # weighted directed graph with n nodes (1-n)
        # times[i] = (source, destination, weight/time)

        # weights are greater than 0

        # starting at node k, send a signal

        # minimum time for all nodes to recieve the signal
        # -1 if impossible for all nodes to recieve the signal

        # Solution:
        # build a weighted directed graph from times
        # start at node k

        # track visited nodes, when len(visited) == n. return the cheapest time

        # track the current time taken so far: 0
        # compare neighbor paths: 1->2 (cost=1), 1->4(cost=4)
        # take the cheapest path, current_time = 1
        # compare neighbor paths: 2->3(cost=1), 1->4(cost=4)

        # since we want to take the cheapest path, we can use a heapq instead of deque, sorted by cost

        directed_graph = defaultdict(list) # {node: [(neighbor, cost)]}
        for source, dest, weight in times:
            directed_graph[source].append((dest, weight))

        priority_q = []
        heapq.heappush(priority_q, (0, k))

        visited = set()
        result = 0
        while priority_q:
            time, node = heapq.heappop(priority_q)
            if node in visited:
                continue
            visited.add(node)
            result = time
            for neighbor, weight in directed_graph[node]:
                if neighbor not in visited:
                    heapq.heappush(priority_q, (time + weight, neighbor))

        return result if len(visited) == n else -1


# 2 -(1)-> 1
#   -(1)-> 3
# 3 -(1)-> 4

# k = 2
# q = [(0, 2)]
# time = 0, node = 2
# visited = {2}
# for neighors in (1,3):
#   q.push(0+1, 1)
#.  q.push(0+1, 3)
# q = [(1,1), (1,3)]
# pop: time = 1, node =1
# visited = {2,1}
# no neighbors
# q = [(1,3)]
# pop: time = 1, node =3
# visited = {2,1,3}
# for neighors in (4):
# q.push((1+1, 4))






