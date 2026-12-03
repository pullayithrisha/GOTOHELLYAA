class Solution:
    def sumOfThree(self, num: int) -> list[int]:
        res=[]
        if num%3==0:
            m=num//3
            res.extend([m-1,m,m+1])
        return res