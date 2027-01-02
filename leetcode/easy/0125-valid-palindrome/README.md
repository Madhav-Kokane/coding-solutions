# Valid Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` *if it is a **palindrome**, or* `false` *otherwise*.

 

Original
Python3
 **Example 1:** 

```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

```

 **Example 2:** 

```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

```

 **Example 3:** 

```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

```

 

 **Constraints:** 

- `1 <= s.length <= 2 * 105`
- `s` consists only of printable ASCII characters.

## Solution

**Language:** Python  
**Runtime:** 24 ms (beats 5.27%)  
**Memory:** 33.2 MB (beats 6.62%)  
**Submitted:** 2027-01-02T06:14:34.566Z  

```py
class Solution:
    def check(self,i,j,s) -> bool:
        if i>=j:
            return True
        
        if i<j and not s[i].isalnum():
            return self.check(i+1,j,s)
        
        if i<j and not s[j].isalnum():
            return self.check(i,j-1,s)
        
        if i<j and s[i].lower() != s[j].lower():
            return False
        
        return self.check(i+1,j-1,s)

    
    def isPalindrome(self, s: str) -> bool:
        n=len(s)
        return self.check(0,n-1,s)
        
```

---

[View on LeetCode](https://leetcode.com/problems/valid-palindrome/)