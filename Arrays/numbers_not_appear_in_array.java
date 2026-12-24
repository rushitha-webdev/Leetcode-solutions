class Solution {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        HashSet<Integer> seen = new HashSet<>();
        List<Integer> not_seen = new ArrayList<>();
        for(int i = 0 ; i<nums.length ; i++){
            seen.add(nums[i]);
        }
        for(int i = 1 ; i<=nums.length;i++){
            if(!seen.contains(i)){
                not_seen.add(i);
            }
        }
        return not_seen;
    }
}