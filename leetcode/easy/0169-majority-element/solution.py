class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt=1
        temp=nums[0]
        for i in range(1,len(nums)):
            if cnt==0:
                temp=nums[i]
                
            if temp==nums[i]:
                cnt=cnt=1
            else:
                cnt=cnt-1

        return temp