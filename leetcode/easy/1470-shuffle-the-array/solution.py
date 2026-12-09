class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result_list=list()
        i=0
        j=n
        cnt=0
        while cnt<n:
            result_list.append(nums[i])
            i+=1
            result_list.append(nums[j])
            j+=1
            cnt+=1
        return result_list