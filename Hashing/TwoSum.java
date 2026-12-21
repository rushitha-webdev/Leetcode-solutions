class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer,Integer> freq= new HashMap<>();
        for(int i = 0 ; i <nums.length ; i++){
            int differ = target-nums[i];
            if(!freq.containsKey(differ)){
                freq.put(nums[i],i);
            }
            else{
                return new int[] {freq.get(differ),i};
            }
        }
        return new int[]{};
    }
}