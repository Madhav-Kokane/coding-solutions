class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hashSet=set()
        for i in nums:
            if i in hashSet:
                return True
            else:
                hashSet.add(i)
        return False
        