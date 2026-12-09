class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        result=list()
        sumn=0

        for i in nums:
            sumn+=i
            result.append(sumn)
        return result
        