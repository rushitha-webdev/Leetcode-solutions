class Solution {
    public int[] sortColors(int[] nums) {
        int low = 0;
        int mid = 0;
        int high = nums.length-1 ;
        int temp;
        while(mid<=high){
            if (nums[mid]==0){
                temp = nums[mid];
                nums[mid]=nums[low];
                nums[low]=temp;
                low+=1;
                mid+=1;
            }
            else if(nums[mid]==1){
                mid+=1;
            }
            else{
                temp = nums[high];
                nums[high] = nums[mid];
                nums[mid] = temp ;
                high-=1;
            }
        }
        return nums;
    }
}