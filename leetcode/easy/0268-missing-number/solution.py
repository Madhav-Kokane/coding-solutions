class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)

        expected_sum=(n*(n+1))/2
        sumn=0
        for i in nums:
            sumn+=i
        
        return int(expected_sum-sumn)
        