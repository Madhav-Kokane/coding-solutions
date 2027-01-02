# First Unique Character in a String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s`, find the **first** non-repeating character in it and return its index. If it **does not** exist, return `-1`.

 

Original
Python3
 **Example 1:** 

 **Input:** s = "leetcode"

 **Output:** 0

 **Explanation:** 

The character `'l'` at index 0 is the first character that does not occur at any other index.

 **Example 2:** 

 **Input:** s = "loveleetcode"

 **Output:** 2

 **Example 3:** 

 **Input:** s = "aabb"

 **Output:** -1

 

 **Constraints:** 

- `1 <= s.length <= 105`
- `s` consists of only lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 87 ms (beats 21.28%)  
**Memory:** 19.8 MB (beats 7.77%)  
**Submitted:** 2027-01-02T06:47:12.365Z  

```py
class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash_set={}
        for i in range(0,len(s)):
            hash_set[s[i]]=hash_set.get(s[i],0)+1

        for i in range(0,len(s)):
            if  hash_set.get(s[i]) == 1:
                return i
        return -1
        
```

---

[View on LeetCode](https://leetcode.com/problems/first-unique-character-in-a-string/)