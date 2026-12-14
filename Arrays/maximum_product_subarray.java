class Solution {
    public int maxProduct(int[] nums) {
        if(nums.length == 0){
            return 0 ;
        }
        int previous_max = nums[0];
        int previous_min = nums[0];
        int max_product = nums[0];
        int i = 1;
        while( i <nums.length){
            int a = nums[i];
            int b = previous_max*nums[i];
            int c = previous_min*nums[i];
            int current_max = Math.max(Math.max(a,b),c);
            int current_min = Math.min(Math.min(a,b),c);
            previous_max = current_max;
            previous_min = current_min;
            max_product = Math.max(current_max,max_product);
            i+=1;
        }
        return max_product;
    }
}