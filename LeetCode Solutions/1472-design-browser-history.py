# 1472. Design Browser History (Medium)
# https://leetcode.com/problems/design-browser-history/

class Node:

    def __init__(self, val : str, prev=None, next=None):
        self.next = next
        self.prev = prev
        self.val = val
    



class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = Node(homepage)
        self.curr = self.homepage


    def visit(self, url: str) -> None:
        self.curr.next = Node(url, self.curr)
        self.curr = self.curr.next



        

    def back(self, steps: int) -> str:
        for _ in range(steps):
            if self.curr.prev == None:
                break

            self.curr = self.curr.prev

        return self.curr.val

        

    def forward(self, steps: int) -> str:
        for _ in range(steps):
            if self.curr.next == None:
                break

            self.curr = self.curr.next

        return self.curr.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)
#homepage
