# 609. Find Duplicate File in System (Medium)
# https://leetcode.com/problems/find-duplicate-file-in-system/

class Solution:
    def findDuplicate(self, paths: list[str]) -> list[list[str]]:
       #paths =
         #"root/a 1.txt(abcd) 2.txt(efgh)",
         #"root/c 3.txt(abcd)",
         #"root/c/d 4.txt(efgh)",
         #"root 4.txt(efgh)"

        #"root/a 1.txt(abcd) 2.txt(efgh)"
        #"root/a","1.txt(abcd)","2.txt(efgh)"
        #
        contentDict = defaultdict(list)
        result = []

        for path in paths:
            path = path.split()
            directory = path[0]

            for i in range(1, len(path)):
                curr = path[i]
                curr = curr.replace("(", " ")
                curr = curr.replace(")", "")

                curr = curr.split()
                dir2 = curr[0]
                content = curr[1]
                temp = directory + "/" + dir2

                contentDict[content].append(temp)

        for duplicateList in contentDict.values():
            if len(duplicateList) > 1:
                result.append(duplicateList)

        return result
