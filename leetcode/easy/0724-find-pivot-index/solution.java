class Solution {
    public int pivotIndex(int[] nums) {
        int n=nums.length;
        int sum=0;
        int[] LtoR=new int[n];
        for(int i=0;i<n;i++){
            LtoR[i]=sum;
            sum+=nums[i];
        }

        int[] RtoL=new int[n];
        sum=0;
        for(int i=n-1;i>=0;i--){
            RtoL[i]=sum;
            sum+=nums[i];
        }

        for(int i=0;i<n;i++){
            if(LtoR[i] == RtoL[i]){
                return i;
            }
        }

        return -1;
    }
}