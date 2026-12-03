# 901. Online Stock Span (Medium)
# https://leetcode.com/problems/online-stock-span/

class StockSpanner:

    def __init__(self):
       #initialize needed things
        self.waiting = []
        self.count = -1
        

    def next(self, price: int) -> int:
        
        #keep track of the indices of elements added
        self.count += 1
        
        

        #while loop that goes through waiting popping values less than current price
        while self.waiting and self.waiting[-1][0] <= price:
        #return the difference in the indices of top of stack and value
            self.waiting.pop()
              
                
        if self.waiting:
            span = (self.count - self.waiting[-1][-1])

        else:
            span = self.count + 1


        self.waiting.append((price, self.count))    

        return span
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)


#[100, 80, 60, 70, 60, 75, 85]

#i   #  #ans  #stack
#0  100 1      100 current max
#1  80  1      100 current max
#2  60  1
#3  70  2      
#4  60  1
#5  75  4   #we looked at every day leading up to it that was smaller
#6  85  6
