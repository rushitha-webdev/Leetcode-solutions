class Solution {
    public int subarraySum(int[] nums, int k) {
        HashMap<Integer,Integer> freq=new HashMap<>();
        int count = 0;
        int prefix_sum = 0;
        freq.put(0,1);
        for(Integer num:nums){
            prefix_sum+=num;
            int required=prefix_sum-k;
            count+=freq.getOrDefault(required,0);
            freq.put(prefix_sum,freq.getOrDefault(prefix_sum,0)+1);
        }
        return count ;
    }
}