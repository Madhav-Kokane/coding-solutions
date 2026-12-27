# Move Zeroes

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.

 **Note** that you must do this in-place without making a copy of the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]

```

 **Example 2:** 

```
Input: nums = [0]
Output: [0]

```

 

 **Constraints:** 

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

 

 **Follow up:** Could you minimize the total number of operations done?

## Solution

**Language:** Python  
**Runtime:** 4 ms (beats 69.15%)  
**Memory:** 20.5 MB (beats 20.70%)  
**Submitted:** 2026-12-27T10:43:56.036Z  

```py
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        back=0
        front=0
        for front in range(len(nums)):
            if nums[front] != 0:
                nums[back],nums[front]=nums[front],nums[back]
                back=back+1
            
        
            
        
```

---

[View on LeetCode](https://leetcode.com/problems/move-zeroes/)