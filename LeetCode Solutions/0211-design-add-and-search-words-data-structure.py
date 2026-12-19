# 211. Design Add and Search Words Data Structure (Medium)
# https://leetcode.com/problems/design-add-and-search-words-data-structure/

#trie data structure nested dicts efficient because only lowercase english letters

class WordDictionary:

    def __init__(self):
        self.parentDict = {}

    def addWord(self, word: str) -> None:
        #dog
        curr = self.parentDict
        for char in word:
            if char not in curr:
                curr[char] = {}

            curr = curr[char]

        #mark end of words
        curr["validWord"] = 0

    def search(self, word: str) -> bool:
        curr = self.parentDict
        n = len(word)

        q = deque()
        q.append(curr)
        i = -1

        while q:
            i += 1
            if i == n:
                for node in q:
                    if "validWord" in node:
                        return True
                return False

            for _ in range(len(q)):
                nCurr = q.popleft()

                if word[i] in nCurr:
                    q.append(nCurr[word[i]])

                elif word[i] == ".":
                    for key, value in nCurr.items():
                        if key != "validWord":
                            q.append(value)
        return False
