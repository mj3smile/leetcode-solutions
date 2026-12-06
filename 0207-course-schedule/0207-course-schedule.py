class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        prereqs = dict()
        for course, prereq in prerequisites:
            prereqs[course] = prereqs.get(course, set())
            prereqs[course].add(prereq)
        
        cache = dict()
        def canTake(course, visited):
            if course not in prereqs:
                return True
            if course in cache:
                return cache[course]
            if course in visited:
                return False
            
            result = True
            visited.add(course)
            for p in prereqs[course]:
                if not canTake(p, visited):
                    result = False
                    break
            
            cache[course] = result
            return result

        for c in range(numCourses):
            if not canTake(c, set()):
                return False
        
        return True