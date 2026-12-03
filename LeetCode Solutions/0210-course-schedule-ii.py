# 210. Course Schedule II (Medium)
# https://leetcode.com/problems/course-schedule-ii/

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        courses = set()
        prereqs = set()
        q = deque()
        preMap = defaultdict(list)
        counts = defaultdict(int)
        result = []



        for course, prereq in prerequisites:
            counts[course] += 1
            preMap[prereq].append(course)
            courses.add(course)
            prereqs.add(prereq)

        for c in range(numCourses):
            if counts[c] == 0:
                q.append(c)


        #[[1,0],[2,0],[3,1],[3,2]]
        
        #c : numprereqs | #prereq : unlocks
        #1       1      |      0   : 1,2
        #2       1      |      1   :  3
        #3       2      |      2   :  3

        #courses = (1,2,3)
        #prereq =  (0,1,2)
        #q = (1,2)
        #result = [0,]

        while q:
            course = q.popleft()
            result.append(course)
            for c in preMap[course]:
                counts[c] -= 1
                if counts[c] == 0:
                    q.append(c)

        if sum(counts.values()) != 0:
            return []
        
        return result
