class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            graph[course].append(prereq)
        

        cycle = set()
        completed = set()
        result = []
        def canComplete(course):
            if course in cycle:
                return False
            if course in completed:
                return True
            cycle.add(course)
            for prereq in graph[course]:
                if not canComplete(prereq):
                    return False
            cycle.remove(course)
            completed.add(course)
            result.append(course)
            return True

        for i in range(numCourses):
            if not canComplete(i):
                return []
        return result