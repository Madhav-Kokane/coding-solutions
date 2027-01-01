class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first=-math.inf
        second=-math.inf
        third=-math.inf

        for i in nums:
            if i>first:
                third=second
                second=first
                first=i
            elif i>second and i<first:
                third=second
                second=i
            elif i>third and i<second:
                third=i
        
        if third==(-math.inf):
            return first
        return third