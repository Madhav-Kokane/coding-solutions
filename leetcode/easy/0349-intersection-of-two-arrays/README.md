# Intersection of Two Arrays

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integer arrays `nums1` and `nums2`, return  *an array of their intersection*. Each element in the result must be  **unique**  and you may return the result in  **any order**.

 

Original
Java
 **Example 1:** 

```
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2]

```

 **Example 2:** 

```
Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
Output: [9,4]
Explanation: [4,9] is also accepted.

```

 

 **Constraints:** 

- 1 <= nums1.length, nums2.length <= 1000
- 0 <= nums1[i], nums2[i] <= 1000

## Solution

**Language:** Java  
**Runtime:** 5 ms (beats 27.44%)  
**Memory:** 44.6 MB (beats 56.81%)  
**Submitted:** 2026-12-01T08:37:04.480Z  

```java
class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        HashSet<Integer> mp=new HashSet<>();
        for(int it : nums1){
            mp.add(it);
        }

        List<Integer> list=new ArrayList<>();

        for(int it : nums2){
            if(mp.contains(it)){
                list.add(it);
                mp.remove(it);
            }
        }

        int[] ans=list.stream().mapToInt(Integer::intValue).toArray();
        return ans;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/intersection-of-two-arrays/)