class Solution {
    public int missingNumber(int[] nums) {
        int sumn=0;
        int n=nums.length;
        for(int i=0;i<n;i++){
            sumn+=nums[i];
        }

        int totalSumn=(n*(n+1))/2;

        // if((totalSumn-sumn) == 0){
        //     return n;
        // }
        return totalSumn-sumn;
        
    }
}