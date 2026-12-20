class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:   
        for i in range(len(nums)):
            nums[i]=nums[i]*nums[i]
        result=[0]*len(nums) 
        i = 0
        j = len(nums)-1 
        pos = len(nums)-1 
        while(i<j):
            if(nums[i]<nums[j]):
                result[pos]=nums[j]
                j-=1 
            else:
                result[pos]=nums[i]
                i+=1  
            pos-=1 
        result[pos]=nums[i]
        return result 

