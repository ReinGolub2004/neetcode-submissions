# 981. Time Based Key-Value Store (Medium)
# https://leetcode.com/problems/time-based-key-value-store/

from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.hashMap = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashMap[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashMap:
            return ""
        
        if self.hashMap[key][0][0] > timestamp:
            return ""


        keyList = self.hashMap[key]
               
        target = timestamp
        l = 0
        r = len(keyList) - 1
       
        while l <= r:

            mid = (l + r) // 2
            if keyList[mid][0] == target:
                return keyList[mid][1]
    
            if keyList[mid][0] > target:
                r = mid - 1

            else:
                l = mid + 1

        return keyList[r][1]


        #              0 1 2 3  4  5  
        #trace with    1,4,8,11,15,21      target = 12

        # l = 0, r = 5, m = 2

        # l = 3, r = 5, m = 4

        # r = 3, l = 3, m = 3
        #returns 11 good 

        #0 1 2
        #1 4 7       target = 5
        
        #l = 0  r = 2  m = 1, mid = 4
        #l = 2  r = 2  m = 2, mid = 4
        #l = 3  r = 2  m = 2  returns 4
        
        

            

            
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)

#hash map sort of key : value pairs
#key can have multiple values depending on what time stamp it is
#im thinking -> hashmap where value is a list of some sort 

#set("foo", "a", 1)
#set("foo", "b", 4)
#set("foo", "c", 10)

#key value
#foo : (1,"a"), (4, "b"), (10, "c")
