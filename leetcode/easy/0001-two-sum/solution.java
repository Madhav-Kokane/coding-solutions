class Solution {
    public int[] twoSum(int[] nums, int target) {
        
        int[] ans=new int[2];
        HashMap<Integer,Integer> hashCheck=new HashMap<>();

        for(int i=0;i<nums.length;i++){
            int diff=target-nums[i];
            if(hashCheck.containsKey(diff)){
                int num1=hashCheck.get(diff);
                int num2=i;
                ans[0]=num1;
                ans[1]=num2;
                return ans;
            }else{
                hashCheck.put(nums[i],i);
            }
        }
        return ans;
    }
}