class Solution:
    def findGCD(self, nums: list[int]) -> int:
        min_num = nums[0]
        max_num = nums[0]
        for i in nums:
            min_num = min(min_num,i)
            max_num = max(max_num,i)
        a = min_num
        b = max_num
        while(b>0):
            a,b=b,a%b 
        return a 