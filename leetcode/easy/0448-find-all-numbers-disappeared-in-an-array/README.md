# Find All Numbers Disappeared in an Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of `n` integers where `nums[i]` is in the range `[1, n]`, return *an array of all the integers in the range* `[1, n]` *that do not appear in* `nums`.

 

Original
Python3
 **Example 1:** 

```
Input:
nums = [4, 3, 2, 7, 8, 2, 3, 1]
Output: [5,6]

```

 **Example 2:** 

```
Input:
nums = [1, 1]
Output: [2]

```

 

 **Constraints:** 

- `n == nums.length`
- `1 <= n <= 105`
- `1 <= nums[i] <= n`

 

 **Follow up:** Could you do it without extra space and in `O(n)` runtime? You may assume the returned list does not count as extra space.

## Solution

**Language:** Python  
**Runtime:** 29 ms (beats 54.48%)  
**Memory:** 31.3 MB (beats 20.83%)  
**Submitted:** 2027-01-01T09:51:02.685Z  

```py
class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        # n=len(nums)+1
        
        # result=list()

        # for i in range(1,n):
        #     if i not in nums:
        #         result.append(i)
        # return result
        
        n=len(nums)+1
        result=list()

        s=set()
        for i in nums:
            s.add(i)
            
        for i in range(1,n):
            if i not in s:
                result.append(i)
        return result
```

---

[View on LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)