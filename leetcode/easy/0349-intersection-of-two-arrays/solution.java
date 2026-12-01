class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        HashSet<Integer> mp=new HashSet<>();
        for(int it : nums1){
            mp.add(it);
        }

        List<Integer> list=new ArrayList<>();

        for(int it : nums2){
            if(mp.contains(it)){
                list.add(it);
                mp.remove(it);
            }
        }

        int[] ans=list.stream().mapToInt(Integer::intValue).toArray();
        return ans;
    }
}