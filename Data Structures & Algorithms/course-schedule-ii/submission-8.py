class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            graph[course].append(prereq)


        cycle = set()
        completed = set()
        result = []
        def canFinish(course):
            if course in cycle:
                return False
            if course in completed:
                return True

            cycle.add(course)
            for pre in graph[course]:
                if not canFinish(pre):
                    return False

            completed.add(course)
            cycle.remove(course)
            result.append(course)
            return True
        
        for i in range(numCourses):
            valid = canFinish(i)
            if not valid:
                return []
        return result

