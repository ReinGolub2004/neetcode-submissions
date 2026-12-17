// 387. First Unique Character in a String (Easy)
// https://leetcode.com/problems/first-unique-character-in-a-string/

class Solution {
public:
    int firstUniqChar(string s) {

        int count[26] = {0};
        for (char c: s) {
            count[c - 'a']++;
        }

        for (int i = 0; i < s.size(); i++) {

            if (count[s[i] - 'a'] == 1){
                return i;
            }
        }
        return -1;

    }
};
