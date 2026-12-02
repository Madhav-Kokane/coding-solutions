class Solution {
    public int heightChecker(int[] heights) {
        int n=heights.length;
        int[] nums=new int[n];

        for(int i=0;i<n;i++){
            nums[i]=heights[i];
        }
        int cnt=0;

        Arrays.sort(nums);
        for(int i=0;i<n;i++){
            if(nums[i] != heights[i]){
                cnt++;
            }
        }
        return cnt;
    }
}