# 49. Group Anagrams (Medium)
# https://leetcode.com/problems/group-anagrams/

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        seen = defaultdict(list)
        result = []

        
        for word in strs:
            seen[tuple(sorted(word))].append(word)

        for wordList in seen.values():
            result.append(wordList)
        return result

                

            

        
        ## Add sorted into to seen

        ## Check if the sorted is in seen

        ## Add to corresponding result list
