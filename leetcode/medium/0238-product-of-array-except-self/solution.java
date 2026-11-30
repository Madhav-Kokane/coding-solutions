class Solution {
    public int[] productExceptSelf(int[] nums) {
        int n=nums.length;
        int[] ans=new int[n];
        if(n == 1){
            return ans;
        }

        int[] LtoR=new int[n];
        int prod=1;
        for(int i=0;i<n;i++){
            prod=prod*nums[i];
            LtoR[i]=prod;
        }

        prod=1;
        int[] RtoL=new int[n];
        for(int i=n-1;i>=0;i--){
            prod=prod*nums[i];
            RtoL[i]=prod;
        }

        for(int i=0;i<n;i++){
            if(i==0){
                ans[i]=RtoL[i+1];
            }else if(i == n-1){
                ans[i]=LtoR[i-1];
            }else{
                ans[i]=LtoR[i-1] * RtoL[i+1];
            }
        }
        return ans;
    }
}