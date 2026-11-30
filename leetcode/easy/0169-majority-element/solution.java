class Solution {
    public int majorityElement(int[] nums) {
        HashMap<Integer,Integer> mp=new HashMap<>();
        int n=nums.length;

        for(int i=0;i<n;i++){
            int num=nums[i];
            mp.put(num,mp.getOrDefault(num,0)+1);
        }

        for(int i=0;i<n;i++){
            int freq=mp.get(nums[i]);
            int req=n/2;
            if(freq>req){
                return nums[i];
            }
        }
        return n/2;
    }
}