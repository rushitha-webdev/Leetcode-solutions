class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_len=1
        start=0
        def expand(left,right):
            nonlocal start,max_len
            while(left>=0 and right<len(s) and s[left]==s[right]):
                current=right-left+1
                if current>max_len :
                    max_len=current 
                    start=left 
                left-=1
                right+=1
        for i in range(len(s)):
            expand(i,i)
            expand(i,i+1)
        return s[start:start+max_len]