# Valid Anagram

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.

 

Original
Python3
 **Example 1:** 

 **Input:** s = "anagram", t = "nagaram"

 **Output:** true

 **Example 2:** 

 **Input:** s = "rat", t = "car"

 **Output:** false

 

 **Constraints:** 

- `1 <= s.length, t.length <= 5 * 104`
- `s` and `t` consist of lowercase English letters.

 

 **Follow up:** What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

## Solution

**Language:** Python  
**Runtime:** 13 ms (beats 49.71%)  
**Memory:** 19.6 MB (beats 29.98%)  
**Submitted:** 2027-01-02T05:38:30.563Z  

```py
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        hashMap=dict()
        for i in s:
            hashMap[i]=hashMap.get(i,0)+1
        for i in t:
            if hashMap.get(i,0) > 0:
                hashMap[i] = hashMap[i]-1
            else:
                return False
        return True

```

---

[View on LeetCode](https://leetcode.com/problems/valid-anagram/)