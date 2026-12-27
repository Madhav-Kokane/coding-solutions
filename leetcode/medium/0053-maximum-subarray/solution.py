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

        