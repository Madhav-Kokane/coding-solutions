class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        # n=len(nums)+1
        
        # result=list()

        # for i in range(1,n):
        #     if i not in nums:
        #         result.append(i)
        # return result
        
        n=len(nums)+1
        result=list()

        s=set()
        for i in nums:
            s.add(i)
            
        for i in range(1,n):
            if i not in s:
                result.append(i)
        return result