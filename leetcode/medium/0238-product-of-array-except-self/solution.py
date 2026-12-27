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


        