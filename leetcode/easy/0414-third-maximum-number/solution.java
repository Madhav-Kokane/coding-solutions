class Solution {
    public int thirdMax(int[] nums) {
        long firstMax=Long.MIN_VALUE;
        long secondMax=Long.MIN_VALUE;
        long thirdMax=Long.MIN_VALUE;

        for(int it : nums){
            if(it>firstMax){
                thirdMax=secondMax;
                secondMax=firstMax;
                firstMax=it;
            }else if(it>secondMax && it!=firstMax){
                thirdMax=secondMax;
                secondMax=it;
            }else if(it>thirdMax && it!=secondMax && it!=firstMax){
                thirdMax=it;
            }
        }
        

        if(thirdMax == Long.MIN_VALUE){
            return (int)firstMax;
        }

        return (int)thirdMax;
    }
}