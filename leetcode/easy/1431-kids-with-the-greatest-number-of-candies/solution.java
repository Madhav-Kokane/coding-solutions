class Solution {
    public List<Boolean> kidsWithCandies(int[] candies, int extraCandies) {
        int n=candies.length;

        int maxCandies=Integer.MIN_VALUE;
        for(int i=0;i<n;i++){
            maxCandies=Math.max(maxCandies,candies[i]);
        }

        List<Boolean> result=new ArrayList<Boolean>();
        for(int i=0;i<n;i++){
            int temp=candies[i]+extraCandies;
            if(temp >= maxCandies){
                // result.set(i,true);
                result.add(i,true);
            }else{
                // result.set(i,false);
                result.add(i,false);
            }
        }
        return result;
    }
}