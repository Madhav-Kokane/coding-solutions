class Solution {
    public int maximumWealth(int[][] accounts) {
        int rowSize=accounts.length;
        int colsSize=accounts[0].length;

        int maxWealth=Integer.MIN_VALUE;
        for(int i=0;i<rowSize;i++){
            int wealth=0;
            for(int j=0;j<colsSize;j++){
                wealth+=accounts[i][j];
            }
            maxWealth=Math.max(maxWealth,wealth);
        }
        return maxWealth;
    }
}