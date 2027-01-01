class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        length=len(nums)
        k=int(k%length)
        nums.reverse()
        m=0
        n=k-1

        while m<n:
            nums[m],nums[n]=nums[n],nums[m]
            m=m+1
            n=n-1
        
        m=k
        n=len(nums)-1

        while m<n:
            nums[m],nums[n]=nums[n],nums[m]
            m=m+1
            n=n-1

        