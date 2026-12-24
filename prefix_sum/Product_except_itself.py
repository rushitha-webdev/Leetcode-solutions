class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = [1]*len(nums)
        prefix=1
        for i in range(len(nums)):
            if i!=0:
                prefix*=nums[i-1]
            result[i]*=prefix 
        suffix=1 
        for i in range(len(nums)-1,-1,-1):
            if i!=len(nums)-1 :
                suffix*=nums[i+1]
            result[i]*=suffix 
        return result