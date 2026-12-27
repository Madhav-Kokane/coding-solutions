class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        back=0
        front=0
        for front in range(len(nums)):
            if nums[front] != 0:
                nums[back],nums[front]=nums[front],nums[back]
                back=back+1
            
        
            
        