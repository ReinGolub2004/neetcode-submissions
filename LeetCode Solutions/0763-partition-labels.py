# 763. Partition Labels (Medium)
# https://leetcode.com/problems/partition-labels/

class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        result = []
        ranges = {}

        for i, char in enumerate(s):
            if char not in ranges:
                ranges[char] = [i, i]

            else:
                ranges[char][1] = i

        currStart = 0
        currEnd = 0

        for start, end in ranges.values():
            if start <= currEnd:
                currEnd = max(end, currEnd)


            else:
                result.append(currEnd - currStart + 1)
                currEnd = end
                currStart = start

        result.append(currEnd - currStart + 1)
        return result

        #[1,5], [4,7], [0,8], [11,11], [9,14], [10,16], [17,22] [18,23]

        #[0, 8] -> 9
        #[9,16]
