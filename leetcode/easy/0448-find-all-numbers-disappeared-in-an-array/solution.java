class Solution {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        int n=nums.length;
        boolean[] isPresent=new boolean[n+1];

        for(int it : nums){
            isPresent[it]=true;
        }

        List<Integer> result=new ArrayList<>();
        for(int i=1;i<=n;i++){
            if(!isPresent[i]){
                result.add(i);
            }
        }

        return result;
    }
}