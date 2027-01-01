# Third Maximum Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer array `nums`.

Return the **third distinct maximum** number in this array. If the third **maximum** does not exist, return the **maximum** number.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [3,2,1]
Output: 1
Explanation:
The first distinct maximum is 3.
The second distinct maximum is 2.
The third distinct maximum is 1.

```

 **Example 2:** 

```
Input: nums = [1,2]
Output: 2
Explanation:
The first distinct maximum is 2.
The second distinct maximum is 1.
The third distinct maximum does not exist, so the maximum (2) is returned instead.

```

 **Example 3:** 

```
Input: nums = [2,2,3,1]
Output: 1
Explanation:
The first distinct maximum is 3.
The second distinct maximum is 2 (both 2's are counted together since they have the same value).
The third distinct maximum is 1.

```

 

 **Constraints:** 

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

 

 **Follow up:** Can you find an `O(n)` solution?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.8 MB (beats 63.76%)  
**Submitted:** 2027-01-01T10:02:42.734Z  

```py
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first=-math.inf
        second=-math.inf
        third=-math.inf

        for i in nums:
            if i>first:
                third=second
                second=first
                first=i
            elif i>second and i<first:
                third=second
                second=i
            elif i>third and i<second:
                third=i
        
        if third==(-math.inf):
            return first
        return third
```

---

[View on LeetCode](https://leetcode.com/problems/third-maximum-number/)