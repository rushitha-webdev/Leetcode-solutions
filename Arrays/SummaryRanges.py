class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        start = 0
        end = 0
        l = []
        if(len(nums) == 0):
            return l 
        while(start<=end and end<len(nums)-1):
            if(nums[end]+1 == nums[end+1]):
                end+=1 
            else:
                if(start==end):
                    str1=str(nums[start])
                else:
                    str1=str(nums[start])+"->"+str(nums[end]) 
                l.append(str1)
                start=end+1 
                end=start 
        if(start==end):
            str1=str(nums[start])
        else:
            str1=str(nums[start])+"->"+str(nums[end])
        l.append(str1)
        return l
