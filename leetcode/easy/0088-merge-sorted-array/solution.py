class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i=m-1
        j=n-1
        ind=(m+n)-1

        while i>=0 and j>=0:
            if nums1[i]>=nums2[j]:
                nums1[ind]=nums1[i]
                ind=ind-1
                i=i-1
            else:
                nums1[ind]=nums2[j]
                ind=ind-1
                j=j-1
        

        while i>=0:
            nums1[ind]=nums1[i]
            ind=ind-1
            i=i-1

        while j>=0:
            nums1[ind]=nums2[j]
            ind=ind-1
            j=j-1
        
        
            

        