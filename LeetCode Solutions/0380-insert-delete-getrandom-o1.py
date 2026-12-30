# 380. Insert Delete GetRandom O(1) (Medium)
# https://leetcode.com/problems/insert-delete-getrandom-o1/

class RandomizedSet:

    def __init__(self):
        self.dict = {}
        self.stack = []

    def insert(self, val: int) -> bool:
        if val in self.dict:
            return False

        if not self.stack:
            self.dict[val] = 0
            self.stack.append(val)

        else:
            self.dict[val] = len(self.stack)
            self.stack.append(val)

        return True

    def remove(self, val: int) -> bool:
        if val not in self.dict:
            return False

        if self.stack[-1] == val:
            self.stack.pop()
            del self.dict[val]

        else:

            end = self.stack[-1]
            index = self.dict[val]

            del self.dict[val]

            self.dict[end] = index
            self.stack[index] = end
            self.stack.pop()

        return True

    def getRandom(self) -> int:

       return random.choice(self.stack)

# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
