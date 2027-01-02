# Longest Common Prefix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string `""`.

 

Original
Python3
 **Example 1:** 

```
Input: strs = ["flower","flow","flight"]
Output: "fl"

```

 **Example 2:** 

```
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.

```

 

 **Constraints:** 

- `1 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- `strs[i]` consists of only lowercase English letters if it is non-empty.

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 5.90%)  
**Memory:** 19.6 MB (beats 7.59%)  
**Submitted:** 2027-01-02T05:54:26.499Z  

```py
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix=strs[0]

        n=len(strs)
        for i in range(1,n):
            j=0
            current_str=strs[i]
 
            while j<len(prefix) and j<len(current_str) and prefix[j] == current_str[j]:
                j=j+1
            
            prefix="".join(current_str[:j])

            if prefix == "":
                return ""
        return prefix
        
```

---

[View on LeetCode](https://leetcode.com/problems/longest-common-prefix/)