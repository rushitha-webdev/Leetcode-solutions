class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1 
        maxArea = 0 
        while(left<right):
            Area = min(height[right],height[left])*(right-left)
            maxArea = max(maxArea,Area)
            if(height[right] > height[left]):
                left+=1 
            else:
                right-=1 
        return maxArea 