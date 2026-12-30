class Solution {
    public int maxArea(int[] height) {
        int left = 0;
        int right = height.length-1;
        int maxArea = 0;
        while(left < right){
            int Area = Math.min(height[left],height[right])*(right-left);
            maxArea = Math.max(maxArea , Area);
            if(height[right] > height[left]){
                left+=1;
            }
            else{
                right-=1;
            }
        }
        return maxArea ; 
    }
}