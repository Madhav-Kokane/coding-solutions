# Maximum Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, find the subarray with the largest sum, and return *its sum*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

```

 **Example 2:** 

```
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

```

 **Example 3:** 

```
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

 

 **Follow up:** If you have figured out the `O(n)` solution, try coding another solution using the **divide and conquer** approach, which is more subtle.

## Solution

**Language:** Python  
**Runtime:** 27 ms (beats 85.80%)  
**Memory:** 31.3 MB (beats 54.36%)  
**Submitted:** 2026-12-27T11:20:40.763Z  

```py
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxSum=-math.inf
        sumn=0
        for i in nums:
            sumn=sumn+i
            maxSum=max(maxSum,sumn)
            if sumn<0:
                sumn=0
        return maxSum

        
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-subarray/)