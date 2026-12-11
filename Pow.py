class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = 1.0
        power = n
        n = abs(n)
        while(n>0):
            if n%2==1 :
                ans*=x 
            x*=x
            n//=2
        if power<0 :
            return 1/ans 
        return ans

    