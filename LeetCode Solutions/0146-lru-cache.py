# 146. LRU Cache (Medium)
# https://leetcode.com/problems/lru-cache/

class Node:

    def __init__(self, key, val, prev=None, nxt=None):
        self.key = key
        self.val = val
        self.nxt = nxt
        self.prev = prev


class LRUCache:

    def __init__(self, capacity: int):

        self.capacity = capacity
        self.head = Node("head", 0)
        self.curr = self.head
        self.map = {}
        
        

    def get(self, key: int) -> int:
        if key in self.map and self.curr == self.map[key]:
        
            return self.map[key].val

        #make most recently used the key and return keys value
        if key in self.map:

            #remove keys prev and next point to eachother
            temp = self.map[key]
            temp.nxt.prev = temp.prev
            temp.prev.nxt = temp.nxt

            temp.prev = self.curr
            temp.nxt = None

            self.curr.nxt = temp
            self.curr = self.curr.nxt
            temp = None

            return self.curr.val
            
            #make curr key in linked list
            
            

        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.map and self.curr == self.map[key]:
            self.map[key].val = value
            return



        if key in self.map:
            
            
            #update value
            #remove key from where it is in linked list
            temp = self.map[key]
            temp.val = value
            temp.prev.nxt = temp.nxt
            temp.nxt.prev = temp.prev

            temp.prev = self.curr
            temp.nxt = None

            self.curr.nxt = temp
            self.curr = self.curr.nxt
            

        else:
            #add key : node
            self.map[key] = Node(key, value, self.curr, None)

            #make curr.next the new node
            self.curr.nxt = self.map[key]

            #make new node point back to curr
            self.curr.nxt.prev = self.curr

            #update curr to end of list
            self.curr = self.curr.nxt

            if len(self.map) > self.capacity:
           
                temp = self.head.nxt
                self.head.nxt = self.head.nxt.nxt
                self.head.nxt.prev = self.head
                del self.map[temp.key]
                temp = None


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
