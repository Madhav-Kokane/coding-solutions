# Majority Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of size `n`, return  *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

 

Original
Java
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

- n == nums.length
- 1 <= n <= 5 * 104
- -109 <= nums[i] <= 109
- The input is generated such that a majority element will exist in the array.

 

 **Follow-up:**  Could you solve the problem in linear time and in `O(1)` space?

## Solution

**Language:** Java  
**Runtime:** 16 ms (beats 24.20%)  
**Memory:** 54.4 MB (beats 98.27%)  
**Submitted:** 2026-11-30T10:20:49.933Z  

```java
class Solution {
    public int majorityElement(int[] nums) {
        HashMap<Integer,Integer> mp=new HashMap<>();
        int n=nums.length;

        for(int i=0;i<n;i++){
            int num=nums[i];
            mp.put(num,mp.getOrDefault(num,0)+1);
        }

        for(int i=0;i<n;i++){
            int freq=mp.get(nums[i]);
            int req=n/2;
            if(freq>req){
                return nums[i];
            }
        }
        return n/2;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)