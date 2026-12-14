class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        if(len(nums)==0):
            return 0 
        previous_max = nums[0]
        previous_min = nums[0]
        max_product = nums[0]
        i = 1
        while(i <len(nums)):
            a = nums[i]
            b = nums[i]*previous_max 
            c = nums[i]*previous_min 
            current_max = max(a,b,c)
            current_min = min(a,b,c)
            previous_max = current_max 
            previous_min = current_min 
            max_product = max(max_product,current_max)
            i+=1
        return max_product 