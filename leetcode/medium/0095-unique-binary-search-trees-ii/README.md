# Unique Binary Search Trees II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer `n`, return *all the structurally unique **BST'** s (binary search trees), which has exactly* `n` *nodes of unique values from* `1` *to* `n`. Return the answer in **any order**.

 

Original
C++
 **Example 1:** 

```
Input: n = 3
Output: [[1,null,2,null,3],[1,null,3,2],[2,1,3],[3,1,null,null,2],[3,2,null,1]]

```

 **Example 2:** 

```
Input: n = 1
Output: [[1]]

```

 

 **Constraints:** 

- `1 <= n <= 8`

## Solution

**Language:** C++  
**Runtime:** 9 ms (beats 5.16%)  
**Memory:** 18.9 MB (beats 67.16%)  
**Submitted:** 2026-12-19T09:41:02.073Z  

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
vector<TreeNode*> solve(int start, int end) {

        vector<TreeNode*> ans;

        // Empty subtree
        if (start > end) {
            ans.push_back(NULL);
            return ans;
        }

        // Try every number as root
        for (int i = start; i <= end; i++) {

            vector<TreeNode*> left = solve(start, i - 1);
            vector<TreeNode*> right = solve(i + 1, end);

            // Combine left and right subtrees
            for (auto l : left) {
                for (auto r : right) {

                    TreeNode* root = new TreeNode(i);

                    root->left = l;
                    root->right = r;

                    ans.push_back(root);
                }
            }
        }

        return ans;
    }

    vector<TreeNode*> generateTrees(int n) {
        return solve(1,n);
    }
};
```

---

[View on LeetCode](https://leetcode.com/problems/unique-binary-search-trees-ii/)