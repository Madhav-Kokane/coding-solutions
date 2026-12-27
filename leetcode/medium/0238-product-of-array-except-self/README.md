# Product of Array Except Self

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, return *an array* `answer` *such that* `answer[i]` *is equal to the product of all the elements of* `nums` *except* `nums[i]`.

The product of any prefix or suffix of `nums` is **guaranteed** to fit in a **32-bit** integer.

You must write an algorithm that runs in `O(n)` time and without using the division operation.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,2,3,4]
Output: [24,12,8,6]

```

 **Example 2:** 

```
Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]

```

 

 **Constraints:** 

- `2 <= nums.length <= 105`
- `-30 <= nums[i] <= 30`
- The input is generated such that `answer[i]` is **guaranteed** to fit in a **32-bit** integer.

 

 **Follow up:**  Can you solve the problem in `O(1)` extra space complexity? (The output array **does not** count as extra space for space complexity analysis.)

## Solution

**Language:** Python  
**Runtime:** 39 ms (beats 18.28%)  
**Memory:** 27.7 MB (beats 13.41%)  
**Submitted:** 2026-12-27T10:37:07.968Z  

```py
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        ltor=[]
        rtol=[]

        prod=1
        for i in nums:
            prod=prod*i
            ltor.append(prod)
        

        prod=1
        for i in range(len(nums)-1,-1,-1):
            prod=prod*nums[i]
            rtol.append(prod)
        rtol.reverse()
        
        result=[]

        for i in range(0,len(nums)):
            if i==0:
                result.append(rtol[i+1])
            elif i==len(nums)-1:
                result.append(ltor[i-1])
            else:
                temp=ltor[i-1]*rtol[i+1]
                result.append(temp)
        return result


        
```

---

[View on LeetCode](https://leetcode.com/problems/product-of-array-except-self/)