class Solution:
    def maxArea(self, h: list[int]) -> int:
        i=0
        j=len(h)-1
        res=0
        while i<=j:
            he=min(h[i],h[j])
            a=he*(j-i)
            res=max(a,res)
            if h[i]<h[j]:
                i+=1
            else:
                j-=1
        return res

