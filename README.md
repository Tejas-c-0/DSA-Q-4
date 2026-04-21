# Length of Last Word

## Problem
Given a string `s`, return the length of the last word.
Ignore trailing spaces.

---

## Approach
- Traverse string from the end
- Skip trailing spaces
- Count characters until a space is found

---

## Complexity
- Time: O(n)
- Space: O(1)

---

## Key Insight
Starting from the end avoids unnecessary processing and handles trailing spaces efficiently.

---

## Example
Input: "Hello World   "  
Output: 5

---

## Code
```python
def lengthOfLastWord(s):
    i = len(s) - 1

    while i >= 0 and s[i] == ' ':
        i -= 1

    length = 0

    while i >= 0 and s[i] != ' ':
        length += 1
        i -= 1

    return length
