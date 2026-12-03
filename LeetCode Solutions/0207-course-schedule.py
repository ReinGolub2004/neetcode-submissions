# 207. Course Schedule (Medium)
# https://leetcode.com/problems/course-schedule/

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        #[ai, bi]
        #course    prereq
        #we need a hashmap with the key as the course and value as a list of the prereqs
        #could potentially do a count as well and decrement it as we reach it every count must be 0 at the end?
        unlocks = defaultdict(list)
        needs = [0] * numCourses
        q = deque()

        for course, prerequisite in prerequisites:
            unlocks[prerequisite].append(course)
            needs[course] += 1



        for i in range(len(needs)):
            if needs[i] == 0:
                q.append(i)
        #queue is 3
        #(3)
        while q:
            curr = q.popleft()
            
            for course in unlocks[curr]:
                needs[course] -= 1
                if needs[course] == 0:
                    q.append(course)


        if sum(needs) == 0:
            return True
        else:
            return False
