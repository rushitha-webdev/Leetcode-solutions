class Solution:
    def findMin(self, nums: list[int]) -> int:
        low = 0
        high = len(nums)-1
        ans = float('inf')
        while(low <= high):
            mid = (low+high)//2 
            if(nums[low]<=nums[mid]):
                ans=min(ans,nums[low])
                low = mid+1
            elif(nums[mid]<nums[high]):
                ans=min(nums[mid],ans)
                high=mid-1
        return ans 