# Majority Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of size `n`, return *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [3,2,3]
Output: 3

```

 **Example 2:** 

```
Input: nums = [2,2,1,1,1,2,2]
Output: 2

```

 

 **Constraints:** 

- `n == nums.length`
- `1 <= n <= 5 * 104`
- `-109 <= nums[i] <= 109`
- The input is generated such that a majority element will exist in the array.

 

 **Follow-up:** Could you solve the problem in linear time and in `O(1)` space?

## Solution

**Language:** Python  
**Runtime:** 12 ms (beats 49.93%)  
**Memory:** 21.6 MB (beats 10.57%)  
**Submitted:** 2026-12-27T11:56:07.898Z  

```py
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt=1
        temp=nums[0]
        for i in range(1,len(nums)):
            if cnt==0:
                temp=nums[i]

            if temp==nums[i]:
                cnt=cnt+1
            else:
                cnt=cnt-1

        return temp
```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)