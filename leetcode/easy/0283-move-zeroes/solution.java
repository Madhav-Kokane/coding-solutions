class Solution {
    public void moveZeroes(int[] nums) {
        int back=0;
        int front=0;
        for(int i=0;i<nums.length;i++){
            if(nums[i] != 0){
                int temp=nums[front];
                nums[front]=nums[back];
                nums[back]=temp;
                back++;
                front++;
            }else{
                front++;
            }
        }
    }
}