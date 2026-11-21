class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int sumn=0;
        int maxSum=INT_MIN;
        for(int i=0;i<nums.size();i++){
            sumn=sumn+nums[i];
            maxSum=max(maxSum,sumn);

            if(sumn<0){
                sumn=0;
            }
        }

        return maxSum;
    }
};