# 93. Restore IP Addresses (Medium)
# https://leetcode.com/problems/restore-ip-addresses/

class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        
        if len(s) < 4 or len(s) > 12:
            return []

        def isValid(part):
            #too big 
            if int(part) > 255:
                return False

            #leading zeros
            if len(part) > 1 and part[0] == "0":
                return False

            return True
    
        res = []
        path = []
        def backtrack(start, dc):
            if dc > 4:
                return

            if start == len(s) and dc == 4:
                res.append(".".join(path))
                return
            
            for i in range(start + 1, min(len(s), start + 3) + 1):

                if isValid(s[start:i]):
                    path.append(s[start:i])
                    backtrack(i, dc + 1)
                    path.pop()

        backtrack(0, 0)
        return res

        #0 1 2 3
        #0 0 0 0

        #backtrack 0, 0 
        #s[0:1] = "0"
        #path = "0".

        #backtrack 1,1
        #s[1:2] = "0"
        #path = "0"."0".

        #backtrack 2,2
        #s[2:3] = "0"
        #path = "0"."0"."0".

        #backtrack 3,3
        ##
