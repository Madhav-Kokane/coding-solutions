# 3Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array nums, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, and `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

Notice that the solution set must not contain duplicate triplets.

 

Original
C++
 **Example 1:** 

```
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.

```

 **Example 2:** 

```
Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.

```

 **Example 3:** 

```
Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.

```

 

 **Constraints:** 

- 3 <= nums.length <= 3000
- -105 <= nums[i] <= 105

## Solution

**Language:** C++  
**Runtime:** 48 ms (beats 59.63%)  
**Memory:** 28.9 MB (beats 82.25%)  
**Submitted:** 2026-11-28T13:27:55.587Z  

```cpp
class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n=nums.size();
        sort(nums.begin(),nums.end());
        vector<vector<int>> result;

        for(int start=0;start<n;start++){
            
            if(start>0 && nums[start]==nums[start-1]){
                continue;
            }

            int high=n-1;
            int mid=start+1;
            while(mid<high){
                int sum=nums[start]+nums[mid]+nums[high];
                if(sum == 0){
                    result.push_back({nums[start],nums[mid],nums[high]});
                    mid++;
                    high--;

                    while(mid<high && nums[mid]==nums[mid-1]){
                        mid++;
                    }

                    while(mid<high && nums[high]==nums[high+1]){
                        high--;
                    }
                }else if(sum<0){
                    mid++;
                }else{
                    high--;
                }
            }
        }
        return result;
       
    }
};
```

---

[View on LeetCode](https://leetcode.com/problems/3sum/)