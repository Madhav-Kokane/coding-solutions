class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n=nums.size();
        sort(nums.begin(),nums.end());
        vector<vector<int>> result;

        for(int start=0;start<n;start++){
            
            if(start>0 && nums[start]==nums[start-1]){
                continue;
            }

            int high=n-1;
            int mid=start+1;
            while(mid<high){
                int sum=nums[start]+nums[mid]+nums[high];
                if(sum == 0){
                    result.push_back({nums[start],nums[mid],nums[high]});
                    mid++;
                    high--;

                    while(mid<high && nums[mid]==nums[mid-1]){
                        mid++;
                    }

                    while(mid<high && nums[high]==nums[high+1]){
                        high--;
                    }
                }else if(sum<0){
                    mid++;
                }else{
                    high--;
                }
            }
        }
        return result;
       
    }
};