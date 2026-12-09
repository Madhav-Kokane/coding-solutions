class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result=list()
        ind=0
        y=0
        z=n
        nums_len=len(nums)
        for i in range(0,nums_len):
            if i%2==0:
                result.append(nums[y])
                y+=1
            else:
                result.append(nums[z])
                z+=1

        return result
        # result_list=list()
        # i=0
        # j=n
        # cnt=0
        # while cnt<n:
        #     result_list.append(nums[i])
        #     i+=1
        #     result_list.append(nums[j])
        #     j+=1
        #     cnt+=1
        # return result_list

    
        