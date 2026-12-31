class Solution:
    def mySqrt(self, x: int) -> int:
        left = 1 
        right = x 
        ans = 1
        if x<2 :
            return x 
        while(left <= right):
            mid = (left+right)//2 
            if(mid*mid==x):
                return mid 
            elif(mid*mid > x):
                right = mid-1 
            else:
                ans = mid 
                left = mid+1 
        return int(ans)