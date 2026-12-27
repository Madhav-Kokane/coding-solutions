class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashMap=dict()

        for i in range(0,len(nums)):
            diff=target-nums[i]
            if diff in hashMap:
                first=hashMap[diff]
                return [first,i]
            else:
                hashMap[nums[i]]=i
        return []
        