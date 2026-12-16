# 127. Word Ladder (Hard)
# https://leetcode.com/problems/word-ladder/

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        #bfs of possible words
        #keep explored possibilities in a set
        
        #hit

        #[hot, dot, dog, lot, log, cog] we have to find every possibility and add it to a bfs queue
        #what defines a word one letter apart
        #every letter except one is the same -> the given words are the same length as begin and end word
        #h i t
        #h o t
        #brute force would be to compare the word to every word in the wordlist letter by letter -> too slow
        #try every character and check if its in wordlist and also not in seen
        q = deque()
        seen = set()
        wordList = set(wordList)
        depth = 1

        q.append(beginWord)
        seen.add(beginWord)
        while q:
            depth += 1
            for _ in range(len(q)):
                node = q.popleft()
                for i in range(len(node)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        listNode = list(node)
                        listNode[i] = c
                        temp = "".join(listNode)

                        if (temp in wordList) and (temp not in seen):
                            if temp == endWord:
                                return depth
                            seen.add(temp)
                            q.append(temp)
        return 0
