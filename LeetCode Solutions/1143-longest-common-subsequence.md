# 1143. Longest Common Subsequence: notes

Reference for 2D DP on two strings. Code: [1143-longest-common-subsequence.py](1143-longest-common-subsequence.py)

**What a cell means:** `dp[i][j]` is the longest common subsequence using anything up to position `i` in `text1` and position `j` in `text2`.

**Where a cell comes from**

- Letters match: diagonal + 1
- No match: the bigger of above and left

## Trace: `text1 = "bab"`, `text2 = "abba"`

![Hand-drawn DP table for bab and abba, with an arrow from each cell to the cell it came from](images/1143-lcs-trace.png)

- A diagonal arrow is a match, the only time a letter gets used. Left and up arrows just carry the best so far.
- The bottom-right cell is the answer: 2.
- Following the arrows back to the zeros spells the subsequence in reverse. The tie in the bottom-right corner gives two of them: `ab` and `ba`.

## Things to watch

- **A match goes diagonal, not left + 1.** The left cell may have already used that letter, so it would be counted twice.
- **The extra row and column of zeros keep the edges safe.** With zeros in front, as in the drawing, everything shifts by one, so row `i` is the letter `text1[i - 1]`:

```python
dp = [[0] * (cols + 1) for _ in range(rows + 1)]

for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        if text1[i - 1] == text2[j - 1]:
            dp[i][j] = dp[i - 1][j - 1] + 1
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

return dp[rows][cols]
```

- The submitted solution has no shift. Its zeros are at the end of the table, where Python's index `-1` lands. That works in Python but not in C++ or Java.

**Complexity:** O(m × n) time and space. Each row only needs the row above it, so space can come down to O(n).
