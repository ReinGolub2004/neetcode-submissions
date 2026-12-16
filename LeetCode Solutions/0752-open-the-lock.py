# 752. Open the Lock (Medium)
# https://leetcode.com/problems/open-the-lock/

from collections import deque

class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        seen = set()
        bad = set(deadends)
        q = deque()
        depth = 0

        if "0000" in bad:
            return -1
        if target == "0000":
            return 0

        q.append("0000")
        seen.add("0000")

        while q:
            depth += 1
            for _ in range(len(q)):
                node = q.popleft()

                for i in range(4):
                    d = int(node[i])
                    up   = node[:i] + str((d + 1) % 10) + node[i+1:]
                    down = node[:i] + str((d - 1) % 10) + node[i+1:]

                    if up == target or down == target:
                        return depth

                    if up not in seen and up not in bad:
                        q.append(up)
                        seen.add(up)
                    if down not in seen and down not in bad:
                        q.append(down)
                        seen.add(down)
        return -1
