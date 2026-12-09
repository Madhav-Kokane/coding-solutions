# Shuffle the Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the array `nums` consisting of `2n` elements in the form `[x1,x2,...,xn,y1,y2,...,yn]`.

 *Return the array in the form*  `[x1,y1,x2,y2,...,xn,yn]`.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [2,5,1,3,4,7], n = 3
Output: [2,3,5,4,1,7] 
Explanation: Since x1=2, x2=5, x3=1, y1=3, y2=4, y3=7 then the answer is [2,3,5,4,1,7].

```

 **Example 2:** 

```
Input: nums = [1,2,3,4,4,3,2,1], n = 4
Output: [1,4,2,3,3,2,4,1]

```

 **Example 3:** 

```
Input: nums = [1,1,2,2], n = 2
Output: [1,2,1,2]

```

 

 **Constraints:** 

- 1 <= n <= 500
- nums.length == 2n
- 1 <= nums[i] <= 10^3

## Solution

**Language:** Python  
**Runtime:** 63 ms (beats 74.64%)  
**Memory:** 19.2 MB (beats 55.88%)  
**Submitted:** 2026-12-09T10:35:55.263Z  

```py
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result=list()
        ind=0
        y=0
        z=n
        nums_len=len(nums)
        for i in range(0,nums_len):
            if i%2==0:
                result.append(nums[y])
                y+=1
            else:
                result.append(nums[z])
                z+=1

        return result
        # result_list=list()
        # i=0
        # j=n
        # cnt=0
        # while cnt<n:
        #     result_list.append(nums[i])
        #     i+=1
        #     result_list.append(nums[j])
        #     j+=1
        #     cnt+=1
        # return result_list

    
        
```

---

[View on LeetCode](https://leetcode.com/problems/shuffle-the-array/)