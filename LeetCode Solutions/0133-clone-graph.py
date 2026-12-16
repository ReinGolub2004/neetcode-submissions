# 133. Clone Graph (Medium)
# https://leetcode.com/problems/clone-graph/

"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
#Input (drawn as a square):
#
#    1 ——— 2
#    |     |
#    4 ——— 3
#
# 1's neighbors: [2, 4]
# 2's neighbors: [1, 3]
# 3's neighbors: [2, 4]
# 4's neighbors: [1, 3]

#Output: the same shape, made of 4 NEW nodes.


#prevent a cycle or clone by checking if we have already seen this node
#first example we are given one as the node

#add 1 to the map mapped to its original
# original node 1 : Node(1)
# original node 2 : Node(2)

#check 1.neighbors, if we havnt seen them create a copy add copies[1].neigbors and to dictionary and bfs queue
#queue(2,4)
#pop the queue
        if not node:
            return None

        q = deque()
        copies = {node: Node(node.val)}
#start bfs
        q.append(node)
        while q:
            curr = q.popleft()
            for neighbor in curr.neighbors:
                if neighbor not in copies:
                    copies[neighbor] = Node(neighbor.val)
                    q.append(neighbor)
                copies[curr].neighbors.append(copies[neighbor])
        return copies[node]
