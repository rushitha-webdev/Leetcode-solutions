class Solution {
    public double myPow(double x, int n) {
        double ans = 1.0;
        long power = Math.abs((long)n);
        while(power>0){
            if(power%2==1){
                ans*=x;
            }
            x*=x;
            power/=2;
        }
        if(n<0){
            return 1/ans;
        }
        return ans;
    }
}