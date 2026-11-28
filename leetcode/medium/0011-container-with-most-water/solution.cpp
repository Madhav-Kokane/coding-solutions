class Solution {
public:
    int maxArea(vector<int>& height) {
        int left=0;
        int right=height.size()-1;
        int maxHold=0;

        while(left<right){
            int new_height=min(height[left],height[right]);
            int width=right-left;

            maxHold=max(maxHold,(new_height*width));

            if(height[left]<height[right]){
                left++;
            }else{
                right--;
            }
        }
        return maxHold;
    }
};