# 208. Implement Trie (Prefix Tree) (Medium)
# https://leetcode.com/problems/implement-trie-prefix-tree/

class Trie:

    def __init__(self):
        self.parentDict = {}
        

        

    def insert(self, word: str) -> None:
        cur = self.parentDict
        for char in word:
    
            #build new nested dictionary
            if char not in cur:
                cur[char] = {}

            cur = cur[char]

        cur["valid"] = 1
            
            
            
        

    def search(self, word: str) -> bool:
        cur = self.parentDict
        for char in word:
            if char not in cur:
                return False
            cur = cur[char]

        if "valid" in cur:
            return True
        else:
            return False
            
        
        
    def startsWith(self, prefix: str) -> bool:
        cur = self.parentDict
        for char in prefix:
            if char not in cur:
                return False
            cur = cur[char]
        return True

        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
